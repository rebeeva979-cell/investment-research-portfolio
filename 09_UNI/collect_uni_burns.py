#!/usr/bin/env python3
"""Verify 30/60/90-day UNI burns on-chain via archive RPC balanceOf(0xdead).

Because tokens sent to 0x000...dEaD can never leave, balanceOf(0xdead, B_now)
minus balanceOf(0xdead, B_prev) is an exact on-chain burn count.

    python3 09_UNI/collect_uni_burns.py
"""
from __future__ import annotations

import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
RPC = "https://rpc.mevblocker.io"
UNI = "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"
CALLDATA = "0x70a08231" + "000000000000000000000000000000000000dead".rjust(64, "0")
UA = {"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}


def rpc(method: str, params: list):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    with urllib.request.urlopen(urllib.request.Request(RPC, data=body, headers=UA), timeout=25) as r:
        return json.load(r)["result"]


def main() -> None:
    head = int(rpc("eth_blockNumber", []), 16)
    pts = []
    for days in (0, 30, 60, 90):
        bn = head - int(days * 86400 / 12)
        ts = int(rpc("eth_getBlockByNumber", [hex(bn), False])["timestamp"], 16)
        bal = int(rpc("eth_call", [{"to": UNI, "data": CALLDATA}, hex(bn)]), 16) / 1e18
        pts.append({"days_ago": days, "block": bn, "date": datetime.fromtimestamp(ts, timezone.utc).strftime("%Y-%m-%d"), "dead_balance_uni": round(bal, 2)})

    b0, b30, b60, b90 = [p["dead_balance_uni"] for p in pts]
    out = {
        "as_of_utc": datetime.now(timezone.utc).isoformat(),
        "rpc": RPC,
        "method": "archive eth_call balanceOf(0xdead) delta",
        "checkpoints": pts,
        "burned_last_30d_uni": round(b0 - b30, 2),
        "burned_30d_to_60d_uni": round(b30 - b60, 2),
        "burned_60d_to_90d_uni": round(b60 - b90, 2),
        "burned_90d_uni": round(b0 - b90, 2),
        "annualized_from_30d_uni": round((b0 - b30) * 365 / 30, 2),
        "annualized_from_90d_uni": round((b0 - b90) * 365 / 90, 2),
    }
    out_dir = HERE / "raw" / pts[0]["date"]
    out_dir.mkdir(parents=True, exist_ok=True)
    p = out_dir / "uni_burns_onchain_summary.json"
    p.write_text(json.dumps(out, indent=1))
    print("wrote", p)


if __name__ == "__main__":
    main()
