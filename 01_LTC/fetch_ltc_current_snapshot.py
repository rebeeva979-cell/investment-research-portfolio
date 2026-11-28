#!/usr/bin/env python3
"""Fetch a current CoinGecko LTC market snapshot without mutating the OHLC series."""
from __future__ import annotations

import argparse
import json
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path


URL = "https://api.coingecko.com/api/v3/coins/litecoin"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    params = {
        "localization": "false", "tickers": "false", "market_data": "true",
        "community_data": "false", "developer_data": "false", "sparkline": "false",
    }
    full_url = URL + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(full_url, headers={"User-Agent": "investment-research-portfolio/1.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        payload = json.load(response)
    md = payload["market_data"]
    out = {
        "asset": "LTC", "id": payload.get("id"), "symbol": payload.get("symbol"),
        "name": payload.get("name"), "source_url": full_url,
        "fetched_at": datetime.now(timezone.utc).isoformat(),
        "market_data": {key: md.get(key) for key in (
            "current_price", "market_cap", "total_volume", "price_change_percentage_24h",
            "price_change_percentage_7d", "price_change_percentage_30d", "circulating_supply",
            "total_supply", "max_supply", "last_updated",
        )},
        "use_note": "Current snapshot only; not appended to historical OHLC series.",
    }
    args.out.write_text(json.dumps(out, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(args.out)


if __name__ == "__main__":
    main()
