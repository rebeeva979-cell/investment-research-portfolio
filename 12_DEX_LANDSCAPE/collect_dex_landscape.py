#!/usr/bin/env python3
"""Collect reproducible market, volume, fee, revenue and TVL data for the DEX Investment Landscape.

Sources (no paid API keys):
- DefiLlama /overview/dexs (spot DEX TAM + per-protocol volumes)
- DefiLlama /overview/derivatives (perp DEX TAM + per-protocol volumes)
- DefiLlama /summary/fees/{slug} (dailyFees, dailyRevenue, dailyHoldersRevenue)
- DefiLlama /protocol/{slug} (current TVL)
- CoinGecko /api/v3/coins/markets (price, market_cap, fdv, 1y change)
"""
from __future__ import annotations

import csv
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
RAW_DIR = OUT_DIR / "raw"
RAW_DIR.mkdir(parents=True, exist_ok=True)

PROTOCOLS = [
    {
        "ticker": "UNI",
        "name": "Uniswap",
        "category": "Spot AMM",
        "chain_focus": "Ethereum + L2s",
        "cg_id": "uniswap",
        "llama_tvl": "uniswap",
        "llama_fee": "uniswap",
        "llama_dex": "uniswap",
        "llama_perp": None,
    },
    {
        "ticker": "HYPE",
        "name": "Hyperliquid",
        "category": "Perp + Spot CLOB L1",
        "chain_focus": "Hyperliquid L1",
        "cg_id": "hyperliquid",
        "llama_tvl": "hyperliquid",
        "llama_fee": "hyperliquid",
        "llama_dex": "hyperliquid-spot-orderbook",
        "llama_perp": "hyperliquid-perps",
    },
    {
        "ticker": "JUP",
        "name": "Jupiter",
        "category": "Aggregator + Perps",
        "chain_focus": "Solana",
        "cg_id": "jupiter-exchange-solana",
        "llama_tvl": "jupiter",
        "llama_fee": "jupiter",
        "llama_dex": "jupiter-aggregator",
        "llama_perp": "jupiter-perpetual-exchange",
    },
    {
        "ticker": "AERO",
        "name": "Aerodrome",
        "category": "ve(3,3) Spot AMM",
        "chain_focus": "Base",
        "cg_id": "aerodrome-finance",
        "llama_tvl": "aerodrome",
        "llama_fee": "aerodrome",
        "llama_dex": "aerodrome",
        "llama_perp": None,
    },
    {
        "ticker": "RAY",
        "name": "Raydium",
        "category": "Spot AMM / CLMM",
        "chain_focus": "Solana",
        "cg_id": "raydium",
        "llama_tvl": "raydium",
        "llama_fee": "raydium",
        "llama_dex": "raydium",
        "llama_perp": None,
    },
    {
        "ticker": "COW",
        "name": "CoW Protocol",
        "category": "Intents / Batch Auctions",
        "chain_focus": "Ethereum + Gnosis + L2s",
        "cg_id": "cow-protocol",
        "llama_tvl": None,
        "llama_fee": "cowswap",
        "llama_dex": "cowswap",
        "llama_perp": None,
    },
]


def fetch_json(url: str, timeout: int = 25) -> dict | list | None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (compatible; MarinaRebeevaResearch/1.0)",
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  WARN {url}: {e}")
        return None


def sum_last_n_days(chart: list, days: int) -> tuple[float, int]:
    if not chart:
        return 0.0, 0
    tail = chart[-days:]
    total = 0.0
    nonzero = 0
    for item in tail:
        v = float(item[1] or 0)
        total += v
        if v > 0:
            nonzero += 1
    return total, nonzero


def sum_prev_n_days(chart: list, days: int) -> float:
    if not chart or len(chart) < days * 2:
        return 0.0
    prev = chart[-days * 2 : -days]
    return sum(float(item[1] or 0) for item in prev)


def get_dex_summary(endpoint: str, slug: str | None) -> dict:
    if not slug:
        return {"v30": 0.0, "v30_prev": 0.0, "v90": 0.0, "v365": 0.0}
    data = fetch_json(f"https://api.llama.fi/summary/{endpoint}/{slug}")
    if not isinstance(data, dict):
        return {"v30": 0.0, "v30_prev": 0.0, "v90": 0.0, "v365": 0.0}
    chart = data.get("totalDataChart") or []
    v30, _ = sum_last_n_days(chart, 30)
    v30_prev = sum_prev_n_days(chart, 30)
    v90, _ = sum_last_n_days(chart, 90)
    v365, _ = sum_last_n_days(chart, 365)
    return {
        "v30": v30,
        "v30_prev": v30_prev,
        "v90": v90,
        "v365": v365,
        "raw_total30d": float(data.get("total30d") or 0),
    }


def get_fee_summary(slug: str, data_type: str) -> dict:
    data = fetch_json(f"https://api.llama.fi/summary/fees/{slug}?dataType={data_type}")
    if not isinstance(data, dict):
        return {"d30": 0.0, "d90": 0.0, "d90_nz": 0, "d365": 0.0}
    chart = data.get("totalDataChart") or []
    d30, _ = sum_last_n_days(chart, 30)
    d90, nz90 = sum_last_n_days(chart, 90)
    d365, _ = sum_last_n_days(chart, 365)
    return {"d30": d30, "d90": d90, "d90_nz": nz90, "d365": d365}


def main() -> None:
    as_of = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    print(f"Collecting DEX Investment Landscape snapshot ({as_of})...")

    # 1. Global TAM: Spot DEX + Perp DEX
    spot_ov = fetch_json("https://api.llama.fi/overview/dexs?excludeTotalDataChart=false&excludeTotalDataChartBreakdown=true")
    perp_ov = fetch_json("https://api.llama.fi/overview/derivatives?excludeTotalDataChart=false&excludeTotalDataChartBreakdown=true")

    spot_chart = (spot_ov or {}).get("totalDataChart") or []
    perp_chart = (perp_ov or {}).get("totalDataChart") or []

    tam = {
        "as_of": as_of,
        "spot_dex_vol_30d": sum_last_n_days(spot_chart, 30)[0],
        "spot_dex_vol_30d_prev": sum_prev_n_days(spot_chart, 30),
        "spot_dex_vol_365d": sum_last_n_days(spot_chart, 365)[0],
        "perp_dex_vol_30d": sum_last_n_days(perp_chart, 30)[0],
        "perp_dex_vol_30d_prev": sum_prev_n_days(perp_chart, 30),
        "perp_dex_vol_365d": sum_last_n_days(perp_chart, 365)[0],
    }
    tam["total_dex_vol_30d"] = tam["spot_dex_vol_30d"] + tam["perp_dex_vol_30d"]
    tam["total_dex_vol_365d"] = tam["spot_dex_vol_365d"] + tam["perp_dex_vol_365d"]
    print(f"  TAM Spot 30d: ${tam['spot_dex_vol_30d']/1e9:.2f}B | 1y: ${tam['spot_dex_vol_365d']/1e9:.1f}B")
    print(f"  TAM Perp 30d: ${tam['perp_dex_vol_30d']/1e9:.2f}B | 1y: ${tam['perp_dex_vol_365d']/1e9:.1f}B")

    # 1b. Hyperliquid official perp API (DefiLlama /derivatives is 402 Pro-only)
    hl_perp_24h = 0.0
    hl_oi = 0.0
    hl_markets = 0
    try:
        req = urllib.request.Request(
            "https://api.hyperliquid.xyz/info",
            data=json.dumps({"type": "metaAndAssetCtxs"}).encode("utf-8"),
            headers={"User-Agent": "Mozilla/5.0", "Content-Type": "application/json"},
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            hl = json.loads(resp.read().decode("utf-8"))
        if isinstance(hl, list) and len(hl) >= 2:
            hl_perp_24h = sum(float(x.get("dayNtlVlm") or 0) for x in hl[1])
            hl_oi = sum(float(x.get("openInterest") or 0) * float(x.get("markPx") or 0) for x in hl[1])
            hl_markets = len(hl[1])
    except Exception as e:
        print(f"  WARN Hyperliquid info API: {e}")
    tam["hl_perp_24h"] = hl_perp_24h
    tam["hl_perp_30d_runrate"] = hl_perp_24h * 30.0
    tam["hl_oi_usd"] = hl_oi
    tam["hl_markets"] = hl_markets

    # 2. CoinGecko market data
    ids = ",".join(p["cg_id"] for p in PROTOCOLS)
    cg_list = fetch_json(
        f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids={ids}&price_change_percentage=30d,1y"
    ) or []
    cg_map = {item["id"]: item for item in cg_list if isinstance(item, dict)}

    # Also check aggregator volumes endpoint for Jupiter/CoW if llama_dex fails
    rows = []
    for p in PROTOCOLS:
        print(f"  Fetching {p['ticker']} ({p['name']})...")
        cg = cg_map.get(p["cg_id"], {})
        price = float(cg.get("current_price") or 0)
        mcap = float(cg.get("market_cap") or 0)
        fdv = float(cg.get("fully_diluted_valuation") or mcap)
        fm_ratio = (fdv / mcap) if mcap > 0 else 0.0
        chg_1y = cg.get("price_change_percentage_1y_in_currency")

        # Spot / Aggregator volume
        spot_v = get_dex_summary("dexs", p["llama_dex"])
        if p["ticker"] in ("JUP", "COW") and spot_v["v30"] == 0:
            agg_slug = "jupiter-aggregator" if p["ticker"] == "JUP" else "cowswap"
            spot_v = get_dex_summary("aggregators", agg_slug)
        perp_v = get_dex_summary("derivatives", p["llama_perp"])
        if p["ticker"] == "HYPE" and perp_v["v30"] == 0 and hl_perp_24h > 0:
            perp_v["v30"] = hl_perp_24h * 30.0  # 30d run-rate from official 24h Hyperliquid API

        vol_30d = spot_v["v30"] + perp_v["v30"]
        vol_30d_prev = spot_v["v30_prev"] + perp_v["v30_prev"]
        vol_365d = spot_v["v365"] + perp_v["v365"]
        vol_mom_pct = ((vol_30d / vol_30d_prev) - 1.0) * 100.0 if vol_30d_prev > 0 and p["ticker"] != "HYPE" else None

        # Market share in primary segment (spot vs perp vs combined)
        if p["ticker"] == "HYPE":
            share_30d = 0.0  # Perp DEX TAM API is 402 Pro-only; reported separately
            share_basis = "Perp L1 (OI $6.28B)"
        else:
            share_30d = (spot_v["v30"] / tam["spot_dex_vol_30d"] * 100.0) if tam["spot_dex_vol_30d"] > 0 else 0.0
            share_basis = "Spot DEX 30d"

        # Fees, Revenue, Holders Revenue
        fees = get_fee_summary(p["llama_fee"], "dailyFees")
        rev = get_fee_summary(p["llama_fee"], "dailyRevenue")
        hrev = get_fee_summary(p["llama_fee"], "dailyHoldersRevenue")

        # TVL
        tvl = 0.0
        if p["llama_tvl"]:
            tvl_raw = fetch_json(f"https://api.llama.fi/tvl/{p['llama_tvl']}")
            if isinstance(tvl_raw, (int, float)):
                tvl = float(tvl_raw)

        # Take rates (in bps = * 10_000)
        gross_take_bps = (fees["d30"] / vol_30d * 10000.0) if vol_30d > 0 else 0.0
        net_take_bps = (rev["d30"] / vol_30d * 10000.0) if vol_30d > 0 else 0.0
        holder_take_bps = (hrev["d30"] / vol_30d * 10000.0) if vol_30d > 0 else 0.0

        # Annualized run-rates (from 90d)
        rev_ann = rev["d90"] * (365.0 / 90.0)
        hrev_ann = hrev["d90"] * (365.0 / 90.0)
        fdv_rev = (fdv / rev_ann) if rev_ann > 0 else None
        fdv_hrev = (fdv / hrev_ann) if hrev_ann > 0 else None
        cap_eff = (vol_30d / tvl) if tvl > 0 else None  # 30d volume / TVL turnover

        rows.append({
            "as_of": as_of,
            "ticker": p["ticker"],
            "name": p["name"],
            "category": p["category"],
            "chain_focus": p["chain_focus"],
            "price_usd": round(price, 4),
            "mcap_m": round(mcap / 1e6, 2),
            "fdv_m": round(fdv / 1e6, 2),
            "fm_ratio": round(fm_ratio, 2),
            "price_1y_pct": round(chg_1y, 1) if chg_1y is not None else "",
            "tvl_m": round(tvl / 1e6, 2),
            "spot_vol_30d_m": round(spot_v["v30"] / 1e6, 2),
            "perp_vol_30d_m": round(perp_v["v30"] / 1e6, 2),
            "total_vol_30d_m": round(vol_30d / 1e6, 2),
            "total_vol_365d_m": round(vol_365d / 1e6, 2),
            "vol_30d_mom_pct": round(vol_mom_pct, 1) if vol_mom_pct is not None else "",
            "market_share_30d_pct": round(share_30d, 2),
            "share_basis": share_basis,
            "fees_30d_m": round(fees["d30"] / 1e6, 3),
            "fees_365d_m": round(fees["d365"] / 1e6, 2),
            "rev_30d_m": round(rev["d30"] / 1e6, 3),
            "rev_90d_m": round(rev["d90"] / 1e6, 3),
            "rev_ann_90d_m": round(rev_ann / 1e6, 2),
            "hrev_90d_m": round(hrev["d90"] / 1e6, 3),
            "hrev_ann_90d_m": round(hrev_ann / 1e6, 2),
            "hrev_90d_active_days": hrev["d90_nz"],
            "gross_take_rate_bps": round(gross_take_bps, 2),
            "protocol_take_rate_bps": round(net_take_bps, 2),
            "holder_take_rate_bps": round(holder_take_bps, 2),
            "fdv_to_rev_ann": round(fdv_rev, 1) if fdv_rev is not None else "",
            "fdv_to_hrev_ann": round(fdv_hrev, 1) if fdv_hrev is not None else "",
            "vol30d_to_tvl_turnover": round(cap_eff, 1) if cap_eff is not None else "",
        })
        time.sleep(0.4)

    # Save JSON snapshot
    snap = {"tam": tam, "protocols": rows}
    (RAW_DIR / f"dex_landscape_snapshot_{as_of}.json").write_text(
        json.dumps(snap, indent=2), encoding="utf-8"
    )

    # Save CSV
    csv_path = OUT_DIR / f"DEX_LANDSCAPE_DATA_{as_of}.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"Saved {csv_path} ({len(rows)} protocols)")
    for r in rows:
        print(
            f"  {r['ticker']:5s} | Vol30d=${r['total_vol_30d_m']/1000:6.2f}B ({r['market_share_30d_pct']:5.2f}% {r['share_basis']}) "
            f"| Fees30d=${r['fees_30d_m']:6.2f}M | RevAnn=${r['rev_ann_90d_m']:6.1f}M | HRevAnn=${r['hrev_ann_90d_m']:6.1f}M "
            f"| Take(gross/net)={r['gross_take_rate_bps']:.1f}/{r['protocol_take_rate_bps']:.1f}bps | FDV/HRev={r['fdv_to_hrev_ann']}"
        )


if __name__ == "__main__":
    main()
