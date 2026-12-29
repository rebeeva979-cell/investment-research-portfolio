# ZRX / 0x Protocol — Investment Research

**As of:** 28 December 2026  
**Status:** `DONE WITH LIMITATIONS`  
**Investment stance:** `HOLD / WATCHLIST — not a high-conviction value-accrual thesis`

This package evaluates whether 0x's product activity and commercial monetization create measurable economic value for ZRX holders.

## Core conclusion

0x remains a commercially monetized trading-infrastructure/API business. Its current pricing page describes a 0.15% EVM transaction fee on the Standard plan, monetization support, and collection of trade surplus. However, the public evidence reviewed does **not** establish a contractual or operational path by which this API monetization is distributed to ZRX holders.

The legacy ZRX value-accrual mechanisms are materially impaired:
- Protocol fees for Exchange V3/V4 were removed in September 2021; the official protocol-fee documentation states the current fee formula is `0 * tx.gasprice`.
- 0x's official Help Center says governance is dormant following the Settler deployment in mid-2024.
- The official staking dashboard currently displays weekly rewards of `0.00 ETH` and no active total-staked figure.

Therefore, **0x product success ≠ ZRX holder cash flow**. The token retains governance/coordination and speculative optionality, but current holder value capture is unproven.

## Contents

- `investment_memo.md` — final investment thesis, risks, scenarios and monitoring triggers.
- `sources.md` — primary sources and market-data references.
- `scenario_model.csv` — transparent price / market-cap sensitivity using the 28 Dec 2026 market snapshot.
- `limitations.md` — unresolved checks and evidence boundaries.

## Reproduction notes

Market snapshot used: ZRX price **$0.061**, circulating supply **848,396,563 ZRX**, max supply **1,000,000,000 ZRX**. These are third-party market-data values and should be refreshed before any trading decision. The scenario model holds circulating supply constant for market-cap sensitivity and uses max supply for FDV sensitivity; it is not a price target.

No wallet-flow or 90-day transfer analysis is represented as complete in this package. Historical wallet labels from earlier working notes are excluded from the final factual conclusion until independently re-queried and reconciled.

## Suggested GitHub placement

Place these files in the existing portfolio repository under a folder such as `research/zrx/`, then add a short portfolio index entry linking to `investment_memo.md`.

## Important

This is independent research, not investment advice. Scenario multiples are arithmetic sensitivities, not forecasts or recommendations.
