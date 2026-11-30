#!/usr/bin/env python3
"""Collect reproducible Stablecoins & Settlement Chains data for Phase 4
(Stablecoins & Payments Investment Landscape).

Sources (no paid API keys):
- DefiLlama Stablecoins API: https://stablecoins.llama.fi/stablecoins?includePrices=true
- DefiLlama Stablecoin Chains API: https://stablecoins.llama.fi/stablecoinchains
"""
from __future__ import annotations

import csv
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RAW_DIR = OUT_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)


def fetch_json(url: str, timeout: int = 25) -> dict | list:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (compatible; MarinaRebeevaResearch/1.0)", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> None:
    as_of = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    print(f"Collecting Stablecoins & Settlement Chains snapshot ({as_of})...")

    stables_raw = fetch_json("https://stablecoins.llama.fi/stablecoins?includePrices=true")
    chains_raw = fetch_json("https://stablecoins.llama.fi/stablecoinchains")

    assets = stables_raw.get("peggedAssets") or []
    total_mcap = 0.0
    parsed_assets = []
    for a in assets:
        circ = (a.get("circulating") or {}).get("peggedUSD") or 0.0
        prev_m = (a.get("circulatingPrevMonth") or {}).get("peggedUSD") or 0.0
        if circ <= 0:
            continue
        total_mcap += circ
        mom = ((circ / prev_m) - 1.0) * 100.0 if prev_m > 0 else None
        parsed_assets.append({
            "symbol": a.get("symbol", ""),
            "name": a.get("name", ""),
            "peg_mechanism": a.get("pegMechanism", ""),
            "mcap_usd": circ,
            "prev_month_usd": prev_m,
            "mom_pct": round(mom, 2) if mom is not None else "",
            "price": a.get("price") or "",
        })

    parsed_assets.sort(key=lambda x: x["mcap_usd"], reverse=True)
    top_symbols = {"USDT", "USDC", "USDS", "DAI", "USDe", "PYUSD", "FDUSD", "USD1", "RLUSD", "EURC", "LUSD", "BOLD"}
    top_assets = []
    for a in parsed_assets[:15]:
        a["share_pct"] = round(a["mcap_usd"] / total_mcap * 100.0, 2)
        a["mcap_b"] = round(a["mcap_usd"] / 1e9, 3)
        top_assets.append(a)

    # Chains
    target_chains = ["Ethereum", "Tron", "Solana", "BSC", "Base", "Arbitrum", "Polygon", "Avalanche", "Stellar", "Optimism"]
    chain_rows = []
    total_chains_mcap = sum(float((c.get("totalCirculatingUSD") or {}).get("peggedUSD") or 0) for c in chains_raw)
    for c in chains_raw:
        name = c.get("name", "")
        val = float((c.get("totalCirculatingUSD") or {}).get("peggedUSD") or 0)
        if name in target_chains and val > 0:
            chain_rows.append({
                "as_of": as_of,
                "chain": name,
                "stablecoin_mcap_b": round(val / 1e9, 3),
                "share_pct": round(val / total_chains_mcap * 100.0, 2) if total_chains_mcap > 0 else 0.0,
            })
    chain_rows.sort(key=lambda x: x["stablecoin_mcap_b"], reverse=True)

    # Save raw summary snapshot
    snap = {
        "as_of": as_of,
        "total_stablecoin_mcap_usd": total_mcap,
        "total_stablecoin_mcap_b": round(total_mcap / 1e9, 2),
        "top_assets": top_assets,
        "chains": chain_rows,
    }
    (RAW_DIR / f"stablecoins_snapshot_{as_of}.json").write_text(json.dumps(snap, indent=2), encoding="utf-8")

    # Save CSVs
    with (OUT_DIR / f"STABLECOINS_SUPPLY_{as_of}.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["symbol", "name", "peg_mechanism", "mcap_b", "share_pct", "mom_pct", "price"])
        w.writeheader()
        for a in top_assets:
            w.writerow({k: a[k] for k in ["symbol", "name", "peg_mechanism", "mcap_b", "share_pct", "mom_pct", "price"]})

    with (OUT_DIR / f"STABLECOIN_CHAINS_{as_of}.csv").open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["as_of", "chain", "stablecoin_mcap_b", "share_pct"])
        w.writeheader()
        w.writerows(chain_rows)

    print(f"Total USD-pegged Stablecoin Supply: ${total_mcap/1e9:.2f}B ({len(parsed_assets)} assets)")
    print("Top 8 Stablecoins:")
    for a in top_assets[:8]:
        print(f"  {a['symbol']:6s} | ${a['mcap_b']:7.2f}B ({a['share_pct']:5.2f}%) | MoM={str(a['mom_pct']):>6s}% | {a['peg_mechanism']}")
    print("Top Settlement Chains:")
    for c in chain_rows[:8]:
        print(f"  {c['chain']:10s} | ${c['stablecoin_mcap_b']:7.2f}B ({c['share_pct']:5.2f}%)")


if __name__ == "__main__":
    main()
