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

## Lead case — ETHFI (`as_of: 2026-11-24` snapshot; valuation model `as_of: 2026-11-30`)

Question: does the documented buyback actually return value to ETHFI holders?

What the on-chain work found (synced with `04_ETHFI/onchain/data/ethfi_metrics.csv`; full claim dates & SLAs tracked in [`FRESHNESS_REGISTER.csv`](FRESHNESS_REGISTER.csv)):

- **667 matched CoW orders** bought **3,105,084 ETHFI for $1,975,784** (average **$0.6363**) between 8 September and 24 November 2026 (69 active days, average 45,001 ETHFI/day).
- The flow runs from Funding Safe `0xf40bcc…f7021` → Buyback Safe `0x43f4ca…6408c` → CoW `0x9008D1…0ab41` → an ops EOA and LayerZero.
- **No ETHFI went from the buyback Safe to sETHFI.** Holder revenue is **$0** over the last 30 and 90 days; the last non-zero observation is 1 April 2026.
- Buyback / revenue is **19.8%** over 30 days versus a 30% buyback allocation (60% including cashback, unverified); annualised it is **$9.07M** (**1.95%** of market cap) and covers ~**30.8%** of scheduled unlocks. Position mark vs spot ($0.466) is **−26.7%**.
- Supply has three conflicting bases: on-chain 998,535,999; CoinGecko 998,535,999 (treats total as circulating); DefiLlama 983,600,557 + 16,399,443 locked = 1B. On-chain burn is 1,464,001.
- Top-10 wallets hold **62.19%** of supply; EOA float is 47.5% with a top-1 EOA at 21.4% of float.
- DEX depth is **$1.23M** (0.26% of market cap); a $250k sale costs ~38.8% by Uniswap QuoterV2.
- Research verdict: **WAIT**, with explicit upgrade and invalidation triggers.

Full numbers, sources and limitations: [`04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md`](04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md).

## Research cases

*Note: verdicts below reflect point-in-time fundamental screening only; personal portfolio sizing and IPS limits are kept private.*

| Case | `as_of` | Question | Public Status |
|---|---|---|---|
| [UNI](docs/uni.html) | `2026-11-28` | Do Uniswap fees reach the UNI holder? 4.81M UNI burned in 90d verified at `0xdead` via archive RPC | `conditional add (staged)` |
| [SKY](docs/sky.html) | `2026-11-30` | Is the token backed by real holder cash flow? 12.8× FDV, F/M 1.01, −18M SKY 90d deflation | `conditional add (staged)` |
| [LYFT](docs/lyft.html) | `2026-11-28` | Do rides convert into clean FCF? SEC 10-Q bridge net of SBC and insurance reserves (6.5–7.9× EV) | `conditional add` |
| [MORPHO](docs/morpho.html) | `2026-11-30` | Does the MORPHO holder receive protocol revenue? $9.59B TVL, fee switch OFF ($0 to holders) | `wait` |
| [ETHFI](docs/ethfi.html) | `2026-11-24` | Does the CoW buyback ($1.98M) reach sETHFI holders? $0 holder revenue since Apr 2026 | `wait` |
| [LTC](docs/ltc.html) | `2026-11-30` | Is Litecoin's security paid for by real demand or by emissions? Fee share 0.20% | `wait` |
| [SNX](docs/snx.html) | `2026-11-28` | Does SIP-423 lock remove sell-side risk? 236.5M SNX in 3-of-5 Safe, 303× gap to $10M hurdle | `defensive` |
| [GPRO](05_OTHER_ASSETS/GPRO_RESEARCH_BRIEF.md) | `2026-11-23` | Merger probability vs residual downside | `wait` |
| [ZNTL](05_OTHER_ASSETS/ZNTL_RESEARCH_BRIEF.md) | `2026-11-23` | Cash runway, clinical risk and dilution | `wait` |
| [ANT](05_OTHER_ASSETS/ANTHROPIC_RESEARCH_BRIEF.md) | `2026-11-22` | IPO valuation, dilution and compute commitments | `wait` |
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
