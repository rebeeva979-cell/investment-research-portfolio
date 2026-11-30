#!/usr/bin/env python3
"""Collect reproducible market, volume, fee, revenue, TVL and CEX-comparison data
for the 12-protocol DEX Investment Landscape + DEX/CEX Ratio.

Sources (no paid API keys):
- DefiLlama /overview/dexs (global spot DEX TAM)
- DefiLlama /summary/dexs/{slug} & /summary/aggregators/{slug} (per-protocol spot/aggregator volumes)
- DefiLlama /summary/fees/{slug} (dailyFees, dailyRevenue, dailyHoldersRevenue)
- DefiLlama /tvl/{slug} (current TVL)
- Hyperliquid Official API https://api.hyperliquid.xyz/info (24h perp volume + OI)
- CoinGecko /api/v3/coins/markets (price, market_cap, fdv, 1y change)
- CoinGecko /api/v3/exchanges?per_page=100 (top-100 CEX 24h spot volume in BTC -> USD for DEX/CEX Ratio)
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
    {"ticker": "UNI", "name": "Uniswap", "category": "Spot AMM", "is_aggregator": False, "chain_focus": "Ethereum + L2s", "cg_id": "uniswap", "llama_tvl": "uniswap", "llama_fee": "uniswap", "llama_dex": "uniswap"},
    {"ticker": "HYPE", "name": "Hyperliquid", "category": "Perp + Spot CLOB L1", "is_aggregator": False, "chain_focus": "Hyperliquid L1", "cg_id": "hyperliquid", "llama_tvl": "hyperliquid", "llama_fee": "hyperliquid", "llama_dex": "hyperliquid-spot-orderbook"},
    {"ticker": "JUP", "name": "Jupiter", "category": "Aggregator + Perps", "is_aggregator": True, "chain_focus": "Solana", "cg_id": "jupiter-exchange-solana", "llama_tvl": "jupiter", "llama_fee": "jupiter", "llama_dex": "jupiter-aggregator"},
    {"ticker": "AERO", "name": "Aerodrome", "category": "ve(3,3) Spot AMM", "is_aggregator": False, "chain_focus": "Base", "cg_id": "aerodrome-finance", "llama_tvl": "aerodrome", "llama_fee": "aerodrome", "llama_dex": "aerodrome"},
    {"ticker": "RAY", "name": "Raydium", "category": "Spot AMM / CLMM", "is_aggregator": False, "chain_focus": "Solana", "cg_id": "raydium", "llama_tvl": "raydium", "llama_fee": "raydium", "llama_dex": "raydium"},
    {"ticker": "COW", "name": "CoW Protocol", "category": "Intents / Batch Auctions", "is_aggregator": True, "chain_focus": "Ethereum + Gnosis + L2s", "cg_id": "cow-protocol", "llama_tvl": None, "llama_fee": "cowswap", "llama_dex": "cowswap"},
    {"ticker": "CAKE", "name": "PancakeSwap", "category": "Multi-chain Spot AMM", "is_aggregator": False, "chain_focus": "BNB Chain + Multi", "cg_id": "pancakeswap-token", "llama_tvl": "pancakeswap", "llama_fee": "pancakeswap", "llama_dex": "pancakeswap"},
    {"ticker": "CRV", "name": "Curve Finance", "category": "Stableswap / AMM", "is_aggregator": False, "chain_focus": "Ethereum + L2s", "cg_id": "curve-dao-token", "llama_tvl": "curve-dex", "llama_fee": "curve-dex", "llama_dex": "curve-dex"},
    {"ticker": "ORCA", "name": "Orca", "category": "CLMM Spot AMM", "is_aggregator": False, "chain_focus": "Solana", "cg_id": "orca", "llama_tvl": "orca", "llama_fee": "orca", "llama_dex": "orca"},
    {"ticker": "MET", "name": "Meteora", "category": "Dynamic LP / DLMM", "is_aggregator": False, "chain_focus": "Solana", "cg_id": "meteora", "llama_tvl": "meteora", "llama_fee": "meteora", "llama_dex": "meteora"},
    {"ticker": "GMX", "name": "GMX", "category": "Perp Pool DEX", "is_aggregator": False, "chain_focus": "Arbitrum + Avalanche", "cg_id": "gmx", "llama_tvl": "gmx", "llama_fee": "gmx", "llama_dex": None},
    {"ticker": "DYDX", "name": "dYdX", "category": "Perp Orderbook L1", "is_aggregator": False, "chain_focus": "dYdX Chain (Cosmos)", "cg_id": "dydx-chain", "llama_tvl": "dydx", "llama_fee": "dydx", "llama_dex": None},
]


def fetch_json(url: str, data: bytes | None = None, timeout: int = 25) -> dict | list | None:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; MarinaRebeevaResearch/1.0)", "Accept": "application/json"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers)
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
    total = sum(float(x[1] or 0) for x in tail)
    nonzero = sum(1 for x in tail if float(x[1] or 0) > 0)
    return total, nonzero


def sum_prev_n_days(chart: list, days: int) -> float:
    if not chart or len(chart) < days * 2:
        return 0.0
    return sum(float(x[1] or 0) for x in chart[-days * 2 : -days])


def get_vol_summary(slug: str | None, is_agg: bool) -> dict:
    if not slug:
        return {"v30": 0.0, "v30_prev": 0.0, "v365": 0.0}
    ep = "aggregators" if is_agg else "dexs"
    data = fetch_json(f"https://api.llama.fi/summary/{ep}/{slug}")
    if not isinstance(data, dict) or not data.get("totalDataChart"):
        alt = "dexs" if is_agg else "aggregators"
        data = fetch_json(f"https://api.llama.fi/summary/{alt}/{slug}")
    if not isinstance(data, dict):
        return {"v30": 0.0, "v30_prev": 0.0, "v365": 0.0}
    chart = data.get("totalDataChart") or []
    return {
        "v30": sum_last_n_days(chart, 30)[0],
        "v30_prev": sum_prev_n_days(chart, 30),
        "v365": sum_last_n_days(chart, 365)[0],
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
    print(f"Collecting 12-Protocol DEX Investment Landscape + DEX/CEX Ratio ({as_of})...")

    # 1. Global Spot DEX TAM
    spot_ov = fetch_json("https://api.llama.fi/overview/dexs?excludeTotalDataChart=false&excludeTotalDataChartBreakdown=true")
    spot_chart = (spot_ov or {}).get("totalDataChart") or []
    spot_24h = float(spot_chart[-1][1]) if spot_chart else 0.0
    spot_30d = sum_last_n_days(spot_chart, 30)[0]
    spot_30d_prev = sum_prev_n_days(spot_chart, 30)
    spot_365d = sum_last_n_days(spot_chart, 365)[0]

    # 2. Global CEX Top-100 24h Spot Volume (CoinGecko /exchanges + BTC price)
    btc_px_raw = fetch_json("https://api.coingecko.com/api/v3/simple/price?ids=bitcoin&vs_currencies=usd") or {}
    btc_price = float((btc_px_raw.get("bitcoin") or {}).get("usd") or 0)
    exchanges = fetch_json("https://api.coingecko.com/api/v3/exchanges?per_page=100&page=1") or []
    cex_24h_btc = sum(float(e.get("trade_volume_24h_btc") or 0) for e in exchanges if isinstance(e, dict))
    cex_24h_usd = cex_24h_btc * btc_price
    cex_30d_est = cex_24h_usd * 30.0
    dex_cex_spot_24h_pct = (spot_24h / (spot_24h + cex_24h_usd) * 100.0) if (spot_24h + cex_24h_usd) > 0 else 0.0
    dex_cex_spot_30d_pct = ((spot_30d / 30.0) / ((spot_30d / 30.0) + cex_24h_usd) * 100.0) if cex_24h_usd > 0 else 0.0

    # 3. Hyperliquid Official API (24h perp volume + OI)
    hl = fetch_json("https://api.hyperliquid.xyz/info", data=json.dumps({"type": "metaAndAssetCtxs"}).encode("utf-8"))
    hl_perp_24h, hl_oi, hl_markets = 0.0, 0.0, 0
    if isinstance(hl, list) and len(hl) >= 2:
        hl_perp_24h = sum(float(x.get("dayNtlVlm") or 0) for x in hl[1])
        hl_oi = sum(float(x.get("openInterest") or 0) * float(x.get("markPx") or 0) for x in hl[1])
        hl_markets = len(hl[1])

    tam = {
        "as_of": as_of,
        "btc_price_usd": btc_price,
        "spot_dex_vol_24h": spot_24h,
        "spot_dex_vol_30d": spot_30d,
        "spot_dex_vol_30d_prev": spot_30d_prev,
        "spot_dex_vol_365d": spot_365d,
        "cex_top100_vol_24h_usd": cex_24h_usd,
        "cex_top100_vol_30d_runrate_usd": cex_30d_est,
        "dex_share_of_spot_24h_pct": round(dex_cex_spot_24h_pct, 2),
        "dex_share_of_spot_30d_avg_pct": round(dex_cex_spot_30d_pct, 2),
        "hl_perp_24h_usd": hl_perp_24h,
        "hl_perp_30d_runrate_usd": hl_perp_24h * 30.0,
        "hl_oi_usd": hl_oi,
        "hl_markets": hl_markets,
    }
    print(f"  Spot DEX 30d: ${spot_30d/1e9:.2f}B (avg ${spot_30d/30/1e9:.2f}B/d) | CEX Top-100 24h: ${cex_24h_usd/1e9:.2f}B | DEX/(DEX+CEX)={dex_cex_spot_30d_pct:.2f}%")

    # 4. CoinGecko markets for all 12 tokens
    ids = ",".join(p["cg_id"] for p in PROTOCOLS)
    cg_list = fetch_json(
        f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids={ids}&price_change_percentage=30d,1y"
    ) or []
    cg_map = {item["id"]: item for item in cg_list if isinstance(item, dict)}

    rows = []
    for p in PROTOCOLS:
        print(f"  Fetching {p['ticker']} ({p['name']})...")
        cg = cg_map.get(p["cg_id"], {})
        price = float(cg.get("current_price") or 0)
        mcap = float(cg.get("market_cap") or 0)
        fdv = float(cg.get("fully_diluted_valuation") or mcap)
        fm_ratio = (fdv / mcap) if mcap > 0 else 0.0
        chg_1y = cg.get("price_change_percentage_1y_in_currency")

        spot_v = get_vol_summary(p["llama_dex"], p["is_aggregator"])
        perp_v30 = (hl_perp_24h * 30.0) if p["ticker"] == "HYPE" else 0.0
        vol_30d = spot_v["v30"] + perp_v30
        vol_mom_pct = (
            ((spot_v["v30"] / spot_v["v30_prev"]) - 1.0) * 100.0
            if spot_v["v30_prev"] > 0 and p["ticker"] != "HYPE"
            else None
        )

        # Avoid double counting: aggregators get their own share label vs underlying AMM spot share
        if p["ticker"] in ("HYPE", "GMX", "DYDX"):
            share_30d = 0.0
            share_basis = "Perp DEX (API 402)" if p["ticker"] != "HYPE" else f"Perp L1 (OI ${hl_oi/1e9:.2f}B)"
        elif p["is_aggregator"]:
            share_30d = (spot_v["v30"] / spot_30d * 100.0) if spot_30d > 0 else 0.0
            share_basis = "Aggregator / Spot TAM (non-additive)"
        else:
            share_30d = (spot_v["v30"] / spot_30d * 100.0) if spot_30d > 0 else 0.0
            share_basis = "Underlying Spot AMM"

        fees = get_fee_summary(p["llama_fee"], "dailyFees")
        rev = get_fee_summary(p["llama_fee"], "dailyRevenue")
        hrev = get_fee_summary(p["llama_fee"], "dailyHoldersRevenue")

        tvl = 0.0
        if p["llama_tvl"]:
            tvl_raw = fetch_json(f"https://api.llama.fi/tvl/{p['llama_tvl']}")
            if isinstance(tvl_raw, (int, float)):
                tvl = float(tvl_raw)

        gross_bps = (fees["d30"] / vol_30d * 10000.0) if vol_30d > 0 else None
        net_bps = (rev["d30"] / vol_30d * 10000.0) if vol_30d > 0 else None
        hold_bps = (hrev["d30"] / vol_30d * 10000.0) if vol_30d > 0 else None

        rev_ann = rev["d90"] * (365.0 / 90.0)
        hrev_ann = hrev["d90"] * (365.0 / 90.0)
        fdv_rev = (fdv / rev_ann) if (fdv > 0 and rev_ann > 0) else None
        fdv_hrev = (fdv / hrev_ann) if (fdv > 0 and hrev_ann > 0) else None
        buyback_yield_pct = (hrev_ann / mcap * 100.0) if (mcap > 0 and hrev_ann > 0) else 0.0
        cap_eff = (vol_30d / tvl) if (tvl > 0 and vol_30d > 0) else None

        rows.append({
            "as_of": as_of,
            "ticker": p["ticker"],
            "name": p["name"],
            "category": p["category"],
            "is_aggregator": p["is_aggregator"],
            "chain_focus": p["chain_focus"],
            "price_usd": round(price, 4),
            "mcap_m": round(mcap / 1e6, 2),
            "fdv_m": round(fdv / 1e6, 2),
            "fm_ratio": round(fm_ratio, 2),
            "price_1y_pct": round(chg_1y, 1) if chg_1y is not None else "",
            "tvl_m": round(tvl / 1e6, 2),
            "spot_vol_30d_m": round(spot_v["v30"] / 1e6, 2),
            "perp_vol_30d_m": round(perp_v30 / 1e6, 2),
            "total_vol_30d_m": round(vol_30d / 1e6, 2),
            "total_vol_365d_m": round(spot_v["v365"] / 1e6, 2),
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
            "gross_take_rate_bps": round(gross_bps, 2) if gross_bps is not None else "",
            "protocol_take_rate_bps": round(net_bps, 2) if net_bps is not None else "",
            "holder_take_rate_bps": round(hold_bps, 2) if hold_bps is not None else "",
            "fdv_to_rev_ann": round(fdv_rev, 1) if fdv_rev is not None else "",
            "fdv_to_hrev_ann": round(fdv_hrev, 1) if fdv_hrev is not None else "",
            "holder_yield_mcap_pct": round(buyback_yield_pct, 2),
            "vol30d_to_tvl_turnover": round(cap_eff, 1) if cap_eff is not None else "",
        })
        time.sleep(0.35)

    snap = {"tam": tam, "protocols": rows}
    (RAW_DIR / f"dex_landscape_snapshot_{as_of}.json").write_text(json.dumps(snap, indent=2), encoding="utf-8")

    csv_path = OUT_DIR / f"DEX_LANDSCAPE_DATA_{as_of}.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"Saved {csv_path} ({len(rows)} protocols)")
    for r in rows:
        print(
            f"  {r['ticker']:5s} | Mcap=${r['mcap_m']:7.1f}M F/M={r['fm_ratio']:4.2f} "
            f"| Vol30d=${r['total_vol_30d_m']/1000:6.2f}B | RevAnn=${r['rev_ann_90d_m']:6.1f}M "
            f"| HRevAnn=${r['hrev_ann_90d_m']:6.1f}M ({r['hrev_90d_active_days']:2d}/90d) | FDV/HRev={str(r['fdv_to_hrev_ann']):>5s}"
        )


if __name__ == "__main__":
    main()
