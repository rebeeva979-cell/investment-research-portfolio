"""Fetch reproducible v0 snapshots for MORPHO and UNI.

The script keeps raw responses together with fetched_at and URL. Aggregator
metrics are marked as aggregator data; RPC supply is kept separately so a
valuation cannot silently mix denominators.
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import datetime, timezone
from pathlib import Path

import requests


ASSETS = {
    "MORPHO": {
        "coingecko_id": "morpho",
        "llama_slug": "morpho",
        "chain": "base",
        "contract": "0xbaa5cc21fd487b8fcc2f632f3f4e8d37262a0842",
        "rpc": "https://mainnet.base.org",
        "explorer": "https://basescan.org/token/0xbaa5cc21fd487b8fcc2f632f3f4e8d37262a0842",
        "blockscout": "https://base.blockscout.com/api/v2",
    },
    "UNI": {
        "coingecko_id": "uniswap",
        "llama_slug": "uniswap",
        "chain": "ethereum",
        "contract": "0x1f9840a85d5af5bf1d1762f925bdaddc4201f984",
        "rpc": "https://ethereum.publicnode.com",
        "explorer": "https://etherscan.io/token/0x1f9840a85d5af5bf1d1762f925bdaddc4201f984",
        "blockscout": "https://eth.blockscout.com/api/v2",
    },
}

HEADERS = {"User-Agent": "investment-research-portfolio/0.1"}


def now() -> str:
    return datetime.now(timezone.utc).isoformat()


def get(url: str, params: dict | None = None) -> tuple[dict, dict]:
    fetched_at = now()
    r = requests.get(url, params=params, headers=HEADERS, timeout=60)
    r.raise_for_status()
    return {"source_url": r.url, "fetched_at": fetched_at, "payload": r.json()}, {"status": r.status_code}


def save_raw(folder: Path, name: str, response: dict) -> None:
    (folder / f"{name}.json").write_text(json.dumps(response, indent=2, ensure_ascii=False) + "\n")


def rpc_call(asset: dict, data: str) -> dict:
    fetched_at = now()
    r = requests.post(
        asset["rpc"],
        json={"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": asset["contract"], "data": data}, "latest"]},
        headers=HEADERS,
        timeout=30,
    )
    r.raise_for_status()
    return {"source_url": asset["rpc"], "fetched_at": fetched_at, "method": "eth_call latest", "payload": r.json()}


def blockscout_get(asset: dict, path: str) -> dict:
    fetched_at = now()
    url = f"{asset['blockscout']}{path}"
    r = requests.get(url, headers=HEADERS, timeout=30)
    if r.status_code >= 400:
        return {"source_url": url, "fetched_at": fetched_at, "status_code": r.status_code, "error": r.text[:300]}
    return {"source_url": url, "fetched_at": fetched_at, "status_code": r.status_code, "payload": r.json()}


def as_float(value):
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def latest_chart_value(chart: list, n: int = 1):
    if not chart:
        return None
    point = chart[-n] if len(chart) >= n else chart[0]
    if isinstance(point, dict):
        return point.get("totalLiquidityUSD") or point.get("value")
    return point[1]


def pct_change(chart: list, days: int = 7):
    if len(chart) < 2:
        return None
    def stamp_value(point):
        if isinstance(point, dict):
            return point.get("date"), point.get("totalLiquidityUSD") or point.get("value")
        return point[0], point[1]

    latest_ts, latest_value = stamp_value(chart[-1])
    latest = float(latest_value)
    cutoff = stamp_value(chart[0])[1]
    for point in reversed(chart):
        point_ts, point_value = stamp_value(point)
        if latest_ts - point_ts >= days * 86400:
            cutoff = point_value
            break
    return (latest / float(cutoff) - 1) * 100 if cutoff else None


def fetch_asset(name: str, asset: dict, root: Path) -> dict:
    folder = root / name / "raw" / datetime.now(timezone.utc).strftime("%Y-%m-%d")
    folder.mkdir(parents=True, exist_ok=True)
    errors = []

    def safe(name_: str, fn):
        try:
            result = fn()
            save_raw(folder, name_, result)
            return result["payload"] if "payload" in result else result
        except Exception as exc:  # noqa: BLE001 - preserve per-source failure
            errors.append(f"{name_}: {exc}")
            payload = {"source_url": "unavailable", "fetched_at": now(), "error": str(exc)}
            save_raw(folder, name_, payload)
            return {}

    protocol = safe("defillama_protocol", lambda: get(f"https://api.llama.fi/protocol/{asset['llama_slug']}")[0])
    fees = safe("defillama_fees", lambda: get(f"https://api.llama.fi/summary/fees/{asset['llama_slug']}", {"dataType": "dailyFees"})[0])
    revenue = safe("defillama_revenue", lambda: get(f"https://api.llama.fi/summary/fees/{asset['llama_slug']}", {"dataType": "dailyRevenue"})[0])
    cg = safe("coingecko", lambda: get(f"https://api.coingecko.com/api/v3/coins/{asset['coingecko_id']}", {"localization": "false", "tickers": "false", "market_data": "true", "community_data": "false", "developer_data": "false", "sparkline": "false"})[0])
    dex = safe("dexscreener", lambda: get(f"https://api.dexscreener.com/latest/dex/tokens/{asset['contract']}" )[0])
    rpc_supply = safe("rpc_total_supply", lambda: rpc_call(asset, "0x18160ddd"))
    rpc_decimals = safe("rpc_decimals", lambda: rpc_call(asset, "0x313ce567"))
    token_info = blockscout_get(asset, f"/tokens/{asset['contract']}")
    save_raw(folder, "blockscout_token", token_info)
    holders_info = blockscout_get(asset, f"/tokens/{asset['contract']}/holders")
    save_raw(folder, "blockscout_holders", holders_info)

    md = (cg or {}).get("market_data", {})
    tvl_chart = (protocol or {}).get("tvl", [])
    fee_chart = (fees or {}).get("totalDataChart", [])
    revenue_chart = (revenue or {}).get("totalDataChart", [])
    rpc_total_raw = ((rpc_supply or {}).get("result") or "0x0")
    rpc_decimals_raw = ((rpc_decimals or {}).get("result") or "0x12")
    rpc_decimals_value = int(rpc_decimals_raw, 16)
    rpc_total_value = int(rpc_total_raw, 16) / (10**rpc_decimals_value)

    pairs = []
    for pair in (dex or {}).get("pairs", []) or []:
        if pair.get("chainId") != asset["chain"]:
            continue
        if ((pair.get("baseToken") or {}).get("address") or "").lower() != asset["contract"].lower():
            continue
        liq = as_float(((pair.get("liquidity") or {}).get("usd"))) or 0
        vol = as_float(((pair.get("volume") or {}).get("h24"))) or 0
        tx = (pair.get("txns") or {}).get("h24") or {}
        pairs.append({
            "dex": pair.get("dexId"), "pair": pair.get("pairAddress"),
            "base_symbol": (pair.get("baseToken") or {}).get("symbol"),
            "quote_symbol": (pair.get("quoteToken") or {}).get("symbol"),
            "price_usd": as_float(pair.get("priceUsd")), "liquidity_usd": liq,
            "volume_24h_usd": vol, "volume_to_liquidity": vol / liq if liq else None,
            "buys_24h": int(tx.get("buys") or 0), "sells_24h": int(tx.get("sells") or 0),
            "market_cap_usd": pair.get("marketCap"), "fdv_usd": pair.get("fdv"),
            "url": pair.get("url"),
        })
    pairs.sort(key=lambda p: p["liquidity_usd"], reverse=True)

    holders = (holders_info or {}).get("payload", {}).get("items", []) if isinstance(holders_info, dict) else []
    holder_rows = []
    for h in holders[:25]:
        try:
            holder_rows.append({
                "address": h.get("address", {}).get("hash"),
                "name": h.get("address", {}).get("name"),
                "is_contract": h.get("address", {}).get("is_contract"),
                "value_raw": h.get("value"),
                "value_tokens": int(h.get("value") or 0) / (10**rpc_decimals_value),
            })
        except (TypeError, ValueError):
            continue
    total_for_share = as_float(md.get("circulating_supply")) or rpc_total_value
    for h in holder_rows:
        h["share_of_circulating_pct"] = h["value_tokens"] / total_for_share * 100 if total_for_share else None
    top10_share = sum(h["share_of_circulating_pct"] or 0 for h in holder_rows[:10]) if holder_rows else None

    cg_total_supply = as_float(md.get("total_supply"))
    supply_gap_pct = ((rpc_total_value / cg_total_supply) - 1) * 100 if cg_total_supply else None
    flags = []
    if supply_gap_pct is not None and abs(supply_gap_pct) > 1:
        flags.append("SUPPLY_SCOPE_CONFLICT")
    if not holder_rows:
        flags.append("HOLDERS_NOT_COLLECTED")
    if as_float(revenue.get("total30d")) == 0:
        flags.append("REVENUE_NOT_REPORTED")
    if not pairs:
        flags.append("DEX_PAIRS_NOT_COLLECTED")

    snapshot = {
        "asset": name, "as_of": now(), "contract": asset["contract"], "chain": asset["chain"],
        "explorer": asset["explorer"], "errors": errors,
        "metrics": {
            "price_usd": md.get("current_price", {}).get("usd"),
            "market_cap_usd": md.get("market_cap", {}).get("usd"),
            "fdv_usd": md.get("fully_diluted_valuation", {}).get("usd"),
            "volume_24h_usd": md.get("total_volume", {}).get("usd"),
            "circulating_supply": md.get("circulating_supply"), "total_supply": md.get("total_supply"),
            "max_supply": md.get("max_supply"), "price_change_24h_pct": md.get("price_change_percentage_24h"),
            "price_change_7d_pct": md.get("price_change_percentage_7d"), "price_change_30d_pct": md.get("price_change_percentage_30d"),
            "rpc_network_supply": rpc_total_value, "rpc_decimals": rpc_decimals_value,
            "rpc_vs_aggregator_supply_gap_pct": supply_gap_pct,
            "tvl_usd": latest_chart_value(tvl_chart), "tvl_7d_change_pct": pct_change(tvl_chart, 7),
            "fees_24h_usd": fees.get("total24h"), "fees_7d_usd": fees.get("total7d"), "fees_30d_usd": fees.get("total30d"),
            "revenue_24h_usd": revenue.get("total24h"), "revenue_7d_usd": revenue.get("total7d"), "revenue_30d_usd": revenue.get("total30d"),
            "top_dex_liquidity_usd": pairs[0]["liquidity_usd"] if pairs else None,
            "top_dex_volume_24h_usd": pairs[0]["volume_24h_usd"] if pairs else None,
            "dex_pair_count": len(pairs), "holders_count": (token_info.get("payload") or {}).get("holders_count") if isinstance(token_info, dict) else None,
            "top10_holder_share_pct": top10_share,
        },
        "sources": {
            "protocol": "DefiLlama /protocol/{slug}", "fees": "DefiLlama /summary/fees/{slug}?dataType=dailyFees",
            "revenue": "DefiLlama /summary/fees/{slug}?dataType=dailyRevenue", "market": f"CoinGecko /coins/{asset['coingecko_id']}",
            "execution": f"DexScreener /latest/dex/tokens/{asset['contract']}", "supply": asset["rpc"],
            "holders": f"{asset['blockscout']}/tokens/{asset['contract']}/holders",
        },
        "tvl_chart": tvl_chart[-180:], "fees_chart": fee_chart[-180:], "revenue_chart": revenue_chart[-180:],
        "pairs": pairs[:10], "top_holders": holder_rows,
        "flags": flags,
        "status": {
            "protocol_economics": "aggregator_snapshot", "supply": "rpc_verified", "holders": "verified" if holder_rows else "not_collected",
            "unlock_schedule": "not_collected", "value_accrual": "not_collected", "governance": "not_collected",
        },
    }
    out = root / name / f"{name}_SNAPSHOT_{datetime.now(timezone.utc).strftime('%Y-%m-%d')}.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(snapshot, indent=2, ensure_ascii=False) + "\n")
    return snapshot


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    result = {name: fetch_asset(name, asset, args.out) for name, asset in ASSETS.items()}
    (args.out / "watchlist_snapshot.json").write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n")
    print(json.dumps({name: {"status": s["status"], "metrics": s["metrics"]} for name, s in result.items()}, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

