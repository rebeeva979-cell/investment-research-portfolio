# ZRX (0x Protocol) — Token Research

**As of:** 25 December 2026  
**Status:** Preliminary / evidence-led research, not final investment valuation  
**Network:** Ethereum ERC-20  
**Token contract:** `0xe41d2489571d322189246dafa5ebde1f4699f498`

## 1. Executive summary

0x is trading infrastructure: its APIs and smart-contract system route and settle token swaps across multiple liquidity sources and EVM networks. The protocol's product usage must be separated from the economics of its governance token, ZRX.

The key finding from the initial source review is a material **value-accrual gap**:

- ZRX is described as the governance token.
- The historical staking design linked ZRX staking and market-maker incentives to protocol fees.
- 0x's current support documentation (last updated 18 June 2026) says governance is dormant following the deployment of 0x Settler in 2024.
- The official staking interface states that protocol fees are paused; it displays weekly rewards of 0.00 ETH.
- Legacy protocol-fee documentation itself states that fees were removed for Exchange V3 and V4 in September 2021.

Therefore, trading volume on 0x cannot be treated as revenue accruing to ZRX holders. At this stage, the evidence does **not** support a cash-flow-based token valuation.

**Preliminary stance: WATCH / NOT INVESTABLE ON CASH-FLOW THESIS until value accrual and governance activity are independently re-established.** This is a research classification, not a price target or personalized investment recommendation.

## 2. Protocol overview and business model

0x provides infrastructure for token trading. Its APIs aggregate liquidity and route swaps; transactions are settled through smart contracts. The September 2026 Kraken asset statement describes 130+ liquidity sources across 15+ EVM-compatible networks and more than 60 million trades settled, with cumulative trade value above $154 billion. These are issuer/venue ecosystem scale indicators, not ZRX revenue.

The current architecture must be evaluated around the Settler contracts and the Swap/Gasless APIs. Historical Exchange V3/V4 staking economics should not be projected forward without evidence that the mechanism is active in the current product architecture.

## 3. Token design and utility

### 3.1 Supply
The token has a stated hard cap of 1,000,000,000 ZRX. The Ethereum token contract is listed in official 0x documentation as `0xe41d2489571d322189246dafa5ebde1f4699f498`.

This package does not claim that the full 1 billion is circulating. Circulating supply, treasury balances, vesting/unlock schedules, and beneficial ownership require a separate dated contract-level and wallet-level reconciliation.

### 3.2 Governance
ZRX has historically represented governance voting power. However, 0x's support article updated 18 June 2026 says governance is currently dormant following the rollout of 0x Settler in mid-2024, and says it is unlikely to become active in the near future absent a compelling event.

The DAO treasury interface continues to describe ZRX-holder control over treasury allocations. That interface is evidence of the governance design and treasury framework; it does not by itself prove active governance participation or current economic value transfer.

### 3.3 Staking and rewards
The legacy staking specification describes staking pools, maker rewards, and voting weight. It is historical mechanism documentation, not proof of current rewards.

The live staking interface currently states that protocol fees are paused and reports weekly rewards of 0.00 ETH. This is a critical negative datapoint for a yield/value-accrual thesis.

## 4. Usage and monetization

DefiLlama's 0x page reported the following aggregator-volume snapshot when checked for this research:

| Metric | Snapshot |
|---|---:|
| DEX aggregator volume, 24h | $7.69m |
| DEX aggregator volume, 7d | $59.22m |
| DEX aggregator volume, 30d | $501.69m |
| Cumulative DEX aggregator volume | $35.674bn |

These are aggregator trading-volume metrics. They are **not** protocol fees, revenue, profit, treasury income, or holder distributions. They may also be affected by chain coverage, attribution methodology, routing and aggregation definitions. The snapshot is stored in `data/market_snapshot.csv`.

A revenue model requires independently verified:
1. 0x protocol fees actually collected under the current Settler/API architecture;
2. revenue retained by ZeroEx Inc. versus DAO/treasury or third parties;
3. recurring operating costs, incentives, rebates and partner economics;
4. any explicit mechanism distributing value to ZRX holders.

No such complete, current dataset was established in this preliminary pass.

## 5. Value-accrual assessment

| Potential mechanism | Evidence status | Preliminary interpretation |
|---|---|---|
| Governance rights | Documented; activity described as dormant | Utility exists in design, but current governance demand is weak/unproven |
| Staking rewards | Interface says fees paused; weekly rewards 0.00 ETH | No current reward stream demonstrated |
| Protocol fee sharing | Legacy mechanism documented; fees removed from V3/V4 in 2021 | Cannot be assumed active |
| Treasury exposure | DAO treasury interface describes ZRX-holder control | Governance optionality, not direct cash flow |
| Buybacks/burns | Not verified in this research pass | Do not include in valuation |
| Direct revenue claim | Not established | No DCF based on volume |

**Conclusion:** 0x product adoption can be commercially meaningful while ZRX token value capture remains limited. The token thesis must be assessed independently from protocol usage.

## 6. Bear / Base / Bull framework

This is a qualitative scenario framework, not a price forecast.

| Scenario | Conditions | Token implication |
|---|---|---|
| Bear | Governance remains dormant; no fee/reward mechanism; product usage does not create ZRX demand | ZRX behaves primarily as a speculative governance token; volume growth may not translate into token value |
| Base | 0x maintains API/settlement usage, but ZRX utility remains governance-oriented and inactive | Product survives; token value accrual remains weak or difficult to quantify |
| Bull | Governance reactivates; transparent fee capture is introduced; a legally and technically durable mechanism links net protocol economics to ZRX | A fundamental valuation framework may become possible after implementation and cash-flow verification |

No numerical token price targets are assigned because a current holder cash-flow stream and defensible supply/market snapshot have not been verified.

## 7. Risks

1. **Value-accrual risk:** protocol usage may not benefit ZRX holders.
2. **Governance inactivity:** official support documentation describes governance as dormant.
3. **Legacy-documentation risk:** old staking and fee pages can create a misleading impression of active rewards.
4. **Competition:** DEX aggregators compete on execution quality, liquidity access, pricing, latency, chain coverage and integrations.
5. **Business/token separation:** ZeroEx Inc. product monetization, partner economics and DAO treasury activity must not be conflated with token-holder economics.
6. **Smart-contract and operational risk:** routing, settlement, bridge integrations, API availability and contract upgrades introduce technical risks.
7. **Regulatory risk:** trading infrastructure and token-related governance may face jurisdiction-specific regulatory constraints.
8. **Data attribution risk:** aggregator volume is not equivalent to unique underlying exchange volume or protocol revenue.

## 8. What must be verified before final valuation

- Current ZRX total supply via `totalSupply()` and dated circulating-supply methodology.
- Holder concentration and labeled exchange, treasury, vesting, team and contract wallets.
- Current DAO treasury balances and historical net outflows.
- Current governance proposal/voting activity, not just the existence of a governance portal.
- Current Settler/API fee schedule and evidence of actual fees collected.
- Whether any active staking contract distributes rewards; reconcile on-chain flows with the staking UI.
- Buyback, burn, or treasury acquisition activity, if any.
- 30d/90d protocol revenue and operating-cost proxies with attribution definitions.
- Market price, circulating market cap, FDV, liquidity and unlock schedule on one common timestamp.

## 9. Preliminary investment conclusion

**Classification: WATCH — value accrual not demonstrated.**

The strongest negative evidence is not that 0x lacks product usage; it is that the documented token utility appears disconnected from current product economics. DefiLlama's volume snapshot confirms measurable routed trading activity, but the official governance/staking evidence does not establish an active holder reward mechanism.

The research should only move from WATCH to a positive fundamental thesis if primary-source verification demonstrates (a) active governance demand or another durable token utility, and (b) a transparent, recurring and material mechanism connecting protocol economics to ZRX.

## 10. Sources

See `data/source_register.csv` and `data/claims_ledger.csv`. Key primary sources:
- 0x official contract addresses and token contract.
- 0x official support article on governance/staking status.
- 0x official staking interface.
- 0x official protocol-fee documentation.
- 0x protocol staking specification.
- 0x DAO treasury interface.
- DefiLlama 0x protocol dashboard.
- Kraken UK Crypto Asset Statement (27 September 2026), used as a secondary disclosure source for protocol scale and token description.

---
*Research note: This is an initial, source-backed screening package. It is not a complete archive-RPC audit, legal opinion, tax opinion, or individualized investment recommendation.*
