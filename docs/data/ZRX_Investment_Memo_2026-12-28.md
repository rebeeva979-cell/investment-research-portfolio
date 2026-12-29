# ZRX / 0x Protocol — Final Investment Memo

**Research date:** 28 December 2026  
**Decision status:** `DONE WITH LIMITATIONS`  
**Investment classification:** `HOLD / WATCHLIST`  
**Core question:** Does 0x create economic value for ZRX holders, and does that value justify the token's market valuation?

## 1. Executive conclusion

**The product has a plausible and monetized business model; the token currently has no demonstrated, material claim on that monetization.**

0x sells trading infrastructure through Swap, Cross-Chain, Gasless and analytics APIs. Its current Standard pricing describes a 0.15% EVM transaction fee, native monetization support, and collection of trade surplus on eligible transactions. This is evidence that commercial monetization exists at the product/API layer.

That revenue must not be attributed to ZRX. The official protocol-fee documentation says the legacy Exchange V3/V4 protocol fees were removed on 29 September 2021 and that the current protocol-fee formula is `0 * tx.gasprice`. The official Help Center, updated June 2026, states that governance is dormant following the Settler deployment in mid-2024. The official staking dashboard displays 0.00 ETH in weekly rewards.

**Result:** current holder cash flow from the reviewed mechanisms = **not demonstrated**. The evidence supports neither a token revenue multiple nor a discounted-cash-flow valuation based on API revenue.

## 2. Business and product assessment

0x provides routing and execution infrastructure rather than a single end-user exchange. The current pricing page presents:
- Swap API (EVM and Solana);
- Cross-Chain API;
- Gasless API;
- Trade Analytics;
- access to 370+ liquidity sources;
- support for 17+ chains;
- monetization options for applications integrating the APIs.

This establishes a commercially relevant product surface. It does **not** establish audited company revenue, operating margin, free cash flow, or the share of economics accruing to any token treasury.

### Critical distinction

| Economic layer | What is evidenced | What cannot be inferred |
|---|---|---|
| API / product | 0x lists transaction fees and trade-surplus monetization | Audited revenue, margin, cash balance |
| Protocol | Legacy V3/V4 protocol fees removed; current documented fee formula is zero | That API fees are protocol fees |
| ZRX holder | Staking reward dashboard at 0.00 ETH; governance dormant | A current yield, buyback, burn, dividend or enforceable claim on company revenue |

## 3. Token utility and value-accrual audit

### 3.1 Legacy protocol fees

The official 0x protocol-fee documentation states:
- fees were removed for all order types in Exchange V3 and V4 under ZEIP-91 on 29 September 2021;
- the current fee expression is `0 * tx.gasprice`;
- RFQ orders have no protocol fee under the described mechanism.

This is direct evidence against treating historical Exchange volume as a current ZRX fee base.

### 3.2 Staking

The historical staking design tied ZRX staking to liquidity rewards funded by protocol fees and to governance voting. That design describes the original mechanism, not proof of present-day rewards.

The live staking dashboard currently reports:
- Weekly rewards: **0.00 ETH**;
- Total ZRX staked: **not displayed / “-”**;
- Next rewards: **not displayed**.

The Help Center provides a guide for unstaking and withdrawing ZRX and warns users to exercise caution with smart contracts. This supports treating the old staking system as a legacy mechanism, not a dependable present yield source.

### 3.3 Governance

The official 0x Help Center says governance is currently dormant following deployment of the new Settler contracts in mid-2024, and unlikely to become active in the near future absent a compelling event.

This weakens the practical value of governance rights today. It does not prove governance can never return; it means the base case should not capitalize a hypothetical future governance revival.

### 3.4 Buybacks, burns and treasury distributions

No current primary-source evidence was established in this research pass for a systematic ZRX buyback, burn, dividend, staking distribution funded by API fees, or automatic transfer of commercial revenue to token holders.

**Conclusion:** no current, measurable holder-value-accrual mechanism has been verified.

## 4. Supply and market snapshot

Third-party market data on 28 December 2026 reports:
- Price: approximately **$0.061**;
- Circulating supply: **848,396,563 ZRX**;
- Maximum supply: **1,000,000,000 ZRX**;
- Circulating share of max supply: **84.84%**;
- Circulating market capitalization: approximately **$51.54M**;
- Implied FDV at the same price: approximately **$61.0M**.

Calculation:
- Circulating market cap = $0.061 × 848,396,563 ≈ **$51.75M** (market-data vendor reports ~$51.54M due to a slightly different underlying price/time snapshot).
- FDV = $0.061 × 1,000,000,000 = **$61.0M**.

The 15–16% gap between circulating and maximum supply is not by itself proof of imminent selling pressure. A proper unlock/treasury analysis requires verified wallet control, transfer restrictions, vesting rights and dated balance changes.

## 5. Scenario sensitivity — not price targets

At a reference price of $0.061:

| Multiple | Implied price | Circulating market cap* | FDV** |
|---:|---:|---:|---:|
| 1× | $0.061 | $51.75M | $61.0M |
| 2× | $0.122 | $103.50M | $122.0M |
| 5× | $0.305 | $258.26M | $305.0M |
| 10× | $0.610 | $517.52M | $610.0M |

\* Circulating supply held constant at 848,396,563 ZRX.  
\** Maximum supply held constant at 1B ZRX.

A 10× outcome would imply approximately $610M FDV without a change in maximum supply. Such a valuation would require a material re-rating based on product growth, a credible token-capture mechanism, renewed governance utility, or a strong speculative cycle. Product growth alone is insufficient evidence for a ZRX valuation uplift.

## 6. Investment thesis

### Bull case
- 0x remains a recognized trading infrastructure/API provider with multi-chain integrations.
- Commercial monetization may grow with integration volume and product adoption.
- ZRX could regain relevance if governance is reactivated and a legally/technically credible value-accrual mechanism is adopted.

### Base case
- Product continues to operate and monetize APIs.
- Commercial economics accrue at the company/application layer.
- ZRX has limited current fundamental support beyond market liquidity, legacy governance/staking design and optionality.
- Token trades primarily on market sentiment and expectations of a future utility/value-capture redesign.

### Bear case
- API competition compresses monetization or integrations migrate.
- Governance remains dormant and token utility continues to decay.
- Holders continue to have no direct claim on product revenue.
- Remaining supply concentration or treasury movements create overhang (requires separate verified wallet-flow analysis).

## 7. What would change the conclusion?

Reopen the thesis only if at least one material catalyst is confirmed by primary evidence:

1. **Revenue linkage:** an approved and implemented mechanism directs a defined share of API/protocol revenue to ZRX holders or a ZRX-controlled treasury.
2. **Staking revival:** protocol-funded staking rewards resume at a measurable, sustainable level.
3. **Governance revival:** active, enforceable governance is restored with meaningful control over economic assets or cash flows.
4. **Supply improvement:** verified net burns or sustained reduction in liquid supply, not merely transfers between labelled wallets.
5. **Fundamentals:** independently verifiable commercial growth and evidence that it benefits the token rather than only the operating company.

## 8. Risks and analytical limitations

- No audited 0x company financial statements were found in the reviewed public source set; API pricing is not realized revenue.
- No current, verified 90-day ZRX wallet-flow dataset was completed in this pass.
- Historical labels such as External Development Pool, Team Vesting and ZRX Vault are not used as conclusive beneficial-owner identities or evidence of unlockability.
- Circulating supply and price are third-party snapshots and vary by provider/time.
- No DCF or revenue multiple is applied because no verified cash flow to ZRX holders exists.
- This memo does not assess smart-contract exploit probability, exchange liquidity depth, legal status or tax treatment.

## 9. Final analyst decision

**ZRX: HOLD / WATCHLIST — not a current value-accrual investment thesis.**

The project/product is more economically credible than the token. 0x's API pricing demonstrates a monetized product layer, while the official sources show that the legacy protocol fee mechanism is zero/removed, governance is dormant, and staking rewards are currently zero. Until a direct and enforceable economic bridge to ZRX is demonstrated, API growth should not be capitalized into ZRX.

**Completion label:** `DONE WITH LIMITATIONS`

The core investment question is answered. The remaining wallet-level and company-financial checks are non-blocking for this conclusion because they cannot establish holder cash flow in the absence of a verified token-capture mechanism.
