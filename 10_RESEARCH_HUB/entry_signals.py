#!/usr/bin/env python3
"""BTC/ETH entry-signal checker for the staged core plan.

Reads daily price, MVRV and supply from the Coin Metrics Community API (no key),
derives realized price and moving averages, and evaluates the tranche triggers
written in 06_PORTFOLIO_CAREER/BTC_ETH_ENTRY_RULES_2026-11-30.md.

ETF flows cannot be fetched automatically (Farside sits behind a Cloudflare
challenge). Add daily totals by hand to data/etf_flows_manual.csv:
    date,product,net_flow_usd_m,source
    2026-11-27,Bitcoin,-389,Farside/press (lead)

    python3 10_RESEARCH_HUB/entry_signals.py
"""
from __future__ import annotations

import csv
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent
ETF_CSV = HUB / "data" / "etf_flows_manual.csv"
UA = {"User-Agent": "Mozilla/5.0"}

# Static on-chain cost bases that Coin Metrics Community does not provide (LEAD, Glassnode via public posts)
LTH_COST_BTC = 48300
STH_COST_BTC = 72500


def coinmetrics() -> dict[str, list[dict]]:
    url = ("https://community-api.coinmetrics.io/v4/timeseries/asset-metrics?assets=btc,eth"
           "&metrics=PriceUSD,CapMVRVCur&frequency=1d&page_size=10000&start_time=2025-09-01")
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=40) as r:
        rows = json.load(r)["data"]
    out: dict[str, list[dict]] = {}
    for row in rows:
        if row.get("PriceUSD"):
            out.setdefault(row["asset"], []).append(row)
    return out


def weekly_closes(rows: list[dict]) -> list[tuple[str, float]]:
    wk: dict[str, tuple[str, float]] = {}
    for r in rows:
        d = datetime.fromisoformat(r["time"].replace("Z", "+00:00"))
        key = f"{d.isocalendar().year}-{d.isocalendar().week:02d}"
        wk[key] = (r["time"][:10], float(r["PriceUSD"]))
    return [wk[k] for k in sorted(wk)]


def etf_5d(product: str) -> tuple[float | None, int]:
    if not ETF_CSV.exists():
        return None, 0
    rows = [r for r in csv.DictReader(open(ETF_CSV)) if r["product"].lower() == product.lower() and r["net_flow_usd_m"]]
    rows.sort(key=lambda r: r["date"])
    last5 = rows[-5:]
    return (sum(float(r["net_flow_usd_m"]) for r in last5) if last5 else None), len(last5)


def evaluate(asset: str, rows: list[dict]) -> dict:
    px = [float(r["PriceUSD"]) for r in rows]
    last = rows[-1]
    price = px[-1]
    mvrv = float(last["CapMVRVCur"])
    realized = price / mvrv
    ma200 = sum(px[-200:]) / 200
    ma50 = sum(px[-50:]) / 50
    wc = weekly_closes(rows)
    last_week_close = wc[-2][1] if len(wc) > 1 else None  # last completed week
    flows, n = etf_5d("Bitcoin" if asset == "btc" else "Ethereum")
    sig = {
        "as_of": last["time"][:10], "price": round(price, 2), "mvrv": round(mvrv, 3),
        "realized_price": round(realized, 1), "ma200": round(ma200, 1), "ma50": round(ma50, 1),
        "last_completed_weekly_close": round(last_week_close, 1) if last_week_close else None,
        "etf_5d_net_usd_m": flows, "etf_days_in_window": n,
    }
    t = {}
    t["T0_base_dca"] = True
    if asset == "btc":
        t["T1_value_close_le_realized"] = price <= realized
        t["T2_deep_value_le_LTH_or_mvrv_le_0.9"] = price <= LTH_COST_BTC or mvrv <= 0.9
        t["R_reserve_mvrv_le_0.8"] = mvrv <= 0.8
    else:
        t["T1_value_mvrv_lt_1"] = mvrv < 1.0
        t["T2_deep_value_mvrv_le_0.7"] = mvrv <= 0.7
        t["R_reserve_mvrv_le_0.6"] = mvrv <= 0.6
    t["T3_trend_weekly_close_gt_ma200_and_etf_5d_pos"] = bool(last_week_close and last_week_close > ma200 and flows is not None and flows > 0)
    t["PAUSE_T3_etf_5d_lt_-1500m"] = bool(flows is not None and flows < -1500)
    sig["triggers"] = t
    return sig


def main() -> None:
    cm = coinmetrics()
    res = {"generated_at": datetime.now(timezone.utc).isoformat(),
           "btc": evaluate("btc", cm["btc"]), "eth": evaluate("eth", cm["eth"]),
           "static_levels_lead": {"btc_lth_cost": LTH_COST_BTC, "btc_sth_cost": STH_COST_BTC}}
    out = HUB / "data" / f"entry_signals_{res['btc']['as_of']}.json"
    out.write_text(json.dumps(res, indent=1))
    for a in ("btc", "eth"):
        s = res[a]
        print(f"{a.upper()} {s['as_of']} price={s['price']} realized={s['realized_price']} MVRV={s['mvrv']} MA200={s['ma200']} weekly={s['last_completed_weekly_close']} ETF5d={s['etf_5d_net_usd_m']}")
        for k, v in s["triggers"].items():
            print(f"   {'ON ' if v else 'off'} {k}")
    print("wrote", out)


if __name__ == "__main__":
    main()
