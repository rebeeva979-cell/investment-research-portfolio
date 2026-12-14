#!/usr/bin/env python3
"""
Direct Ethereum Archive RPC verification of Uniswap (UNI) Effective Burns (0xdead),
Timelock Treasury Deltas, L1 Bridge Escrows, and Latest Burn Tx Hashes.
Method:
  - Because 0x000...dEaD has no private key, balanceOf(0xdead, B2) - balanceOf(0xdead, B1)
    is mathematically exact with zero missed logs or indexer gaps.
  - Also fetches recent UNI -> 0xdead Transfer logs via eth_getLogs for Etherscan spot-checks.
"""

import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UNI_TOKEN = "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"
BURN_DEAD = "0x000000000000000000000000000000000000dead"
TIMELOCK = "0x1a9c8182c09f50c8318d769245bea52c32be35bc"
TRANSFER_TOPIC = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
DEAD_TOPIC = "0x" + BURN_DEAD[2:].rjust(64, "0")

BRIDGES = [
    ("Arbitrum L1 Gateway", "0xa3a7b6f88361f48403514059f1f16c8e78d60eec"),
    ("Optimism L1 Bridge", "0x99c9fc46f92e8a1c0dec1b1747d010903e884be1"),
    ("Base L1 Bridge", "0x3154cf16ccdb4c6d922629664174b904d80f2c35"),
    ("Polygon ERC20Predicate", "0x40ec5b33f54e0e8a33a975908c5ba1c14e5bbbdf"),
]

OUT_DIR = Path(".")
REPORT_DATE = datetime.now(timezone.utc).strftime("%Y-%m-%d")
RPC_ENDPOINTS = ["https://rpc.mevblocker.io", "https://eth.drpc.org", "https://ethereum-rpc.publicnode.com"]
HEADERS = {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}


def rpc_call(method: str, params: list):
    time.sleep(0.35)
    payload = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode("utf-8")
    last_err = None
    for ep in RPC_ENDPOINTS:
        try:
            req = urllib.request.Request(ep, data=payload, headers=HEADERS, method="POST")
            with urllib.request.urlopen(req, timeout=25) as r:
                d = json.loads(r.read().decode("utf-8"))
                if "result" in d and d["result"] is not None:
                    return d["result"]
                last_err = d
        except Exception as e:
            last_err = e
    raise RuntimeError(f"RPC failed for {method}: {last_err}")


def bal_at(addr: str, block_tag: str) -> float:
    data = "0x70a08231" + addr[2:].rjust(64, "0")
    return int(rpc_call("eth_call", [{"to": UNI_TOKEN, "data": data}, block_tag]), 16) / 1e18


def blk_ts(blk: int) -> int:
    return int(rpc_call("eth_getBlockByNumber", [hex(blk), False])["timestamp"], 16)


def main():
    head = int(rpc_call("eth_blockNumber", []), 16)
    head_ts = blk_ts(head)
    tot_sup = int(rpc_call("eth_call", [{"to": UNI_TOKEN, "data": "0x18160ddd"}, hex(head)]), 16) / 1e18

    print(f"[1/3] Archive RPC Checkpoints anchored at block #{head} ({datetime.fromtimestamp(head_ts, tz=timezone.utc).strftime('%Y-%m-%d %H:%M UTC')})")
    offsets = [0, 7, 14, 30, 60, 90]
    pts = {}
    for d in offsets:
        bn = head - int(d * 86400 / 12.02)
        ts = blk_ts(bn)
        dt = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d")
        dead_b = bal_at(BURN_DEAD, hex(bn))
        tl_b = bal_at(TIMELOCK, hex(bn))
        pts[d] = {"days_ago": d, "block": bn, "date": dt, "dead": dead_b, "timelock": tl_b}
        print(f"      -{d:2d}d | blk #{bn} ({dt}) | 0xdead={dead_b:14,.2f} | Timelock={tl_b:14,.2f}")

    # Live 4 L1 Bridge Escrows
    br_bals = [(name, a, bal_at(a, hex(head))) for name, a in BRIDGES]
    tot_br = sum(x[2] for x in br_bals)

    # Deltas
    burn_7d = pts[0]["dead"] - pts[7]["dead"]
    burn_14d = pts[0]["dead"] - pts[14]["dead"]
    burn_30d = pts[0]["dead"] - pts[30]["dead"]
    burn_30_60 = pts[30]["dead"] - pts[60]["dead"]
    burn_60_90 = pts[60]["dead"] - pts[90]["dead"]
    burn_90d = pts[0]["dead"] - pts[90]["dead"]
    tl_delta_90d = pts[0]["timelock"] - pts[90]["timelock"]

    # Fetch recent burn txs in small 5,000-block steps (up to 60,000 blocks back = ~8 days)
    print("[2/3] Fetching latest UNI -> 0xdead Transfer logs via eth_getLogs (last ~8 days)...")
    logs = []
    cur = head
    for _ in range(12):
        frm = max(0, cur - 4999)
        try:
            batch = rpc_call("eth_getLogs", [{
                "address": UNI_TOKEN,
                "fromBlock": hex(frm),
                "toBlock": hex(cur),
                "topics": [TRANSFER_TOPIC, None, DEAD_TOPIC],
            }])
            logs.extend(batch)
        except Exception as e:
            print(f"      WARN eth_getLogs {frm}..{cur}: {e}")
            break
        cur = frm - 1
        if len(logs) >= 15:
            break

    # Deduplicate and sort newest first
    seen, recent_txs = set(), []
    for lg in logs:
        txh = lg["transactionHash"].lower()
        lidx = int(lg["logIndex"], 16)
        if (txh, lidx) in seen:
            continue
        seen.add((txh, lidx))
        bn = int(lg["blockNumber"], 16)
        sender = "0x" + lg["topics"][1][-40:].lower()
        amt = int(lg["data"], 16) / 1e18
        recent_txs.append((bn, lidx, txh, sender, amt))
    recent_txs.sort(key=lambda x: (x[0], x[1]), reverse=True)

    sample_10 = []
    for bn, lidx, txh, sender, amt in recent_txs[:10]:
        ts = blk_ts(bn)
        dt = datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%d %H:%M:%S")
        sample_10.append((dt, bn, txh, sender, amt))

    print(f"      Found {len(recent_txs)} recent UNI burn events; top 10 timestamped.")

    # Save report
    md_path = OUT_DIR / f"UNI_BURN_LOGS_VERIFICATION_{REPORT_DATE}.md"
    lines = [
        f"# UNI Effective Burn (`0xdead`) & Timelock — Direct Archive RPC Verification ({REPORT_DATE})",
        "",
        f"- **Checkpoint Block:** `#{head}` (`{datetime.fromtimestamp(head_ts, tz=timezone.utc).strftime('%Y-%m-%d %H:%M UTC')}`)",
        "- **Method:** Direct Ethereum Archive RPC (`eth_call balanceOf` at exact historical blocks + `eth_getLogs` for latest Etherscan tx hashes). Zero third-party indexers.",
        "",
        "## 1. Exact On-Chain Burn Pace (Archive RPC `0xdead` Deltas)",
        "",
        "| Window | Period | Exact Burned UNI | Annualized Pace (UNI/yr) | Daily Avg (UNI/d) |",
        "|---|---|---:|---:|---:|",
        f"| **Last 7d** | `{pts[7]['date']} → {pts[0]['date']}` | **{burn_7d:,.2f}** | {burn_7d*365/7:,.0f} | {burn_7d/7:,.1f} |",
        f"| **Last 14d (Dec)** | `{pts[14]['date']} → {pts[0]['date']}` | **{burn_14d:,.2f}** | {burn_14d*365/14:,.0f} | {burn_14d/14:,.1f} |",
        f"| **Last 30d** | `{pts[30]['date']} → {pts[0]['date']}` | **{burn_30d:,.2f}** | {burn_30d*365/30:,.0f} | {burn_30d/30:,.1f} |",
        f"| **Prior 30d (30–60d)** | `{pts[60]['date']} → {pts[30]['date']}` | **{burn_30_60:,.2f}** | {burn_30_60*365/30:,.0f} | {burn_30_60/30:,.1f} |",
        f"| **60–90d ago** | `{pts[90]['date']} → {pts[60]['date']}` | **{burn_60_90:,.2f}** | {burn_60_90*365/30:,.0f} | {burn_60_90/30:,.1f} |",
        f"| **Total 90d** | `{pts[90]['date']} → {pts[0]['date']}` | **{burn_90d:,.2f}** | {burn_90d*365/90:,.0f} | {burn_90d/90:,.1f} |",
        "",
        "## 2. Supply & Treasury Checkpoint (Block `#{head}`)",
        f"- Canonical `totalSupply`: **{tot_sup:,.2f} UNI**",
        f"- Effective Burn (`0xdead`): **{pts[0]['dead']:,.2f} UNI** ({pts[0]['dead']/tot_sup*100:.2f}%)",
        f"- Governance Timelock: **{pts[0]['timelock']:,.2f} UNI** ({pts[0]['timelock']/tot_sup*100:.2f}%) | **90d Timelock Delta:** `{tl_delta_90d:+,.2f} UNI`",
        f"- 4 Major L1 Bridge Escrows: **{tot_br:,.2f} UNI** ({tot_br/tot_sup*100:.2f}%)",
        "",
        "## 3. Sample of Latest UNI Burn Transactions (Manual Etherscan Audit)",
        "",
        "| # | Exact UTC Time | Block | Burned UNI | Burn Source Contract (`from`) | Etherscan Tx |",
        "|---:|---|---:|---:|---|---|",
    ]
    for i, (dt, bn, h, s, amt) in enumerate(sample_10, 1):
        lines.append(f"| {i} | `{dt}` | `{bn}` | **{amt:,.2f}** | [`{s[:10]}…{s[-6:]}`](https://etherscan.io/address/{s}) | [`{h[:10]}…{h[-6:]}`](https://etherscan.io/tx/{h}) |")

    md_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"[3/3] DONE! Written to {md_path}")
    print(f"7d={burn_7d:,.0f} ({burn_7d/7:,.0f}/d) | 14d={burn_14d:,.0f} ({burn_14d/14:,.0f}/d) | 30d={burn_30d:,.0f} ({burn_30d/30:,.0f}/d) | 30-60d={burn_30_60:,.0f} | 60-90d={burn_60_90:,.0f} | 90d={burn_90d:,.0f}")
    print(f"90d Timelock Delta: {tl_delta_90d:+,.2f} UNI")
    for row in sample_10[:5]:
        print("  TX:", row)


if __name__ == "__main__":
    main()
