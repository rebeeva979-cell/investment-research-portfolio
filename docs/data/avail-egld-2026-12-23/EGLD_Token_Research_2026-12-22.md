# EGLD — MultiversX Token Research & On-chain Intelligence

**As of:** 22 December 2026 | **Portfolio:** Marina Rebeeva — Investment Research Portfolio  
**Research status:** extended public-source and direct API audit, WAIT FOR EVIDENCE | **Risk:** high / turnaround  
**Scope:** supply, economic regime, staking, network adoption, event study, valuation sensitivity, research dashboard. Reviewed public sources; not a full node/RPC audit. Draft for review before public publication.

> **Revision note:** Part I preserves the early Dec 22 snapshot. Part II adds direct chain audit, later supply and wallet data, funding, Foundation disclosures, derivatives and peer benchmarks. Later figures supersede time-sensitive early snapshot values.

## 1. Executive summary

MultiversX is a proof-of-stake smart-contract L1. EGLD pays for computation, secures the chain through stake and supports governance. The investment question is whether sustained fee-paying demand and value capture can offset new issuance and compensate for ecosystem and security risk. Token ownership is not equity ownership or a claim on Foundation cash.

* **Structural change:** the fixed historical cap of 31,415,926 EGLD has been superseded by tail inflation. Current total supply ~31.444m already exceeds it by 28,384. This invalidates a fixed-cap scarcity thesis [1–4].
* **Event catalyst:** after the September network incident and five-day outage, Upbit lifted its warning designation on December 17, following its review of the team's response [5–7]. The December rally coincided with exchange-risk relief; it is not proof of a causal fundamental re-rating.
* **Economics:** DeFiLlama reports $9.49m TVL, $5.73m DEX volume and $1,850 chain fees over 30 days. Annualized fees at the observed pace are $22,200 versus a same-source market cap of $71.55m [8]. Low fees can be valuable to users while producing little token value capture.
* **Tech:** Supernova activated September 10, reducing the block interval to 600ms. This is a capability change, not evidence of customer demand [6].
* **Staking:** 13.95m EGLD (~44.36%) staked, explorer average staking APR 9.87%. Reward yield is not dollar profit or guaranteed income [1].
* **Conclusion:** a speculative recovery case rather than proven intrinsic undervaluation. On-chain issuance, security remediation, sustainable usage, and liquidity should be verified before changing the research status.

## 2. Market snapshot and data reconciliation

| Metric | Snapshot | Source / qualification |
|---|---:|---|
| Reference price | $2.36 | MultiversX Explorer, Dec 22 [1] |
| Official displayed supply | 31,444,310 | Explorer labels circulating [1] |
| Third-party total supply | 31,444,310 | Binance / CMC [2] |
| Third-party circulating | 31,439,154 | Binance / CMC [2] |
| Circulating cap (calculated) | ~$74.20m | $2.36 × vendor circulating |
| Current-total-supply valuation proxy | ~$74.21m | $2.36 × total; not long-run max-supply FDV |
| CEX/aggregator turnover | $13.52m | explorer 24h, not bid depth [1] |
| ATH | $542.58, Nov 23 2021 | Binance / CMC [2] |
| Drawdown vs ATH | -99.565% | $2.36 / $542.58 - 1 |
| Vendor ATL | ~$1.65, Dec 2026 | Binance / CMC [2] |
| Staked | 13,950,056 EGLD | explorer [1] |
| Stake ratio | 44.36% | explorer [1] |
| Marked stake value | ~$32.92m | stake × price, not attack cost |
| Staking users | 98,967 | explorer, addresses / accounts not verified unique humans [1] |
| APR | 9.87% | explorer average, variable [1] |
| Lifetime transactions | 644,677,224 | explorer; counters include heterogeneous operations [1] |
| Lifetime accounts | 9,312,664 | not distinct humans [1] |
| Today transactions / active addresses | 164,221 / 83,915 | partial day; definitions require audit [1] |

Do not mix asynchronous vendor quotes into a return series. Some explorers show different circulating/total labels and validator counts; reconcile supply from native chain state and count eligible, active, waiting and total validator keys separately. Binance lists near-equal current-supply FDV and cap; this does **not** establish absence of future dilution. A vendor page still displaying the old cap is stale if it contradicts the new protocol config. Market price is not available as execution liquidity. 

## 3. Tokenomics: cap removal, issuance and staking

The historical economic design started with 20m genesis EGLD and contemplated decreasing issuance to a ~31.416m maximum subject to fee offsets. The new model was activated at epoch 1951 on December 2, 2025 [3,4]. Protocol configuration: start-year inflation 0.08757, decay parameter 0.0025, floor 0.02 [4]. The Foundation's 2025 report, page 14, describes an annual reduction of 0.25 percentage point and a 2% floor. Earlier governance discussion contemplated a 2–5% floor; do not confuse the proposal with the report/config [3,9].

| Emission category | Allocation |
|---|---:|
| Network staking rewards | 50% |
| Ecosystem Growth Fund | 20% |
| Growth Dividend | 20% |
| Protocol sustainability | 10% |

Foundation says 60% annual emission is guaranteed; conditional release of the remaining 40% depends on growth metrics. This is a governance description rather than a reconciled ledger of minted, locked, distributed and burned tokens. Do not treat the 40% conditional component as zero issued by default; actual minting and circulating treatment must be audited separately. The advertised inflation ceiling is also not actual trailing twelve-month net inflation.

At the December 22 total supply S = 31,444,310, a static one-year illustrative 8.507% maximum-rate case (8.757% - 0.25 percentage point; validate exact runtime epoch/supply basis) produces ~2.675m EGLD gross theoretical issuance. At 60% of that envelope, ~1.605m EGLD. The equivalent notionals at $2.36 are ~$6.31m and ~$3.79m. Neither is a prediction of actual minting or selling. For an illustrative future supply model, apply the effective net supply growth rate after all burns and lock/release treatment.

| Assumed net supply increase (12mo) | New supply | Price at unchanged starting cap of $74.21m | Dilution effect |
|---:|---:|---:|---:|
| 2% | 32.073m | $2.314 | -1.96% |
| 5% | 33.017m | $2.248 | -4.76% |
| 8.5% | 34.117m | $2.175 | -7.83% |

Formulas: S1 = S0 × (1 + g), P1 = cap / S1. Constant-cap test only; it is not a forecast and cannot independently establish the impact of selling. Circulating and total are near-equal now but may diverge through conditional funding pools.

Staking dilution-adjusted ownership growth = (1 + staking reward rate) / (1 + net supply growth) - 1. At 9.87% nominal APR and 8.507% hypothetical net growth, ~1.26% increase in the holder's share of supply, before provider charges, taxes, withdrawal constraints and token price moves. At 5.1042% net growth, ~4.53%. APR and future emission could change; use the non-compounded annual illustration. Official staking page lists a ten-day unbonding period [10]. Verify provider-specific fee and risk.

### Fee burn

Phase 1 notes specify a future base-fee split after Supernova: initial 90% to builders and 10% burned, evolving toward 50/50 over eight years, priority fees to validators, and burn of non-contract/failed transaction fees [11]. Mainnet Supernova is confirmed live; exact activation flag/epoch for the new fee regime and realized burn are **not independently confirmed in this memo**. The Foundation report anticipated the change about one month after the upgrade. Do not treat proposed allocation as measured revenue or claim that all gas goes to holders. Protocol economics config and per-epoch fee distribution need reconciliation.

## 4. Network activity and economics — December 22

Same-vendor DefiLlama snapshot [8]:

| Metric | Value |
|---|---:|
| DeFi TVL | $9.49m |
| DEX volume 24h / 7d / 30d | $149,911 / $2.41m / $5.73m |
| Chain fees 24h / 7d / 30d | $58 / $545 / $1,850 |
| Chain revenue 30d under vendor methodology | $0 |
| Market cap | $71.55m |
| Market cap / TVL | 7.54x |
| Annualized chain fees, 30-day × 12 | $22,200 |
| Market cap / annualized gross fees | ~3,223x |
| Gross fees / market cap | ~0.031% per year |

At $2.36, $22,200 = ~9,407 EGLD/year at constant price. In an intentionally optimistic illustration, even burning 100% of this measured fee run-rate (not actual burn) would offset only ~0.35–0.59% of the 1.605–2.675m illustrative gross issuance envelope. In USD terms, gross fees would need to rise ~171–284x at the same price and 100% burn to match it. Actual capture can be lower, and the vendor's chain-fee series may omit flows. A low-price token does not mechanically imply low valuation relative to monetization.

DefiLlama lists Hatom (TVL $7.88m), xExchange ($2.86m), XOXNO (~$876k), Ashswap (~$654k). The component values are not additive to chain TVL due to category exclusions, double-counting and reconciliation differences. Protocol fees (e.g. xExchange) ≠ base chain fees ≠ EGLD holder revenue. Stablecoin market cap displayed $0; coverage gap possible; verify canonical bridged stablecoins instead of asserting no stablecoins. Track TVL both in USD and units of underlying tokens and isolate price effects.

## 5. Technology, competition and security

Supernova activated September 10, 2026; 6s to 600ms block interval, advertised sub-250ms finality within a shard and ~2.4s cross-shard settlement [6]. Actual performance and adoption require independent measurement. Dec 2 Patch 7 implements smart-contract limits, VM hardening and API changes [12]. Competitive set: Solana, Sui, Aptos, Avalanche, Ethereum and its L2s; compare quarterly *real* paid users/cohort retention, adjusted transactions, fee capture, liquidity, DEX volume, stablecoin supply, developer activity and reliability. Do not compare theoretical TPS to actual rival throughput.

September 19 VM security incident led to a five-day network pause, a coordinated hard fork and checkpoint recovery; production resumed September 24. December 16 post-mortem v1.25 reports invalid credits were removed and Ethereum bridge resumed September 25, with no illegitimate transfer through it. This is the project's own investigation; off-chain exchange positions and residual trust/security effects differ from on-chain restored balances [7]. Upbit's 17 December review lifted its warning designation, however future review/delisting remains possible [5]. Avoid equating restored chain balances with absence of economic loss or future risk.

## 6. Event study: December recovery rally

| Date (2026) | Price (close unless noted) |
|---|---:|
| Dec 4 | $1.73 |
| Dec 16 | $1.78 |
| Dec 17 | $2.36 |
| Dec 18 | $2.51 |
| Dec 19 | $2.51 |
| Dec 20 | $2.75 |
| Dec 20 intraday high (Yahoo) | $3.1668 |
| Dec 21 | $2.37 |
| Dec 22 reference quote | $2.36 |

CoinGecko historical close series [13], Yahoo OHLC [14]. Approx +77.9% from Dec 16 close to Dec 20 high, then -25.5% high to reference. Yahoo volume: Dec 16 $2.73m; Dec 17 $52.42m; Dec 18 $53.26m; Dec 20 $67.57m. Different aggregators vary in coverage. Avoid mixed-date market cap calculations. Upbit warning removal is a verified coincident event; short covering, KRW-market premium and new investors are hypotheses, not established causes. Test using venue-level trades, KRW premium, spot vs perp volumes, funding, OI, liquidations, exchange deposits / withdrawals and benchmark-adjusted returns. Open interest and actual liquidation amounts not verified.

## 7. Forward valuation sensitivities — not fair value estimates

Use 34m EGLD as an illustrative end-2027 supply denominator (about 8.1% above current total; not a forecast). Model terminal network capitalization as a scenario input rather than discounting corporate FCF to token holders. Range endpoints intentionally judgment-based; no probabilities assigned because adoption and emissions data are insufficient.

| Scenario | Assumed capitalization | Implied EGLD price | Conditions |
|---|---:|---:|---|
| Bear | $15–40m | $0.44–1.18 | Adoption declines or security/exchange risks recur; issuance exceeds durable demand |
| Base | $60–120m | $1.76–3.53 | Network stability, modest liquidity and usage recovery; issuance continues |
| Bull | $200–500m | $5.88–14.71 | Sustained paid activity, meaningful new liquidity/apps, measured value capture; improved security confidence |

A $10 EGLD requires ~$340m capitalization at this denominator; $50 requires $1.7bn; old $542.58 ATH would require ~$18.45bn. None is a justified forecast. Supply and market cap jointly determine price. A reverse-valuation stress test: at $74.21m valuation and target gross-fee multiple 100x, annual gross fees would need $742k (~33x observed run-rate); 20x requires $3.71m (~167x). Since gross fees are not holder revenue, this is a generous demand benchmark, not intrinsic fair value or a recommendation.

## 8. Comparison with AVAIL

Previous portfolio memo dated Dec 21: AVAIL cap ~$4.49m, total ~11.279bn, official circulating ~4.157bn (~36.86%); ~220.24m scheduled but unverified release around Dec 23 (~5.30% of reported circulating). Cached DA fees ~20.6k AVAIL over 30 days (~$22) with coverage gaps. EGLD has near-equal current circulating and total supply but ongoing tail issuance, far higher measured chain fees and a recent security incident. **Do not rank valuations based on unlike fees** (DA-specific indexed fees vs L1 chain fees) or infer AVAIL's future circulating release as actual sold supply. Both carry monetization and dilution risk. AVAIL has distinct large scheduled vesting risk; EGLD has changed scarcity regime and chain reliability risk.

## 9. Research roadmap / portfolio dashboard specification

1. **Supply ledger** by epoch: total issued, incremental mint, locked emission buckets, actual payouts, burn, net total supply change, effective circulating. Verify identity against start/end balance; separate staking release (old supply) from minting (new). Retrieve official API /economics and node config/state; archive raw JSON and timestamps. API direct retrieval failed in this web session.
2. **Validator economics and ownership:** stake distribution by provider, active vs eligible nodes, operator clustering, concentration and governance ballots; avoid counting pool contracts as independent people. Compute top-10 stake share, Nakamoto threshold by operator cluster, net staking flow, unbonding queue. Identify Foundation/DAO funding wallets only by evidence.
3. **Fee capture:** reconcile fee ledger in native EGLD (base, priority, dev, validator, burn, protocol, failed), cross-check actual fee-regime activation and effective fees separately from application fees. Record 7/30/90d fee and burn vs issuance ratios.
4. **Adoption:** daily paid transactions, distinct paying signers, 7/30d retention, fee per payer, stablecoin settlement, adjusted DEX turnover and TVL, excluding bots/self-trade when identifiable. Audit explorer account/transaction definition.
5. **Market microstructure:** same-venue OHLCV, CEX depth ±2%, KRW premium, holdings by labelled exchange, inflows and outflows, perp funding/OI, liquidations; do not infer trades from transfers alone.
6. **Security/event timeline:** links to post-mortem versions, recovery releases, audit evidence, Upbit notice, live exchange access and independent security review. Maintain a chronology with UTC dates.
7. **Funding and team:** reconstruct equity/SAFT/token rounds from official sources, treasury assets and obligations; no present verified cash burn, runway, investor cost basis or Foundation treasury valuation in this memo. Do not treat token market cap as corporate valuation.
8. **Valuation sheet:** link supply assumptions to price/cap matrix; reverse-implied required monetization; compute concentration/staking-adjusted dilution; include data quality and timestamp labels.

Research promotion criteria (analyst-chosen, not mechanically backtested): 90 days of stable chain operation; sustained fee-paying user, fees and stablecoin/DEX liquidity growth over at least three monthly observations; transparent emission and burn reconciliation; no material exchange warning recurrence; credible evidence of security remediation. Until then WAIT FOR EVIDENCE. A low nominal price and historic ATH do not establish investment value.

## 10. Sources and audit notes

Primary: official explorer, governance, protocol config, Foundation reports, release notes and exchange notice. Secondary: aggregators for market price, volume and DeFi classification. All retrieved December 22, 2026 unless document date specified. Values are snapshots and may change. No wallet/RPC audit, verified full historical supply, exact fee activation flag, current Foundation treasury/VC ownership or independently audited probabilities. No investment advice.

[1] MultiversX Explorer: https://explorer.multiversx.com/?origin=mvx.tools ; statistics https://explorer.multiversx.com/statistics

[2] Binance EGLD/USDT, CMC data: https://www.binance.com/en/trade/EGLD_USDT?contentId=399814445959800

[3] MultiversX Foundation, State of the Foundation Report 2025, pp.14,26: https://files.multiversx.com/MultiversX-State-of-the-Foundation-Report-2025.pdf

[4] Mainnet economics config: https://github.com/multiversx/mx-chain-mainnet-config/blob/master/economics.toml ; terminology https://docs.multiversx.com/welcome/terminology/

[5] Upbit Thailand, Investment Warning (EGLD) Lifted, 17 Dec 2026: https://th.upbit.com/service_center/notice?id=a3c92ef1-96db-443a-ab6d-40e2ebe9125e

[6] Supernova activation calendar: https://supernova.multiversx.com/calendar ; release https://multiversx.com/release/release-supernova-v2-0-6

[7] MultiversX post-mortem v1.25, Dec 16 2026: https://cdn.multiversx.com/webflow/MultiversX_Post-Mortem_Incident_Report_v1.25.pdf

[8] DefiLlama: https://defillama.com/chain/multiversx

[9] Agora, Economic Evolution proposal: https://agora.multiversx.com/t/1-the-economic-evolution-from-scarcity-to-sustainability/531 ; fee proposal https://agora.multiversx.com/t/2-updated-fee-market-and-burn-mechanism/532

[10] Staking: https://multiversx.com/staking

[11] Phase 1 release, Staking V5 and new emissions: https://multiversx.com/release/release-economics-update-phase-1-v1-11-1

[12] Supernova patch 7: https://multiversx.com/release/release-supernova-patch-7-v2-1-11

[13] CoinGecko history: https://www.coingecko.com/en/coins/multiversx/historical_data

[14] Yahoo Finance OHLCV: https://ca.finance.yahoo.com/quote/EGLD-USD/history/

[15] Project token description: https://multiversx.com/egld

[16] Companion AVAIL portfolio memo, December 21, 2026: AVAIL_Token_Research_2026-12-21.md (internal comparative reference).

---

# Part II — Extended due diligence and direct on-chain audit

**Revision:** 22 December 2026, after the initial intraday report. The figures in Part I are preserved as the earlier snapshot; the direct API results below supersede those values for supply, stake, emission, and wallet concentration. Public-chain data and independently calculated metrics are not independently audited financial statements. See the accompanying offline dashboard and raw evidence package.

## 11. Funding history, investors and initial distribution

Binance Launchpad and the project's June 19, 2019 announcement identify the initial capital raising:

| Period | Round | Raised | ERD-equivalent terms (converted to EGLD) | Allocation |
|---|---|---:|---:|---:|
| Apr–May 2019, announced June 19 | Private sale | $1.90m | $0.50 / EGLD | 3.8m EGLD |
| July 2, 2019 | Binance Launchpad sale | $3.25m | $0.65 / EGLD | 5.0m EGLD |
| Total documented token-sale proceeds | | $5.15m | | 8.8m (44% of genesis allocation) |

Binance Labs, Electric Capital, NGC Partners, Maven 11, Woodstock and geographically dispersed angels were listed by the project; Binance's own release additionally mentions Authorito Capital. Individual amounts, purchases after the initial round, remaining positions, hedges and realized exits are unknown. The original unit was ERD; migration at 1,000 ERD = 1 EGLD completed on Binance September 1, 2020. Do not count both ERD and EGLD as separate tokens. At the earlier reference quote $2.36 private-sale cost compares to 4.72x and public-sale to 3.63x; not realized returns. At ATH $542.58 the theoretical multiple is 1,085x/835x.

| Genesis category | EGLD | Share |
|---|---:|---:|
| Launchpad | 5,000,000 | 25% |
| Private sale | 3,800,000 | 19% |
| Team | 3,800,000 | 19% |
| Reserve | 3,400,000 | 17% |
| Advisors | 500,000 | 2.5% |
| Ecosystem rewards | 1,400,000 | 7% |
| Marketing | 1,700,000 | 8.5% |
| Community | 400,000 | 2% |

Original schedule final team release Jan 4 2023 brought scheduled genesis allocation availability to 20m. This is the vesting schedule, not a chain-observed sale or proof of current ownership [17–21].

xMoney (separate business) announced $21.5m strategic funding September 30 2025, led by Sui Foundation with MultiversX support. xMoney has expanded to Sui and introduced its own XMN. This is equity/product-ecosystem financing, not an EGLD token round or guaranteed EGLD fee capture. Earlier strategic acquisition history: TwistPay Oct 2021; Utrust Jan 2022, per project timeline. No comprehensive later corporate raise terms or investor cost bases were verified [22–24].

## 12. Foundation finance and potential runway

October 2025 Foundation report states around $105m of assets (65% shares and equity, 30% crypto including EGLD and other assets, 5% stablecoins and fiat). Computed $68.25m equity / $31.5m crypto / $5.25m liquid fiat and stablecoins at that historical mark. The report claimed >10y runway (under own assumptions, $0.5m monthly operating burn). It does not provide an independently verified current balance sheet, asset-level marks, liens, liquidity or token-holder rights. April 2026 edition reports spending $9.1m FY2024, $7.7m FY2025, $3.6m FY2026E; $0.3m/mo expected operating run-rate, ~50 people vs 85 in 2025. Majority holdings in xMoney and xPortal; independent management. Annual expenses and cash burn are distinct; 2026 estimate is not actual FY result [25–26].

Conditional liquid runway: $5.25m historical liquid bucket / $0.3m estimated monthly spend = 17.5 months, / $0.5m = 10.5 months. This is a static stress test with old asset data, not runway from Dec 2026. Illiquid investments, crypto revaluation, liabilities and actual spending remain unresolved. Tokenholders lack a demonstrated claim on Foundation assets. A treasury mark above token cap is not NAV arbitrage.

### Named native accounts: actual balances (API result near 18:22 UTC, Dec 22)

| Label | Native EGLD on Dec 22 snapshot | Oct 31 2025 (00:00 UTC previous event) | Dec 31 2025 (00:00 UTC) | Address |
|---|---:|---:|---:|---|
| MultiversX Foundation | 5,152.479 | 5,152.478 | 5,152.478 | erd195fe57d7fm5h33585sc7wl8trqhrmy85z3dg6f6mqd0724ymljxq3zjemc |
| MultiversX Foundation | 1.430 | 64.223 | 3,091.386 | erd1vup7q384decm8l8mu4ehz75c5mfs089nd32fteru95tm8d0a8dqs8g0yst |
| MultiversX Foundation: Protocol Treasury | 0.005 | 0.005 | 0.005 | erd16rp9ur5crj6lcjyttr0ftft8vspmcgq3kk00wmzkv6p7lnqg3v8quhqhh5 |
| Protocol Sustainability Fund | 5,767.791 | 280.780 | 0.702 | erd1qqqqqqqqqqqqqpgqfgn5rprsz2hz2rcdmgq7zcz7kzz0g8lnpfzqntl2g3 |
| Growth Dividend Fund for Users | 524,556.620 | not sampled | not sampled | erd1qqqqqqqqqqqqqpgqhh54y3z2srvvclhfgt6dmtrc6l4tua0fjmlskl58yg |
| Ecosystem Growth Fund for Builders | 524,556.620 | not sampled | not sampled | erd1qqqqqqqqqqqqqpgqa9unh4m4j3nyg3l7cvlw8wshumx58m6089pspt29xm |

Sources: direct `/accounts?name=Foundation`, `?name=Sustainability`, `/accounts?size=100`, `/accounts/{address}/history?before=timestamp&size=1`; protocol config confirms the three fund addresses [27–29]. Exclude PeerMe council and XOXNO Foundation from the Foundation's native wallet total. The two explicitly labeled Foundation accounts and treasury sum to only ~5,154 native EGLD; this is **not** total Foundation assets, not exhaustive, excludes staked/delegated assets, ESDTs, cross-chain, equity, fiat and unlabelled addresses. Accounting for 2025 report's $105m would require a complete map and asset/liability disclosure. One labelled address's decrease from ~3,091 to ~1.43 EGLD is not evidence of sales. Protocol sustainability can distribute rewards independently; do not conflate with corporate treasury. The 2 incentive contracts together hold 1,049,113 EGLD (3.34% of snapshot supply). They rose from 515,901.578 each just before Dec 17 to 524,556.620 each at snapshot, +17,310 combined; not proof of KPI-gated releases or beneficial ownership. Historic first-party release confirmed 20% for each fund; their balances are already issued, not additionally added as future dilution.

## 13. Actual supply history from epoch-start meta blocks (direct API)

Fetched 54 selected start-of-epoch meta blocks, including all 31 boundaries 2302–2332 for the 30-epoch interval. The gateway endpoint `/internal/json/startofepoch/metablock/by-epoch/{epoch}` returns `epochStart.economics.totalSupply` and `totalNewlyMinted` in atomic 10^18 units. Parsed JSON numbers with decimal arithmetic; the gateway internal representation can round large numbers. Verified current epoch against standard node block response and `/network/economics` string fields. The full annual gross-mint and burn-event series was not downloaded; annual changes below are exact-to-rounded precision **net supply changes**, not annual gross issuance.

| Date (UTC, sampled epoch start) | Epoch | Supply EGLD | Net change vs prior row | Growth |
|---|---:|---:|---:|---:|
| Genesis July 2020 | 0 | 20,000,000 | — | — |
| 2020-12-31 | 154 | 20,913,050 | 913,050 | 4.57% |
| 2021-12-31 | 519 | 22,969,202 | 2,056,153 | 9.83% |
| 2022-12-31 | 884 | 24,796,382 | 1,827,180 | 7.96% |
| 2023-12-31 | 1249 | 26,400,533 | 1,604,151 | 6.47% |
| 2024-12-31 | 1615 | 27,775,830 | 1,375,297 | 5.21% |
| 2025-12-31 | 1980 | 29,029,663 | 1,253,834 | 4.51% |
| 2026-12-22 16:35 | 2332 | 31,451,505 | 2,421,842 | 8.34% YTD |

Dates have intraday epoch boundaries, not exact 23:59 UTC closes; two partial calendar years. Epoch 1951 (Dec 2 2025) minted 2,783.41 EGLD; epoch 1952 (Dec 3) minted 6,592.07. This confirms a discontinuity in actual issuance around the regime activation. Former maximum 31,415,926 crossed at epoch 2328; epoch 2327 supply 31,415,599.87, epoch 2328 31,422,754.13. Updated overshoot 35,579.11 EGLD on Dec 22 epoch 2332. Post-genesis supply growth 57.26%. Do not double count genesis unlocks as mint [28–30].

### 30-epoch reconciliation

| Metric | Measurement |
|---|---:|
| Opening supply (epoch 2302, 22 Nov 16:35 UTC) | 31,236,953.6448 EGLD |
| Closing supply (epoch 2332, 22 Dec 16:35 UTC) | 31,451,505.1076 EGLD |
| Gross newly minted (epochs 2303–2332) | 214,551.4628 EGLD |
| Net issuance = close − open | 214,551.4628 EGLD |
| Residual = gross − net | ~0 within API numeric precision |
| Net supply growth | 0.68685% |
| Simple annualized 30d growth | 8.35669% |
| Reward distribution less new mint | 908.0218 EGLD |
| Observed residual / gross mint | ~0% |
| Actual burn ratio (event-verified) | N/A; not independently determined |

All 30 epochs reconcile to rounding precision for supply delta vs newly minted. This is not proof of zero burn: the header's newly minted field may already be net of certain offsets, and burn events and exact chain rules need verification. Difference between totalToDistribute and totalNewlyMinted is a distribution/issuance difference, not tokens burned. Current fetched config lists staking model split and old fee model settings; no confirmed phase-2 fee-burn activation in the sampled config. Do not label unused proposal targets actual burns.

Latest API /economics snapshot: total & reported circulating 31,451,505; quote $2.28; cap $71.709m; stake 13,952,849 (~44.36%), APR 9.8641%, base APR 11.8241%, top-up APR 7.2111%. Node economy total supply exact 31,451,505.107591001406543207 EGLD. Staking ownership-adjusted yield using nominal APR and simple annualized current 30d net rate = (1+.098641)/(1+.083566924)-1 = **1.39%** (illustration only). This is not USD return. Older quote/market metrics in Part I are kept with their original timing [27–30].

## 14. Wallet concentration and on-chain event study

Direct `/accounts?size=100&withAssets=true` returns indexed native balances sorted by balance; snapshot at about 18:22 UTC. Calculated raw top10 72.21%, top20 79.94%, top100 87.50%; ten exchange-tagged addresses among top100 total 5.502m EGLD (17.49% of total). These are address balances, NOT independently owned whales. Native staked custody, exchange customer deposits, wrapped token collateral and smart contracts are separate categories. Do not add staking pool receipts or wrapped EGLD again.

| Rank (snapshot) | Label | EGLD | Share |
|---|---|---:|---:|
| 1 | Staking Module | 13,952,848 | 44.36% |
| 2 | Binance Staking | 2,000,000 | 6.36% |
| 3 | Upbit | 1,959,444 | 6.23% |
| 4 | Unlabelled (erd18mv...) | 1,229,994 | 3.91% |
| 5 | Unlabelled (erd1ts0...) | 1,082,049 | 3.44% |
| 6 | Binance.com | 624,313 | 1.99% |
| 7 | Growth Dividend Fund | 524,557 | 1.67% |
| 8 | Ecosystem Growth Fund | 524,557 | 1.67% |
| 9 | Unlabelled (erd1a2t...) | 432,262 | 1.37% |
| 10 | Unlabelled (erd1y27...) | 381,532 | 1.21% |

No assumption about whether unlabeled addresses are internal exchange, project, investor or market-maker. Historical top 100 membership not reconstructed; these histories track selected *current* ranked wallets, not historical ranked concentration.

| Selected address | Dec 10 00:00 | Dec 17 00:00 | Dec 20 00:00 | Dec 22 00:00 |
|---|---:|---:|---:|---:|
| Upbit | 1,119,579 | 1,119,582 | 1,941,566 | 1,994,438 |
| Binance.com (rank 6) | 1,954,313 | 1,954,313 | 624,313 | 624,313 |
| Binance Staking | 2,000,000 | 2,000,000 | 2,000,000 | 2,000,000 |
| Unlabelled #4 | 1,229,994 | 1,229,994 | 1,229,994 | 1,229,994 |
| Unlabelled #5 | 90,397 | 64,390 | 879,470 | 1,053,095 |
| Bybit | 424,276 | 435,981 | 260,496 | 269,691 |
| Growth Dividend Fund | 505,826 | 515,902 | 520,228 | 523,113 |
| Ecosystem Growth Fund | 505,826 | 515,902 | 520,228 | 523,113 |

### Binance 1.33m transfer cluster

Four success transactions from `erd1ylwuswz9zuk4acuq4aa6d0x9ys293yhlpwg6vpuwntndyej4u44q896zlz` (Binance.com) to `erd1ts0g6r0hn2tme5t53epyp9lurm7893v52c30xp5zur05mm92r4hqx6jd26` (unlabelled current rank 5) on December 17 UTC:

| UTC | EGLD | Hash |
|---|---:|---|
| 08:06:07 | 30,000 | 4dbc477a5998777611a2006deb08b57089216e10db8a586975d616a21b43bcfa |
| 09:52:31 | 100,000 | 022f5de857bd4839dfa57c71159b55b26c4c1d9b363152a48c369a00daeac8d3 |
| 10:36:55 | 500,000 | bb786ad10b5c02b67c5f7b94d0ff277de4b62784c5cf0728b3ae5e8059f83070 |
| 15:01:30 | 700,000 | d878538ad7b9216f4891032d6fd4da227e418da65435a716190be7057cdb056d |

Total 1.33m EGLD (~4.23% of current total). Only the smallest transfer precedes the 09:30 UTC notice cutoff; avoid claiming all came before the rally. Three tiny inbound 0.0001 EGLD transfers into Binance also observed; fee/amount distinction. Large outbound wallet movement may represent inventory management, customer withdrawals, or internal reorganization, not established buying. Chain address ownership unidentified. Confirm links individually in explorer `https://explorer.multiversx.com/transactions/<hash>`.

### Exchange-wallet flows

Data pulled via address transfers endpoint with `status=success`, both time boundaries, size and independent count. Count coverage matched retrieved rows for 10 address-period combinations. Filtered direct normal Transaction rows of positive native value; excluded self transfers and duplicate hashes. All 733 Upbit and 993 Bybit entries in the post period were retrieved; gross values are direct native transfers only. The universe is five known addresses (3 Binance incl. staking, Upbit, Bybit); NOT all exchange wallets or economic deposits/withdrawals. Transaction flow differs from balance change by fees, indexing, staking/internal operations and possible custody transfers. Do not sum both sides of the same interexchange transfer as economic flow.

| Address | Dec 10–16 in / out / net (EGLD) | Dec 17–21 in / out / net (EGLD) |
|---|---:|---:|
| Upbit | 3.01 / 0 / +3.01 | 984,856.35 / 110,000 / +874,856.35 |
| Binance rank 6 | 0 / 0 / 0 | 0.0003 / 1,330,000 / −1,330,000 |
| Binance staking rank 2 | 0 / 0 / 0 | 0 / 0 / 0 |
| Binance rank 14 | 0 / 0 / 0 | 0 / 0 / 0 |
| Bybit | 28,001.15 / 16,296.44 / +11,704.72 | 439,138.38 / 605,427.96 / −166,289.59 |

Upbit split Dec 17 (analysis cutoff 09:30 UTC per Korean notice reporting [31]): pre notice 43,001.76 EGLD from 3 transactions; after 619,850.14 from 377. Dec 18 140,723.24; Dec 19 18,408.57; Dec 20 139,694.56; Dec 21 23,178.07 incoming. Trading access and exchange deposits had been restricted; queued credits and wallet operations can explain concentrations. One Bybit→unlabelled address at 09:30:14 UTC sent ~13,362.57 EGLD; that same address transferred ~28,608.49 EGLD to Upbit at 09:32:46. Amounts are different, so do not assert exact trace of identical coins; this suggests a route worth testing. No proof of coordinated trading or manipulation. Check full tx hashes in bundled CSV.

## 15. Futures, funding and liquidation risk

Coinranking historical aggregated futures figures (provider-native funding column; interval/aggregation not confirmed, do not annualize) [32]:

| UTC date | Close (provider) | OI USD | Volume USD | Funding reported |
|---|---:|---:|---:|---:|
| Dec 15 | $1.78 | $2.99m | $3.74m | +0.0071% |
| Dec 16 | $1.79 | $3.02m | $2.60m | +0.0091% |
| Dec 17 | $2.33 | $13.52m | $138.76m | −0.75% |
| Dec 18 | $2.50 | $19.06m | $238.34m | −0.31% |

OI expanded 6.31x over two days; reported futures volume 91.67x. OI USD rises with price, so rough OI token-equivalent grew ~4.52x from $3.02m/$1.79 to $19.06m/$2.50. Not exact contract count. Negative funding normally means shorts pay longs. Short squeeze can amplify moves, but OI is a paired notional, not isolated long/short interest; rising OI also means new positions. Do not infer actual direction of traders or a squeeze from negative funding alone.

Cross-check: Kraken Dec 20 20:19 (as displayed; timezone unspecified) EGLD perpetual OI ~$276.7k, funding −0.0013777% per hour [33]; separate Marketlight Dec 20 16:33 UTC OI-weighted 6-exchange rate −0.3987% per 8h [34]. Different venues/time/intervals. Perpguard reports Binance >$524.8k positions liquidated in preceding 24h to Dec 21 01:52 UTC; not entire-market liquidations [35]. CoinGlass Dec 22 snapshot OI $15.53m, 24h futures volume $36.26m, spot $7.70m, funding −0.0626% as displayed, 24h liquidation $145.29k with 86% long, spot net inflow −$717.9k [36]. Snapshot inconsistent with exact same-time total/FDV definitions; use only derivative metrics. Net inflow vendor classification not the same as on-chain direct wallet transfer. Cannot establish complete daily Dec 17–20 aggregate short liquidation series; no sum of disjoint windows or competing aggregators. Interpret rally as exchange-risk relief + elevated leveraged activity with potential squeeze amplification, not established new investment.

## 16. Peer comparison — same-source DefiLlama 22 Dec 2026

| Chain | Cap ($m) | DeFi TVL ($m) | DEX volume 30d ($m) | Chain fees 30d ($m) | Cap/TVL | Cap/annualized gross fees |
|---|---:|---:|---:|---:|---:|---:|
| MultiversX | 71.67 | 9.49 | 5.73 | 0.00185 | 7.55x | 3,228x |
| Solana | 33,946 | 3,933 | 34,028 | 9.79 | 8.63x | 289x |
| Sui | 2,272 | 330.02 | 666.21 | 0.12245 | 6.88x | 1,546x |
| Aptos | 298.52 | 26.79 | 84.80 | 0.071019 | 11.14x | 350x |
| Avalanche | 2,480 | 402.73 | 1,410 | 0.397951 | 6.16x | 519x |

Dashboard snapshots have slightly asynchronous timestamps and data coverage. Gross fees annualized 30d ×12, not earnings. Native token captures differ (burn, staking, priority tips, MEV, fee economics); this is not apples-to-apples P/E. DEX volume/TVL (30d) 0.60x EGLD vs SOL 8.65x, SUI 2.02x, APT 3.17x, AVAX 3.50x. EGLD smaller than peers by capitalization but its fee-adjusted valuation is more demanding on these observations; its low fees may also reflect cheap execution. Value capture, paid user retention, liquidity and security matter more than nominal token price. Stablecoin coverage for EGLD unconfirmed. Cross-check peer indexers before comparing transactions or revenue [37].

## 17. Dashboard and reproducible research evidence

Deliverables:
- EGLD_Onchain_Dashboard_2026-12-22.html — offline, interactive snapshot (not live API refresh); annual supply and 30-epoch chart, labelled-wallet history and flows, peers, funding and staking dilution calculator.
- EGLD_Onchain_Audit_2026-12-22.zip — CSV inputs, raw gateway meta blocks, native-account histories and transfers, source links, method notes; independently auditable. Public chain data only.

Key formulas, in native EGLD not USD:
- Net issuance = end total supply − start total supply.
- Gross newly minted = sum of epoch-specific totalNewlyMinted on (start epoch, end epoch].
- Reconciliation residual = gross mint − net supply change. **Not event-verified burn.** Actual Burn Ratio = independently enumerated native burn / gross issuance, N/A if coverage or denominator invalid. Mark residual-derived proxy separately.
- Net supply growth = net issuance / opening total; simple annualized (30d ×365/30).
- Staking rate = total native staked / total supply (dated); staking ownership yield = (1+nominal APR)/(1+assumed net supply-growth rate)−1.
- Exchange wallet flow = sum direct successful native-value transfers in − out. For exchange cluster compute internal transfers once and net external edges only after cluster verification.
- Concentration = sum current native balances / same-date native total; never mix beneficiary and custody counts.
- Distinguish asset timestamp, last balance change timestamps and extraction timestamp. Account API uses smallest 10^18 units. Fractions / high-precision figures must be Decimal (not binary float) for reconciliation; displayed values rounded.

QA: 31 consecutive epoch boundaries, validated sequence and reconciliation within encoding precision; 44 selected historical wallet points, 10 count-checked address-period flow windows, 100 ranked current addresses. API labels are not verified beneficial ownership. Latest event timestamp in account response is not date of API extraction. Native total through latest epoch is not necessarily instant outstanding at every later block. No authenticated private data, corporate accounts, all-exchange clustering, burn events or actual realized investor returns obtained.

Updated status: **WAIT FOR EVIDENCE**, not a recommendation. The audit now establishes accelerated actual net supply growth, significant specific exchange-wallet movements, and a high-leverage futures event. It does not establish that early VCs are buying, that Foundation sold, or that EGLD has a current floor based on corporate assets.

## 18. Supplemental sources

[17] https://medium.com/elrondnetwork/elrond-secures-1-9-million-in-private-funding-round-press-release-9d0cfe87a56c
[18] https://www.binance.com/en/research/projects/multiversx
[19] https://www.binance.com/en/blog/all/352715414882172928
[20] https://www.binance.com/en/support/announcement/detail/24feffc4fccf446f9c97fe527cf379be
[21] https://files.multiversx.com/multiversx-token-metrics.pdf
[22] https://www.xmoney.com/blog/xmoney-strategic-funding-round?dc03bac9_page=1
[23] https://www.xmoney.com/blog/xmoney-expanding-to-sui
[24] https://multiversx.com/transformation
[25] https://files.multiversx.com/MultiversxX-State-of-the-Foundation-Report.pdf (Oct 2025, p.4)
[26] https://files.multiversx.com/MultiversX-State-of-the-Foundation-Report-2025.pdf (Apr 2026, pp.4–8,14)
[27] https://api.multiversx.com/economics and https://api.multiversx.com/accounts?size=100&withAssets=true (direct retrieval and archived bytes)
[28] https://gateway.multiversx.com/network/economics and https://gateway.multiversx.com/block/4294967295/by-nonce/46061394
[29] https://raw.githubusercontent.com/multiversx/mx-chain-mainnet-config/master/economics.toml ; https://raw.githubusercontent.com/multiversx/mx-chain-mainnet-config/master/enableEpochs.toml (mutable branches archived in ZIP)
[30] https://gateway.multiversx.com/internal/json/startofepoch/metablock/by-epoch/2332 (other epochs via path substitution; see epochs.csv) and https://docs.multiversx.com/sdk-and-tools/indices/es-index-blocks/
[31] https://th.upbit.com/service_center/notice?id=a3c92ef1-96db-443a-ab6d-40e2ebe9125e ; https://coinyong.com/en/news/egld-1217-upbit-caution-lifted
[32] https://coinranking.com/coin/omwkOTglq%2Bmultiversx-egld/futures
[33] https://www.kraken.com/pro/perps/crypto-perpetuals/multiversx/usdt
[34] https://marketlight.ai/crypto/multiversx/funding
[35] https://perpguard.com/binance-liquidation-heatmap/EGLDUSDT
[36] https://www.coinglass.com/currencies/EGLD
[37] https://defillama.com/chain/multiversx ; https://defillama.com/chain/solana ; https://defillama.com/chain/sui ; https://defillama.com/chain/aptos ; https://defillama.com/chain/avalanche
