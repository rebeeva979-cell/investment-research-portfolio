# AVAIL — Token Research & On-chain Intelligence
**Research date:** 21 December 2026 | **Researcher:** Marina Rebeeva — Investment Research Portfolio  
**Scope:** token economics, supply, DA usage, Nexus/Atomic, investor and wallet intelligence, valuation sensitivity.  
**Status:** preliminary research; WAIT FOR EVIDENCE. Public-source checks, not a full RPC audit. Review before publication.

## 1. Investment thesis and key findings

Avail is a modular data-availability (DA) network that has broadened into cross-chain deposits, intent routing and trading. It is an infrastructure project, not a conventional equity claim on operating cash flows. The key question is whether its products create sufficient *external, durable AVAIL demand* to offset staking issuance and large vesting releases.

- Near Dec 21 reference price $0.00107989, circulating cap ~$4.490m, current issued supply valuation ~$12.180m. Initial supply 10bn; recent estimated total 11.279bn; official circulating supply 4.157bn (36.86% of total). Supply is not a hard-capped maximum.
- Announced fundraising $75m by June 2024, versus much smaller token valuation today. This is not net asset value or evidence of remaining corporate cash.
- Cached Cumulo near Dec 18: ~137k DA calls and 20.6k AVAIL gross chain fees over 30 days (~$22 at reference price). Coverage issue: some days show nonzero DA calls but zero bytes. Independent raw block reconstruction required.
- Nexus official token mechanics say fee revenue supports market AVAIL buybacks. No verified total buyback amounts, destination, burn or holder payouts found in public materials consulted; unknown is NOT zero.
- CoinGecko Dec 21 shows a 220.24m AVAIL release around Dec 23, matching simple official allocation math; ~5.30% current circulating supply. Other trackers disagree.
- Largest Ethereum holder is a **contract**, and transfers link it to bridging; do not classify as one beneficial investor. Wallet #2 sent 34.85m AVAIL to an address labeled FalconX on Nov 13; transfer verified by two explorer pages, sale not established.
- Spot liquidity is thin: selected 5 CEX markets have aggregate indicative -2% bid depth ~$17.43k on a Dec 21 CoinGecko display. Upcoming release notional ~$238k, roughly 13.6x that shallow snapshot. Not an execution simulation or selling forecast.

## 2. Market and valuation snapshot

| Metric | Value | Evidence |
|---|---:|---|
| Reference quote | $0.00107989 | structured crypto quote, Dec 21 intraday |
| 24h change | −3.97% | same feed |
| Circulating supply | 4,157,430,413 AVAIL | official API [1] |
| Estimated total supply | 11,279,012,653 | Dec 20 CryptoSlate [2] |
| Circulating cap | $4,489,568 | price × official circ |
| Current-total-supply FDV proxy | $12,180,093 | price × total; not max-supply valuation |
| Circulating fraction | 36.86% | calculated, mixed-date |
| FDV / cap | 2.713x | calculated |
| New total vs initial 10bn | +1.279bn / +12.79% | net change; sources of issuance require native audit |
| ATH (vendor) | $0.2439236 | Binance [3]; other vendors ~$0.2395 |
| Drawdown | −99.56% | calculated |
| 24h reported trading turnover | ~$163k | Dec 20 CryptoSlate, not market depth |

Cross-check: Catapult Dec 21 09:40 UTC $0.001075, circ ~4.16bn and total ~11.28bn [4]. CoinGecko direct page Dec 21 ~$0.001073, cap $4.463m, turnover $140k [5]. Use the reference quote consistently for calculations; market and order-book values move. Official total-supply API did not load previously; direct native state not independently queried.

Selected historical structured pricing closes (sample days, not month-end): Aug 15 2024 $0.141296; Dec 13 2024 $0.11606; Mar 13 2025 $0.0275683; Jun 11 $0.019708; Sep 9 $0.01287228; Dec 8 $0.00687949; Mar 8 2026 $0.00463186; Jun 6 $0.0029077; Sep 4 $0.00260434; Dec 21 intraday $0.00107989. Versus start-of-year reference $0.0064842, ~83% decline. No causal decomposition established.

## 3. Venture financing and corporate runway

| Round | Date | Amount |
|---|---|---:|
| Pre-seed | pre-2024 | $5m (reported) |
| Seed | Feb 26 2024 | $27m |
| Series A | June 4 2024 announcement | $43m |
| Total | | $75m |

Founders Fund, Dragonfly, Cyber Fund, SevenX, Figment, Nomad, HashKey, Mirana, Foresight among reported backers [6–8]. Seed reportedly structured using future-token agreements; precise instrument terms, investor allocations, acquisition prices and returns are not public/verified. Do not divide $75m by the 1.4125bn investor allocation to infer all round prices. No current verified corporate cash, debt, cash burn or runway. Older Subscan treasury balance 392.745m AVAIL would mark ~$424k today but is not verified current balance or corporate fiat cash. Fundraising is not a price floor.

### Arcana acquisition — additional supply and operating risk

Official Aug 27 2025 acquisition: technology and team; 100% XAR supply acquired with 4 XAR : 1 AVAIL swap. Public holder release in two phases (50% after six months, 50% after twelve months), staking-equivalent rewards on locked allocation, team vesting over three years [9]. Gate confirmed XAR migration Sep 1 2026 [10]. Distinguish migration-related distribution, existing allocation grants, additional minting and staking rewards. Quantities actually delivered and whether AVAIL came from existing reserves or new issuance not verified. Do not add the entire XAR nominal supply to AVAIL outstanding. Announced Arcana developer/wallet/transaction totals are historic Arcana metrics, not current paid Nexus activity. The acquisition creates product upside but possible extra distribution and expenses.

## 4. Tokenomics, dilution and December unlock

Original 10bn allocation from official token page [11]. Regulatory MiCA whitepaper identifies issuer-retained community/research + ecosystem total 53.875% [12].

| Original category | Allocation | Tokens | TGE | Cliff | Vesting |
|---|---:|---:|---:|---:|---|
| Ecosystem | 30% | 3bn | 20% | 12 months; 0% | 36 mo |
| Community & research | 23.875% | 2.3875bn | 20% | 12 mo; 0% | 36 mo |
| Contributors | 20% | 2bn | 0% | 12 mo; 25% | 36 mo |
| Investors | 14.125% | 1.4125bn | 0% | 12 mo; 25% | 18 mo |
| Unification drop | 6% | .6bn | 100% | — | — |
| Future public initiatives | 6% | .6bn | 100% per table | — | — |

TGE-eligible 2.2775bn from published table; not necessarily distributed or circulating at TGE. Team+investor allocation 34.125%. Issuer-retained allocation 53.875% does not imply dispersed beneficial owners.

### December 22–23 watch window (updated cross-check)

| Category | Simple monthly unlock calculation | CoinGecko Dec 23 |
|---|---:|---:|
| Ecosystem | 2.4bn / 36 | 66.67m |
| Community & research | 1.91bn / 36 | 53.06m |
| Core contributors | 1.5bn / 36 | 41.67m |
| Investors | 1.059375bn / 18 | 58.85m |
| Total | 220.243m | 220.24m |

CoinGecko latest direct page [5] matches the official residual-allocation reconstruction. This is scheduled, not verified released. Blockworks [13] estimated 224.90m Dec 22 (different team/investor rates), Jan 22 and Feb 22 162.58m each; Catapult/CMC [4] earlier estimated 228.32m Dec 23; RootData different assumption 209.13m Dec 22. The range is a tracker methodology conflict, not four separate unlocks. No wallet-level actual schedule confirmed. Verify after Dec 23 on native and EVM chain. Do not claim the investor tranche is permanently over solely because a tracker omits it in January.

At reference price, 220.243m = ~$237,838, 5.30% of current circulating float and 1.95% of estimated total. Even if 100% enters reported float (not necessarily sold), unchanged market cap would imply $0.00102556 (−5.03%). At current price, cap required to absorb additional float increases by ~$238k. Both are algebraic sensitivities, not price forecasts.

TokenRadar [14] models ~2.31bn release over next 12 months including PoS issuance. Not circulating forecast. Catapult/CMC earlier unlocked estimate ~6.78bn, official circ 4.157bn: inconsistent definitions. Use separate released, circulating, bonded, transferable, locked and issued fields.

### Constant-cap 12-month dilution test
| Fraction of 2.31bn estimated releases entering float | Future float | Price at unchanged $4.49m cap | Change |
|---:|---:|---:|---:|
| 25% | 4.735bn | $0.000948 | −12.2% |
| 50% | 5.312bn | $0.000845 | −21.7% |
| 100% | 6.467bn | $0.000694 | −35.7% |

No additional inflation double count in this release model. Actual market cap, reward issuance, unlock flows and trading vary.

## 5. Network health, staking and revenue

Subscan older cache [15]: 11.244bn total issuance, 3.732bn bonded, 3.711bn staked, 3.728bn transferable, 392.745m treasury, inflation 3.64%, 205,539 holders and 292,447 accounts. Official landing page shows 4.5bn+ stake, 80 validators; Cumulo near Dec 18 shows 3.64bn active stake, 70 validators, mean commission 16.99%, Nakamoto coefficient 24 for >33% stake [16]. Different snapshots and definitions; no RPC-reconciled current stake. Active stake at research quote ~$3.93m, not attack cost. Older 3.64% inflation extrapolated to recent total = 410.56m new tokens/year, ~$443k. Not verified prospective schedule. RootData lists 5%, illustrating conflict; actual runtime issuance and reward data required. Staking guide [17] says inflation finances rewards and transaction fees accrue to block producers. APY is neither external profit nor passive tokenholder cash yield.

### DA 30-day indexed snapshot (near Dec 18, secondary)

| Metric | Value |
|---|---:|
| Transactions | 141,754 |
| DA calls | 137,049 (96.7%) |
| Indexed DA bytes | 4.78 GB |
| Gross network fees | 20,600 AVAIL |
| USD at reference price | $22.25 |
| Annualized fees (sensitivity) | 250,633 AVAIL / ~$271 |
| Fees vs modeled annual inflation | ~0.061% in token units |

Source [16] cached explorer; live HTML did not expose underlying dataset previously. Not independently validated by archival RPC. Dec 6 5,606 DA calls 217.71MB; Dec 10 5,558 and 226.19MB; Dec 11 2,978 and 92.55MB; Dec 12 1,054 & 0 bytes; Dec 14 1,241 & 0; Dec 17 1,111 & 0. Possible parser/metadata/coverage issue; do not claim network has stopped. Version 56 in earlier Subscan vs 57 in Cumulo, not proof runtime changes caused anomaly. Audit raw finalized payloads and fee events. Conversion at current quote not realized historical USD. Annualized gross fees do not measure total protocol revenue, net profit or buybacks.

## 6. Product adoption, Nexus and value capture

| Product | Function | Monetization test |
|---|---|---|
| DA | KZG commitments, data availability sampling, rollup posting | fees, byte volume, active paying apps and retention |
| Nexus | Intent routing, multichain balances/deposits, solvers | actual net fees after gas/bridge/solver/LP costs |
| Atomic | Trade venue routing and atomic settlement | attributable routing fee and direct AVAIL linkage |
| Fusion/shared security | security roadmap | verified live deployments, real fees and stake |

DA mainnet 23 July 2024 [18]. Official March 2026 AVAIL token mechanism [19] describes Nexus protocol revenue feeding purchases of AVAIL. Developers integrate via Nexus SDK [20]; providers include Mayan/Relay and Nexus solvers. Product site testimonials mention QuickSwap, Clober, Bean, Atlantis, KalqiX, Space & Time. Atomic July 2026 official release names QuickSwap, KyberSwap and KalqiX [21]. Integrations, entire partner volumes, theoretical throughput and maximum transfer limits are not Avail revenue. Count only transactions actually attributable to AVAIL.

Cumulo Nexus cached dashboard [22] 17 Dec showed zero intents/volume and zero active chains; this conflicts with official product availability so likely incomplete telemetry; do **not** report global Nexus revenue/volume as zero. No reliable net revenue, buyback totals, destination or burn transactions identified in consulted sources. Search limitation ≠ proof of absence.

Value capture audit path: stablecoin/user fee → separate pass-through gas/LP/solver/provider fees → project retained fee → wallet/contract → AVAIL market purchase → burn/treasury/staking/distribution → subsequent transfers. Avoid double-counting fees converted to AVAIL for DA, market purchases funded by same revenue, and treasury recycling. Buyback alone is not a burn or tokenholder distribution. A staking reward minted by inflation is not cash flow to passive holders.

## 7. Cross-chain contract verification and ownership

Verified official addresses [23,24] (same as previously provisional dashboard candidates):
| Chain | AVAIL contract | Representation |
|---|---|---|
| Native | Native token (not ERC-20) | Main supply |
| Ethereum | 0xeeb4d8400aeefafc1b2953e0094134a887c76bd8 | VectorX bridge representation, 18 decimals |
| Base | 0xd89d90d26b48940fa8f58385fe84625d468e057a | Wormhole, 18 decimals |
| BNB Chain | 0x39702843a6733932ec7ce0dde404e5a6dbd8c989 | bridged Wormhole, 18 decimals |

Historic explorer caches [25–27], NOT today: Ethereum 873.08m tokens ~3,443 holders (5 months old); Base 65.49m ~10,323 holders (4 months old); BSC 322.94m ~1,840 holders (5 months old). Do not sum these mixed-date wrapper supplies and native issuance; Base/BSC may be secured by Ethereum escrow already counted in Ethereum supply. Same economic token can be held at origin + represented at destination. Do not add holder counts as unique people. Query native totalIssuance and same-time EVM totalSupply, verify bridge lock/burn/mint accounting.

### Ethereum top holder audit

Yieldo Dec 20 21:28 UTC [28]: 4,127 Ethereum holders, top ten 79.13% of Ethereum representation. Catapult Dec 20 00:18 UTC [4] 4.09k holders, top ten 83.06% (different data and denominator). Neither is global top-10 concentration. A meaningful ex-infrastructure holder measure requires classification first.

| Holder | Reported AVAIL balance (Catapult early Dec 20) | Yieldo share (later snapshot) | Classification |
|---|---:|---:|---|
| 0x2e65520ff593b583a2e5895174ef7f40f78a90bd | 365.85m | 38.60% | proxy contract confirmed by Etherscan [29]; transfer in bridge flow [30], likely infrastructure; exact ownership/roles needs contract audit |
| 0x6892ba7febc703d19aebb35b79846f1fe33153c8 | 101.83m | 10.76% | unidentified holder; actual transfer to FalconX-labeled address below |
| 0xc882b111a75c0c657fc507c04fbfcd2cc984f071 | 60.46m | 6.39% | Gate.io 5 per Yieldo (unverified exchange label) |
| 0x013f…af5591 | 58.11m | 6.14% | unknown |
| 0xe71f731c2b76b145354a2bd9e8216f7b0e40d555 | 50.32m | 5.29% | Uniswap V3 USDC/AVAIL pair confirmed Etherscan [31] |
| 0x0d6f…d2c859 | 50.11m | 5.29% | unknown |
| 0xdee3…232dba | 35.22m | 3.72% | unknown |

Different timestamp / denominator, values shown side by side only; do not reconstruct a false unified snapshot. If the contract, CEX label and LP pool are removed (38.60 + 6.39 + 5.29 = 50.28% of representation), remaining reported top ten hold 28.85% of gross representation; not the top-ten share of remaining beneficial float. Unknown contracts/wallets may still be infrastructure, custody or nominees. No evidence identifies Founders Fund/Dragonfly balances. No current native rich-list audit.

**New transaction evidence — Nov 13 2026**

- Ethereum block 26,404,743; timestamp 2026-11-13 08:07:23 UTC; status successful.
- ERC-20 transfer 34,850,000 AVAIL.
- Sender: 0x6892bA7fEBc703D19aEBb35b79846f1fE33153c8.
- Recipient: 0x1157A2076b9bB22a85CC2C162f20fAB3898F4101, labeled FalconX Hot Wallet 1 in two explorer displays [32,33].
- Transaction: 0xef12089d533a438f369a64f6f3128a7c89e65b40b5f7fabf1dc8059a3aabb1ba.
- At today's ref price $37,634; tracker contemporaneous USD marks differ (~$59–61k). Use token count as robust evidence. 0.84% of current circulating (mixed-time context).
- Not a proven sale, insider disposal, market manipulation or ownership change. FalconX can be custody/OTC/liquidity; reconstruct preceding and subsequent transfer chains and exchange net flows. Direct raw RPC receipt not independently retrieved.

## 8. Market liquidity and listing risk

CoinGecko direct Dec 21 display [5], market rows rounded:
| Venue | +2% depth ($) | −2% depth ($) | reported 24h turnover ($) |
|---|---:|---:|---:|
| Bybit | 3,374.03 | 7,568.69 | 39,622.48 |
| Gate | 586.00 | 1,411.62 | 6,637.13 |
| MEXC | 94.59 | 1,404.74 | 52,083.83 |
| Ourbit | 2,798.38 | 6,181.59 | 11,665.57 |
| KuCoin (anomaly flagged) | 322.00 | 866.05 | 12,388.00 |
| **Selected CEX total** | **7,175.00** | **17,432.69** | **122,397.01** |
| Uniswap V3 ETH | 1,119.59 | 1,116.23 | 687.58 |
| PancakeSwap V3 BSC (anomaly flagged) | 1,973.65 | 1,967.72 | 2,384.26 |

This is non-atomic, secondary indexed order-book/depth data; summing different venues does not imply a user can execute total at same price. Fees, slippage, access and transfer constraints omitted. Snapshot measurement differs from prior day's volume and the CEX +2% depth number is not bid-side sell liquidity. 220.24m unlock mark ~$237.8k / selected CEX -2% depth ~$17.43k = ~13.64x. A hypothetical 10% unlock sale mark ~$23.8k exceeds the selected quoted depth; not a prediction. Reported turnover is not executable liquidity. Phemex officially delisted AVAIL spot July 6 2026 [34]; not proof all other listings at risk. Binance Alpha is distinct from Binance main spot. Yieldo Dec 21 secondary withdrawal status showed Bitget suspended while some others available; verify each exchange directly. Extremely shallow market amplifies volatility and exit risk.

## 9. Competition

Approximate Dec 20/21 market snapshots, different providers:
| Asset | Circulating cap | Current-total-supply valuation |
|---|---:|---:|
| AVAIL | $4.49m | $12.18m |
| Celestia TIA | $251.7m | $297.8m |
| EigenCloud EIGEN | $94.23m | $165.20m |
| Across ACX (routing not DA) | ~$29.72m | — |

Celestia purpose-built DA; ETH blobs use Ethereum security directly; EigenDA uses operator/restaking security (EIGEN is broader business, not pure DA). Growthepie Dec 20 30d average cost/MB: TIA $0.0163, EigenDA $0.0228, ETH $0.187, AVAIL missing in source [35–38]. Do not compare partial AVAIL gross fee/byte proxy to harmonized data or use competitor cap as price target. Nexus competes with cross-chain intent/routing systems; validate fee and retention independently. ETH blob expansion and DA low-cost competition can commoditize supply.

## 10. Reverse valuation and scenario sensitivity

No economically well-supported DCF to holders without observable net holder capture. Reverse calculation: annual external gross buyback flow / $12.18m current-issued supply valuation. Not a promised yield or intrinsic value.

| Gross buyback / FDV hurdle | Annual purchases | Monthly purchases |
|---:|---:|---:|
| 5% | $609k | $50.75k |
| 10% | $1.218m | $101.5k |
| 15% | $1.827m | $152.25k |
| 20% | $2.436m | $203k |

At hypothetical net fee 10 bps and 50% allocation to buyback, 10% hurdle requires $2.436bn annual attributable routed volume. At net 2 bps and 50%, $12.18bn volume. DA annualized gross fee proxy ~$271 is >4,500x smaller than $1.218m. Not all DA fees accrue to tokenholders.

Illustrative 2027 gross buyback proxy (not price prediction): future supply 11.690bn at assumed 3.64% issuance; routed volume × gross fee × retained share × purchase share; capitalization at hypothetical 15% gross purchase hurdle.

| Input | Bear | Base | Bull |
|---|---:|---:|---:|
| Attributable annual route volume | $100m | $2bn | $10bn |
| Gross fee | 5bps | 10bps | 15bps |
| Retained net fee share | 20% | 40% | 60% |
| Buyback share of net fees | 25% | 50% | 75% |
| Modeled annual buyback | $2.5k | $400k | $6.75m |
| Implied supply valuation | $16.7k | $2.667m | $45m |
| Illustrative price | $0.00000143 | $0.000228 | $0.003850 |

Inputs are hypotheses, not measured commercial results. Severe low scenario is a single-channel proxy and ignores monetary/security utility; gross purchases may be recycled not distributed. No defensible probabilities or fair price target. At current total supply $0.01 requires $112.79m FDV, $0.05 $563.95m, $0.10 $1.128bn, old ~$0.2439 high $2.75bn. Future issuance increases valuation hurdles.

## 11. Research and dashboard priorities

| Priority | Gate | Evidence |
|---|---|---|
| P0 | Unlock Dec 22–23 | on-chain releases, balance changes, actual CEX transfers; don't treat release as sale |
| P0 | DA genuine demand | finalized RPC logs, bytes and fees; app_id, payer, retention; investigate zero-byte anomaly |
| P0 | Nexus/Atomic buyback | revenue net of pass-through and traced buyback/treasury/burn distribution |
| P0 | Liquidity | actual venue order books, depth, execution, listing/withdrawal status |
| P1 | Wallet/bridge reconciliation | native plus EVM totalSupply, escrow, stAVAIL; unique beneficial owner analysis |
| P1 | Token migration | XAR conversion source allocation and amount, vesting/reward flows |
| P1 | Staking | runtime inflation and staking rewards, concentration, APY net of dilution |
| P1 | VC/foundation | actual holdings, token unlocks, treasury, corporate cash/runway |

Data model: block height/hash and timestamp, runtime spec version, extrinsic/event index, call and signer, status, fee raw, app_id, payload bytes; daily native issuance/stake/vesting; verified chain-specific token transfer events keyed by chain/hash/log index; bridge escrow and mint/burn matching; labeled addresses with provenance; DEX and CEX-specific time-series; Nexus intent ID and fee/revenue separation. Archive raw records; exclude partial days, dedup wrapped calls, bridge legs, duplicate swaps. Use earlier personal AVAIL dashboard as specification, not evidence implementation. Public RPC endpoint guide [39]. No direct node run or independent dataset exported today.

## 12. Sources and audit ledger

Research date 21 Dec 2026; retain snapshot dates. Source types: official disclosure/API, public explorer, secondary analytics. No full native/EVM RPC reconciliation or formal audit; direct explorer links sometimes return cached or incomplete outputs. No GitHub publication performed.

1. Official circulating API https://www.availproject.org/api/circulating-supply → https://finance-apis.availproject.org/circulating-supply
2. CryptoSlate market data https://cryptoslate.com/coins/avail/
3. Binance price https://www.binance.com/en/price/avail
4. Catapult supply and Ethereum holder snapshot https://catapult.trade/data/coins/avail
5. CoinGecko updated market depth and unlock https://www.coingecko.com/en/coins/avail
6. Seed https://blog.availproject.org/avail-raises-27m-to-accelerate-the-unification-of-web3/
7. Series A https://blog.availproject.org/avail-raises-a-total-of-75m-to-build-unification-layer-for-web3/
8. Founder interview https://www.theblock.co/news/deals/2024-06-04-peter-thiel-founders-fund-series-a-avail-298374
9. Arcana acquisition https://blog.availproject.org/avail-acquires-arcana-to-accelerate-multichain-scalability/
10. Gate migration https://www.gate.com/help/annlist/others/101478/gate-has-completed-arcana-network-xar-migration-to-avail-avail
11. Official token and vesting https://www.availproject.org/token
12. MiCA whitepaper https://www.availproject.org/mica.pdf
13. Blockworks unlocks https://app.blockworks.com/projects/avail/token-unlocks
14. TokenRadar release model https://tokenradar.ai/tokens/avail/tokenomics
15. Subscan https://avail.subscan.io/
16. Cumulo DA explorer https://cumulo.pro/services/avail/stats
17. Official staking https://blog.availproject.org/stake-avail-earn-rewards/
18. Mainnet https://blog.availproject.org/avail-da-mainnet-is-live/
19. Official token mechanism https://blog.availproject.org/avail-the-token-powering-blockchain-unification/
20. Nexus SDK https://docs.availproject.org/docs/nexus/get-started
21. Atomic https://blog.availproject.org/avail-atomic-optimal-price-execution-across-clobs-and-propamms/
22. Cumulo Nexus (coverage incomplete) https://cumulo.pro/services/avail/nexus
23. Official ERC-20/BEP-20 addresses https://blog.availproject.org/how-to-buy-the-avail-token-from-anywhere/
24. Bridge guide https://docs.availproject.org/docs/da/user-guides/bridge-avail/avail-ethereum
25. Ethereum token https://etherscan.io/token/0xeeb4d8400aeefafc1b2953e0094134a887c76bd8
26. Base token https://basescan.org/token/0xd89d90d26b48940fa8f58385fe84625d468e057a
27. BSC token https://bscscan.com/token/0x39702843a6733932ec7ce0dde404e5a6dbd8c989
28. Yieldo Ethereum concentration https://yieldo.me/coins/avail
29. Largest address contract https://etherscan.io/address/0x2e65520ff593b583a2e5895174ef7f40f78a90bd
30. Bridge transfer example https://etherscan.io/tx/0x862469e011db038452c19871f76439be715b17bf7e3fdcaa67016a57e44e547e
31. Uniswap pair https://etherscan.io/address/0xe71f731c2b76b145354a2bd9e8216f7b0e40d555
32. FalconX transfer https://routescan.io/tx/0xef12089d533a438f369a64f6f3128a7c89e65b40b5f7fabf1dc8059a3aabb1ba?chainid=1
33. Same tx cross-check https://ethscanner.io/tx/0xef12089d533a438f369a64f6f3128a7c89e65b40b5f7fabf1dc8059a3aabb1ba
34. Phemex delisting https://phemex.com/announcements/phemex-will-delist-the-perp-usdt-spot-pair-100536
35. TIA market https://www.binance.com/en/price/celestia
36. EIGEN market https://www.mexc.com/price/EIGEN
37. ACX https://www.coingecko.com/en/coins/across-protocol/historical_data
38. Growthepie https://www.growthepie.com/answers/what-is-data-availability
39. OnFinality native RPC docs https://onfinality.io/en/networks/avail

**Research conclusion:** WAIT FOR EVIDENCE — no empirically supported holder cash-flow multiple or fair-value price until independent buyback and supply reconciliation. This is an educational research classification, not personal financial advice.
