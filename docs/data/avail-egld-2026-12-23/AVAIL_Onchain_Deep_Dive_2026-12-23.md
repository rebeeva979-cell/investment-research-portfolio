# AVAIL — On-chain Deep Dive | 23 December 2026
**Portfolio:** Marina Rebeeva • Crypto & Tokenomics Research  
**Companion:** AVAIL_Token_Research_2026-12-21.md. This dated supplement preserves the original snapshot and supersedes its supply estimate, wallet attribution and Arcana uncertainty where verified below.  
**Status:** WAIT FOR EVIDENCE; no verified net Nexus revenue or aggregate buyback. Research, not an allocation instruction.

## 1. Executive findings
- Direct archived native state: 10,743,523,225.227823 → 11,284,466,760.135578 AVAIL over approximately one year, +540,943,534.907754 or **5.0351% net supply growth**. Two independent archive endpoints returned the same claim at an identical finalized block. This is NET issuance, not gross minted reward emissions or unlocked circulating tokens.
- Official circulating endpoint returned 4,161,186,137 AVAIL on Dec 23; 36.8753% of native issuance. Non-circulating proxy 7,123,280,623, not an independently reconstructed lock ledger.
- Followed a fixed cohort of ten previously indexed large native accounts plus the officially listed public allocation account. Cohort share 50.24% of native issuance at current block, not updated top ten or beneficial ownership concentration. Foundation public initiatives address remained ~238m.
- FalconX and SevenX attributed by Arkham. Do not infer customer-level ownership, insider dumping or trading from custody balances.
- Verified Arcana contract balances and 459 indexed token-transfer records: AVAIL flows reconcile to RPC balance within 0.00001 token. User withdrawal calls total 31.840489m AVAIL; do not confuse with all XAR acquisitions, issuance, or complete off-contract payments.
- Five direct observed fee payment events total 1.182892110355014025 AVAIL across 60 finalized native blocks. Cannot infer global monthly revenue from 20-minute sample. Nexus net revenues, buyback transaction ledger and burn are not confirmed.

## 2. Native issuance — monthly state checkpoints
Genesis hash: 0xb91746b45e0346cc2f815a520b9c6cb4d5c0902af848db0a80f85932d2e8276a. Keys: Balances.TotalIssuance, Timestamp.Now and System.Account (Blake2_128Concat). Decode SCALE little-endian u128, 18 decimals. For each target day use an archived block within 120 seconds of 00:00 UTC; last is exact finalized snapshot 09:45:20 UTC. Checkpoint deltas include all monetary effects; no gross mint/burn attribution. Exact hashes, timestamps and raw responses are in audit package.

| Target date | Block | Native issued (m) | Δ (m) |
|---|---:|---:|---:|
| 2025-12-23 | 2,317,474 | 10,743.523 | — |
| 2026-01-23 | 2,451,365 | 10,786.971 | 43.448 |
| 2026-02-23 | 2,585,229 | 10,831.287 | 44.316 |
| 2026-03-23 | 2,706,164 | 10,872.427 | 41.141 |
| 2026-04-23 | 2,840,048 | 10,917.340 | 44.912 |
| 2026-05-23 | 2,969,602 | 10,961.533 | 44.193 |
| 2026-06-23 | 3,103,459 | 11,006.672 | 45.139 |
| 2026-07-23 | 3,232,942 | 11,052.861 | 46.190 |
| 2026-08-23 | 3,366,825 | 11,099.374 | 46.512 |
| 2026-09-23 | 3,497,478 | 11,135.448 | 36.075 |
| 2026-10-23 | 3,626,891 | 11,191.543 | 56.095 |
| 2026-11-23 | 3,760,692 | 11,237.831 | 46.287 |
| 2026-12-23 | 3,891,999 | 11,284.467 | 46.636 |

## 3. Fixed-cohort holder movements
Source list: historical Subscan AVAIL holder table, not current rank. Protocol bridge and treasury accounts derive from pallet IDs; public allocation disclosed by AVAIL official token blog. System balances = free + reserved; frozen is not subtracted from issuance; account balance does not establish spendable balance. No zero value is inferred from failed lookup: account missing at historical state means no System.Account record then. Changes may arise from transfers, unlock reorganization, staking, mint/other accounting; gross flows cannot be deduced from a net delta.

| Cohort address / label | Dec 2025 (m) | Dec 2026 (m) | Change (m) |
|---|---:|---:|---:|
| `5G6CDp84HWfcfrrQsfiqgJMCVXXUK9YuK9d4L2y88J69vG7m` / Unlabelled #1 | 590.025 | 1,054.167 | 464.142 |
| `modl:avl/brdg` / Native bridge (system) | 677.429 | 947.703 | 270.274 |
| `5FZf49eUCD1H4vLXrgSSDN3v67XGhrzpiJN8UqhLogaD3u4Z` / Unlabelled #3 | 222.843 | 956.176 | 733.333 |
| `5GyjM2XHpeWGMpsKDv2bkPmrpniufxXrs2GAYsDoduVtoxj3` / Unlabelled #4 | 118.858 | 731.107 | 612.248 |
| `5CZxGwVvvCaF5THje3cbWy28xkMWn7oZym7qJtGkNzi4n3qN` / Unlabelled #5 | 0.000 | 596.258 | 596.258 |
| `modl:py/trsry` / Protocol treasury (system) | 321.873 | 404.206 | 82.333 |
| `5H8j3h8VaADoV6v6AuSw814YCrSZy3N8XameFLPg61h3RrV8` / Unlabelled #7 | 290.000 | 290.000 | 0.000 |
| `5GVrzMcp4sqhRytChnSFyrXPH2abLdaQvCrPovA5Rmh5QHMH` / Unlabelled #8 | 306.689 | 206.689 | -100.000 |
| `5ENCTzAK4iKSgR9AbVPw9cNUXHLLVLMHcWQmu5vGhTbLvwzF` / Unlabelled #9 | 280.000 | 241.644 | -38.356 |
| `5FUU1HDBYfzVjUaxcdibUd59QsAYh2nNLYNK1i2TjjZQEhyc` / Unlabelled #10 | 300.000 | 241.146 | -58.854 |
| `5FtmS7yZvxps28shKggLJejmDtsxyRgzhcS68sNFALuxw1UP` / Public allocation (Foundation-disclosed) | 238.000 | 238.000 | 0.000 |

Large increases do not prove accumulation through exchange purchases; the unidentified addresses cannot be confidently assigned to the team/Founders Fund/Dragonfly. A full beneficial-owner ledger remains unavailable. Bridge exposure is backed/wrapped exposure, so NEVER add native and EVM supply as distinct units.

### Ethereum current state (direct RPC)
Block 26,692,272, 09:43:11 UTC; wrapper totalSupply 946,767,049.822177828805664979. Third-party labels are tentative; current state queried by contract balanceOf. Historical Ethereum archive requests failed with HTTP 403/429 (the tested second provider answered one old totalSupply call but rate-limited the series). No full 12-month Ethereum historical series asserted.
| Address | Label | Balance (m) |
|---|---|---:|
| `0x2e65520ff593b583a2e5895174ef7f40f78a90bd` | NTT bridge manager (Arkham) | 365.645254 |
| `0x6892ba7febc703d19aebb35b79846f1fe33153c8` | FalconX hot wallet (Arkham) | 101.831053 |
| `0xc882b111a75c0c657fc507c04fbfcd2cc984f071` | Gate cold wallet (Arkham) | 60.463808 |
| `0x013FE0F696AC3e84Ed219221F98e404c5caf5591` | Unlabelled | 58.113920 |
| `0xe71f731c2b76b145354a2bd9e8216f7b0e40d555` | Uniswap V3 pool (Arkham) | 50.289177 |
| `0xDEe34FADC0c4ae16Bb61EF8C72b30Bb8DD232dbA` | Unlabelled | 35.219942 |
| `0x1157A2076b9bB22a85CC2C162f20fAB3898F4101` | FalconX hot wallet 1 (explorer) | 0.000000 |

Arkham also attributes 50.113m AVAIL to SevenX Ventures, a known investor; evidence is a third-party entity summary, not independent proof of ownership or cost basis. The full SevenX address is not independently resolved. Founders Fund and Dragonfly addresses unverified. 
A successful direct receipt for 2026-11-13 confirms transfer of 34,850,000 AVAIL from 0x6892…53c8 to 0x1157…4101. Both are attributed to FalconX (Arkham/explorer). The destination has zero AVAIL at the above RPC snapshot, but full onward transfer lineage is not established; internal/custodial movement, not demonstrated disposal.

## 4. DA fee reconciliation
Sample: 60 consecutive finalized blocks 3891940–3891999. Sidecar decodes all extrinsics and events; 5 signed extrinsics, all submitData, five actual TransactionFeePaid events. Tips zero. Compare raw System.Events state from two independent archive endpoints for block 3891947, identical response and little-endian amount present. This cross-check is limited to one event raw bytes; other sample events decoded via Sidecar. Do not annualize short nonrandom sample.
| Block | Extrinsic | actual_fee AVAIL |
|---|---|---:|
| 3891947 | `0x35a099812afe4e9f16ae9f7b97561c3fb3ea03e4ac247e5eadf0aef0cfa464c3` | 0.309691338147079281 |
| 3891952 | `0x65f404afd81a362858b118393af92d49723789e4d5c1fde1f8bab941f08a818a` | 0.127479414018178615 |
| 3891969 | `0x451faf381dfc20d843f6c2bdbffd810dd2bd9c075ab88b0e06e9032b0bf1c1fa` | 0.309498902966569646 |
| 3891993 | `0xa7fd8bc913b7b658bdb59279408f5934de9e18328c2c0621f8136c98ae3c3844` | 0.308750341029904991 |
| 3891997 | `0x2d1cb783a45331941eac17a0ee3694e46c3e30cbb96839687e9923c20dec42b1` | 0.127472114193281492 |

Total 1.182892110355014025 AVAIL. The cached earlier 30d estimate 20,600 AVAIL remains unverified by full scan. Gross fee ≠ protocol retained revenue ≠ buyback ≠ burn.

## 5. Nexus monetization & buyback — scoped forensic check
Official vault address 0xa009A9Fdc0eF474e7A3938a89f80329139291568 across supported chains. Official docs distinguish Nexus solvers from Mayan/Relay and escrow deposits from solver repayments. Each quote uses one provider. Neither vault balances nor incoming user principal are recognized revenue. Base direct RPC sample 74,143,214–74,145,213 (400s) found zero USDC Transfer events into/out of this vault; code 130 bytes, USDC balance zero. Arbitrum comparable block count covers only 582s; code 130 bytes and USDC balance zero but logs blocked. Ethereum dRPC rate-limited. This explicitly does not establish total Nexus usage/revenue zero. Need independent fee invoice/retained-revenue ledger, protocol fee receiver, swaps executed with fee-funded assets, AVAIL acquired, destination and burn/distribution evidence to conclude buyback occurred. No transaction-level aggregate substantiated. For all routes: amount received from user - principal repaid - pass-through gas/LP/solver/refunds = retained fee, if attribution permits. Exclude returned principal and third-party provider turnover.

## 6. Arcana acquisition — contract and flow reconciliation
Official deal Aug 27 2025, 4 XAR : 1 AVAIL, 50% unlock after six months, 50% after twelve; team vesting 3 years; staking-equivalent locked reward promised separately. Code at 0x384eCF4a80a71bB4aAe77aE287DC78Dc100c58E4 confirms deposit deadline 2026-02-27 20:00 UTC, unlocks 2026-02-28 and 2026-08-28 20:00 UTC. Gate completion Sep 1 2026. Code includes owner drain function, so net state alone cannot establish cumulative user claims. Swap portal frontend contains verified contract address; independently checked code and native ERC20 balance calls at ETH block 26,692,275.

| Item | Tokens | Evidence |
|---|---:|---|
| XAR max/total | 1,000,000,000 | ERC20 totalSupply |
| Nominal principal upper bound at 4:1 | 250,000,000 AVAIL | arithmetic; not necessarily minted or payable through this contract |
| XAR deposited (303 indexed Transfer rows) | 193,628,689.720111 XAR | five Etherscan pages, amount tooltip precision |
| XAR balance at snapshot | 193,628,689.720111 XAR | direct balanceOf |
| Deposits / 4 | 48,407,172.430028 AVAIL | theoretical equivalent for this contract; no claim of remaining liability |
| AVAIL received (10 transfers) | 34,019,435.000000 AVAIL | indexed transfer ledger |
| AVAIL paid by Withdraw (143 transfers) | 31,840,488.651244 AVAIL | indexed method labels, not full claim ledger |
| Other AVAIL outbound (2 transfers) | 16,058.270680 AVAIL | Aggregate3 and Redeem Delegatio... labels |
| AVAIL net retained | 2,162,888.078076 AVAIL | indexed incoming − outgoing |
| AVAIL RPC balance | 2,162,888.078076 AVAIL | exact reconciliation within 1e-5 AVAIL |
 
459 indexed token transfer rows, 459 distinct transaction hashes, 2025-08-27 to 2026-11-07. One unrelated HEX incoming excluded. Indexed UI exposes amount precision in tooltips; reconciliation within ~1e-5 token independently validates summed totals but not legal ownership, claims, or off-contract settlement. XAR deposit / 4 ≈ 48.407m (1.16% of native circulating); gross possible nominal upper bound ≈ 6.0% of present circulating. Explicitly distinguish pre-existing AVAIL inventory vs new native mint: no additional issuance attribution is proven by swap flows. No complete acquisition cost, team liabilities or consolidated revenue available. Product upside: Arcana's MPC/wallet/auth/chain-abstraction team and technology accelerate Nexus. The actual financial return requires incremental attributable net fees, cost and retention.

## 7. Dashboard and reproducibility
Offline interactive HTML uses historical native state, direct ETH snapshot, status labels, Arcana ledger, fee sample and scenario calculator. Source JSON and CSV accompany it. Native monthly balance snapshots show net movement only; complete gross transfer histories not retrieved. On-chain classifications are evidence-tiered. No live feed, no GitHub publication, no portfolio return forecast. Status: **WAIT FOR EVIDENCE** on net monetization and actual buyback.

## Sources
1. [Official token allocations](https://www.availproject.org/token)
2. [Official circulating supply API](https://www.availproject.org/api/circulating-supply)
3. [Official foundation allocation address](https://blog.availproject.org/avail-the-token-powering-blockchain-unification/)
4. [Native archive RPC 1](https://avail.rpc.kjnodes.com)
5. [Native archive RPC 2](https://avail.api.onfinality.io/public)
6. [Sidecar decoded finalized blocks](https://avail.api.onfinality.io/rest/public/blocks/head)
7. [Subscan historical rich list](https://avail.subscan.io/system_token_detail?unique_id=AVAIL)
8. [Arkham AVAIL entity labels](https://arkm.com/explorer/token/avail)
9. [Arkham SevenX](https://arkm.com/explorer/entity/sevenx-ventures)
10. [Ethereum ERC20 AVAIL](https://etherscan.io/token/0xeeb4d8400aeefafc1b2953e0094134a887c76bd8)
11. [Receipt inspected directly](https://etherscan.io/tx/0xef12089d533a438f369a64f6f3128a7c89e65b40b5f7fabf1dc8059a3aabb1ba)
12. [Nexus vault contracts](https://docs.availproject.org/docs/nexus/contracts)
13. [Nexus fee mechanics](https://blog.availproject.org/how-avail-nexus-works-simplifying-multichain-fragmentation/)
14. [Nexus solvers and fees](https://docs.availproject.org/docs/nexus/concepts/solvers)
15. [Arcana acquisition](https://blog.availproject.org/avail-acquires-arcana-to-accelerate-multichain-scalability/)
16. [Official swap portal](https://xarswap.availproject.org/)
17. [Arcana migration contract code](https://www.codeslaw.app/contracts/ethereum/0x384ecf4a80a71bb4aae77ae287dc78dc100c58e4)
18. [Arcana token transfers (five pages indexed)](https://etherscan.io/tokentxns?a=0x384eCF4a80a71bB4aAe77aE287DC78Dc100c58E4&ps=100&p=1)
19. [Gate migration notice](https://www.gate.com/announcements/article/101478)
