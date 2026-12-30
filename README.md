# Investment Research & Digital Assets Portfolio — Marina Rebeeva

**Investment Research & Digital Assets Analyst | DeFi Economics · On-chain Analytics · Equity Research · SQL & Data Validation · Minsk / remote**

[RU] Портфолио воспроизводимых исследований цифровых активов и публичных акций: экономика протоколов, оценка токенов, on-chain forensics, сверка предложения, FCF-мосты по отчётности SEC и Decision Cards с условиями отмены.
[EN] A portfolio of reproducible digital-asset and equity research: protocol economics, token valuation, on-chain forensics, supply reconciliation, SEC 10-Q FCF bridges and decision cards with explicit invalidation triggers.

## Start here

- **Search all research and models:** [`docs/research.html`](docs/research.html) · [catalog CSV](docs/data/research_catalog.csv). Filter by work type and readiness; labels describe the material, not a new investment verdict.

- **Live bilingual portfolio (RU/EN):** https://rebeeva979-cell.github.io/investment-research-portfolio/
- **Venture & Sector Research #01 (DEX Landscape):** [`docs/dex-landscape.html`](docs/dex-landscape.html) · [full memo](12_DEX_LANDSCAPE/DEX_INVESTMENT_LANDSCAPE_2026-11-30.md)
- **Cross-asset & DeFi screening matrix:** [`docs/screen.html`](docs/screen.html)
- **Lead on-chain case (ETHFI):** [`docs/ethfi.html`](docs/ethfi.html) · [verification report](04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md)
- **Method & evidence taxonomy:** [`docs/method.html`](docs/method.html)
- **CV (EN/RU):** [`docs/cv.html`](docs/cv.html) · [PDF (EN)](docs/assets/Marina_Rebeeva_CV.pdf) · [PDF (RU)](docs/assets/Marina_Rebeeva_CV_RU.pdf)

GitHub Pages serves `docs/` as the site root. Internal career notes, personal IPS,
personal holdings and private work plans are intentionally excluded from the public repository.

## Lead case — ETHFI (`as_of: 2026-11-24` full snapshot → `2026-12-14` direct RPC audit)

Question: does the documented buyback actually return value to ETHFI holders?

- **Direct RPC audit (`2026-12-14`, [`docs/onchain-sql.html`](docs/onchain-sql.html)):** **4,277,928 ETHFI** bought for **$2,437,084 USDC** via CoW (**824–826** trades, VWAP **$0.5697**, `Diff = 0.000000` vs RPC), plus **$950k USDC** (27.8%) routed outside CoW; **0 ETHFI burned** and **0 routed to sETHFI**.
- **Committed snapshot pipeline (`2026-11-24`, `04_ETHFI/onchain/data/ethfi_metrics.csv`; full claim dates tracked in [`FRESHNESS_REGISTER.csv`](FRESHNESS_REGISTER.csv)):** 667 matched CoW orders bought 3,105,084 ETHFI for $1,975,784 (average $0.6363, 69 active days); Funding Safe `0xf40bcc…f7021` → Buyback Safe `0x43f4ca…6408c` → CoW `0x9008D1…0ab41` → ops EOA & LayerZero.
- **No ETHFI went from the buyback Safe to sETHFI.** Holder revenue is **$0** over the last 30 and 90 days; the last non-zero observation is 1 April 2026.
- Buyback / revenue was **19.8%** over 30 days (Nov snapshot); annualised $9.07M (1.95% of market cap) covering ~30.8% of scheduled unlocks.
- Supply has three conflicting bases: on-chain 998,535,999; CoinGecko 998,535,999; DefiLlama 983,600,557 + 16,399,443 locked = 1B. On-chain burn is 1,464,001.
- Top-10 wallets hold **62.19%** of supply; DEX depth **$1.23M** (0.26% of market cap); $250k sale slippage ~38.8% via Uniswap QuoterV2.
- Research verdict: **WAIT**, with explicit upgrade and invalidation triggers.

Full numbers, sources and limitations: [`04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md`](04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md).

## Research cases

*Note: verdicts below reflect point-in-time fundamental screening only; personal portfolio sizing and IPS limits are kept private.*

| Case | `as_of` | Question | Public Status |
|---|---|---|---|
| [GetCourse v1.1](docs/getcourse.html) | `2026-12-28` | RUB 2.43B net loss vs RUB 2.01B EBIT & RUB 4.70B subsidiary contribution; EV-only FCFF DCF (RUB 4.0 / 7.2 / 11.4B) | `watchlist / valuation-sensitive` |
| [ZRX / 0x v1.1](docs/zrx.html) | `2026-12-28` | 0.15% API fee vs `0 * tx.gasprice` protocol fee, dormant governance & 0.00 ETH staking rewards | `hold / watchlist` |
| [AAPL](docs/aapl.html) | `2026-12-21` | FY26 10-K: $136.1B FCF, 85–100% R&D-adj ROIC, 5-peer panel, interactive 9Y DCF ($225.75 Base vs $337.76) | `wait (valuation risk)` |
| [ZNTL](docs/zntl.html) | `2026-12-20` | Biotech rNPV ($0.25 / $0.95 / $4.30 vs $1.42), $228.9M cash vs $11.43M/mo burn & ATM dilution | `wait / binary` |
| [GPRO](docs/gpro.html) | `2026-12-21` | Distressed merger arb (+115.5% gross spread) vs Dec 31 / Jan 5 funding gates & NWC break-even matrix | `wait / no-go` |
| [ANT](docs/ant.html) | `2026-12-21` | SEC 424B4 IPO audit: 85.5% functional GM vs $900.9B compute commitments & 9Y DCF ($64.65 vs $155.07) | `watch / wait` |
| [LYFT](docs/lyft.html) | `2026-12-16` | Revised ADD → WAIT: stripping $599.8M working-capital inflow & SBC lifts EV/FCF from 4.24× to 42.21× | `wait (revised)` |
| [UNI](docs/uni.html) | `2026-12-14` | Archive RPC: 115.83M UNI burned permanently at `0xdead` (+1.04M in 14d Dec), 0 Timelock outflows | `conditional add (staged)` |
| [SKY](docs/sky.html) | `2026-12-14` | $87.7M/yr holder flow (12.8× FDV, 30 Nov), paused on 14% fund buyout proposal (−38% discount) & rate risk | `wait (governance risk)` |
| [ETHFI](docs/ethfi.html) | `2026-12-14` | Direct RPC: 4.28M ETHFI ($2.44M CoW) + $950k non-CoW; 0 burned and $0 to sETHFI holders | `wait` |
| [MORPHO](docs/morpho.html) | `2026-11-30` | Does the MORPHO holder receive protocol revenue? $9.59B TVL, fee switch OFF ($0 to holders) | `wait` |
| [LTC](docs/ltc.html) | `2026-11-30` | Is Litecoin's security paid for by real demand or by emissions? Fee share 0.20% | `wait` |
| [SNX](docs/snx.html) | `2026-11-28` | Does SIP-423 lock remove sell-side risk? 236.5M SNX in 3-of-5 Safe, 303× gap to $10M hurdle | `defensive` |
| [HNT](07_HNT/HNT_RESEARCH_BRIEF-2026-11-22.md) | `2026-11-22` | Carrier usage, DC burn, BME and HIP-149 dilution | `wait` |

## Research additions — updated 29 December 2026

- **GetCourse v1.1 (research cut-off 28 Dec 2026, FY2025):** [bilingual case & interactive FCFF DCF](docs/getcourse.html) · [GitHub package `getcourse/`](getcourse/) ([report](getcourse/research_report.md), [stdlib DCF model](getcourse/model/dcf_model.py), [financials CSV](getcourse/data/financials_2025.csv), [source register](getcourse/data/source_register.csv)) · [archived 25 Dec v1.0 draft](21_GETCOURSE_RESEARCH_2026-12-25/README_RU.md). Separates RUB 2.006bn operating profit from the RUB 4.700bn subsidiary-property contribution charge (RUB 2.578bn cash outflow; RUB 2.123bn gap) and models EV-only scenarios (RUB 4.0 / 7.2 / 11.4bn; no equity bridge claimed).
- **ZRX / 0x v1.1 (cut-off 28 Dec 2026):** [bilingual case](docs/zrx.html) · [GitHub package `zrx/`](zrx/) ([investment memo](zrx/investment_memo.md), [sources](zrx/sources.md), [limitations](zrx/limitations.md), [scenario model](zrx/scenario_model.csv)) · [archived 25 Dec v1.0](22_ZRX_RESEARCH_2026-12-25/README.md). HOLD / WATCHLIST: 0x monetizes its API (0.15% EVM fee), but the protocol fee is `0 * tx.gasprice`, governance is dormant and staking rewards are 0.00 ETH — no holder cash flow demonstrated. Wallet-flow analysis not completed.
- **Tenbagger (23–24 Dec):** [full report](docs/tenbagger.html) · [interactive screener](docs/tenbagger-screener.html). Original 23 Dec package retained; 24 Dec report and supplementary sources added separately.
- **Financial modeling study pack:** [read guide and download DOCX/XLSX](docs/financial-modeling.html) · [source files](23_FINANCIAL_MODELING_STUDY/README.md). Fictional training business, not actual operating results.

Publication dates are distinct from research/data dates. Supplied source labels are retained; publication does not assert a fresh audit of the underlying financial or on-chain data. All new pages have downloadable packages. The Financial AI Audit workbook has recalculated formula caches; GetCourse's workbook is intentionally an unfilled valuation template.

## Small-cap tenbagger screening pack (2026-12-23)

Preliminary screening of six assets (COMP, VSEH, ZRX, ROSE, LRC, SBER) with evidence labels, a scorecard template and the reverse-valuation methodology: [`20_SMALLCAP_TENBAGGER_RESEARCH_2026-12-23/`](20_SMALLCAP_TENBAGGER_RESEARCH_2026-12-23/README.md).

This is a screening framework, not a buy list or investment advice. Market data as of 23 Dec 2026.

## Structure

```text
docs/                       public bilingual site (GitHub Pages root)
   index.html               proof-first home
   screen.html              16-asset DeFi/equity filter + cross-asset expansion
   ethfi.html               full ETHFI on-chain forensics case
   uni.html, sky.html       UNI and SKY holder cash-flow cases
   lyft.html, morpho.html   LYFT SEC 10-Q FCF bridge and MORPHO fee-switch case
   aapl.html, getcourse.html AAPL 9Y DCF + 5-peer panel and GetCourse v1.1 EV-only FCFF DCF
   zntl.html, gpro.html, ant.html Biotech rNPV, distressed merger arb, and SEC 424B4 IPO 9Y DCF
   snx.html, ltc.html       SNX SIP-423 overhang and LTC mining economics
   method.html              evidence taxonomy, pipeline, checklists
   cv.html                  web CV + EN/RU PDFs
   assets/                  CSS, JS, SVG charts, CSV, PDFs
getcourse/                  GetCourse v1.1 (FY2025) accounting forensics, CSVs & stdlib FCFF DCF
01_LTC/ … 05_OTHER_ASSETS/  research cases and data packs
04_ETHFI/                   ETHFI thesis, model, risk, on-chain report
   onchain/                  reproducible fetch → build → check pipeline
07_HNT/                     HNT carrier economics and emission-risk case
08_MORPHO/, 09_UNI/, 11_SKY/ protocol snapshots, claims ledgers and decision cards
scripts/                    build_case_pages.py, build_screen_page.py, build_case_charts.py
```

## Reproducibility

The ETHFI case is generated from committed public-API snapshots in [`04_ETHFI/onchain/`](04_ETHFI/onchain/):

```text
fetch_onchain.py → raw/*.json → build_outputs.py → data/*.csv + assets/*.svg → docs/
                         │
                    manifest.py (SHA-256)
                         │
                    check_site.py (links, tables, numbers, CSV drift)
```

```bash
make build      # rebuild metrics and charts from the committed snapshots
make check      # manifest + 9 unit tests + site consistency
make refresh    # fetch a new snapshot, then rebuild
```

Primary sources: Ethereum archive RPC, Blockscout, CoW Protocol API, Uniswap QuoterV2, SEC EDGAR 10-Q/10-K filings. Aggregators: DefiLlama, CoinGecko, DexScreener. No paid terminals or API keys are used. Every input is pinned by SHA-256 in `MANIFEST.csv`; see `04_ETHFI/onchain/SOURCES.md` for the verified / inferred / lead split.

## Disclaimer

Independent research and a portfolio project, not client asset management or individual investment advice. All market and on-chain values are point-in-time and can change. Address labels are heuristics, not legal identity.
