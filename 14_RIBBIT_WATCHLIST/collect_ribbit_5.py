#!/usr/bin/env python3
"""Audit the 5-token Ribbit Capital / Micky Malka watchlist:
UNI, MORPHO, ENA (Ethena), STON (STON.fi on TON), TIBBIR (Base).

Checks the 5-point pre-buy checklist:
1. Investor link (verified VC round vs unverified on-chain attribution)
2. Valuation & dilution (Price, Mcap, FDV, F/M)
3. Liquidity (DexScreener / CEX depth)
4. Supply / Wallet / Contract flags
5. Fundamentals (TVL, 30d/90d fees, protocol revenue, holders revenue)
"""
from __future__ import annotations

import csv
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)


def get_json(url: str, timeout: int = 20) -> dict | list | None:
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except Exception as e:
        print(f"  WARN {url}: {e}")
        return None


def sum_last(chart: list, n: int) -> tuple[float, int]:
    if not chart:
        return 0.0, 0
    tail = chart[-n:]
    return sum(float(x[1] or 0) for x in tail), sum(1 for x in tail if float(x[1] or 0) > 0)


def get_fee(slug: str | None, dtype: str) -> tuple[float, float, int]:
    if not slug:
        return 0.0, 0.0, 0
    d = get_json(f"https://api.llama.fi/summary/fees/{slug}?dataType={dtype}")
    if not isinstance(d, dict):
        return 0.0, 0.0, 0
    ch = d.get("totalDataChart") or []
    s30, _ = sum_last(ch, 30)
    s90, nz = sum_last(ch, 90)
    return s30, s90, nz


def main() -> None:
    as_of = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    items = [
        {"ticker": "UNI", "name": "Uniswap", "cg_id": "uniswap", "tvl_slug": "uniswap", "fee_slug": "uniswap", "dex_slug": "uniswap", "link": "VC equity portfolio (not direct UNI holding proof)"},
        {"ticker": "MORPHO", "name": "Morpho", "cg_id": "morpho", "tvl_slug": "morpho", "fee_slug": "morpho", "dex_slug": None, "link": "Verified: Ribbit led $50M round (Aug 2024)"},
        {"ticker": "ENA", "name": "Ethena", "cg_id": "ethena", "tvl_slug": "ethena", "fee_slug": "ethena", "dex_slug": None, "link": "Industry DBs cite Ribbit in Ethena Labs equity"},
        {"ticker": "STON", "name": "STON.fi", "cg_id": "ston", "tvl_slug": "ston.fi", "fee_slug": "ston.fi", "dex_slug": "ston.fi", "link": "Verified: Ribbit + CoinFund led $9.5M round (Jul 2025)"},
        {"ticker": "TIBBIR", "name": "Ribbita (Base)", "cg_id": "ribbita-by-virtuals", "tvl_slug": None, "fee_slug": None, "dex_slug": None, "link": "UNVERIFIED: wallet rumor only; no official Ribbit backing"},
    ]

    ids = ",".join(x["cg_id"] for x in items)
    cg_list = get_json(f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&ids={ids}&price_change_percentage=30d,1y") or []
    cg_map = {c["id"]: c for c in cg_list if isinstance(c, dict)}

    # DexScreener check for TIBBIR on Base
    tib_ds = get_json("https://api.dexscreener.com/latest/dex/tokens/0xa4a2e2ca3fbfe21aed83471d28b6f65a233c6e00") or {}
    tib_pairs = [p for p in (tib_ds.get("pairs") or []) if p.get("chainId") == "base"]
    tib_liq = sum(float((p.get("liquidity") or {}).get("usd") or 0) for p in tib_pairs)
    tib_vol24 = sum(float((p.get("volume") or {}).get("h24") or 0) for p in tib_pairs)
    tib_px = float(tib_pairs[0].get("priceUsd") or 0) if tib_pairs else 0.0

    rows = []
    for it in items:
        cg = cg_map.get(it["cg_id"], {})
        px = float(cg.get("current_price") or (tib_px if it["ticker"] == "TIBBIR" else 0))
        mcap = float(cg.get("market_cap") or 0)
        fdv = float(cg.get("fully_diluted_valuation") or mcap)
        fm = (fdv / mcap) if mcap > 0 else 0.0
        chg1y = cg.get("price_change_percentage_1y_in_currency")
        vol24 = float(cg.get("total_volume") or (tib_vol24 if it["ticker"] == "TIBBIR" else 0))

        tvl = 0.0
        if it["tvl_slug"]:
            t = get_json(f"https://api.llama.fi/tvl/{it['tvl_slug']}")
            if isinstance(t, (int, float)):
                tvl = float(t)

        dex_v30 = 0.0
        if it["dex_slug"]:
            dv = get_json(f"https://api.llama.fi/summary/dexs/{it['dex_slug']}")
            if isinstance(dv, dict):
                dex_v30, _ = sum_last(dv.get("totalDataChart") or [], 30)

        f30, f90, _ = get_fee(it["fee_slug"], "dailyFees")
        r30, r90, _ = get_fee(it["fee_slug"], "dailyRevenue")
        h30, h90, hnz = get_fee(it["fee_slug"], "dailyHoldersRevenue")

        rev_ann = r90 * (365.0 / 90.0)
        hrev_ann = h90 * (365.0 / 90.0)
        fdv_hrev = (fdv / hrev_ann) if (fdv > 0 and hrev_ann > 0) else None
        fdv_rev = (fdv / rev_ann) if (fdv > 0 and rev_ann > 0) else None

        rows.append({
            "as_of": as_of,
            "ticker": it["ticker"],
            "name": it["name"],
            "investor_link": it["link"],
            "price_usd": round(px, 4),
            "mcap_m": round(mcap / 1e6, 2),
            "fdv_m": round(fdv / 1e6, 2),
            "fm_ratio": round(fm, 2),
            "price_1y_pct": round(chg1y, 1) if chg1y is not None else "",
            "vol_24h_m": round(vol24 / 1e6, 2),
            "tvl_m": round(tvl / 1e6, 2),
            "dex_vol_30d_m": round(dex_v30 / 1e6, 2),
            "fees_30d_m": round(f30 / 1e6, 3),
            "rev_ann_90d_m": round(rev_ann / 1e6, 2),
            "hrev_ann_90d_m": round(hrev_ann / 1e6, 2),
            "hrev_90d_days": hnz,
            "fdv_to_rev": round(fdv_rev, 1) if fdv_rev else "",
            "fdv_to_hrev": round(fdv_hrev, 1) if fdv_hrev else "",
            "base_dex_liq_m": round(tib_liq / 1e6, 2) if it["ticker"] == "TIBBIR" else "",
        })
        time.sleep(0.3)

    csv_path = OUT_DIR / f"RIBBIT_5_SCREEN_{as_of}.csv"
    with csv_path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    print(f"Saved {csv_path}")
    for r in rows:
        print(
            f"  {r['ticker']:6s} | px=${r['price_usd']:<7.4f} Mcap=${r['mcap_m']:7.1f}M FDV=${r['fdv_m']:7.1f}M F/M={r['fm_ratio']:4.2f} "
            f"| TVL=${r['tvl_m']:7.1f}M | RevAnn=${r['rev_ann_90d_m']:6.2f}M | HRevAnn=${r['hrev_ann_90d_m']:6.2f}M ({r['hrev_90d_days']:2d}/90d) | 1y={r['price_1y_pct']}%"
        )
    print(f"  TIBBIR Base DexScreener: pairs={len(tib_pairs)}, total_liq=${tib_liq/1e6:.2f}M, vol24h=${tib_vol24/1e6:.2f}M, px=${tib_px:.4f}")


if __name__ == "__main__":
    main()
