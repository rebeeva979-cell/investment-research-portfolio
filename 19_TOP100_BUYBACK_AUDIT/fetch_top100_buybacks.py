#!/usr/bin/env python3
"""
Fetches live CoinGecko Top-100 by market cap + DefiLlama fees / revenue / holdersRevenue
and produces a reproducible audit dataset for Top-100 Buyback & Burn Analysis.
"""

import csv
import datetime as dt
import json
import pathlib
import urllib.request

OUT_DIR = pathlib.Path(
    "/home/nikolay/Documents/codex/00-UPRAVLENIE/PUBLIC_EXPORT_2026-11-30/19_TOP100_BUYBACK_AUDIT"
)
OUT_DIR.mkdir(parents=True, exist_ok=True)
TODAY = dt.date.today().isoformat()


def fetch_json(url: str) -> dict | list:
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "Mozilla/5.0 (InvestmentResearch/1.0)", "Accept": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    print("1) Fetching CoinGecko Top-100...")
    cg_url = (
        "https://api.coingecko.com/api/v3/coins/markets"
        "?vs_currency=usd&order=market_cap_desc&per_page=100&page=1&sparkline=false&price_change_percentage=30d"
    )
    top100 = fetch_json(cg_url)
    print(f"   Got {len(top100)} coins from CoinGecko.")

    print("2) Fetching DefiLlama protocols map...")
    protocols = fetch_json("https://api.llama.fi/protocols")
    gecko_to_proto: dict[str, list[dict]] = {}
    sym_to_proto: dict[str, list[dict]] = {}
    for p in protocols:
        gid = (p.get("gecko_id") or "").strip().lower()
        sym = (p.get("symbol") or "").strip().upper()
        if gid:
            gecko_to_proto.setdefault(gid, []).append(p)
        if sym and sym != "-":
            sym_to_proto.setdefault(sym, []).append(p)

    print("3) Fetching DefiLlama fees, revenue, and holdersRevenue...")
    dl_fees = fetch_json(
        "https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true&dataType=dailyFees"
    ).get("protocols", [])
    dl_rev = fetch_json(
        "https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true&dataType=dailyRevenue"
    ).get("protocols", [])
    dl_hrev = fetch_json(
        "https://api.llama.fi/overview/fees?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true&dataType=dailyHoldersRevenue"
    ).get("protocols", [])

    def index_dl(items: list[dict]) -> dict[str, dict]:
        idx = {}
        for it in items:
            slug = (it.get("slug") or "").lower()
            name = (it.get("name") or "").lower()
            dlid = str(it.get("defillamaId") or "")
            parent = (it.get("parentProtocol") or "").lower()
            for k in (slug, name, dlid, parent):
                if k:
                    prev = idx.get(k)
                    val_new = it.get("total30d") or 0
                    val_old = (prev.get("total30d") or 0) if prev else -1
                    if val_new > val_old:
                        idx[k] = it
        return idx

    fees_idx = index_dl(dl_fees)
    rev_idx = index_dl(dl_rev)
    hrev_idx = index_dl(dl_hrev)

    # Manual slug overrides for major L1s/protocols whose CoinGecko id differs from DefiLlama slug
    SLUG_MAP = {
        "binancecoin": "bsc",
        "ethereum": "ethereum",
        "solana": "solana",
        "tron": "tron",
        "bitcoin": "bitcoin",
        "ripple": "xrpl",
        "hyperliquid": "hyperliquid",
        "uniswap": "uniswap",
        "aave": "aave",
        "sky": "sky",
        "maker": "sky",
        "pancakeswap-token": "pancakeswap",
        "lido-dao": "lido",
        "ethena": "ethena",
        "jupiter-exchange-solana": "jupiter",
        "raydium": "raydium",
        "curve-dao-token": "curve-dex",
        "ether-fi": "ether.fi",
        "pump-fun": "pump",
        "pendle": "pendle",
        "morpho": "morpho",
        "aerodrome-finance": "aerodrome",
        "avalanche-2": "avalanche",
        "sui": "sui",
        "near": "near",
        "arbitrum": "arbitrum",
        "optimism": "optimism",
        "polygon-ecosystem-token": "polygon",
        "chainlink": "chainlink",
        "ondo-finance": "ondo-finance",
        "virtual-protocol": "virtuals-protocol",
        "injective-protocol": "injective",
        "celestia": "celestia",
        "toncoin": "ton",
        "aptos": "aptos",
        "mantle": "mantle",
        "berachain-bera": "berachain",
        "story-2": "story",
        "jito-governance-token": "jito",
        "gmx": "gmx",
        "dydx-chain": "dydx",
    }

    def lookup_metric(cg_id: str, sym: str, name: str, idx: dict[str, dict]) -> float:
        candidates = []
        if cg_id in SLUG_MAP:
            candidates.append(SLUG_MAP[cg_id])
        candidates.extend([cg_id, name.lower()])
        for p in gecko_to_proto.get(cg_id, []):
            if p.get("slug"):
                candidates.append(p["slug"].lower())
            if p.get("parentProtocol"):
                candidates.append(p["parentProtocol"].lower())
            if p.get("id"):
                candidates.append(str(p["id"]))
        for c in candidates:
            if c in idx:
                v30 = idx[c].get("total30d")
                if v30 is not None and v30 > 0:
                    return float(v30) * 12.0
                v24 = idx[c].get("total24h")
                if v24 is not None and v24 > 0:
                    return float(v24) * 365.0
        return 0.0

    rows = []
    for c in top100:
        rank = c.get("market_cap_rank") or 0
        cg_id = (c.get("id") or "").lower()
        sym = (c.get("symbol") or "").upper()
        name = c.get("name") or ""
        price = float(c.get("current_price") or 0)
        mcap = float(c.get("market_cap") or 0)
        fdv = float(c.get("fully_diluted_valuation") or mcap)
        fm = round(fdv / mcap, 2) if mcap > 0 else 1.0
        fees_ann = lookup_metric(cg_id, sym, name, fees_idx)
        rev_ann = lookup_metric(cg_id, sym, name, rev_idx)
        hrev_ann = lookup_metric(cg_id, sym, name, hrev_idx)
        rows.append({
            "rank": rank,
            "cg_id": cg_id,
            "symbol": sym,
            "name": name,
            "price": price,
            "mcap_m": round(mcap / 1e6, 2),
            "fdv_m": round(fdv / 1e6, 2),
            "fdv_mcap": fm,
            "fees_ann_m": round(fees_ann / 1e6, 2),
            "rev_ann_m": round(rev_ann / 1e6, 2),
            "hrev_ann_m": round(hrev_ann / 1e6, 2),
        })

    raw_json = OUT_DIR / f"top100_raw_{TODAY}.json"
    raw_json.write_text(json.dumps(rows, indent=2), encoding="utf-8")
    print(f"Saved {len(rows)} rows -> {raw_json}")
    for r in rows[:40]:
        print(
            f"#{r['rank']:>2} {r['symbol']:<8} MCap=${r['mcap_m']:>9,.1f}M F/M={r['fdv_mcap']:<4} "
            f"Fees=${r['fees_ann_m']:>7,.1f}M Rev=${r['rev_ann_m']:>7,.1f}M HRev=${r['hrev_ann_m']:>7,.1f}M"
        )
    print("--- Ranks 41-100 with Fees > $5M or HRev > $1M ---")
    for r in rows[40:]:
        if r["fees_ann_m"] >= 5 or r["hrev_ann_m"] >= 1 or r["rev_ann_m"] >= 5:
            print(
                f"#{r['rank']:>2} {r['symbol']:<8} ({r['cg_id']}) MCap=${r['mcap_m']:>8,.1f}M F/M={r['fdv_mcap']:<4} "
                f"Fees=${r['fees_ann_m']:>7,.1f}M Rev=${r['rev_ann_m']:>7,.1f}M HRev=${r['hrev_ann_m']:>7,.1f}M"
            )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
