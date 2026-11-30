# Venture & Sector Research #01 — DEX Investment Landscape

**As of:** 30 November 2026  
**Scope:** Uniswap (`UNI`), Hyperliquid (`HYPE`), Jupiter (`JUP`), Aerodrome (`AERO`), Raydium (`RAY`), CoW Protocol (`COW`)  
**Core question:** *Which DEX protocols can create durable economic value over the next 3–7 years — and how much of that value actually accrues to the token investor?*  
**Data & script:** [`collect_dex_landscape.py`](collect_dex_landscape.py) · [`DEX_LANDSCAPE_DATA_2026-11-30.csv`](DEX_LANDSCAPE_DATA_2026-11-30.csv) · [`DEX_CLAIMS_LEDGER.csv`](DEX_CLAIMS_LEDGER.csv)

---

## Executive Verdict (3–7 Year Value Creation vs. Investor Capture)

Popularity, volume and TVL do not translate automatically into investor returns. Across the six largest DEX architectures, the gap between **protocol value creation** and **spot token value capture** is the single most important driver of long-term returns:

| Protocol | Category | 3–7y Value Creation | Investor Value Capture | Dilution Risk (`F/M`) | Valuation (`FDV / HRev`) | Research Stance |
|---|---|---|---|---:|---:|---|
| **Hyperliquid (`HYPE`)** | Perp + Spot CLOB L1 | **Very High** ($875M/yr rev, $6.28B OI) | **High** (90/90d buybacks via Assistance Fund) | **High** (`4.00×`, team unlocks) | `70.1×` | **WAIT** (best business, expensive FDV) |
| **Uniswap (`UNI`)** | Multi-chain Spot AMM | **High** (22.95% spot share, $674B/yr) | **Medium-High** (4.81M UNI burned in 90d, RPC) | **Low** (`1.46×`, DAO Timelock) | `34.0×` (43× at Oct–Nov pace) | **ADD · STAGED** |
| **Raydium (`RAY`)** | Solana AMM / CLMM | **Medium** (cyclical Solana flow) | **Medium-High** (90/90d buybacks, $29.6M/yr) | **Medium** (`2.06×`) | `24.4×` | **WATCH / DEEP-DIVE** |
| **Jupiter (`JUP`)** | Solana Aggregator + Perps | **High** (dominant Solana retail funnel) | **Medium** (88/90d Litterbox, $32.8M/yr) | **Medium-High** (`2.07×`, Jan 2027 unlock) | `50.1×` | **WAIT** |
| **CoW Protocol (`COW`)** | Intents / Batch Auctions | **Medium-High** (+57.2% MoM, MEV moat) | **None today** ($0 holders revenue) | **Medium** (`1.74×`) | `5.5×` FDV/Rev (`∞` HRev) | **WAIT** (fee switch catalyst) |
| **Aerodrome (`AERO`)** | Base `ve(3,3)` AMM | **Medium-High** (10.91% spot, 96× turnover) | **Broken for spot** (fees go to 4y `veAERO`) | **Extreme** (`8.92×`) | `6.0×` (ve-locked only) | **AVOID (spot)** |

**Core conclusion:** Over a 3–7 year horizon, **Hyperliquid** and **Uniswap** sit on the strongest structural moats (vertical CLOB execution vs. multi-chain AMM liquidity standard), while **CoW Protocol** owns the most underrated architectural niche (MEV-protected intents at `5.5×` FDV/Revenue). For an investor deploying capital *today*, only **UNI** combines verified on-chain value capture with clean dilution (`F/M 1.46`), while **HYPE** is the #1 watchlist candidate on an FDV reset and **RAY** warrants a dedicated on-chain audit.

---

## 10-Metric Comparative Matrix (Snapshot: 30 Nov 2026)

| Metric | UNI (Uniswap) | HYPE (Hyperliquid) | JUP (Jupiter) | AERO (Aerodrome) | RAY (Raydium) | COW (CoW Protocol) |
|---|---:|---:|---:|---:|---:|---:|
| **1. TAM (Segment)** | Spot DEX: **$240.8B / 30d** ($3.21T / 1y) | Perp DEX (Pro API 402; HL alone **$185.1B/30d** run-rate) | Spot DEX + Solana Perps | Spot DEX ($240.8B / 30d) | Spot DEX ($240.8B / 30d) | Spot / Intent DEX ($240.8B / 30d) |
| **2. Market Share (30d)** | **22.95%** Spot DEX | Perp L1 leader (**OI $6.28B**, 235 mkts) | **4.59%** Spot Aggregator | **10.91%** Spot DEX | **1.85%** Spot DEX | **2.04%** Spot Intents |
| **3. Volume (30d) & Growth (MoM)** | **$55.28B** (−15.0% MoM) | **~$190.1B** ($185.1B perp run-rate + $5.04B spot) | **$11.05B** spot (−18.8% MoM)* | **$26.27B** (**+51.8% MoM**) | **$4.47B** (−12.2% MoM) | **$4.90B** (**+57.2% MoM**) |
| **4. Revenue (Ann. from 90d)** | Fees $52.0M/30d · Rev **$120.4M/yr** | Fees $96.8M/30d · Rev **$875.2M/yr** | Fees $21.8M/30d · Rev **$90.8M/yr** | Fees $10.1M/30d · Rev **$127.0M/yr** | Fees $10.6M/30d · Rev **$47.1M/yr** | Fees $3.16M/30d · Rev **$17.2M/yr** |
| **5. Take Rate (Gross / Net / Holder, bps)** | 9.40 / **1.15** / 1.15 bps | 5.09 / **3.88** / 3.88 bps | 19.74* / **5.98*** / 3.67* bps | 3.84 / **3.16** / 3.09* bps | 23.70 / **3.80** / 2.36 bps | 6.45 / **3.59** / **0.00** bps |
| **6. Stickiness / Capital Turnover** | 19.2× vol/TVL · 90/90d rev | 25.9× vol/TVL · 90/90d rev | 7.3× vol/TVL · 88/90d rev | **96.0×** vol/TVL · 90/90d rev | 5.7× vol/TVL · 90/90d rev | Solver network (zero TVL model) |
| **7. Value Accrual (90d Ann.)** | **$120.4M/yr** (burn at `0xdead`, RPC verified) | **$875.2M/yr** (Assistance Fund buybacks) | **$32.8M/yr** (Litterbox buybacks) | **$125.6M/yr** (to 4y `veAERO` only) | **$29.6M/yr** (programmatic buybacks) | **$0/yr** (DAO treasury only) |
| **8. Token Dilution (`FDV / Mcap`)** | **1.46×** (Mcap $2.81B / FDV $4.10B) | **4.00×** ($15.35B / $61.36B) | **2.07×** ($0.80B / $1.64B) | **8.92×** ($85M / $757M) | **2.06×** ($352M / $723M) | **1.74×** ($55M / $95M) |
| **9. Valuation (`FDV / Rev` · `FDV / HRev`)** | 34.0× · **34.0×** (42.7× Oct–Nov pace) | 70.1× · **70.1×** | 18.1× · **50.1×** | 6.0× · **6.0×** (ve-locked) | 15.4× · **24.4×** | **5.5×** · **∞ ($0 HRev)** |
| **10. Competitive Moat** | Liquidity standard, v4 hooks, brand | Vertical L1 CLOB, latency, OI depth | Solana UX distribution & routing | Base ecosystem alignment & gauges | Solana launchpad + CLMM liquidity | Batch auctions, solver competition, MEV shield |

*\*Methodological notes:*
- *DefiLlama `/overview/derivatives` and `/summary/derivatives/*` return `HTTP 402 Payment Required` (Pro-only). Hyperliquid's perp volume (`$6.17B` 24h → `$185.1B` 30d run-rate) and Open Interest (`$6.28B`) were queried directly from the official `https://api.hyperliquid.xyz/info` endpoint. Jupiter's perp volume is excluded from its spot-only `$11.05B` denominator, so Jupiter's reported bps take rate is an upper bound.*
- *Wallet-level cohort retention (D30/D90 returning traders) is not available from free REST APIs without custom Dune SQL; proxy stickiness uses 90-day active revenue consistency (`d90_nz`) and 30d volume-to-TVL capital turnover.*

---

## Key Analytical Insights

### 1. Volume Alone Is a Trap — Take Rate and Capital Efficiency Separate Business Models
- **Hyperliquid** earns **$96.85M in 30-day fees** on ~$190B monthly volume (`5.09 bps` gross, `3.88 bps` net) — retaining **76%** of gross fees for the protocol/token because it does not pay external AMM LPs.
- **Uniswap** moves **$55.28B/month** (22.95% of all spot DEX volume), but LPs take ~88% of gross fees (`9.40 bps` gross → `1.15 bps` protocol/burn). UNI wins through sheer volume scale and minimal dilution, not high take rates.
- **Aerodrome** achieves an extraordinary **96.0× monthly volume-to-TVL turnover** on Base (`$26.27B` on `$274M` TVL, `+51.8% MoM`), proving concentrated liquidity + gauge incentives maximize capital efficiency — yet **spot AERO holders do not capture it**.
- **CoW Protocol** requires **$0 TVL** (intent-based batch auctions settled by competing solvers), grew **+57.2% MoM** during a down market, and earns `3.59 bps` net protocol revenue (`$17.2M/yr` at `$95M` FDV = **`5.5× FDV/Rev`**). Its sole investment blocker is `$0` holder distribution.

### 2. Where Value Leaks Away from Token Investors
1. **FDV & Unlock Overhang (`HYPE`, `JUP`):** Hyperliquid has the best P&L in crypto (`$875M/yr`), but a `4.00×` FDV/Mcap ratio (`$61.4B` FDV) prices in years of flawless compounding before team unlocks clear. Jupiter (`F/M 2.07×`) faces a major January 2027 unlock.
2. **ve(3,3) Extraction (`AERO`):** High headline holder yield (`$125.6M/yr`) masks an `8.92×` FDV/Mcap structure where spot holders bear emissions dilution while 4-year lockers collect fees.
3. **Fee Switch Off (`COW`):** Protocol revenue is real (`$17.2M/yr`), but until governance routes fees to COW stakers or buybacks, equity-like value accrual is zero.

### 3. 3–7 Year Strategic Positioning
- **Winners in Value Creation:** **Hyperliquid** (derivatives CLOB) and **Uniswap** (spot AMM standard) have the deepest two-sided liquidity moats; **CoW Protocol** has the cleanest structural tailwind as institutional/DAO order flow moves to MEV-protected intents.
- **Actionable Watchlist Triggers:**
  - `UNI`: already passes the 3-part filter (`ADD · STAGED`), monitor monthly burn at `0xdead` (invalidation: `<850k UNI/mo` for 2 months).
  - `HYPE`: upgrade from `WAIT` only if `FDV / annualized holder revenue` compresses below `35×` (`<$30B` FDV at current run-rate) with transparent unlock absorption.
  - `COW`: upgrade from `WAIT` immediately if governance activates a live on-chain fee switch / buyback for COW holders while `FDV / Rev < 15×`.
  - `RAY`: run dedicated on-chain verification of Solana buyback wallet and emission schedule before any capital allocation.

---

## Venture & Sector Research Roadmap (6-Project Series)

This report is **Project #01** of a six-part sector research series designed for venture funds, liquid token funds and fintech investors:

1. **DEX Investment Landscape** *(Completed — 30.11.2026)*: Uniswap, Hyperliquid, Jupiter, Aerodrome, Raydium, CoW Protocol.
2. **Stablecoins & Payments** *(Planned)*: Circle, Tether, Bridge, BVNK, M0 — who captures margin as stablecoin rails scale?
3. **Tokenization & RWA** *(Planned)*: Ondo, Centrifuge, Securitize, Maple — real distribution vs. regulatory wrappers.
4. **Crypto Lending** *(Planned)*: Aave, Morpho, Euler, Spark — modular vaults vs. monolithic liquidity pools.
5. **FinTech LATAM** *(Planned)*: Nubank, Mercado Pago, Bitso — unit economics and credit scaling in Latin America.
6. **Blockchain Infrastructure** *(Planned)*: Avail, Celestia, EigenLayer — DA/restaking fee capture vs. token inflation.

---

*Disclaimer: Independent research and portfolio case study, not individual investment advice. All figures are point-in-time as of 30 November 2026.*
