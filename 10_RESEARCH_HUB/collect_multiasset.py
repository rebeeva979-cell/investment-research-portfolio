#!/usr/bin/env python3
"""Collect live 1y market data for cross-asset classes: metals, Treasuries, OFZ (MOEX), agriculture, broad ETFs.

Sources: Yahoo Chart API (secondary, global ETFs/equities), MOEX ISS API (primary exchange data, OFZ/RGBI/IMOEX).
Usage: python3 10_RESEARCH_HUB/collect_multiasset.py --out 10_RESEARCH_HUB/data/2026-11-30/multiasset.json
"""
from __future__ import annotations

import argparse
import json
import math
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}

YAHOO_UNIVERSE = {
    # Metals & nuclear
    "GLD":  ("metals", "Gold ETF (SPDR)"),
    "SLV":  ("metals", "Silver ETF (iShares)"),
    "COPX": ("metals", "Copper Miners ETF"),
    "URA":  ("metals", "Uranium ETF (Global X)"),
    # US Bonds / Cash
    "SGOV": ("bonds_us", "0-3m US T-Bills ETF"),
    "IEF":  ("bonds_us", "7-10y US Treasury ETF"),
    "TLT":  ("bonds_us", "20y+ US Treasury ETF"),
    # Agriculture & Fertilizers
    "DBA":  ("agriculture", "Agriculture Commodities ETF"),
    "MOO":  ("agriculture", "Agribusiness Equities ETF"),
    "NTR":  ("agriculture", "Nutrien (Potash/Fertilizers)"),
    "ADM":  ("agriculture", "Archer-Daniels-Midland (Agri Trading)"),
    # Broad Core & Energy
    "VOO":  ("equity_core", "S&P 500 ETF (Vanguard)"),
    "SCHD": ("equity_div", "US Dividend Equity ETF"),
    "XLE":  ("energy", "US Energy Sector ETF"),
}


def get(u: str):
    try:
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=25) as r:
            return json.load(r)
    except Exception as e:  # noqa: BLE001
        return {"_error": str(e)}


def fetch_yahoo(ticker: str) -> dict:
    d = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1y&interval=1d")
    try:
        res = d["chart"]["result"][0]
        closes = [c for c in res["indicators"]["quote"][0]["close"] if c is not None]
        meta = res["meta"]
        last = meta.get("regularMarketPrice") or closes[-1]
        hi = max(closes)
        lo = min(closes)
        rets = [math.log(closes[i] / closes[i - 1]) for i in range(1, len(closes)) if closes[i - 1] > 0 and closes[i] > 0]
        vol_ann = (math.sqrt(sum((r - sum(rets) / len(rets)) ** 2 for r in rets) / max(1, len(rets) - 1)) * math.sqrt(252) * 100) if len(rets) > 10 else None
        return {
            "price": round(last, 2),
            "chg_3m_pct": round((last / closes[-63] - 1) * 100, 1) if len(closes) > 63 else None,
            "chg_1y_pct": round((last / closes[0] - 1) * 100, 1) if closes else None,
            "dd_from_52w_high_pct": round((last / hi - 1) * 100, 1),
            "vol_ann_pct": round(vol_ann, 1) if vol_ann is not None else None,
            "high_1y": round(hi, 2),
            "low_1y": round(lo, 2),
        }
    except Exception as e:  # noqa: BLE001
        return {"_error": str(e)}


def fetch_moex_ofz() -> dict:
    out = {}
    # RGBI & IMOEX indices
    for idx in ("RGBI", "IMOEX"):
        d = get(f"https://iss.moex.com/iss/engines/stock/markets/index/securities/{idx}.json?iss.meta=off&iss.only=marketdata")
        try:
            cols = d["marketdata"]["columns"]
            row = d["marketdata"]["data"][0]
            m = dict(zip(cols, row))
            out[idx] = {"last": m.get("CURRENTVALUE") or m.get("LASTVALUE"), "chg_pct": m.get("LASTCHANGEPRC")}
        except Exception as e:  # noqa: BLE001
            out[idx] = {"_error": str(e)}
    # Key liquid OFZ-PD issues on TQOB board
    for sec in ("SU26238RMFS4", "SU26243RMFS4", "SU26248RMFS3"):
        d = get(f"https://iss.moex.com/iss/engines/stock/markets/bonds/boards/TQOB/securities/{sec}.json?iss.meta=off&iss.only=securities,marketdata")
        try:
            sc = dict(zip(d["securities"]["columns"], d["securities"]["data"][0]))
            md = dict(zip(d["marketdata"]["columns"], d["marketdata"]["data"][0]))
            out[sec] = {
                "name": sc.get("SHORTNAME"),
                "matdate": sc.get("MATDATE"),
                "coupon_pct": sc.get("COUPONPERCENT"),
                "price_pct": md.get("LAST") or md.get("MARKETPRICE") or sc.get("PREVPRICE"),
                "yield_ytm_pct": md.get("YIELD") or sc.get("YIELDATPREVWAPRICE"),
            }
        except Exception as e:  # noqa: BLE001
            out[sec] = {"_error": str(e)}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    res = {"fetched_at": datetime.now(timezone.utc).isoformat(), "global_etfs": {}, "moex_ofz": {}}
    for tk, (cat, name) in YAHOO_UNIVERSE.items():
        m = fetch_yahoo(tk)
        m["category"] = cat
        m["name"] = name
        res["global_etfs"][tk] = m
        print(f"{tk:5} [{cat:11}] px={m.get('price')} 3m={m.get('chg_3m_pct')}% 1y={m.get('chg_1y_pct')}% dd52w={m.get('dd_from_52w_high_pct')}% vol={m.get('vol_ann_pct')}%")
        time.sleep(0.15)
    res["moex_ofz"] = fetch_moex_ofz()
    print("MOEX:", json.dumps(res["moex_ofz"], ensure_ascii=False))
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(res, indent=1, ensure_ascii=False))
    print("wrote", args.out)


if __name__ == "__main__":
    main()
