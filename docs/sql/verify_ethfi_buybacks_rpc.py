#!/usr/bin/env python3
"""
Direct Ethereum on-chain verification of ether.fi (ETHFI) Buyback Safe flows.
Mirrors DUNE_SQL_02_ETHFI_COW_BUYBACKS_V2_VERIFIED.sql using:
  - Blockscout Ethereum API v2 (ERC-20 Transfer logs for Buyback Safe)
  - Public Ethereum JSON-RPC (eth_call balanceOf & blockNumber check)
  - DefiLlama Coins API (historical ETHFI USD prices; missing prices stay NULL)
  - Local SQLite (exact 4-CTE SQL aggregation, zero paid SaaS dependencies)
"""

import csv
import json
import sqlite3
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ETHFI_TOKEN = "0xfe0c30065b384f05761f15d0cc899d4f9f9cc0eb"
BUYBACK_SAFE = "0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c"
COW_SETTLEMENT = "0x9008d19f58aabd9ed0d60971565aa8510560ab41"
SETHFI_STAKING = "0x86b5780b606940eb59a062aa85a07959518c0161"
OPS_EOA = "0x9eac7114d1a1eabc4732a886795cfd9e6e35843f"
LZ_MULTICALL = "0xacddac6c77318b615f7f6fb9bb67c6833e9c05f1"
BURN_DEAD = "0x000000000000000000000000000000000000dead"
BURN_ZERO = "0x0000000000000000000000000000000000000000"

START_DATE = "2026-09-01"
OUT_DIR = Path(".")
REPORT_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")

RPC_ENDPOINTS = [
    "https://ethereum-rpc.publicnode.com",
    "https://eth.llamarpc.com",
    "https://rpc.ankr.com/eth",
]


def http_get_json(url: str, timeout: int = 30) -> dict:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "InvestmentResearchVerifier/2.1 (+https://github.com/rebeeva979-cell)",
            "Accept": "application/json",
        },
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def rpc_call(method: str, params: list) -> str:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    last_err = None
    for endpoint in RPC_ENDPOINTS:
        try:
            req = urllib.request.Request(
                endpoint,
                data=payload,
                headers={"Content-Type": "application/json", "User-Agent": "InvestmentResearchVerifier/2.1"},
                method="POST",
            )
            with urllib.request.urlopen(req, timeout=20) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if "result" in data:
                    return data["result"]
                last_err = RuntimeError(f"RPC error from {endpoint}: {data}")
        except Exception as e:
            last_err = e
    raise RuntimeError(f"All RPC endpoints failed for {method}: {last_err}")


def fetch_blockscout_transfers() -> list[dict]:
    base_url = f"https://eth.blockscout.com/api/v2/addresses/{BUYBACK_SAFE}/token-transfers"
    params = {"type": "ERC-20", "token": ETHFI_TOKEN}
    rows = []
    seen = set()
    page = 0

    while True:
        page += 1
        url = f"{base_url}?{urllib.parse.urlencode(params)}"
        data = http_get_json(url)
        items = data.get("items", [])
        if not items:
            break

        for it in items:
            tx_hash = (it.get("transaction_hash") or it.get("tx_hash") or "").lower()
            log_index = int(it.get("log_index", 0))
            key = (tx_hash, log_index)
            if key in seen:
                continue
            seen.add(key)

            ts = it.get("timestamp") or ""
            block_num = int(it.get("block_number") or 0)
            sender = ((it.get("from") or {}).get("hash") or "").lower()
            recipient = ((it.get("to") or {}).get("hash") or "").lower()
            total = it.get("total") or {}
            raw_val = int(total.get("value") or 0)
            decimals = int(total.get("decimals") or 18)
            amount_ethfi = raw_val / (10 ** decimals)

            rows.append({
                "evt_block_time": ts,
                "day": ts[:10],
                "hour_bucket": ts[:13] + ":00:00Z" if len(ts) >= 13 else "",
                "evt_block_number": block_num,
                "evt_tx_hash": tx_hash,
                "evt_index": log_index,
                "sender": sender,
                "recipient": recipient,
                "raw_value": str(raw_val),
                "amount_ethfi": amount_ethfi,
            })

        next_params = data.get("next_page_params")
        if not next_params or page >= 100:
            break
        params = {"type": "ERC-20", "token": ETHFI_TOKEN, **next_params}

    return rows


def fetch_defillama_daily_prices(start_date: str) -> dict[str, float]:
    start_ts = int(datetime.strptime(start_date, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp())
    now_ts = int(datetime.now(timezone.utc).timestamp())
    span_days = max(1, (now_ts - start_ts) // 86400 + 3)
    url = (
        f"https://coins.llama.fi/chart/ethereum:{ETHFI_TOKEN}"
        f"?start={start_ts}&span={span_days}&period=1d&searchWidth=600"
    )
    data = http_get_json(url)
    prices_list = data.get("coins", {}).get(f"ethereum:{ETHFI_TOKEN}", {}).get("prices", [])
    daily = {}
    for p in prices_list:
        d = datetime.fromtimestamp(p["timestamp"], tz=timezone.utc).strftime("%Y-%m-%d")
        daily[d] = float(p["price"])
    return daily


def get_onchain_state() -> tuple[int, float, float]:
    block_hex = rpc_call("eth_blockNumber", [])
    block_num = int(block_hex, 16)

    # balanceOf(BUYBACK_SAFE) -> 0x70a08231 + 32-byte padded address
    call_data = "0x70a08231" + BUYBACK_SAFE[2:].rjust(64, "0")
    bal_hex = rpc_call("eth_call", [{"to": ETHFI_TOKEN, "data": call_data}, "latest"])
    safe_bal = int(bal_hex, 16) / 1e18

    # balanceOf(0xdead)
    dead_data = "0x70a08231" + BURN_DEAD[2:].rjust(64, "0")
    dead_hex = rpc_call("eth_call", [{"to": ETHFI_TOKEN, "data": dead_data}, "latest"])
    dead_bal = int(dead_hex, 16) / 1e18

    return block_num, safe_bal, dead_bal


def run_sqlite_verification(transfers: list[dict], daily_prices: dict[str, float]):
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()

    cur.execute("""
        CREATE TABLE safe_transfers_raw (
            evt_block_time TEXT,
            day TEXT,
            hour_bucket TEXT,
            evt_block_number INTEGER,
            evt_tx_hash TEXT,
            evt_index INTEGER,
            sender TEXT,
            recipient TEXT,
            amount_ethfi REAL,
            PRIMARY KEY (evt_tx_hash, evt_index)
        )
    """)
    cur.execute("""
        CREATE TABLE daily_prices (
            day TEXT PRIMARY KEY,
            price_usd REAL
        )
    """)

    cur.executemany(
        """INSERT OR IGNORE INTO safe_transfers_raw
           (evt_block_time, day, hour_bucket, evt_block_number, evt_tx_hash, evt_index, sender, recipient, amount_ethfi)
           VALUES (:evt_block_time, :day, :hour_bucket, :evt_block_number, :evt_tx_hash, :evt_index, :sender, :recipient, :amount_ethfi)""",
        transfers,
    )
    cur.executemany(
        "INSERT OR REPLACE INTO daily_prices (day, price_usd) VALUES (?, ?)",
        list(daily_prices.items()),
    )

    classification_cte = f"""
    WITH safe_transfers AS (
        SELECT
            evt_block_time,
            day,
            evt_block_number,
            evt_tx_hash,
            evt_index,
            sender,
            recipient,
            amount_ethfi,
            CASE
                WHEN recipient = '{BUYBACK_SAFE}' AND sender = '{COW_SETTLEMENT}'
                    THEN 'buyback_from_cow'
                WHEN recipient = '{BUYBACK_SAFE}'
                    THEN 'other_inflow_to_safe'
                WHEN sender = '{BUYBACK_SAFE}' AND recipient = '{SETHFI_STAKING}'
                    THEN 'outflow_to_sethfi'
                WHEN sender = '{BUYBACK_SAFE}' AND recipient = '{OPS_EOA}'
                    THEN 'outflow_to_ops_eoa'
                WHEN sender = '{BUYBACK_SAFE}' AND recipient = '{LZ_MULTICALL}'
                    THEN 'outflow_to_layerzero'
                WHEN sender = '{BUYBACK_SAFE}' AND recipient IN ('{BURN_DEAD}', '{BURN_ZERO}')
                    THEN 'outflow_to_burn'
                ELSE 'other_outflow_from_safe'
            END AS flow_class
        FROM safe_transfers_raw
        WHERE day >= '{START_DATE}'
          AND (recipient = '{BUYBACK_SAFE}' OR sender = '{BUYBACK_SAFE}')
    ),
    priced_events AS (
        SELECT
            s.*,
            p.price_usd,
            CASE WHEN p.price_usd IS NOT NULL THEN s.amount_ethfi * p.price_usd ELSE NULL END AS amount_usd
        FROM safe_transfers s
        LEFT JOIN daily_prices p ON s.day = p.day
    )
    """

    # 1. Summary by flow_class (since START_DATE)
    summary_by_class = cur.execute(classification_cte + """
        SELECT
            flow_class,
            COUNT(*) AS transfer_events,
            COUNT(DISTINCT evt_tx_hash) AS unique_txs,
            ROUND(SUM(amount_ethfi), 4) AS total_ethfi,
            ROUND(SUM(amount_usd), 2) AS total_usd_known,
            COUNT(CASE WHEN price_usd IS NULL THEN 1 END) AS missing_price_events,
            MIN(day) AS first_day,
            MAX(day) AS last_day
        FROM priced_events
        GROUP BY flow_class
        ORDER BY total_ethfi DESC
    """).fetchall()

    # 2. All-time totals (without date filter) to reconcile with current balanceOf(Buyback Safe)
    all_time_recon = cur.execute(f"""
        SELECT
            COUNT(*) AS total_events,
            MIN(day) AS first_day,
            MAX(day) AS last_day,
            ROUND(SUM(CASE WHEN recipient = '{BUYBACK_SAFE}' THEN amount_ethfi ELSE 0 END), 6) AS total_in,
            ROUND(SUM(CASE WHEN sender = '{BUYBACK_SAFE}' THEN amount_ethfi ELSE 0 END), 6) AS total_out
        FROM safe_transfers_raw
    """).fetchone()

    # 3. Daily table (mirrors DuneSQL V2)
    daily_rows = cur.execute(classification_cte + """
        SELECT
            day,
            COUNT(DISTINCT CASE WHEN flow_class = 'buyback_from_cow' THEN evt_tx_hash END) AS cow_buyback_txs,
            ROUND(SUM(CASE WHEN flow_class = 'buyback_from_cow' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_bought_cow,
            ROUND(SUM(CASE WHEN flow_class = 'buyback_from_cow' THEN amount_usd END), 2) AS usd_bought_cow,
            ROUND(SUM(CASE WHEN flow_class = 'other_inflow_to_safe' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_other_inflow,
            ROUND(SUM(CASE WHEN flow_class = 'outflow_to_sethfi' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_sethfi,
            ROUND(SUM(CASE WHEN flow_class = 'outflow_to_ops_eoa' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_ops_eoa,
            ROUND(SUM(CASE WHEN flow_class = 'outflow_to_layerzero' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_to_layerzero,
            ROUND(SUM(CASE WHEN flow_class = 'outflow_to_burn' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_burned,
            ROUND(SUM(CASE WHEN flow_class = 'other_outflow_from_safe' THEN amount_ethfi ELSE 0 END), 2) AS ethfi_other_outflow,
            COUNT(CASE WHEN flow_class = 'buyback_from_cow' AND price_usd IS NULL THEN 1 END) AS missing_price_events
        FROM priced_events
        GROUP BY day
        ORDER BY day DESC
    """).fetchall()

    # 4. Top 10 latest CoW buybacks for manual Etherscan check
    sample_10_cow = cur.execute(classification_cte + """
        SELECT evt_block_time, evt_block_number, evt_tx_hash, evt_index,
               ROUND(amount_ethfi, 4) AS amount_ethfi,
               ROUND(price_usd, 4) AS price_usd,
               ROUND(amount_usd, 2) AS amount_usd
        FROM priced_events
        WHERE flow_class = 'buyback_from_cow'
        ORDER BY evt_block_time DESC
        LIMIT 10
    """).fetchall()

    # 5. Any unknown/other counterparties (to make sure we didn't miss a new staking/ops contract)
    other_counterparties = cur.execute(classification_cte + """
        SELECT
            flow_class,
            CASE WHEN flow_class LIKE '%inflow%' THEN sender ELSE recipient END AS counterparty,
            COUNT(*) AS events,
            ROUND(SUM(amount_ethfi), 2) AS total_ethfi,
            MIN(day) AS first_day,
            MAX(day) AS last_day
        FROM priced_events
        WHERE flow_class IN ('other_inflow_to_safe', 'other_outflow_from_safe')
        GROUP BY 1, 2
        ORDER BY total_ethfi DESC
        LIMIT 10
    """).fetchall()

    conn.close()
    return summary_by_class, all_time_recon, daily_rows, sample_10_cow, other_counterparties


def main():
    print("[1/4] Fetching ETHFI Buyback Safe ERC-20 transfers from Blockscout v2...")
    transfers = fetch_blockscout_transfers()
    print(f"      Retrieved {len(transfers)} unique ETHFI transfer events touching Buyback Safe.")

    print("[2/4] Querying Ethereum RPC for current block & balanceOf(Buyback Safe, 0xdead)...")
    block_num, safe_bal, dead_bal = get_onchain_state()
    print(f"      Block #{block_num} | Buyback Safe balance: {safe_bal:,.4f} ETHFI | 0xdead balance: {dead_bal:,.4f} ETHFI")

    print("[3/4] Fetching historical daily ETHFI USD prices from DefiLlama...")
    daily_prices = fetch_defillama_daily_prices(START_DATE)
    print(f"      Retrieved {len(daily_prices)} daily price points.")

    print("[4/4] Running local SQLite 4-CTE verification (exact mirror of DuneSQL V2)...")
    summary_by_class, all_time_recon, daily_rows, sample_10_cow, other_cp = run_sqlite_verification(
        transfers, daily_prices
    )

    # Save raw CSV
    raw_csv = OUT_DIR / f"ethfi_buyback_safe_transfers_{REPORT_DATE}.csv"
    with open(raw_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(
            f,
            fieldnames=[
                "evt_block_time", "day", "hour_bucket", "evt_block_number",
                "evt_tx_hash", "evt_index", "sender", "recipient", "raw_value", "amount_ethfi",
            ],
        )
        w.writeheader()
        w.writerows(transfers)

    # Save daily SQL CSV
    daily_csv = OUT_DIR / f"ethfi_buyback_safe_daily_sql_{REPORT_DATE}.csv"
    with open(daily_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "day", "cow_buyback_txs", "ethfi_bought_cow", "usd_bought_cow",
            "ethfi_other_inflow", "ethfi_to_sethfi", "ethfi_to_ops_eoa",
            "ethfi_to_layerzero", "ethfi_burned", "ethfi_other_outflow", "missing_price_events",
        ])
        w.writerows(daily_rows)

    # Reconciliation math
    all_events, all_first, all_last, total_in, total_out = all_time_recon
    net_from_logs = (total_in or 0.0) - (total_out or 0.0)
    recon_diff = abs(net_from_logs - safe_bal)

    # Build Markdown verification report
    md_path = OUT_DIR / f"ETHFI_BUYBACK_SAFE_VERIFICATION_{REPORT_DATE}.md"
    lines = [
        f"# ETHFI Buyback Safe — On-Chain RPC + Local SQL Verification ({REPORT_DATE})",
        "",
        f"- **Execution Method:** Blockscout Ethereum API v2 (`Transfer` logs) + Ethereum JSON-RPC (`eth_call balanceOf` at block `{block_num}`) + DefiLlama daily USD prices + Local SQLite (exact 4-CTE mirror of `DUNE_SQL_02_ETHFI_COW_BUYBACKS_V2_VERIFIED.sql`).",
        f"- **Token:** `ETHFI` (`{ETHFI_TOKEN}`, 18 decimals)",
        f"- **Buyback Safe:** `{BUYBACK_SAFE}`",
        f"- **Analysis Window:** `{START_DATE}` → `{REPORT_DATE}` (UTC)",
        "",
        "## 1. Balance Reconciliation (All-Time Logs vs Live RPC `balanceOf`)",
        f"- All-time ETHFI transfer events touching Buyback Safe: **{all_events}** (`{all_first}` → `{all_last}`)",
        f"- Cumulative Inflows (logs): **{total_in:,.4f} ETHFI**",
        f"- Cumulative Outflows (logs): **{total_out:,.4f} ETHFI**",
        f"- Implied Balance (`In - Out`): **{net_from_logs:,.4f} ETHFI**",
        f"- Live RPC `balanceOf(Buyback Safe)` at block `{block_num}`: **{safe_bal:,.4f} ETHFI**",
        f"- **Reconciliation Diff:** `{recon_diff:,.6f} ETHFI` ({'PASS — exact match' if recon_diff < 0.01 else 'CHECK — pagination or non-standard mint/burn'})",
        f"- Live RPC `balanceOf(0xdead)`: **{dead_bal:,.4f} ETHFI**",
        "",
        f"## 2. Flow Classification Since `{START_DATE}` (SQLite 4-CTE Output)",
        "",
        "| `flow_class` | Events | Unique Txs | Total ETHFI | Total USD (known) | Missing Price Events | Period |",
        "|---|---:|---:|---:|---:|---:|---|",
    ]
    for r in summary_by_class:
        fc, ev, txs, ethfi_amt, usd_amt, miss, d1, d2 = r
        usd_str = f"${usd_amt:,.2f}" if usd_amt is not None else "NULL"
        lines.append(f"| `{fc}` | {ev} | {txs} | {ethfi_amt:,.2f} | {usd_str} | {miss} | {d1} → {d2} |")

    if other_cp:
        lines += [
            "",
            "## 3. Unclassified / Other Counterparties (Check for New Contracts)",
            "",
            "| `flow_class` | Counterparty Address | Events | Total ETHFI | Period |",
            "|---|---|---:|---:|---|",
        ]
        for fc, cp, ev, amt, d1, d2 in other_cp:
            lines.append(f"| `{fc}` | [`{cp}`](https://etherscan.io/address/{cp}) | {ev} | {amt:,.2f} | {d1} → {d2} |")

    lines += [
        "",
        "## 4. Sample of 10 Latest CoW Buyback Transactions (for Manual Etherscan Check)",
        "",
        "| # | UTC Time | Block | ETHFI Bought | Daily Price | Est. USD | Etherscan Tx |",
        "|---:|---|---:|---:|---:|---:|---|",
    ]
    for idx, r in enumerate(sample_10_cow, 1):
        ts, blk, txh, lidx, amt, prc, usd = r
        prc_s = f"${prc:.4f}" if prc is not None else "NULL"
        usd_s = f"${usd:,.2f}" if usd is not None else "NULL"
        lines.append(
            f"| {idx} | `{ts}` | `{blk}` | {amt:,.4f} | {prc_s} | {usd_s} | [`{txh[:10]}…{txh[-6:]}`](https://etherscan.io/tx/{txh}) |"
        )

    lines += [
        "",
        "## 5. Output Files",
        f"- Raw transfers CSV: `{raw_csv}`",
        f"- Daily SQL summary CSV: `{daily_csv}`",
        f"- Script: `{OUT_DIR / 'verify_ethfi_buybacks_rpc.py'}`",
    ]

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nDONE! Report written to: {md_path}")
    print("\n--- SUMMARY BY FLOW CLASS ---")
    for r in summary_by_class:
        print(r)
    print("\n--- RECONCILIATION ---")
    print(f"In={total_in:,.4f} | Out={total_out:,.4f} | Net={net_from_logs:,.4f} | Live RPC Safe={safe_bal:,.4f} | Diff={recon_diff:,.6f} | 0xdead={dead_bal:,.4f}")
    print("\n--- OTHER COUNTERPARTIES ---")
    for r in other_cp:
        print(r)


if __name__ == "__main__":
    main()
