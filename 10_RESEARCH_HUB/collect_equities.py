"""Collect equity snapshots (price + SEC fundamentals + recent filings) for the research hub.

Sources: Yahoo chart API (secondary, price only), SEC submissions + Company Facts (primary).
Usage: python3 collect_equities.py --out data/2026-11-27/equities.json
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

SEC_UA = {"User-Agent": "Marina Rebeeva research n.kobets.gc@gmail.com"}
WEB_UA = {"User-Agent": "Mozilla/5.0"}
TICKERS = {"ZNTL": "0001725160", "GPRO": "0001500435", "LYFT": "0001759509"}

# YTD flow tags (quarterly = YTD difference) and point-in-time balance tags
FLOW_TAGS = ["Revenues", "OperatingIncomeLoss", "NetIncomeLoss",
             "NetCashProvidedByUsedInOperatingActivities", "ShareBasedCompensation",
             "PaymentsForRepurchaseOfCommonStock", "ResearchAndDevelopmentExpense"]
BAL_TAGS = ["CashAndCashEquivalentsAtCarryingValue", "ShortTermInvestments",
            "AvailableForSaleSecuritiesDebtSecuritiesCurrent", "MarketableSecuritiesCurrent",
            "LongTermDebt", "LongTermDebtNoncurrent", "Liabilities"]


def get(url: str, headers: dict, tries: int = 3):
    err = None
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=60) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(3 * (i + 1))
    return {"_error": err, "_url": url}


def ttm(points: list[dict]) -> dict | None:
    """TTM from YTD facts: last FY + current YTD - prior-year same YTD."""
    by = {(p["start"], p["end"]): p["val"] for p in points if p.get("start")}
    if not by:
        return None
    ytd_cur = max((k for k in by if k[0][5:] == "01-01"), key=lambda k: k[1], default=None)
    if not ytd_cur:
        return None
    y = int(ytd_cur[1][:4])
    fy_prev = by.get((f"{y-1}-01-01", f"{y-1}-12-31"))
    prior = by.get((f"{y-1}-01-01", f"{y-1}{ytd_cur[1][4:]}"))
    if ytd_cur[1][5:] == "12-31":
        return {"value": by[ytd_cur], "end": ytd_cur[1], "method": "FY"}
    if fy_prev is None or prior is None:
        return {"value": None, "end": ytd_cur[1], "method": "insufficient history"}
    return {"value": fy_prev + by[ytd_cur] - prior, "end": ytd_cur[1], "method": "FY-1 + YTD - YTD-1"}


def collect(ticker: str, cik: str) -> dict:
    out: dict = {"ticker": ticker, "cik": cik}
    y = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}?range=1y&interval=1d", WEB_UA)
    try:
        r = y["chart"]["result"][0]
        closes = [c for c in r["indicators"]["quote"][0]["close"] if c]
        out["price"] = {"last": r["meta"]["regularMarketPrice"],
                        "as_of": datetime.fromtimestamp(r["meta"]["regularMarketTime"], timezone.utc).isoformat(),
                        "high_1y": max(closes), "low_1y": min(closes),
                        "chg_3m_pct": (closes[-1] / closes[-63] - 1) * 100 if len(closes) > 63 else None,
                        "source": "Yahoo chart API (secondary)"}
    except Exception:  # noqa: BLE001
        out["price"] = {"_error": str(y)[:300]}
    sub = get(f"https://data.sec.gov/submissions/CIK{cik}.json", SEC_UA)
    rec = sub.get("filings", {}).get("recent", {}) if isinstance(sub, dict) else {}
    out["filings"] = [
        {"date": rec["filingDate"][i], "form": rec["form"][i], "doc": rec["primaryDocument"][i],
         "url": f"https://www.sec.gov/Archives/edgar/data/{int(cik)}/{rec['accessionNumber'][i].replace('-', '')}/{rec['primaryDocument'][i]}"}
        for i in range(min(25, len(rec.get("form", []))))
    ]
    facts = get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json", SEC_UA)
    g = facts.get("facts", {}).get("us-gaap", {}) if isinstance(facts, dict) else {}
    pts = lambda tag, unit="USD": [p for p in g.get(tag, {}).get("units", {}).get(unit, []) if p.get("form") in ("10-Q", "10-K")]
    out["ttm"] = {t: ttm(pts(t)) for t in FLOW_TAGS if t in g}
    out["balance"] = {}
    for t in BAL_TAGS:
        p = sorted(pts(t), key=lambda x: x["end"])
        if p:
            out["balance"][t] = {"value": p[-1]["val"], "end": p[-1]["end"]}
    dei = facts.get("facts", {}).get("dei", {}).get("EntityCommonStockSharesOutstanding", {}).get("units", {}).get("shares", []) if isinstance(facts, dict) else []
    if dei:
        last = sorted(dei, key=lambda x: x["end"])[-1]
        out["shares_outstanding"] = {"value": last["val"], "end": last["end"]}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    res = {"fetched_at": datetime.now(timezone.utc).isoformat(), "assets": {}}
    for t, cik in TICKERS.items():
        res["assets"][t] = collect(t, cik)
        time.sleep(0.5)
    a.out.parent.mkdir(parents=True, exist_ok=True)
    a.out.write_text(json.dumps(res, indent=1))
    print(f"wrote {a.out}")


if __name__ == "__main__":
    main()
