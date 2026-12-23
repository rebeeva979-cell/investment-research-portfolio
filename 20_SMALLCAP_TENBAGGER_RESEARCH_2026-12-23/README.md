# Small-Cap & Tenbagger Research

A reproducible research series on identifying businesses and digital assets with the *capacity* to compound substantially — without treating a low nominal price or a 10x price target as evidence of undervaluation.

**Research status:** preliminary screening / source-led research. Not a buy list or investment advice.

## Research universe

| Asset | Research question | Initial classification |
|---|---|---|
| COMP | Does Compound's protocol economics translate into value for COMP holders? | Active protocol; token value-capture under review |
| VSEH | Can earnings and free cash flow compound enough to support a major re-rating? | Public operating company |
| ZRX | Does 0x's API monetization create value for ZRX holders? | Product monetization / token-rights mismatch risk |
| ROSE | Can Sapphire and ROFL create durable paid demand for Oasis? | Adoption and token-emission case |
| LRC | Does any live product or enforceable token utility remain? | Distressed / speculative; excluded from fundamental shortlist pending evidence |
| SBER | What valuation is justified by sustainable ROE, capital and dividends? | Large-cap benchmark; not a small-cap candidate |

## Repository layout

- `research/` — asset research notes and methodology.
- `data/initial_screen.csv` — preliminary screening snapshot and caveats.
- `data/scorecard_template.csv` — evidence-based scoring template.
- `SOURCES.md` — primary-source register.
- `README.md` — project overview.

## Evidence labels

- **Verified:** supported by a primary source or reproducible on-chain / financial data.
- **Inferred:** analytical interpretation based on verified facts.
- **Missing:** not yet established; do not replace with assumptions.
- **Stale snapshot:** historical value retained for context, not a current quote.

## Scoring

Score only where documentary evidence exists. Mark unknown fields `N/A`; do not assign zero merely because evidence is missing.

| Dimension | Weight |
|---|---:|
| Business / protocol viability and financial resilience | 20 |
| Proven demand and scalability | 20 |
| Unit economics and value capture | 20 |
| Dilution, supply and ownership concentration | 15 |
| Reverse valuation realism | 15 |
| Catalysts and liquidity | 10 |

A score is not a probability of a 10x return. Hard-fail cases (inactive product, no enforceable holder rights, inability to exit, imminent solvency risk) are separated into distressed/speculative research.

## Method

1. Establish the product and who pays.
2. Reconcile reported revenue, fees, TVL, cash flow and holder revenue — never treat them as interchangeable.
3. Trace value capture to equity holders or token holders.
4. Reconcile share count / token supply, dilution and concentration.
5. Reverse-engineer the operating result or market capitalization required for 10x.
6. Build bear / base / bull cases with explicit assumptions.
7. Define catalysts, falsification conditions and data refresh cadence.

## Reproducibility and publication

All market values in the initial screen are dated 2026-12-23 and are rough, unsynchronized reference points. Refresh prices, circulating supply, shares outstanding and financial statements before using any valuation. Do not publish private holdings, personal portfolio limits, career materials, account data or internal notes in this repository.

## Disclaimer

Independent educational research. Not investment advice, not a recommendation to buy or sell, and not asset management. Cryptoassets and small-cap equities can result in substantial or total loss.
