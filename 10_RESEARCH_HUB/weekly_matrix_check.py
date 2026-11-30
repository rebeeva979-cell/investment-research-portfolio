#!/usr/bin/env python3
"""Weekly automated trigger & falsifier checker for MASTER_DECISION_MATRIX_2026-11-28.csv.

Runs:
  1. BTC/ETH entry signals (Coin Metrics MVRV, Realized Price, MA200, manual ETF flows)
  2. UNI 30/60/90d on-chain burns via archive RPC (rpc.mevblocker.io)
  3. SKY 30/60/90d archive RPC supply, DSPauseProxy buyback sink & LockstakeEngine
  4. Live CoinGecko + DefiLlama 90d holdersRevenue check for top matrix candidates

Outputs a concise markdown weekly digest in 10_RESEARCH_HUB/data/weekly_digest_<date>.md.

    python3 10_RESEARCH_HUB/weekly_matrix_check.py
"""
from __future__ import annotations

import json
import subprocess
import sys
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent
ROOT = HUB.parent
RPC = "https://rpc.mevblocker.io"
UA = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}

WATCH = {
    "UNI":    ("uniswap", "uniswap"),
    "SKY":    ("sky", "sky"),
    "AAVE":   ("aave", "aave"),
    "HYPE":   ("hyperliquid", "hyperliquid"),
    "LDO":    ("lido-dao", "lido"),
    "JUP":    ("jupiter-exchange-solana", "jupiter"),
    "SYRUP":  ("syrup", "maple-finance"),
    "MORPHO": ("morpho", "morpho"),
    "LTC":    ("litecoin", "litecoin"),
}


def get(u: str, tries: int = 3):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(2 * (i + 1))
    return {"_e": err}


def rpc(method: str, params: list):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": method, "params": params}).encode()
    with urllib.request.urlopen(urllib.request.Request(RPC, data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"}), timeout=25) as r:
        return json.load(r)["result"]


def sky_archive_check() -> dict:
    sky = "0x56072c95faa701256059aa122697b133aded9279"
    pause = "be8e3e3618f7474f8cb1d074a26affef007e98fb"
    lse = "ce01c90de7fd1bcfa39e237fe6d8d9f569e8a6a3"
    head = int(rpc("eth_blockNumber", []), 16)
    pts = []
    for days in (0, 30, 90):
        bn = head - int(days * 86400 / 12)
        tot = int(rpc("eth_call", [{"to": sky, "data": "0x18160ddd"}, hex(bn)]), 16) / 1e18
        pbal = int(rpc("eth_call", [{"to": sky, "data": "0x70a08231" + pause.rjust(64, "0")}, hex(bn)]), 16) / 1e18
        lbal = int(rpc("eth_call", [{"to": sky, "data": "0x70a08231" + lse.rjust(64, "0")}, hex(bn)]), 16) / 1e18
        pts.append({"days_ago": days, "total_supply": round(tot, 1), "pause_bal": round(pbal, 1), "lockstake_bal": round(lbal, 1)})
    return {
        "now": pts[0],
        "delta_30d_supply": round(pts[0]["total_supply"] - pts[1]["total_supply"], 1),
        "delta_90d_supply": round(pts[0]["total_supply"] - pts[2]["total_supply"], 1),
        "delta_30d_pause": round(pts[0]["pause_bal"] - pts[1]["pause_bal"], 1),
        "delta_30d_lockstake": round(pts[0]["lockstake_bal"] - pts[1]["lockstake_bal"], 1),
    }


def main() -> None:
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    alerts: list[str] = []

    # 1. BTC/ETH entry signals
    subprocess.run([sys.executable, str(HUB / "entry_signals.py")], cwd=ROOT, check=True)
    sig_files = sorted((HUB / "data").glob("entry_signals_*.json"))
    sig = json.loads(sig_files[-1].read_text()) if sig_files else {}
    for a in ("btc", "eth"):
        s = sig.get(a, {})
        for k, v in (s.get("triggers") or {}).items():
            if v and k != "T0_base_dca":
                alerts.append(f"**{a.upper()} TRIGGER ON:** `{k}` (price={s.get('price')}, MVRV={s.get('mvrv')})")

    # 2. UNI archive RPC burns
    subprocess.run([sys.executable, str(ROOT / "09_UNI" / "collect_uni_burns.py")], cwd=ROOT, check=True)
    uni_files = sorted((ROOT / "09_UNI" / "raw").glob("*/uni_burns_onchain_summary.json"))
    uni = json.loads(uni_files[-1].read_text()) if uni_files else {}
    if (uni.get("burned_last_30d_uni") or 0) < 850_000:
        alerts.append(f"**UNI FALSIFIER WARNING:** 30d burn = {uni.get('burned_last_30d_uni'):,.0f} UNI (<850k threshold)")

    # 3. SKY archive RPC check
    sky = sky_archive_check()
    if sky["delta_30d_lockstake"] < -1_000_000_000:
        alerts.append(f"**SKY RISK FLAG:** LockstakeEngine 30d outflow = {sky['delta_30d_lockstake']:,.0f} SKY")

    # 4. Live CoinGecko + DefiLlama 90d holdersRevenue
    ids = ",".join(v[0] for v in WATCH.values())
    mk = get(f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids={ids}&price_change_percentage=7d,30d")
    mkd = {m["id"]: m for m in mk} if isinstance(mk, list) else {}

    rows = []
    for t, (cg_id, dl_slug) in WATCH.items():
        c = mkd.get(cg_id, {})
        mcap = c.get("market_cap") or 0
        fdv = c.get("fully_diluted_valuation") or 0
        d = get(f"https://api.llama.fi/summary/fees/{dl_slug}?dataType=dailyHoldersRevenue&excludeTotalDataChartBreakdown=true")
        ch = d.get("totalDataChart") if isinstance(d, dict) else None
        h30 = sum(x[1] or 0 for x in ch[-30:]) if ch else 0
        h90 = sum(x[1] or 0 for x in ch[-90:]) if ch else 0
        h_ann = h90 * 365 / 90 if h90 else 0
        mult = f"{fdv / h_ann:.1f}×" if h_ann else "∞"
        rows.append(f"| {t} | ${c.get('current_price', 0):.4g} | ${mcap/1e6:,.0f}M | {(fdv/mcap if mcap else 0):.2f} | ${h30/1e6:.2f}M | ${h90/1e6:.2f}M | {mult} |")
        if t == "AAVE" and h30 > 1_000_000:
            alerts.append(f"**AAVE TRIGGER:** 30d holdersRevenue resumed (${h30/1e6:.2f}M) — verify on-chain!")
        if t == "HYPE" and fdv > 0 and fdv < 30_000_000_000:
            alerts.append(f"**HYPE TRIGGER:** FDV dropped below $30B (${fdv/1e9:.1f}B)")
        if t == "MORPHO" and h30 > 0:
            alerts.append(f"**MORPHO TRIGGER:** holdersRevenue > 0 (${h30/1e6:.2f}M) — check fee switch!")
        if t == "SKY" and h30 < 3_000_000:
            alerts.append(f"**SKY FALSIFIER WARNING:** 30d holdersRevenue = ${h30/1e6:.2f}M (<$3M)")
        time.sleep(0.2)

    digest = f"""# Weekly Matrix Check — {today}

## Alerts & Triggers
{chr(10).join('- ' + a for a in alerts) if alerts else '- Нет новых сработавших триггеров или нарушений falsifiers.'}

## On-chain Archive RPC Checks
- **UNI (30d / 90d burn):** `{uni.get('burned_last_30d_uni', 0):,.0f}` / `{uni.get('burned_90d_uni', 0):,.0f}` UNI
- **SKY (30d / 90d supply delta):** `{sky['delta_30d_supply']:+,.0f}` / `{sky['delta_90d_supply']:+,.0f}` SKY · `DSPauseProxy` 30d: `{sky['delta_30d_pause']:+,.0f}` · `Lockstake` 30d: `{sky['delta_30d_lockstake']:+,.0f}`

## Live Matrix Snapshot (90d Holders Revenue)
| Asset | Price | Mcap | F/M | Hold 30d | Hold 90d | FDV / Hold_ann |
|---|---:|---:|---:|---:|---:|---:|
{chr(10).join(rows)}
"""
    out = HUB / "data" / f"weekly_digest_{today}.md"
    out.write_text(digest, encoding="utf-8")
    print(digest)
    print("wrote", out)


if __name__ == "__main__":
    main()
