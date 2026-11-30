# Crypto Investment Research Portfolio — Marina Rebeeva

**On-chain research analyst · DeFi & digital assets · Minsk / remote**

[RU] Портфолио воспроизводимых исследований цифровых активов: on-chain forensics, tokenomics, supply reconciliation, ликвидность и Decision Cards с условиями отмены.
[EN] A portfolio of reproducible digital-asset research: on-chain forensics, tokenomics, supply reconciliation, liquidity and decision cards with invalidation triggers.

## Start here

- **Bilingual portfolio (RU/EN):** [`docs/index.html`](docs/index.html)
- **ETHFI case:** [`docs/ethfi.html`](docs/ethfi.html) · [verification report](04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md)
- **Method:** [`docs/method.html`](docs/method.html) · source verification and research workflow are described in the repository documents.
- **CV:** [`docs/cv.html`](docs/cv.html) · [PDF](docs/assets/Marina_Rebeeva_CV.pdf)

GitHub Pages should use `docs/` as the site root. Internal career files, IPS,
personal holdings and work plans are intentionally excluded from this export.

## Lead case — ETHFI

Question: does the documented buyback actually return value to ETHFI holders?

What the on-chain work found:

- 566 CoW trades bought **2,542,499 ETHFI for $1,645,541** (average $0.6472) between 17 September and 20 November 2026.
- The flow runs from Funding Safe `0xf40bcc…f7021` → Buyback Safe `0x43f4ca…6408c` → CoW `0x9008D1…0ab41` → an ops EOA and LayerZero.
- **No ETHFI went from the buyback Safe to sETHFI.** Holder revenue is **$0** over the last 30 and 90 days; the last non-zero observation is 1 April 2026.
- Buyback / revenue is **17.3%** over 30 days versus a 30% buyback allocation (60% including cashback, unverified); annualised it is 1.71% of market cap and covers ~26% of scheduled unlocks.
- Supply has three conflicting bases: on-chain 998,535,999; CoinGecko 998,535,999 (treats total as circulating); DefiLlama 983,600,557 + 16,399,443 locked = 1B. On-chain burn is 1,464,001.
- Top-10 wallets hold **62.19%** of supply; EOA float is 47.5% with a top-1 EOA at 21.4% of float.
- DEX depth is **$1.23M** (0.26% of market cap); a $250k sale costs ~38.8% by Uniswap QuoterV2.
- Decision: **WAIT, 0–2%**, with explicit upgrade and invalidation triggers.

Full numbers, sources and limitations: [`04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md`](04_ETHFI/ETHFI_ONCHAIN_VERIFICATION_2026-11-20.md).

## Other cases

| Case | Question | Status |
|---|---|---|
| [LTC](01_LTC/LTC_RESEARCH_MEMO.md) | Is Litecoin's security paid for by real demand or by emissions? | `wait`, max 3% |
| [SNX](02_SNX/SNX_SIP423_RESEARCH_REPORT_2026-11-19.md) | Does SIP-423 lock remove sell-side risk? | `defensive`, 0% now |
| [UNI](docs/uni.html) | Do Uniswap fees reach the UNI holder? Burn verified at `0xdead` by RPC | `add`, staged, max 10% |
| [SKY](docs/sky.html) | Is the token backed by real holder cash flow? 12.8× FDV, F/M 1.01 | `add`, staged, max 6% |
| [LYFT](docs/lyft.html) | Do rides convert into clean FCF? 10-Q bridge net of SBC and reserves | `add`, max 3% |
| [MORPHO](docs/morpho.html) | Does the MORPHO holder receive protocol revenue? Fee switch is off | `wait`, 0% |
| [GPRO](05_OTHER_ASSETS/GPRO_RESEARCH_BRIEF.md) | Merger probability vs residual downside | `wait`, max 1% |
| [ZNTL](05_OTHER_ASSETS/ZNTL_RESEARCH_BRIEF.md) | Cash runway, clinical risk and dilution | `wait`, max 0.5% |
| [ANT](05_OTHER_ASSETS/ANTHROPIC_RESEARCH_BRIEF.md) | IPO valuation, dilution and compute commitments | `wait`, max 0.5% |
| [HNT](07_HNT/HNT_RESEARCH_BRIEF-2026-11-22.md) | Carrier usage, DC burn, BME and HIP-149 dilution | `wait`, 0% new buys |

## Structure

```text
docs/                       public bilingual site (GitHub Pages root)
   index.html               proof-first home
   ethfi.html               full ETHFI case
   uni.html, sky.html       UNI and SKY holder cash-flow cases
   lyft.html, morpho.html   LYFT FCF bridge and MORPHO supply/fee-switch case
   method.html              evidence taxonomy, pipeline, checklists
   cv.html                  web CV + PDF
   assets/                  CSS, JS, SVG charts, CSV, PDFs
01_LTC/ … 05_OTHER_ASSETS/  research cases and data packs
04_ETHFI/                   ETHFI thesis, model, risk, on-chain report
   onchain/                  reproducible fetch → build → check pipeline
07_HNT/                     HNT carrier economics and emission-risk case
08_MORPHO/, 09_UNI/, 11_SKY/ protocol snapshots, claims ledgers and decision cards
scripts/                    build_case_pages.py — regenerates the four new case pages

Note: career planning, IPS, personal holdings, internal work plans and AI/on-chain
department materials are kept outside the public export. They are not required to
reproduce the research cases and should not be published with this repository.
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

Primary sources: Ethereum RPC, Blockscout, CoW Protocol API, Uniswap QuoterV2. Aggregators: DefiLlama, CoinGecko, DexScreener. No paid terminals or API keys are used. Every input is pinned by SHA-256 in `MANIFEST.csv`; see `04_ETHFI/onchain/SOURCES.md` for the verified / inferred / lead split.

## Publish

1. Create a GitHub repository and push this folder.
2. Settings → Pages → Source: `Deploy from a branch` → `main` / `/docs`.
3. Verify `/`, `/ethfi.html`, `/method.html`, `/cv.html`, the PDF and CSV in an incognito window.
4. Add the final URL to `docs/cv.html`, the CV PDF and LinkedIn after the public export passes a manual review.

## Disclaimer

Personal research and a portfolio project, not client asset management or individual investment advice. All market and on-chain values are point-in-time and can change. Address labels are heuristics, not legal identity.
