# LTC verification update — 28 November 2026

## Verdict

**PASS WITH NOTES — method and null handling are sound; market series remains stale.**

## What changed

- Refreshed the LTC fetch through 28.11.2026.
- On-chain data now reaches **27.11.2026**; latest block height is **3,220,542**.
- Rebuilt `LTC_LOOKER_DATASET.xlsx` and `LTC_Dashboard.html`.
- Added `LTC_CLAIMS_LEDGER.csv` with a separate current-market snapshot claim (`LTC-010`).
- Saved `LTC_MARKET_CURRENT_SNAPSHOT.json` from CoinGecko at **28.11.2026 11:57 UTC**: LTC **$44.03**, market cap **$3.429B**, 24h volume **$215.65M**. This is a point-in-time snapshot, not a replacement for historical OHLC.

## Open limitation

The market OHLC series still ends on **19.11.2026** because the Yahoo-derived input is lagging. This is explicitly marked `stale`; the current Coin Metrics on-chain price and the CoinGecko point-in-time snapshot are kept separate and are not silently inserted into the OHLC series.

## Verified claims

- 92.71% of modeled max supply mined;
- 6.12M LTC remaining under the model;
- fee share of miner revenue 0.175% on the latest row;
- next halving block 3,360,000;
- `adjusted_transfer_value` remains NULL/NOT_AVAILABLE;
- realized-cap field exists but Coin Metrics licensing remains open before commercial publication.

## Decision impact

The investment status remains `wait / do not add`. The data refresh does not remove the core thesis risk: network fees are a small share of miner security budget and the portfolio weight is above the IPS limit. The dashboard should not be published as “current market” until the OHLC source is refreshed or replaced with a licensed source.
