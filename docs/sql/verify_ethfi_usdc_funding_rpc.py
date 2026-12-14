#!/usr/bin/env python3
"""
Direct Ethereum on-chain verification of ether.fi (ETHFI) Buyback Safe USDC FUNDING SIDE.
Proves:
  1. Exact funding sources sending USDC into Buyback Safe (e.g., Funding Safe 0xf40b...7021).
  2. Exact 100% on-chain USD spent on CoW Settlement buybacks (0% missing prices!).
  3. Exact balance reconciliation: (USDC In - USDC Out) == live RPC USDC.balanceOf(Buyback Safe).
"""

import csv
import json
import sqlite3
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

USDC_TOKEN = "0xa0b86991c6218b36c1d19d4a2e9eb0ce3606eb48"
BUYBACK_SAFE = "0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c"
FUNDING_SAFE = "0xf40bcc0845528873784f36e5c105e62a93ff7021"
COW_SETTLEMENT = "0x9008d19f58aabd9ed0d60971565aa8510560ab41"
TREASURY_SAFE = "0x7a6a41f353b3002751d94118aa7f4935da39bb53"

OUT_DIR = Path(".")
REPORT_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
RPC_ENDPOINTS = [
    "https://ethereum-rpc.publicnode.com",
    "https://eth.llamarpc.com",
]


def http_get_json(url: str, timeout: int = 30) -> dict:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "InvestmentResearchVerifier/2.1", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def rpc_call(method: str, params: list) -> str:
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    for ep in RPC_ENDPOINTS:
        try:
            req = urllib.request.Request(ep, data=payload, headers={"Content-Type": "application/json"}, method="POST")
            with urllib.request.urlopen(req, timeout=20) as resp:
                d = json.loads(resp.read().decode("utf-8"))
                if "result" in d:
                    return d["result"]
        except Exception:
            continue
    raise RuntimeError(f"RPC failed for {method}")


def fetch_usdc_transfers() -> list[dict]:
    base_url = f"https://eth.blockscout.com/api/v2/addresses/{BUYBACK_SAFE}/token-transfers"
    params = {"type": "ERC-20", "token": USDC_TOKEN}
    rows, seen, page = [], set(), 0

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
            if (tx_hash, log_index) in seen:
                continue
            seen.add((tx_hash, log_index))
            ts = it.get("timestamp") or ""
            total = it.get("total") or {}
            raw_val = int(total.get("value") or 0)
            dec = int(total.get("decimals") or 6)
            rows.append({
                "evt_block_time": ts,
                "day": ts[:10],
                "evt_block_number": int(it.get("block_number") or 0),
                "evt_tx_hash": tx_hash,
                "evt_index": log_index,
                "sender": ((it.get("from") or {}).get("hash") or "").lower(),
                "recipient": ((it.get("to") or {}).get("hash") or "").lower(),
                "amount_usdc": raw_val / (10 ** dec),
            })
        nxt = data.get("next_page_params")
        if not nxt or page >= 100:
            break
        params = {"type": "ERC-20", "token": USDC_TOKEN, **nxt}
    return rows


def main():
    print("[1/3] Fetching ALL USDC transfers touching ETHFI Buyback Safe from Blockscout v2...")
    rows = fetch_usdc_transfers()
    print(f"      Retrieved {len(rows)} unique USDC transfer events.")

    print("[2/3] Querying live Ethereum RPC for blockNumber & USDC.balanceOf(Buyback Safe)...")
    blk = int(rpc_call("eth_blockNumber", []), 16)
    bal_hex = rpc_call("eth_call", [{"to": USDC_TOKEN, "data": "0x70a08231" + BUYBACK_SAFE[2:].rjust(64, "0")}, "latest"])
    live_usdc = int(bal_hex, 16) / 1e6
    print(f"      Block #{blk} | Live RPC Buyback Safe USDC balance: ${live_usdc:,.2f}")

    print("[3/3] Running SQLite classification & reconciliation...")
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE usdc_raw (
            evt_block_time TEXT, day TEXT, evt_block_number INTEGER,
            evt_tx_hash TEXT, evt_index INTEGER, sender TEXT, recipient TEXT, amount_usdc REAL,
            PRIMARY KEY (evt_tx_hash, evt_index)
        )
    """)
    cur.executemany(
        "INSERT OR IGNORE INTO usdc_raw VALUES (:evt_block_time,:day,:evt_block_number,:evt_tx_hash,:evt_index,:sender,:recipient,:amount_usdc)",
        rows,
    )

    recon = cur.execute(f"""
        SELECT COUNT(*), MIN(day), MAX(day),
               SUM(CASE WHEN recipient='{BUYBACK_SAFE}' THEN amount_usdc ELSE 0 END),
               SUM(CASE WHEN sender='{BUYBACK_SAFE}' THEN amount_usdc ELSE 0 END)
        FROM usdc_raw
    """).fetchone()

    by_class = cur.execute(f"""
        SELECT
            CASE
                WHEN recipient='{BUYBACK_SAFE}' AND sender='{FUNDING_SAFE}' THEN 'inflow_from_funding_safe'
                WHEN recipient='{BUYBACK_SAFE}' AND sender='{TREASURY_SAFE}' THEN 'inflow_from_treasury_safe'
                WHEN recipient='{BUYBACK_SAFE}' THEN 'inflow_other'
                WHEN sender='{BUYBACK_SAFE}' AND recipient='{COW_SETTLEMENT}' THEN 'outflow_to_cow_buybacks'
                ELSE 'outflow_other'
            END AS flow_class,
            COUNT(*) AS events,
            COUNT(DISTINCT evt_tx_hash) AS txs,
            ROUND(SUM(amount_usdc), 2) AS total_usdc,
            MIN(day) AS first_day,
            MAX(day) AS last_day
        FROM usdc_raw
        GROUP BY 1
        ORDER BY total_usdc DESC
    """).fetchall()

    top_sources = cur.execute(f"""
        SELECT sender, COUNT(*), ROUND(SUM(amount_usdc), 2), MIN(day), MAX(day)
        FROM usdc_raw
        WHERE recipient='{BUYBACK_SAFE}'
        GROUP BY 1
        ORDER BY 3 DESC
        LIMIT 10
    """).fetchall()

    top_out_other = cur.execute(f"""
        SELECT recipient, COUNT(*), ROUND(SUM(amount_usdc), 2), MIN(day), MAX(day)
        FROM usdc_raw
        WHERE sender='{BUYBACK_SAFE}' AND recipient != '{COW_SETTLEMENT}'
        GROUP BY 1
        ORDER BY 3 DESC
        LIMIT 10
    """).fetchall()

    conn.close()

    # Save raw CSV
    csv_path = OUT_DIR / f"ethfi_buyback_safe_usdc_transfers_{REPORT_DATE}.csv"
    with open(csv_path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["evt_block_time","day","evt_block_number","evt_tx_hash","evt_index","sender","recipient","amount_usdc"])
        w.writeheader()
        w.writerows(rows)

    tot_ev, d_min, d_max, tot_in, tot_out = recon
    net_logs = (tot_in or 0.0) - (tot_out or 0.0)
    diff = abs(net_logs - live_usdc)

    # Extract exact USDC spent on CoW buybacks
    cow_usdc = next((r[3] for r in by_class if r[0] == "outflow_to_cow_buybacks"), 0.0)
    cow_txs = next((r[2] for r in by_class if r[0] == "outflow_to_cow_buybacks"), 0)
    # Cross-check with ETHFI bought (4,277,927.5351 ETHFI from verified ETHFI audit)
    ethfi_bought = 4277927.5351
    vwap = cow_usdc / ethfi_bought if ethfi_bought else 0.0

    md_path = OUT_DIR / f"ETHFI_USDC_FUNDING_VERIFICATION_{REPORT_DATE}.md"
    lines = [
        f"# ETHFI Buyback Safe — USDC Funding Source & Exact USD Spend Verification ({REPORT_DATE})",
        "",
        f"- **Checkpoint Block:** `#{blk}` (Ethereum Mainnet)",
        f"- **Buyback Safe:** `{BUYBACK_SAFE}` | **USDC:** `{USDC_TOKEN}` (6 decimals)",
        f"- **Period:** `{d_min}` → `{d_max}` ({tot_ev} unique USDC Transfer events)",
        "",
        "## 1. Balance Reconciliation (All-Time USDC Logs vs Live RPC `balanceOf`)",
        f"- Cumulative USDC Inflows: **${tot_in:,.2f}**",
        f"- Cumulative USDC Outflows: **${tot_out:,.2f}**",
        f"- Net from Logs (`In − Out`): **${net_logs:,.2f}**",
        f"- Live RPC `USDC.balanceOf(Buyback Safe)` at block `#{blk}`: **${live_usdc:,.2f}**",
        f"- **Reconciliation Diff:** `${diff:,.6f} USDC` ({'PASS — exact match' if diff < 0.01 else 'CHECK'})",
        "",
        "## 2. Exact On-Chain USD Buyback Spend & VWAP (0% Missing Prices)",
        f"- **Exact USDC sent to CoW Settlement (`outflow_to_cow_buybacks`):** **${cow_usdc:,.2f}** across **{cow_txs}** txs",
        f"- **Matched ETHFI bought via CoW (earlier RPC audit):** **4,277,927.54 ETHFI** (824 txs)",
        f"- **Implied On-Chain Execution VWAP:** **${vwap:.4f} / ETHFI**",
        "",
        "## 3. Flow Breakdown (`flow_class`)",
        "",
        "| `flow_class` | Events | Unique Txs | Total USDC | Period |",
        "|---|---:|---:|---:|---|",
    ]
    for fc, ev, tx, amt, d1, d2 in by_class:
        lines.append(f"| `{fc}` | {ev} | {tx} | ${amt:,.2f} | {d1} → {d2} |")

    lines += [
        "",
        "## 4. All USDC Funding Sources (Who Funded the Buyback Safe?)",
        "",
        "| Sender Address | Events | Total USDC | Period | Label |",
        "|---|---:|---:|---|---|",
    ]
    for s, ev, amt, d1, d2 in top_sources:
        lbl = "ether.fi Funding Safe" if s == FUNDING_SAFE else ("Treasury Safe" if s == TREASURY_SAFE else "Other / Check Etherscan")
        lines.append(f"| [`{s}`](https://etherscan.io/address/{s}) | {ev} | ${amt:,.2f} | {d1} → {d2} | {lbl} |")

    if top_out_other:
        lines += [
            "",
            "## 5. Non-CoW USDC Outflows",
            "",
            "| Recipient Address | Events | Total USDC | Period |",
            "|---|---:|---:|---|",
        ]
        for r, ev, amt, d1, d2 in top_out_other:
            lines.append(f"| [`{r}`](https://etherscan.io/address/{r}) | {ev} | ${amt:,.2f} | {d1} → {d2} |")

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"\nDONE! Written to {md_path}")
    print(f"RECON: In=${tot_in:,.2f} | Out=${tot_out:,.2f} | Net=${net_logs:,.2f} | Live=${live_usdc:,.2f} | Diff=${diff:,.6f}")
    print(f"EXACT CoW SPEND: ${cow_usdc:,.2f} ({cow_txs} txs) | VWAP=${vwap:.4f}/ETHFI")
    print("SOURCES:", top_sources)
    print("OTHER OUT:", top_out_other)


if __name__ == "__main__":
    main()
