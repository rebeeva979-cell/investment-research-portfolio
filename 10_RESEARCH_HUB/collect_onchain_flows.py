"""Collect on-chain holder value-accrual flows, DefiLlama 90d holder revenue series, and unlock schedules.

Outputs a reproducible JSON snapshot for the research hub.
Usage: python3 collect_onchain_flows.py --out data/2026-11-27/onchain_flows.json
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.request
from collections import defaultdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0", "Accept": "application/json"}
UNI_TOKEN = "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984"
UNI_FIREPIT = "0x0D5Cd355e2aBEB8fb1552F56c965B867346d6721"
DEAD = "0x000000000000000000000000000000000000dEaD"
AAVE_TOKEN = "0x7fc66500c84a76ad7e9c93437bfc5ac33e2ddae9"
AAVE_SWAPPER = "0xA700b4eB416Be35b2911fd5Dee80678ff64fF6C9"
AAVE_RESERVE = "0x25f2226b597e8f9514b3f68f00f494cf4f286491"
AAVE_COLLECTOR = "0x464C71f6c2F760DdA6093dCB91C24c39e5d6e18c"


def get(url: str, tries: int = 3, timeout: int = 25):
    err = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001
            err = str(e)
            time.sleep(2 * (i + 1))
    return {"_error": err, "_url": url}


def rpc_call(to: str, data: str):
    body = json.dumps({
        "jsonrpc": "2.0", "id": 1, "method": "eth_call",
        "params": [{"to": to, "data": data}, "latest"],
    }).encode()
    req = urllib.request.Request(
        "https://ethereum.publicnode.com",
        data=body,
        headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"},
    )
    with urllib.request.urlopen(req, timeout=20) as r:
        res = json.load(r)
    return int(res["result"], 16) / 1e18 if "result" in res else res


def blockscout_transfers(address: str, token: str, direction: str, cutoff_date: str, max_pages: int = 20):
    items, params, pages = [], "", 0
    truncated = False
    while pages < max_pages:
        url = f"https://eth.blockscout.com/api/v2/addresses/{address}/token-transfers?type=ERC-20&filter={direction}&token={token}{params}"
        d = get(url, tries=2, timeout=25)
        if not isinstance(d, dict) or "items" not in d:
            return {"items": items, "error": d, "pages": pages, "truncated": True}
        for it in d["items"]:
            ts = it.get("timestamp", "")
            items.append({
                "date": ts[:10],
                "ts": ts,
                "from": it.get("from", {}).get("hash"),
                "to": it.get("to", {}).get("hash"),
                "value": int(it["total"]["value"]) / 1e18,
                "tx": it.get("transaction_hash"),
            })
        pages += 1
        np = d.get("next_page_params")
        if not np or not items or items[-1]["date"] < cutoff_date:
            break
        params = "&" + "&".join(f"{k}={v}" for k, v in np.items())
        time.sleep(0.35)
    else:
        truncated = True
    return {"items": items, "pages": pages, "truncated": truncated}


def summarize_series(chart: list[list]):
    if not chart:
        return None
    now_d = chart[-1][0]
    d30 = chart[-30:]
    d90 = chart[-90:]
    nonzero = [x for x in chart if (x[1] or 0) > 0]
    return {
        "last_date": now_d,
        "sum_30d": round(sum(x[1] or 0 for x in d30), 2),
        "sum_90d": round(sum(x[1] or 0 for x in d90), 2),
        "nonzero_days_90d": sum(1 for x in d90 if (x[1] or 0) > 0),
        "last_nonzero_date": nonzero[-1][0] if nonzero else None,
        "last_nonzero_val": round(nonzero[-1][1], 2) if nonzero else None,
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    now = datetime.now(timezone.utc)
    cutoff_90 = (now - timedelta(days=90)).strftime("%Y-%m-%d")
    out: dict = {"fetched_at": now.isoformat(), "cutoff_90d": cutoff_90}

    # 1. DefiLlama 150-day dailyHoldersRevenue and dailyRevenue
    dl = {}
    for slug in ["uniswap", "aave", "jupiter", "lido", "ether.fi", "chainlink", "morpho", "compound-finance"]:
        entry = {}
        for dtp in ["dailyHoldersRevenue", "dailyRevenue"]:
            d = get(f"https://api.llama.fi/summary/fees/{slug}?dataType={dtp}&excludeTotalDataChartBreakdown=true")
            ch = d.get("totalDataChart") if isinstance(d, dict) else None
            if ch:
                series = [[datetime.fromtimestamp(t, timezone.utc).strftime("%Y-%m-%d"), v] for t, v in ch[-150:]]
                entry[dtp] = summarize_series(series)
                entry[f"{dtp}_tail30"] = series[-30:]
        dl[slug] = entry
        print(f"dl {slug}: rev90={entry.get('dailyRevenue', {}).get('sum_90d')} hold90={entry.get('dailyHoldersRevenue', {}).get('sum_90d')}", file=sys.stderr)
    out["defillama"] = dl

    # 2. UNI on-chain burn (RPC balance at 0xdead + 90d Blockscout transfers via Firepit)
    dead_pad = "000000000000000000000000000000000000dead".rjust(64, "0")
    uni_dead_bal = rpc_call(UNI_TOKEN, "0x70a08231" + dead_pad)
    uni_tot = rpc_call(UNI_TOKEN, "0x18160ddd")
    uni_tx = blockscout_transfers(UNI_FIREPIT, UNI_TOKEN, "from", cutoff_90, max_pages=15)
    uni_90 = [x for x in uni_tx["items"] if x["date"] >= cutoff_90 and (x.get("to") or "").lower() == DEAD.lower()]
    by_m = defaultdict(float)
    by_from = defaultdict(float)
    for x in uni_90:
        by_m[x["date"][:7]] += x["value"]
        by_from[x["from"]] += x["value"]
    out["uni_onchain"] = {
        "total_supply_rpc": uni_tot,
        "dead_balance_rpc": uni_dead_bal,
        "burns_90d_uni": round(sum(x["value"] for x in uni_90), 2),
        "burns_90d_tx_count": len(uni_90),
        "burns_90d_by_month": {k: round(v, 2) for k, v in sorted(by_m.items())},
        "burns_90d_top_senders": sorted(((round(v, 2), k) for k, v in by_from.items()), reverse=True)[:5],
        "oldest_fetched_date": uni_tx["items"][-1]["date"] if uni_tx["items"] else None,
        "truncated": uni_tx["truncated"],
        "pages": uni_tx["pages"],
    }
    print("uni onchain:", out["uni_onchain"]["dead_balance_rpc"], "90d:", out["uni_onchain"]["burns_90d_uni"], file=sys.stderr)

    # 3. AAVE on-chain buyback check (Swapper / AFC + Collector + Ecosystem Reserve)
    aave_swap = blockscout_transfers(AAVE_SWAPPER, AAVE_TOKEN, "from", "2026-04-01", max_pages=10)
    aave_swap_in = blockscout_transfers(AAVE_SWAPPER, AAVE_TOKEN, "to", "2026-04-01", max_pages=10)
    aave_col = blockscout_transfers(AAVE_COLLECTOR, AAVE_TOKEN, "to", "2026-04-01", max_pages=5)
    def agg_aave(items):
        m = defaultdict(float)
        for x in items:
            m[x["date"][:7]] += x["value"]
        return {
            "count": len(items),
            "newest": items[0]["date"] if items else None,
            "oldest": items[-1]["date"] if items else None,
            "by_month": {k: round(v, 2) for k, v in sorted(m.items())},
            "sample_recent": items[:5],
        }
    out["aave_onchain"] = {
        "swapper_addr": AAVE_SWAPPER,
        "swapper_aave_out": agg_aave(aave_swap["items"]),
        "swapper_aave_in": agg_aave(aave_swap_in["items"]),
        "collector_aave_in": agg_aave(aave_col["items"]),
    }
    print("aave swapper newest in/out:", out["aave_onchain"]["swapper_aave_in"]["newest"], out["aave_onchain"]["swapper_aave_out"]["newest"], file=sys.stderr)

    # 4. DefiLlama emissions (unlock schedules)
    em = {}
    for slug in ["jupiter", "avail", "uniswap", "ether.fi", "morpho", "oasis-network"]:
        d = get(f"https://api.llama.fi/emission/{slug}", tries=2, timeout=20)
        if isinstance(d, dict) and "_error" not in d and "body" in d:
            body = json.loads(d["body"]) if isinstance(d["body"], str) else d["body"]
            ev = body.get("metadata", {}).get("events", [])
            upcoming = [e for e in ev if e.get("timestamp", 0) >= now.timestamp()]
            em[slug] = {
                "upcoming_count": len(upcoming),
                "next_events": [
                    {"date": datetime.fromtimestamp(e["timestamp"], timezone.utc).strftime("%Y-%m-%d"),
                     "desc": e.get("description"), "noOfTokens": e.get("noOfTokens")}
                    for e in sorted(upcoming, key=lambda x: x["timestamp"])[:5]
                ],
            }
        else:
            em[slug] = {"_error": str(d)[:160]}
    out["emissions"] = em

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {args.out}", file=sys.stderr)


if __name__ == "__main__":
    main()
