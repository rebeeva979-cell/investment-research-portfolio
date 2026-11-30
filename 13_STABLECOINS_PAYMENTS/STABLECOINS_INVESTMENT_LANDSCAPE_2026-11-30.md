# Venture & Sector Research #02 — Stablecoins & Payments Investment Landscape

**As of:** 30 November 2026  
**Core hypothesis:** *Stablecoins are becoming a primary rail for cross-border settlement, but economic value is split across issuers, distribution partners, settlement chains and payment processors — and falling interest rates compress pure-play issuer margins.*  
**Data & script:** [`collect_stablecoins_landscape.py`](collect_stablecoins_landscape.py) · [`STABLECOINS_SUPPLY_2026-11-30.csv`](STABLECOINS_SUPPLY_2026-11-30.csv) · [`STABLECOIN_CHAINS_2026-11-30.csv`](STABLECOIN_CHAINS_2026-11-30.csv) · [`STABLECOINS_CLAIMS_LEDGER.csv`](STABLECOINS_CLAIMS_LEDGER.csv)

---

## 1. Market Size & Duopoly Structure (Verified Snapshot: 30 Nov 2026)

- **Total USD-pegged Stablecoin Supply:** **$281.37B** across 357 tracked assets (DefiLlama Stablecoins API).
- **USDT + USDC Duopoly = 86.19% of total supply:**
  - **USDT (Tether):** `$173.46B` (`61.65%`, −3.57% MoM) — dominant global emerging-market & exchange settlement rail.
  - **USDC (Circle):** `$69.05B` (`24.54%`, −3.96% MoM) — dominant US-regulated, fintech & DeFi collateral rail.
  - **Sky Protocol (`DAI + USDS`):** `$6.81B` combined (`$3.71B` DAI + `$3.10B` USDS = `2.42%`) — largest decentralized issuer with verified token-holder cash flow (`SKY`, 12.7× FDV).
  - **Ethena (`USDe`):** `$4.92B` (`1.75%`, +8.92% MoM) — synthetic delta-neutral yield dollar.
  - **RLUSD (Ripple):** `$2.81B` (`1.00%`, +16.43% MoM) — fastest-growing institutional fiat-backed challenger in November.
- **Settlement Rail Concentration:** **Ethereum (`$126.94B`, 45.75%)** and **Tron (`$92.54B`, 33.35%)** control **79.1%** of all stablecoin supply, followed by **BSC (`$12.61B`, 4.54%)**, **Solana (`$12.43B`, 4.48%)**, **Base (`$4.75B`, 1.71%)** and **Arbitrum (`$3.83B`, 1.38%)**.

---

## 2. Five-Layer Value Chain & Investability Map

| Layer | Companies / Protocols | Core Margin Driver | Investability (Public / Token / Private) |
|---|---|---|---|
| **1. Fiat & Decentralized Issuers** | Circle, Tether, Sky, Ethena, Liquity, M0, Paxos | Net interest spread on T-bill / RWA reserves minus distribution revenue share | **Circle:** Public equity (`CRCL`, post-IPO) · **Tether / Paxos / M0:** Private · **Sky (`SKY`) / Ethena (`ENA`) / Liquity (`LQTY`):** Liquid tokens |
| **2. Settlement Infrastructure** | Ethereum, Tron, Solana, Base, Stellar | Base-layer transaction fees, MEV, stablecoin liquidity moat | **ETH / TRX / SOL / XLM:** Liquid tokens · **Base:** Subsidiary of Coinbase (`COIN`) |
| **3. Payment Processors & Rails** | Bridge (acquired by Stripe), BVNK, Stripe | B2B cross-border FX spread, orchestration API fees, compliance | **Stripe / Bridge / BVNK:** Private (indirect exposure via public fintech peers) |
| **4. DeFi Liquidity & Lending** | Aave, Morpho, Curve | Borrow/lend spread, stablecoin swap fees, institutional vault curation | **AAVE / MORPHO / CRV:** Liquid tokens (note: fee switch OFF on MORPHO; paused on AAVE) |
| **5. Distribution & Super-Apps** | Coinbase, Bitso, Nubank, Mercado Pago | Revenue share from issuers (e.g., Coinbase's USDC share), FX & retail credit | **Coinbase (`COIN`) / Nubank (`NU`) / MercadoLibre (`MELI`):** Public equities · **Bitso:** Private |

**Key analytical takeaway:** Distribution beats raw issuance. When Fed funds rates decline by 100–200 bps, a pure-play fiat issuer with a 40–50% distribution revenue-share contract experiences disproportionate operating-profit compression — whereas **distribution owners** (`COIN`, `NU`, `MELI`) and **low-overhead decentralized balance sheets** (`SKY`) retain broader monetization levers.

---

## 3. Stablecoins & Payments in Brazil and LATAM

Brazil is one of the highest-signal real-world testbeds for stablecoin payments because it pairs **world-class domestic instant payments (Pix)** with persistent **cross-border FX friction and USD demand**:
- **Pix (Banco Central do Brasil):** Instant, 24/7, near-zero-cost domestic BRL settlement — meaning stablecoins do **not** compete with Pix for local coffee purchases; they compete on **cross-border USD rails, B2B imports, remittances and dollar savings**.
- **USD Stablecoin Adoption:** USDT and USDC serve as programmable digital dollars for Brazilian importers, remote contractors and retail savers hedging BRL volatility.
- **Distribution Players:** **Nubank (`NU`)** and **Mercado Pago (`MELI`)** control massive consumer distribution and Pix rails; **Bitso** and **Mercado Bitcoin** bridge local BRL liquidity to global crypto/stablecoin corridors.
- **Regulatory Trajectory:** Under Brazil's Virtual Assets Legal Framework (Law 14.478/2022) and ongoing Banco Central do Brasil (BCB) public consultations, stablecoin VASPs are moving toward formal prudential supervision and FX reporting — raising compliance moats for licensed incumbents (`NU`, `MELI`, `Bitso`, `Hashdex`).
- **Methodology caveat:** Separating true B2B/remittance payment volume from exchange internal transfers, arbitrage and bridge volume requires adjusted entity-labelled on-chain datasets (e.g., Visa/Allium or custom Dune SQL) — raw transfer volume must never be cited as "payment volume."

---

## 4. December Grant Extension — Canton Foundation Research Track

For the monthly **Canton Community Research Grants** (up to 50,000 CC/month pool, December cycle), this framework naturally extends into an institutional RWA & settlement deep dive:
- **Proposed December topic:** *Privacy-Preserving Institutional Settlement vs. Public Stablecoin Rails: Where Canton Network Fits Alongside Ethereum, Tron and Solana.*
- **Deliverables to add in December:** Canton Coin (`CC`) burn-and-mint tokenomics audit, institutional RWA custody/privacy comparison (DTCC/Broadridge/Goldman vs. public ERC-20 rails), and reproducible claims ledger.

---

*Disclaimer: Independent research and portfolio case study, not individual investment advice. All figures are point-in-time as of 30 November 2026.*
