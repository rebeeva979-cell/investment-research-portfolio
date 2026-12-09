# Top-100 Crypto Buyback & Burn Audit (2026-12-06)

*Live CoinGecko Top-100 snapshot + DefiLlama fees/revenue/holdersRevenue + primary RPC audits (`CAKE`, `UNI`, `VVV`, `CRV`, `ETHFI`). Independent research — not investment advice.*

## Executive Summary (100 of 100 Assets Accounted For)
- **Group A (Real On-Chain Buyback / Burn from Real Fees):** **6** tokens (`$1,442.1M/yr` combined annualized flow) — `HYPE`, `TRX`, `BNB`, `SKY`, `UNI`, `CAKE`.
- **Group B (Buyback/Burn Trap — Inflation, Unlocks, or RPC Red Flag):** **11** tokens (`$411.4M/yr` gross burn/buyback offset by issuance/unlocks) — `ETH`, `SOL`, `PUMP`, `JUP`, `VVV`, `AVAX`, `POL`, `NEAR`, `RENDER`, `INJ`, `ASTER`.
- **CEX Tokens (Off-Chain Exchange Buyback/Burn):** **8** tokens (`LEO`, `WBT`, `OKB`, `HTX`, `BGB`, `GT`, `KCS`, `NEXO`).
- **Group C (High Revenue/TVL, but $0 to Token Holders):** **8** tokens (`AAVE`, `ENA`, `MORPHO`, `ONDO`, `ARB`, `STRK`, `MNT`, `LINK`).
- **Group D (Non-Buyback Universe):** **67** tokens (30 stablecoins/gold/RWA funds, 32 L1/PoW/utility without material burn, 5 memecoins).

## Key Group A & Group B Table
| Rank | Ticker | Group | MCap ($M) | FDV/MCap | HRev/Burn ($M/yr) | FDV/HRev | Source | Reality Check |
|---:|---|---|---:|---:|---:|---:|---|---|
| #3 | **ETH** | B | $172,118.1 | 1.0× | $127.0 | 1354.9× | DefiLlama API | Real burn, but at current low gas fees staking issuance (~0.7%/yr) exceeds burn — currently mildly inflationary |
| #5 | **BNB** | A | $58,229.9 | 1.0× | $13.7 | 4265.9× | DefiLlama + BNB | Real supply reduction (F/M 1.0×); quarterly Auto-Burn supplements on-chain gas burn |
| #7 | **SOL** | B | $35,213.7 | 1.08× | $10.7 | 3538.1× | DefiLlama API | Burn ($10.7M/yr) is tiny compared to staking inflation (~4–5%/yr, >$1.5B/yr new SOL) |
| #9 | **TRX** | A | $24,619.5 | 1.0× | $258.1 | 95.4× | DefiLlama API (agg.) | Per DefiLlama aggregator ($258M/yr burned, F/M 1.0×) — steady supply contraction (aggregator only) |
| #10 | **HYPE** | A | $14,594.8 | 4.0× | $937.3 | 62.2× | Memo 06.12 + API | Largest real buyback in crypto ($937M/yr), but priced at 62× FDV (WAIT, target < $30) |
| #15 | **LINK** | C | $5,668.4 | 1.3× | $0.0 | — | CoinGecko API | Mission-critical product, but no buyback & burn model (F/M 1.3×) |
| #22 | **NEAR** | B | $3,766.1 | 1.0× | $1.0 | — | DefiLlama API | $1M/yr burn is dwarfed by ~5%/yr staking inflation (~$188M/yr) |
| #30 | **AVAX** | B | $2,455.3 | 1.06× | $6.1 | 422.3× | DefiLlama API | Validator staking emissions vastly exceed fee burn ($6.1M/yr) |
| #33 | **UNI** | A | $2,356.7 | 1.46× | $74.8 | 46.0× | RPC Audit 30.11 | Burn verified on-chain (~1.15 bps), though Oct–Nov burn pace halved vs September |
| #53 | **AAVE** | C | $1,225.1 | 1.04× | $0.0 | — | Memo 06.12 | Strong lending business ($21.2B supplied, passed 06.12 stress test), but $0 steady holder payout (WAIT) |
| #54 | **ENA** | C | $1,223.4 | 1.1× | $0.0 | — | DefiLlama API | Yield goes to sUSDe holders and reserve fund, not ENA token holders |
| #56 | **VVV** | B | $1,147.4 | 1.65× | $14.5 | 130.2× | RPC Audit 01.12 | RED FLAG (Base RPC 01.12): 115.3M on-chain vs 81.3M CoinGecko ($807M gap), 0xdead nearly empty |
| #60 | **ONDO** | C | $1,107.8 | 2.05× | $0.0 | — | DefiLlama API | F/M 2.05× unlock overhang with zero fee accrual to token |
| #61 | **SKY** | A | $1,045.8 | 1.01× | $133.1 | 7.9× | DefiLlama + PR 30.11 | ~8× FDV/HRev, F/M 1.01×; governance risk: 14% bought by Galaxy/Hermeneutic at −38% (locked to 08.2027) |
| #63 | **ASTER** | B | $995.8 | 3.02× | $0.0 | — | CoinGecko API | Heavy unlock overhang: F/M 3.02× ($3.0B FDV vs $1.0B MCap) |
| #68 | **MORPHO** | C | $882.8 | 1.41× | $0.0 | — | DefiLlama API | Strong backers (Ribbit), awaiting governance fee switch activation (WAIT) |
| #69 | **MNT** | C | $878.1 | 1.88× | $0.0 | — | DefiLlama API | F/M 1.88×; no automated fee buyback |
| #72 | **PUMP** | B | $786.6 | 2.33× | $185.7 | 9.9× | DefiLlama API | Strong cash flow, BUT heavy F/M 2.33× unlock overhang and high memecoin cycle risk |
| #75 | **ARB** | C | $747.5 | 1.43× | $0.0 | — | DefiLlama API | Governance-only L2 token with no buyback/burn (F/M 1.43×) |
| #79 | **JUP** | B | $649.1 | 2.07× | $49.2 | 27.2× | DefiLlama API | Unlock trap (F/M 2.07×) + DefiLlama aggregator anomaly (HRev $49.2M > Fees $13.9M — slug mismatch) |
| #80 | **POL** | B | $642.8 | 1.0× | $10.4 | 61.6× | DefiLlama API | POL annual token inflation (~2%/yr) exceeds current fee burn |
| #84 | **RENDER** | B | $576.1 | 1.01× | $3.6 | 162.2× | DefiLlama API | Node/creator emissions currently exceed burn volume |
| #91 | **STRK** | C | $524.6 | 1.29× | $0.0 | — | DefiLlama API | No buyback or burn mechanism |
| #92 | **INJ** | B | $521.9 | 1.0× | $3.0 | 171.1× | DefiLlama API | Burn auction is real, but staking inflation exceeds $3.05M/yr burn |
| #99 | **CAKE** | A | $464.8 | 1.03× | $25.1 | 19.1× | RPC Audit 01.12 | RPC-verified 01.12: 5.64B CAKE at 0xdead, 334.3M net supply, F/M 1.03×, ~19× FDV |
