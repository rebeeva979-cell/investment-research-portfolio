"""Collect reproducible on-chain & DEX security snapshot for TIBBIR (Ribbita).

Sources: Base RPC (primary), GoPlus Security API, DexScreener API, CoinGecko API.
Usage: python3 collect_tibbir.py --out data/2026-11-27/tibbir.json
"""
from __future__ import annotations

import argparse
import json
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}
BASE_CONTRACT = "0xA4A2E2ca3fBfE21aed83471D28b6f65A233C6e00"
ROBINHOOD_CONTRACT = "0x4db7374E966097be94C6680d49156D580F097Bbf"


def get(url: str):
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=25) as r:
            return json.load(r)
    except Exception as e:  # noqa: BLE001
        return {"_error": str(e)}


def rpc(url: str, to: str, data: str):
    body = json.dumps({"jsonrpc": "2.0", "id": 1, "method": "eth_call", "params": [{"to": to, "data": data}, "latest"]}).encode()
    try:
        req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r).get("result")
    except Exception as e:  # noqa: BLE001
        return {"_error": str(e)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()

    ts_hex = rpc("https://mainnet.base.org", BASE_CONTRACT, "0x18160ddd")
    own_hex = rpc("https://mainnet.base.org", BASE_CONTRACT, "0x8da5cb5b")
    ds = get("https://api.dexscreener.com/latest/dex/search?q=TIBBIR")
    gp = get(f"https://api.gopluslabs.io/api/v1/token_security/8453?contract_addresses={BASE_CONTRACT}")
    cg_new = get("https://api.coingecko.com/api/v3/coins/ribbita-by-virtuals-2?localization=false&tickers=false&community_data=false&developer_data=false")
    cg_old = get("https://api.coingecko.com/api/v3/coins/ribbita-by-virtuals?localization=false&tickers=false&community_data=false&developer_data=false")

    gp_v = next(iter(gp.get("result", {}).values())) if isinstance(gp, dict) and gp.get("result") else {}
    out = {
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "contracts": {"base_legacy": BASE_CONTRACT, "robinhood_migrated": ROBINHOOD_CONTRACT},
        "base_rpc": {
            "total_supply": int(ts_hex, 16) / 1e18 if isinstance(ts_hex, str) and ts_hex.startswith("0x") else ts_hex,
            "owner": ("0x" + own_hex[-40:]) if isinstance(own_hex, str) and own_hex.startswith("0x") else own_hex,
        },
        "goplus_base": {k: gp_v.get(k) for k in [
            "is_open_source", "is_proxy", "is_mintable", "can_take_back_ownership",
            "owner_address", "creator_address", "holder_count", "lp_holder_count",
            "is_honeypot", "buy_tax", "sell_tax", "cannot_sell_all", "is_blacklisted", "total_supply"
        ]},
        "goplus_top_holders": gp_v.get("holders", [])[:10],
        "goplus_lp_holders": gp_v.get("lp_holders", [])[:10],
        "dexscreener_pairs": [
            {
                "chain": p.get("chainId"), "dex": p.get("dexId"),
                "address": p.get("baseToken", {}).get("address"),
                "price_usd": p.get("priceUsd"), "liquidity_usd": p.get("liquidity", {}).get("usd"),
                "volume_24h_usd": p.get("volume", {}).get("h24"),
                "mcap": p.get("marketCap"), "fdv": p.get("fdv"),
            }
            for p in (ds.get("pairs", [])[:10] if isinstance(ds, dict) else [])
        ],
        "coingecko": {
            "ribbita_robinhood": {
                "price": cg_new.get("market_data", {}).get("current_price", {}).get("usd"),
                "fdv": cg_new.get("market_data", {}).get("fully_diluted_valuation", {}).get("usd"),
                "vol_24h": cg_new.get("market_data", {}).get("total_volume", {}).get("usd"),
                "chg_30d": cg_new.get("market_data", {}).get("price_change_percentage_30d"),
            },
            "ribbita_base_old": {
                "price": cg_old.get("market_data", {}).get("current_price", {}).get("usd"),
                "fdv": cg_old.get("market_data", {}).get("fully_diluted_valuation", {}).get("usd"),
                "vol_24h": cg_old.get("market_data", {}).get("total_volume", {}).get("usd"),
                "chg_30d": cg_old.get("market_data", {}).get("price_change_percentage_30d"),
            },
        },
    }
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(json.dumps(out, indent=1, ensure_ascii=False))
    print(f"wrote {args.out}")


if __name__ == "__main__":
    main()
