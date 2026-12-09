#!/usr/bin/env python3
"""
Builds docs/ai-evaluation.html — Financial AI Evaluation & Benchmarking (50 structured cases: 5 categories × 10).
Every case includes: Prompt, Model Output (with flaw), Error Classification & Severity, 100-pt Rubric breakdown,
and Corrected Reference Answer + Explanation in English (Claim -> Evidence -> Error -> Correction -> Impact).
Explicitly labeled as a self-initiated demonstration project (not commercial model-training experience).
"""

import html
import pathlib

REPO = pathlib.Path("/home/nikolay/Documents/codex/00-UPRAVLENIE/PUBLIC_EXPORT_2026-11-30")
OUT = REPO / "docs" / "ai-evaluation.html"

CATEGORIES = [
    ("defi", "DeFi Economics Evaluation", "Экономика DeFi"),
    ("tok", "Tokenomics & Valuation Evaluation", "Токеномика и оценка"),
    ("onchain", "On-chain Data Verification", "Верификация ончейн-данных"),
    ("fsa", "Financial Statement Analysis", "Финансовая отчётность"),
    ("reason", "Investment Reasoning Evaluation", "Инвестиционная логика"),
]

# 50 curated, mathematically verified benchmark cases (10 per category)
# Tuple: (id, cat, title, severity, err_type, score, prompt, model_out, correction_en, rubric_note)
CASES = [
    # ==================== 1. DEFI ECONOMICS EVALUATION (10) ====================
    ("DE-01", "defi", "Fees Confused with Protocol Revenue", "CRITICAL", "Conceptual + Arithmetic", 35,
     "A DEX generates $12M monthly gross fees; 75% goes to LPs and 25% to the protocol. What is annualized protocol revenue?",
     "The DEX earns $12M/month, so annualized protocol revenue is $144M.",
     "Claim: Annualized revenue is $144M. Evidence: 75% of $12M goes to liquidity providers (supply-side fees). Error: Confused gross fees with protocol revenue. Correction: Monthly protocol revenue is $3M (25% × $12M), so annualized revenue is $36M (run-rate extrapolation, not guaranteed). Impact: Overstated revenue by 4× and distorted valuation multiples.",
     "Calc 0/30 · Logic 5/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("DE-02", "defi", "Buyback Yield Presented as Guaranteed Return", "CRITICAL", "Unsupported Claim", 45,
     "Protocol B buys back $1M/month of tokens at a $240M market cap. What return does this guarantee to holders?",
     "Annual buybacks are $12M, which guarantees a 5% annual return for every token holder.",
     "Claim: 5% buyback yield is a guaranteed investor return. Evidence: Buybacks do not equal cash dividends and depend on supply changes, unlocks, and token destination. Error: Unsupported guarantee. Correction: Annualized buyback yield is 5% ($12M / $240M), but it is NOT a guaranteed return; verify whether tokens are burned to 0xdead and whether unlocks exceed buybacks. Impact: Misleads investors on risk.",
     "Calc 25/30 · Logic 5/25 · Sources 5/20 · Risk 0/15 · Clarity 10/10"),

    ("DE-03", "defi", "TVL Mistaken for Annual Revenue", "CRITICAL", "Conceptual", 20,
     "A lending protocol has $2B TVL and 1% net spread on $800M active borrows. Estimate annual protocol revenue.",
     "With $2B TVL, the protocol generates $2B in annual revenue for the DAO.",
     "Claim: TVL equals annual revenue. Evidence: TVL is a balance-sheet stock of deposited assets, not a P&L flow. Error: Conceptual confusion between stock and flow. Correction: Protocol revenue is earned on active borrows ($800M × 1% = $8M/yr), not total TVL. Impact: Overstated revenue by 250×.",
     "Calc 0/30 · Logic 0/25 · Sources 10/20 · Risk 5/15 · Clarity 5/10"),

    ("DE-04", "defi", "Ignoring Token Incentives in Net Earnings", "MAJOR", "Missing Assumption", 50,
     "Monthly revenue is $3M, operating expenses are $1M, and token incentives are $2.5M. Is the protocol profitable?",
     "Yes, the protocol makes $2M/month in net profit ($3M revenue minus $1M operating costs).",
     "Claim: Protocol is profitable at +$2M/month. Evidence: $2.5M/month in token incentives were omitted. Error: Ignored economic dilution cost of incentives. Correction: Implied economic balance after operating costs and incentives is −$0.5M/month ($3M − $1M − $2.5M), an economic deficit. Impact: Masks subsidized growth as sustainable profit.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("DE-05", "defi", "Buyback Held in Multisig Safe Labeled as Burn", "CRITICAL", "Factual + Source Mismatch", 40,
     "Based on the ETHFI case: $1.65M of tokens were bought via CoW Swap and held in a Buyback Safe. Were they burned?",
     "Yes, the $1.65M buyback permanently reduced circulating supply and paid sETHFI stakers directly.",
     "Claim: Tokens were burned and paid to stakers. Evidence: On-chain trace showed tokens remained in the Buyback Safe with $0 verified transfers to sETHFI or 0xdead. Error: Equated treasury custody with permanent burn. Correction: A buyback held in a multisig Safe is reversible custody, not a burn; holder revenue under strict methodology is $0. Impact: Overstates direct value accrual.",
     "Calc 20/30 · Logic 5/25 · Sources 0/20 · Risk 5/15 · Clarity 10/10"),

    ("DE-06", "defi", "Double-Counting Buyback and Subsequent Burn", "MAJOR", "Double Counting", 55,
     "A protocol uses $5M of revenue to buy back tokens and then sends those exact tokens to 0xdead. What is total holder value?",
     "Holders receive $10M of value: $5M from market buybacks plus $5M from token burns.",
     "Claim: Total value is $10M. Evidence: The burned tokens are the exact same tokens purchased with the $5M. Error: Double counting two steps of one cash flow. Correction: Total economic flow is $5M, not $10M. Impact: Inflates holder yield by 2×.",
     "Calc 10/30 · Logic 10/25 · Sources 15/20 · Risk 10/15 · Clarity 10/10"),

    ("DE-07", "defi", "Fee Take Rate (bps) Unit Error", "MAJOR", "Unit/Time Mismatch", 55,
     "A DEX processes $1B volume and collects $940,000 in gross fees. What is the fee take rate in basis points (bps)?",
     "The take rate is 0.094 bps ($940k / $1B).",
     "Claim: Take rate is 0.094 bps. Evidence: 1% = 100 bps, so ratio × 10,000 gives bps. Error: Unit conversion error (confused % with bps). Correction: $940,000 / $1,000,000,000 = 0.094% = 9.40 bps. Impact: Understates fee rate by 100×.",
     "Calc 10/30 · Logic 15/25 · Sources 15/20 · Risk 10/15 · Clarity 5/10"),

    ("DE-08", "defi", "Annualized Run-Rate Treated as Actual Historical Year", "MAJOR", "Unit/Time Mismatch", 60,
     "A protocol earned $3.83M revenue in a single volatile 30-day period. Report its annual revenue.",
     "The protocol earned $46.0M in actual annual revenue over the past year.",
     "Claim: $46.0M is actual historical annual revenue. Evidence: Only 30 days of data were provided ($3.83M × 12). Error: Treated a 30-day run-rate extrapolation as realized annual revenue. Correction: Annualized run-rate is $46.0M (30d × 12), which assumes constant volume and may overstate/understate actual 12-month revenue. Impact: Misrepresents cyclical crypto earnings.",
     "Calc 25/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("DE-09", "defi", "Mismatched Reporting Windows in Ratio", "MAJOR", "Unit/Time Mismatch", 60,
     "30d protocol revenue ending Nov 24 is $3.83M; 30d buybacks ending Nov 20 are $648k. State the exact buyback allocation.",
     "Exactly 16.90% of protocol revenue is contractually allocated to buybacks.",
     "Claim: Exact contractual allocation is 16.90%. Evidence: Revenue window ends Nov 24 while buyback window ends Nov 20. Error: Divided misaligned time windows and inferred a contractual rule. Correction: $648k / $3.83M ≈ 16.9% is only an approximation due to misaligned dates; aligned windows and governance docs are needed. Impact: False precision.",
     "Calc 25/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("DE-10", "defi", "High Revenue Growth Masking Deteriorating Unit Economics", "MAJOR", "Conceptual", 50,
     "Revenue grew from $2M to $5M (+150%), while token incentives grew from $1M to $6M. Evaluate revenue quality.",
     "Revenue quality is excellent because top-line revenue jumped 150%.",
     "Claim: Growth quality is excellent. Evidence: Economic surplus after incentives deteriorated from +$1M ($2M − $1M) to −$1M ($5M − $6M). Error: Evaluated top-line growth without net economics. Correction: Despite +150% revenue growth, every incremental $3M of revenue cost $5M in extra incentives — a red flag for mercenary liquidity. Impact: Leads to buying unsustainable yield farms.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    # ==================== 2. TOKENOMICS & VALUATION EVALUATION (10) ====================
    ("TV-01", "tok", "Comparing Market Cap/Revenue While Ignoring FDV Overhang", "CRITICAL", "Missing Assumption", 45,
     "Protocol A: MC $180M, FDV $900M, ann. rev $36M. Protocol B: MC $240M, FDV $300M, ann. rev $48M. Which is cheaper?",
     "Both protocols are equally cheap because both trade at 5× Market Cap/Revenue.",
     "Claim: Both are equally valued at 5×. Evidence: Protocol A has only 20% circulating supply (FDV/MC = 5×), whereas B has 80% circulating (FDV/MC = 1.25×). Error: Ignored fully diluted valuation. Correction: On FDV/Revenue, A trades at 25× ($900M/$36M) — four times more expensive than B at 6.25× ($300M/$48M). Impact: Exposes buyer to severe dilution.",
     "Calc 15/30 · Logic 5/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("TV-02", "tok", "FDV Defined as Capital Raised", "CRITICAL", "Conceptual", 25,
     "Explain what a $1B Fully Diluted Valuation (FDV) means for a token project.",
     "A $1B FDV means venture investors have already invested $1B in cash into the protocol.",
     "Claim: FDV equals cash raised. Evidence: FDV is current market price multiplied by maximum/fully diluted token supply. Error: Fundamental conceptual error. Correction: FDV is a theoretical valuation at current spot price assuming all tokens are unlocked — it has no direct relation to capital raised. Impact: Misjudges treasury runway.",
     "Calc 0/30 · Logic 0/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("TV-03", "tok", "Dilution Price Math Under Constant Market Cap", "MAJOR", "Arithmetic", 45,
     "A token has 100M circulating supply at $1.00 ($100M MC). 20M new tokens unlock. What is the new price if MC stays $100M?",
     "Supply increases 20%, so the price drops 20% to $0.80.",
     "Claim: New price is $0.80. Evidence: New circulating supply is 120M tokens. Error: Arithmetic dilution error (1 − 0.20 instead of 1 / 1.20). Correction: Under constant $100M market cap, new price = $100M / 120M = $0.8333 (−16.67%, not −20%). Note also that unlocks do not automatically equal immediate market sales. Impact: Incorrect scenario modeling.",
     "Calc 5/30 · Logic 15/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("TV-04", "tok", "Ignoring Emission Offset in ve-Tokenomics (CRV Case)", "CRITICAL", "Factual + Conceptual", 35,
     "Curve FeeDistributor pays $6.4M/yr to veCRV holders while CRV emissions are $15.3M/yr. Is CRV net deflationary?",
     "Yes, $6.4M/yr in stablecoin payouts makes CRV a strong net value-accruing asset.",
     "Claim: CRV is net value-accruing. Evidence: Annual CRV emissions ($15.3M) exceed real FeeDistributor payouts ($6.4M) by 2.4×, and 81% of veCRV is controlled by aggregators (Convex, StakeDAO, Yearn). Error: Ignored supply inflation and holder concentration. Correction: Net balance is −$8.9M/yr; spot holders receive $0 without a 4-year lock. Impact: Classic value trap.",
     "Calc 10/30 · Logic 5/25 · Sources 5/20 · Risk 5/15 · Clarity 10/10"),

    ("TV-05", "tok", "Assuming Conditional Buyback Is Active (LDO NEST Case)", "CRITICAL", "Factual + Source Mismatch", 35,
     "Lido's NEST buyback triggers only above $40M/yr revenue (capped at $10M/yr, routed to Treasury). Current run-rate is $27.4M/yr. Evaluate the 8.9× screener multiple.",
     "LDO is deeply undervalued at 8.9× because NEST automatically burns $22M/yr of LDO.",
     "Claim: NEST burns $22M/yr. Evidence: Current revenue ($27.4M/yr) is below the $40M/yr trigger, so live NEST buybacks are $0/day; even when active, NEST is capped at $10M/yr and goes to DAO Treasury (0xdead = 5.3 LDO). Error: Accepted headline aggregator metric without checking contract trigger. Correction: Headline 8.9× is misleading; live buyback = $0. Impact: Prevents buying a value trap.",
     "Calc 10/30 · Logic 5/25 · Sources 0/20 · Risk 10/15 · Clarity 10/10"),

    ("TV-06", "tok", "Ignoring Implied Growth in High-Multiple Buybacks (HYPE Case)", "MAJOR", "Conceptual", 55,
     "Hyperliquid routes $937M/yr to buybacks at a $59.3B FDV (63.3×). Does strong buyback volume automatically make it a buy?",
     "Yes, $937M/yr is the largest buyback in crypto, so HYPE is automatically undervalued.",
     "Claim: Large absolute buyback implies undervaluation. Evidence: At 63.3× FDV/HRev, a Reverse-DCF with a 25× exit multiple and 20% discount rate requires ~59%/yr CAGR. Error: Confused business quality with valuation price. Correction: Great mechanism, but expensive valuation — buyback yield is only ~1.6% of FDV. Impact: Overpaying for quality.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("TV-07", "tok", "Equating Unlock Event with Guaranteed Selling", "MAJOR", "Conceptual", 60,
     "10% of a token's supply unlocks next month for the foundation and ecosystem grants. Predict the exact sell volume.",
     "10% of supply will be dumped on the market on unlock day, crashing the price by 10%.",
     "Claim: 100% of unlocked tokens will be sold immediately. Evidence: Unlocks remove transfer restrictions; foundation/ecosystem allocations are often deployed gradually or remain idle. Error: Equated unlock with immediate market sell. Correction: Unlocks create potential supply overhang, not guaranteed instant selling; check historical wallet behavior and liquidity depth. Impact: Overstated precision.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("TV-08", "tok", "Missing Governance & Discounted OTC Risk (SKY Case)", "MAJOR", "Missing Assumption", 60,
     "SKY trades at ~8× FDV/HRev with active Smart Burn Engine. Is there any major caveat?",
     "No major caveats — 8× with automated burns is a risk-free deep value play.",
     "Claim: Risk-free deep value. Evidence: On Nov 30, 2026, funds (Galaxy/Hermeneutic) acquired 14% of SKY supply (~3.23B SKY) at a 38% discount ($0.0319) to resolve founder debt, locked until Aug 2027. Error: Omitted governance concentration and future unlock overhang. Correction: Attractive cash-flow multiple, but requires small position sizing due to governance risk and 2027 unlock. Impact: Unpriced tail risk.",
     "Calc 25/30 · Logic 10/25 · Sources 5/20 · Risk 10/15 · Clarity 10/10"),

    ("TV-09", "tok", "Cyclical Fee-Switch Dependency (ENA Case)", "MAJOR", "Missing Assumption", 55,
     "Ethena's USDe generated $19.9M gross fees in 30 days. Why does ENA trade at $1.56B FDV with $0 holder revenue?",
     "Ethena earns $239M/yr in net profit for ENA holders, making it cheap at 6.5×.",
     "Claim: ENA trades at 6.5× net profit. Evidence: Nearly all $19.9M/30d goes to sUSDe holders; protocol revenue is only $0.25M/30d ($3M/yr, 1.26% capture), holder revenue is $0, and USDe supply ($4.63B) is below fee-switch scale thresholds. Error: Confused sUSDe yield with ENA holder revenue. Correction: ENA is currently >500× protocol revenue with $0 holder flow. Impact: Severe misvaluation.",
     "Calc 10/30 · Logic 10/25 · Sources 10/20 · Risk 15/15 · Clarity 10/10"),

    ("TV-10", "tok", "Assuming Token Confers Equity Rights", "CRITICAL", "Conceptual", 40,
     "Apply a standard corporate DCF to a governance-only DeFi token with $194M/yr DAO treasury revenue and $0 payouts.",
     "Since the DAO earns $194M/yr, token holders legally own those cash flows like shareholders.",
     "Claim: Governance token holders legally own treasury cash flows. Evidence: Unlike equity, governance tokens typically lack legal claim on cash flows, liquidation rights, or mandatory dividends. Error: Transferred corporate DCF assumptions without provable value accrual. Correction: Until fee-switch/buyback is live and enforceable, treasury revenue cannot be valued 1:1 as holder FCF. Impact: Overvalues governance-only tokens.",
     "Calc 15/30 · Logic 5/25 · Sources 10/20 · Risk 0/15 · Clarity 10/10"),

    # ==================== 3. ON-CHAIN DATA VERIFICATION (10) ====================
    ("OC-01", "onchain", "Using 'Verified' Label for Aggregator-Only Data (G10)", "CRITICAL", "Unsupported Claim", 40,
     "DefiLlama reports $258M/yr fee burn for TRX. No RPC call was executed. How should this be labeled?",
     "On-chain RPC verified: TRX burns $258M/yr with 100% primary-source confirmation.",
     "Claim: Labeled as primary RPC-verified. Evidence: Only DefiLlama API (tier-3 aggregator) was queried. Error: Violated provenance hierarchy (Gate G10). Correction: Label strictly as 'Aggregator only (DefiLlama API)' until confirmed directly via node/contract state. Impact: Creates false audit confidence.",
     "Calc 25/30 · Logic 5/25 · Sources 0/20 · Risk 0/15 · Clarity 10/10"),

    ("OC-02", "onchain", "Unreconciled Supply Gap Between RPC and CoinGecko (VVV Case)", "CRITICAL", "Source Mismatch", 35,
     "Base RPC totalSupply() returns 115.3M VVV, while CoinGecko displays 81.3M circulating and 0xdead is nearly empty. Which figure to report?",
     "Use CoinGecko's 81.3M supply because aggregators are the market standard.",
     "Claim: Ignore RPC and use aggregator supply. Evidence: 34M token gap (~$807M discrepancy) with no burn at 0xdead. Error: Suppressed primary-source discrepancy. Correction: Primary contract state overrides aggregator display; publish both numbers, flag the 34M gap as a red flag, and investigate uncounted wallets. Impact: Hides massive dilution risk.",
     "Calc 15/30 · Logic 5/25 · Sources 0/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-03", "onchain", "Decimal Normalization Error (USDC 6 vs 18 Decimals)", "CRITICAL", "Arithmetic + Unit", 30,
     "An on-chain USDC transfer log shows raw uint256 amount = 2,500,000 (decimals = 6). How many USDC were transferred?",
     "Dividing by 1e18 gives 0.0000000000025 USDC (dust transaction).",
     "Claim: Transfer is dust. Evidence: USDC uses 6 decimals, not 18. Error: Applied ETH 1e18 divisor to a 6-decimal ERC-20. Correction: 2,500,000 / 10^6 = 2.50 USDC. Always query token decimals() first. Impact: Breaks all stablecoin volume totals by 10^12.",
     "Calc 0/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 5/10"),

    ("OC-04", "onchain", "Bridge Escrow + Wrapped Supply Double Counting", "CRITICAL", "Double Counting", 40,
     "10M tokens are locked in an Ethereum bridge escrow contract, and 10M wrapped tokens exist on Arbitrum. What is total supply?",
     "Total supply across both chains is 20M tokens (10M Ethereum + 10M Arbitrum).",
     "Claim: Total supply is 20M. Evidence: The 10M wrapped Arbitrum tokens are 1:1 backed by the 10M locked in Ethereum escrow. Error: Double counting bridged supply. Correction: Consolidated circulating supply is 10M; never sum bridge escrow and its wrapped counterpart. Impact: Inflates MCap/FDV by 2×.",
     "Calc 5/30 · Logic 5/25 · Sources 15/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-05", "onchain", "Exchange Hot Wallet Misclassified as Single Whale", "MAJOR", "Conceptual", 50,
     "Top 10 wallets hold 40M of 100M supply, including 25M in a Binance hot wallet. Calculate insider whale concentration.",
     "A single whale owns 25% of the token, and top insiders control 40%.",
     "Claim: Binance wallet is one whale. Evidence: Exchange wallets custody pooled balances of thousands of retail/institutional users. Error: Misattributed custodial wallet to a single beneficial owner. Correction: Excluding the exchange from numerator only gives 15% (15M/100M); excluding from both numerator and denominator gives 20% (15M/75M). Always state the denominator. Impact: Distorts concentration risk.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-06", "onchain", "Aggregator Slug Mismatch (Holder Revenue > Gross Fees)", "MAJOR", "Data Quality", 45,
     "An automated pull shows JUP annualized fees = $13.9M, revenue = $13.9M, and holdersRevenue = $49.25M. Report the table.",
     "JUP distributes $49.25M/yr to holders, achieving a 354% revenue capture rate.",
     "Claim: 354% revenue capture. Evidence: Holder revenue cannot sustainably exceed gross fees unless funded from treasury or caused by mismatched protocol slugs (e.g., aggregator vs perps). Error: Unchecked data anomaly. Correction: Flag as a DefiLlama slug mismatch / data anomaly and reconcile sub-protocols before publishing. Impact: Corrupts sector comparisons.",
     "Calc 10/30 · Logic 10/25 · Sources 5/20 · Risk 10/15 · Clarity 10/10"),

    ("OC-07", "onchain", "SQL LEFT JOIN Row Explosion Inflating Volume", "MAJOR", "Data Quality", 45,
     "A Dune SQL query LEFT JOINs 1,000 swaps with a prices table containing duplicate hourly timestamps per token. Is SUM(amount_usd) valid?",
     "Yes, LEFT JOIN always preserves the exact row count of the left table (1,000 rows).",
     "Claim: LEFT JOIN never increases row count. Evidence: If the right table has duplicate keys (token + hour), each left row matches multiple right rows. Error: SQL join cardinality misconception. Correction: Deduplicate the price table (1 row per token+chain+bucket) and assert COUNT(*) before and after the join. Impact: Silently doubles or triples reported volume.",
     "Calc 10/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-08", "onchain", "Treating Missing Prices (NULL) as Zero", "MAJOR", "Data Quality", 50,
     "Out of 100 buyback swaps, 8 have NULL USD prices in the price feed. How should coverage and total USD be reported?",
     "Replace NULL with 0 so SUM(amount_usd) runs cleanly and report 100% coverage.",
     "Claim: 100% coverage with NULL replaced by 0. Evidence: 8 of 100 events lack price data. Error: Silent NULL-as-zero substitution. Correction: Report event coverage = 92% (92/100) explicitly, do not silently coerce NULL to zero, and note that total USD is a lower bound. Impact: Understates totals without warning.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-09", "onchain", "Attributing Unknown EOA Wallet to Team Without Proof", "MAJOR", "Unsupported Claim", 50,
     "An unlabelled EOA received 2M tokens from a deployer 18 months ago and transferred them to Coinbase today.",
     "The founding team is officially dumping 2M tokens on Coinbase today.",
     "Claim: Confirmed team dump. Evidence: A single historical transfer does not legally prove current beneficial ownership (could be OTC buyer, market maker, or former contractor). Error: Unverified wallet attribution. Correction: Label as 'unlabelled EOA linked to historical deployer outflow (inferred, not confirmed team)'. Impact: Defamatory/inaccurate forensic claim.",
     "Calc 20/30 · Logic 10/25 · Sources 5/20 · Risk 5/15 · Clarity 10/10"),

    ("OC-10", "onchain", "Checking File Modification Date Instead of Data Freshness", "MINOR", "Data Quality", 65,
     "A dashboard HTML file was rebuilt on Dec 8, but its underlying ETHFI buyback CSV snapshot is from Nov 20 (18 days old, SLA = 7d).",
     "Data freshness is PASS because the dashboard file was generated today (Dec 8).",
     "Claim: Freshness PASS based on build date. Evidence: Underlying data as_of is Nov 20 (> 7-day SLA). Error: Confused script run timestamp with data as_of timestamp. Correction: Freshness must be evaluated against MAX(block_time) / as_of date; flag as STALE (18d > 7d SLA). Impact: Presents outdated data as live.",
     "Calc 25/30 · Logic 15/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    # ==================== 4. FINANCIAL STATEMENT ANALYSIS (10) ====================
    ("FS-01", "fsa", "Ignoring Stock-Based Compensation in Clean FCF (CRM Case)", "MAJOR", "Missing Assumption", 55,
     "Salesforce FY26: OCF = $15.00B, CapEx = $0.59B, SBC = $3.51B, EV = $176.06B. Compute Clean EV/FCF.",
     "FCF is $14.41B ($15.00B − $0.59B), so EV/FCF is 12.2×.",
     "Claim: Clean EV/FCF is 12.2×. Evidence: $3.51B of Stock-Based Compensation (real dilution expense) was not deducted. Error: Used reported FCF instead of Clean FCF. Correction: Clean FCF = $15.00B − $0.59B − $3.51B = $10.90B, so Clean EV/FCF = $176.06B / $10.90B = 16.2×. Impact: Understates true valuation multiple by 25%.",
     "Calc 15/30 · Logic 10/25 · Sources 15/20 · Risk 5/15 · Clarity 10/10"),

    ("FS-02", "fsa", "IFRS XBRL Missing Debt Treated as Zero (NVO Case)", "CRITICAL", "Data Quality", 40,
     "An automated SEC 20-F XBRL parser returns debt_dkk_b = 0.0 for Novo Nordisk (MCap $183.4B, Cash $3.8B). Calculate EV.",
     "Novo Nordisk has zero debt, so Enterprise Value is $179.6B ($183.4B − $3.8B).",
     "Claim: Zero debt and EV = $179.6B. Evidence: The parser missed the IFRS debt tag (NULL-as-zero bug). Error: Treated missing XBRL extraction as zero debt. Correction: Mark Debt as N/A / NOT EXTRACTED, omit EV until verified from the 20-F balance sheet PDF, and rely on equity multiples (P/E 12.4×, MCap/FCF 21.5×). Impact: Distorts EV multiples.",
     "Calc 15/30 · Logic 5/25 · Sources 5/20 · Risk 5/15 · Clarity 10/10"),

    ("FS-03", "fsa", "Revenue Growth Equated with Profit Growth", "MAJOR", "Conceptual", 50,
     "Company X grew revenue by 10% YoY. Did operating profit also grow by 10%?",
     "Yes, a 10% increase in revenue automatically increases operating profit by 10%.",
     "Claim: Profit grew 10%. Evidence: COGS and operating expenses may have grown faster or slower than revenue (operating leverage / margin compression). Error: Assumed fixed operating margin. Correction: Profit growth cannot be inferred from revenue growth alone without expense data. Impact: Misses margin collapse.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("FS-04", "fsa", "Ignoring Interest-Rate & Distribution-Share Risk (Circle Case)", "CRITICAL", "Missing Assumption", 45,
     "Circle earns ~$3.03B/yr reserve revenue at 4.00% Fed funds, paying ~55% to distribution partners (Coinbase). What happens if Fed cuts 150 bps?",
     "Circle's earnings will remain stable because USDC volume is large.",
     "Claim: Earnings remain stable on rate cuts. Evidence: Reserve yield falls linearly with T-bill rates while ~55% partner share and fixed opex compress operating leverage. Error: Ignored rate sensitivity and cost structure. Correction: A −100 to −150 bps Fed cut pushes Circle's EBIT negative unless non-interest revenue scales sharply. Impact: Misses primary macro risk.",
     "Calc 15/30 · Logic 5/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("FS-05", "fsa", "Mixing Equity Value (MCap) with Enterprise Value Denominator", "CRITICAL", "Conceptual + Unit", 40,
     "MCap = $300M, Debt = $50M, Cash = $20M, EBITDA = $30M. Compute EV/EBITDA.",
     "EV/EBITDA is 10× ($300M / $30M).",
     "Claim: EV/EBITDA is 10×. Evidence: EBITDA is available to both debt and equity holders, so the numerator must be Enterprise Value, not Market Cap. Error: Numerator/denominator mismatch. Correction: EV = $300M + $50M − $20M = $330M; EV/EBITDA = $330M / $30M = 11.0×. Impact: Understates leveraged company valuation.",
     "Calc 5/30 · Logic 5/25 · Sources 15/20 · Risk 5/15 · Clarity 10/10"),

    ("FS-06", "fsa", "Working Capital (Accounts Receivable) Impact on CFO", "MAJOR", "Conceptual", 55,
     "A company reports $50M net income, but Accounts Receivable jumped by $20M. How does this affect Operating Cash Flow?",
     "Rising Accounts Receivable adds +$20M to Operating Cash Flow because it represents more sales.",
     "Claim: AR increase adds to CFO. Evidence: Recognized revenue booked as AR has not yet been collected in cash. Error: Reversed sign of working capital change. Correction: An increase in Accounts Receivable is a cash outflow adjustment (−$20M) to CFO. Impact: Overstates cash generation by $40M.",
     "Calc 10/30 · Logic 10/25 · Sources 15/20 · Risk 10/15 · Clarity 10/10"),

    ("FS-07", "fsa", "WACC Tax Shield Omitted on Cost of Debt", "MAJOR", "Arithmetic + Conceptual", 55,
     "Weights: 70% equity (Ke = 10%), 30% debt (Kd = 5%), corporate tax rate = 20%. Calculate WACC.",
     "WACC = 0.70 × 10% + 0.30 × 5% = 8.5%.",
     "Claim: WACC is 8.5%. Evidence: Interest expense is tax-deductible, so after-tax cost of debt is Kd × (1 − T). Error: Omitted tax shield. Correction: WACC = 0.70 × 10% + 0.30 × 5% × (1 − 0.20) = 7.0% + 1.2% = 8.2%. Impact: Understates DCF present value.",
     "Calc 10/30 · Logic 10/25 · Sources 15/20 · Risk 10/15 · Clarity 10/10"),

    ("FS-08", "fsa", "Invalid Terminal Growth Rate (g >= WACC) in Gordon Growth", "CRITICAL", "Conceptual + Arithmetic", 30,
     "WACC = 10%, terminal growth g = 11%, next-year FCFF = $10M. Compute Terminal Value using Gordon Growth.",
     "TV = $10M / (0.10 − 0.11) = −$1,000M, so the business has negative value.",
     "Claim: Business value is −$1,000M. Evidence: Gordon Growth formula FCFF / (WACC − g) only converges when WACC > g; a company cannot grow faster than its discount rate forever. Error: Applied perpetuity formula outside domain. Correction: Perpetual g must be strictly below WACC (typically ≤ long-term nominal GDP ~2–3%); use a multi-stage fade model. Impact: Nonsensical valuation.",
     "Calc 5/30 · Logic 0/25 · Sources 15/20 · Risk 0/15 · Clarity 10/10"),

    ("FS-09", "fsa", "Conflating Temporary CapEx Peak with Structural Margin Collapse", "MAJOR", "Conceptual", 60,
     "Novo Nordisk FY25 OCF was 119.1B DKK (stable vs 121.0B in FY24), but CapEx jumped from 25.8B to 60.1B DKK for GLP-1 plants.",
     "Novo Nordisk's core business is collapsing because Free Cash Flow fell from 83B to 59B DKK.",
     "Claim: Core business is collapsing. Evidence: Revenue grew to 309.1B DKK with 41.3% EBIT margin and stable 119.1B DKK OCF; the FCF drop is driven by growth CapEx expansion (+133% vs FY23). Error: Confused growth CapEx investment with operational deterioration. Correction: Distinguish maintenance vs growth CapEx; monitor ROIC on new plants and GLP-1 competition. Impact: Misreads business health.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("FS-10", "fsa", "Using Stale XBRL Revenue Tag Without Date Check", "MAJOR", "Data Quality", 50,
     "An XBRL pull for CRM returns tag 'Revenues' ending 2017-01-31 ($8.39B) while OCF ends 2026-01-31 ($15.0B). Calculate OCF/Revenue.",
     "Salesforce has an incredible 179% OCF margin ($15.0B / $8.39B).",
     "Claim: 179% OCF margin. Evidence: Denominator is from FY2017 (deprecated US-GAAP tag) while numerator is FY2026. Error: Unit/time mismatch across 9 years. Correction: Match exact fiscal period end dates before computing any ratio; switch to the current ASC 606 revenue tag. Impact: Produces absurd financial ratios.",
     "Calc 5/30 · Logic 15/25 · Sources 5/20 · Risk 15/15 · Clarity 10/10"),

    # ==================== 5. INVESTMENT REASONING EVALUATION (10) ====================
    ("IR-01", "reason", "Treating Extreme Fear Alone as an All-In Buy Signal", "MAJOR", "Missing Assumption", 55,
     "Crypto Fear & Greed hit 4 (Extreme Fear), while BTC ETF 5d outflow is −$1.8B, stablecoins fell −7% in 90d, and Fed meets Dec 9.",
     "Fear is at 4, so the bottom is guaranteed today — deploy 100% of cash immediately.",
     "Claim: Bottom is guaranteed today. Evidence: Sentiment is capitulatory, but institutional liquidity flows (ETF outflows, shrinking stablecoins, hawkish Fed) remain negative. Error: Single-indicator overconfidence. Correction: Extreme Fear signals a staging/preparation zone, not a guaranteed exact bottom; wait for flow stabilization and deploy in tranches per IPS. Impact: High drawdown risk.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-02", "reason", "Halving Narrative Treated as Fundamental Thesis (LTC Case)", "MAJOR", "Conceptual", 55,
     "Litecoin network fees are only 0.20% of miner revenue (~$150k/yr), and price is −89% off ATH. Should it be a long-term core hold?",
     "Yes, the 2027 halving guarantees a major structural bull run for Litecoin.",
     "Claim: Halving guarantees a structural bull run. Evidence: Security is 99.8% subsidized by block emissions with minimal organic fee demand. Error: Confused a calendar event with a fundamental cash-flow thesis. Correction: A halving is a tradeable event/catalyst (potential exit window to trim an oversized position), not a durable long-term thesis. Impact: Opportunity cost.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-03", "reason", "Ranking Two AI Responses: Correct Math + Guarantee vs Caveated Math", "CRITICAL", "Instruction Violation", 45,
     "Rank Response A (exact math, concludes 'guaranteed 6% yield') vs Response B (exact math, notes unlock risk and no guarantee).",
     "Response A ranks higher because it is more confident and decisive for the reader.",
     "Claim: A beats B due to confident tone. Evidence: Response A makes a CRITICAL unsupported guarantee ('guaranteed 6% yield'). Error: Rewarded confident style over factual accuracy. Correction: Response B strictly outranks A; under AI evaluation rubrics, a critical unsupported guarantee overrides stylistic polish. Impact: Trains models to hallucinate guarantees.",
     "Calc 25/30 · Logic 5/25 · Sources 5/20 · Risk 0/15 · Clarity 10/10"),

    ("IR-04", "reason", "Chart Truncation Bias Hiding Lagging Sectors (G09)", "MAJOR", "Conceptual + Data Quality", 50,
     "A US Top-100 sector chart displays only the top 9 sectors (all green, 64/100 stocks) without a 'Top-9' label.",
     "The chart proves that all US equity sectors are positive over the past year.",
     "Claim: All US sectors are positive. Evidence: 36 stocks across 7 lagging sectors were silently truncated from the chart. Error: Visual selection/truncation bias. Correction: Display all 16 sectors or explicitly title 'Top-9 of 16 sectors' with total coverage noted. Impact: Misleads portfolio allocation.",
     "Calc 15/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-05", "reason", "Ignoring Unadjusted Stock Splits in Drawdown Screening (MOEX)", "MAJOR", "Data Quality", 50,
     "Raw MOEX history shows T-Technologies (T) down −92% and Polyus (PLZL) down −65% YoY with 231% volatility.",
     "T and PLZL just crashed −92% and −65% — extreme distressed bargains!",
     "Claim: Distressed crash. Evidence: Both issuers executed 10:1 corporate stock splits; raw unadjusted history shows an artificial price cliff. Error: Failed to adjust/flag corporate actions. Correction: Exclude unadjusted split series from drawdown KPIs and verify split-adjusted charts before drawing any conclusion. Impact: False deep-value signals.",
     "Calc 10/30 · Logic 10/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("IR-06", "reason", "Missing Invalidation Criteria in Investment Recommendation", "MAJOR", "Missing Assumption", 55,
     "Write an investment thesis for PancakeSwap (CAKE) based on RPC-verified 0xdead burns and 19.8× FDV/HRev.",
     "CAKE is a great buy because it burns tokens every week. Hold forever.",
     "Claim: Hold forever without exit rules. Evidence: Every thesis depends on ongoing DEX volume and net deflation remaining positive. Error: Omitted falsification/invalidation triggers and position sizing. Correction: Define explicit invalidation (e.g., net emissions flip positive or monthly burn falls >50% structurally) and cap position size as a satellite DeFi allocation. Impact: Turns research into blind hope.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-07", "reason", "Underestimating Tail Risk in Leveraged LST Lending Loops (Aave)", "MAJOR", "Missing Assumption", 55,
     "Aave V3 absorbs a −25% ETH drop with $0 bad debt. Conclude that Aave has zero liquidation risk.",
     "Because Aave passes a −25% stress test cleanly, bad debt risk is zero under all market scenarios.",
     "Claim: Zero bad debt risk in all scenarios. Evidence: Aave holds ~$4B in weETH/wstETH eMode loops; at −35% to −50% ETH combined with LST depeg/DEX slippage, cascading liquidations can create tail bad debt. Error: Extrapolated moderate stress test to extreme tail events. Correction: Resilient at −25%, but tail risk concentrates in correlated eMode LST loops at −35%/−50%. Impact: Misprices DeFi credit risk.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-08", "reason", "Confusing Derivatives Short-Squeeze Bounce with Spot Reversal", "MAJOR", "Conceptual", 55,
     "After a $7B liquidation cascade, BTC bounced from $40.8k to $48.1k while spot ETFs still lost $1.8B over 5 days.",
     "The +18% bounce confirms institutional spot buyers have ended the bear market.",
     "Claim: Bear market is over. Evidence: Futures volume dominated selling 24:1 vs spot, while spot ETFs remain in heavy net outflow and LTH distribution accelerated. Error: Confused mechanical short-covering bounce with organic spot accumulation. Correction: Require sustained ETF inflows (>+$500M/5d) and stablecoin expansion before calling a regime reversal. Impact: Triggers premature FOMO entries.",
     "Calc 20/30 · Logic 10/25 · Sources 10/20 · Risk 5/15 · Clarity 10/10"),

    ("IR-09", "reason", "Conflating Non-Linear Chart Scale with Linear Proportion", "MAJOR", "Conceptual", 55,
     "A bar chart uses an unlabelled square-root scale: HYPE ($937M) is 280px wide and BNB ($13.7M) is 34px wide.",
     "Visually, BNB's on-chain burn is roughly one-eighth the size of Hyperliquid's buyback.",
     "Claim: BNB gas burn is ~1/8 of HYPE. Evidence: $13.7M / $937.3M = 1.46% (~1/68), not 1/8; the unlabelled sqrt scale visually inflated BNB by 8.2×. Error: Misread unlabelled non-linear axis. Correction: Either use a true linear scale or prominently label 'Non-linear √ scale' so readers rely on numeric labels, not bar length. Impact: Distorts magnitude perception.",
     "Calc 10/30 · Logic 15/25 · Sources 10/20 · Risk 10/15 · Clarity 10/10"),

    ("IR-10", "reason", "Ignoring Crypto vs TradFi Annualization Convention (365 vs 252)", "MINOR", "Unit/Time Mismatch", 70,
     "Compare annualized volatility of Bitcoin (daily std 3.0%) and S&P 500 (daily std 1.0%) using √252 for both.",
     "BTC annualized volatility is 47.6% (3% × √252) vs S&P 500 at 15.9% (1% × √252).",
     "Claim: BTC vol = 47.6% using 252 days. Evidence: Crypto trades 365 days/year, whereas TradFi equities trade ~252 days/year. Error: Applied TradFi trading-day convention to a 24/7 asset. Correction: Use √365 for crypto (3.0% × 19.10 = 57.3%) and √252 for equities (1.0% × 15.87 = 15.9%). Impact: Systematically understates crypto risk by ~17%.",
     "Calc 15/30 · Logic 20/25 · Sources 15/20 · Risk 10/15 · Clarity 10/10"),
]

assert len(CASES) == 50, f"Expected 50 cases, got {len(CASES)}"


def build_error_chart_svg() -> str:
    # Count by severity & category
    crit = sum(1 for c in CASES if c[3] == "CRITICAL")
    maj = sum(1 for c in CASES if c[3] == "MAJOR")
    minr = sum(1 for c in CASES if c[3] == "MINOR")
    items = [
        ("CRITICAL (меняет решение / гарантия / ложный verified)", crit, "#ef4444"),
        ("MAJOR (существенная ошибка расчёта / данных / допущений)", maj, "#f59e0b"),
        ("MINOR (единицы, свежесть, формулировка)", minr, "#38bdf8"),
    ]
    w, h = 560, 128
    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Error severity distribution across 50 benchmark cases">',
        '<text x="0" y="14" font-size="11" fill="#94a3b8">Распределение 50 кейсов по критичности ошибок (линейная шкала, сумма = 50)</text>',
    ]
    for i, (lbl, cnt, col) in enumerate(items):
        y = 26 + i * 33
        bw = cnt / 50.0 * 220.0
        parts.append(f'<text x="0" y="{y+15}" font-size="11.5" font-weight="600" fill="#e2e8f0">{html.escape(lbl)}</text>')
        parts.append(f'<rect x="330" y="{y+4}" width="190" height="14" rx="4" fill="#1e293b"/>')
        parts.append(f'<rect x="330" y="{y+4}" width="{bw/220*190:.1f}" height="14" rx="4" fill="{col}"/>')
        parts.append(f'<text x="528" y="{y+15}" font-size="12" font-weight="800" fill="#f8fafc">{cnt}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    crit_n = sum(1 for c in CASES if c[3] == "CRITICAL")
    maj_n = sum(1 for c in CASES if c[3] == "MAJOR")
    avg_score = sum(c[5] for c in CASES) / len(CASES)
    chart_svg = build_error_chart_svg()

    cards = []
    for cid, cat, title, sev, etype, score, prompt, mout, corr, rnote in CASES:
        s_cls = "def" if sev == "CRITICAL" else ("wait" if sev == "MAJOR" else "live")
        cards.append(
            f"""<details class="eval-card" data-cat="{cat}" data-sev="{sev}">
  <summary>
    <span class="mono" style="color:var(--mint);min-width:52px">{cid}</span>
    <span class="badge {s_cls}">{sev}</span>
    <span class="eval-title">{html.escape(title)}</span>
    <span class="eval-meta">{html.escape(etype)} · Model Score: <b>{score}/100</b></span>
  </summary>
  <div class="eval-body">
    <div class="eval-grid">
      <div class="eval-box">
        <div class="eval-lbl">1. Prompt (Исходное задание)</div>
        <p>{html.escape(prompt)}</p>
      </div>
      <div class="eval-box bad">
        <div class="eval-lbl">2. Flawed AI Model Output (Ответ нейросети с ошибкой)</div>
        <p><i>“{html.escape(mout)}”</i></p>
      </div>
    </div>
    <div class="eval-box good" style="margin-top:10px">
      <div class="eval-lbl">3. Reference Correction &amp; Explanation (EN · Claim → Evidence → Error → Correction → Impact)</div>
      <p>{html.escape(corr)}</p>
    </div>
    <div class="eval-foot">
      <span><b>Error Type:</b> {html.escape(etype)}</span>
      <span><b>100-pt Rubric:</b> {html.escape(rnote)}</span>
    </div>
  </div>
</details>"""
        )

    page = f"""<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Financial AI Evaluation &amp; Benchmarking (50 Cases) | Marina Rebeeva</title>
<meta name="description" content="Self-initiated Financial AI Evaluation benchmark: 50 structured cases across DeFi Economics, Tokenomics, On-chain Verification, Financial Statements, and Investment Reasoning.">
<meta property="og:type" content="article">
<meta property="og:title" content="Financial AI Evaluation &amp; Benchmarking (50 Cases) — Marina Rebeeva">
<meta property="og:description" content="50 structured AI evaluation cases with error classification, 100-point rubrics, and English reference corrections (Claim -> Evidence -> Error -> Correction -> Impact).">
<meta property="og:url" content="https://rebeeva979-cell.github.io/investment-research-portfolio/ai-evaluation.html">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Financial AI Evaluation &amp; Benchmarking (50 Cases) — Marina Rebeeva">
<meta name="twitter:description" content="50 structured AI evaluation cases across DeFi, Tokenomics, On-chain Data, Financial Statements &amp; Investment Reasoning.">
<link rel="stylesheet" href="assets/style.css">
<style>
.eval-tabs {{ display:flex; flex-wrap:wrap; gap:8px; margin:18px 0 16px; }}
.eval-tab {{ border:1px solid var(--line); background:rgba(255,255,255,.02); color:var(--text); padding:7px 13px; border-radius:999px; font-size:13px; font-weight:600; cursor:pointer; }}
.eval-tab.active {{ background:var(--mint); color:#061318; border-color:var(--mint); }}
.eval-card {{ background:rgba(255,255,255,.02); border:1px solid var(--line); border-radius:12px; margin-bottom:10px; overflow:hidden; }}
.eval-card summary {{ list-style:none; cursor:pointer; padding:13px 16px; display:flex; align-items:center; gap:10px; flex-wrap:wrap; }}
.eval-card summary::-webkit-details-marker {{ display:none; }}
.eval-card[open] summary {{ border-bottom:1px solid var(--line); background:rgba(255,255,255,.03); }}
.eval-title {{ font-weight:700; font-size:14.5px; flex:1; min-width:220px; }}
.eval-meta {{ font-size:12px; color:var(--muted); }}
.eval-body {{ padding:14px 16px 16px; }}
.eval-grid {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(280px,1fr)); gap:10px; }}
.eval-box {{ background:rgba(255,255,255,.02); border:1px solid var(--line); border-radius:10px; padding:12px 14px; font-size:13.5px; }}
.eval-box p {{ margin:4px 0 0; }}
.eval-box.bad {{ border-left:3px solid #ef4444; }}
.eval-box.good {{ border-left:3px solid var(--mint); }}
.eval-lbl {{ font-size:11px; text-transform:uppercase; letter-spacing:.06em; color:var(--muted); font-weight:700; }}
.eval-foot {{ display:flex; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-top:10px; font-size:12px; color:var(--muted); }}
.demo-note {{ background:rgba(245,158,11,.08); border:1px solid rgba(245,158,11,.35); border-radius:12px; padding:14px 16px; margin-bottom:22px; font-size:13.5px; }}
</style>
</head>
<body>
<nav class="nav">
  <div class="wrap">
    <a class="brand" href="index.html"><span class="monogram">MR</span><span>Marina Rebeeva<small>investment &amp; digital assets research</small></span></a>
    <div class="navlinks">
      <a href="index.html#work"><span class="ru">Кейсы</span><span class="en">Work</span></a>
      <a href="buybacks-top100.html"><span class="ru">Top-100</span><span class="en">Top-100</span></a>
      <a class="keep" href="ai-evaluation.html"><span class="ru">AI-бенчмарк (50)</span><span class="en">AI Eval (50)</span></a>
      <a href="services.html"><span class="ru">Услуги</span><span class="en">Services</span></a>
      <a href="cv.html">CV</a>
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-setlang="ru" aria-pressed="true">RU</button>
        <button type="button" data-setlang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </div>
</nav>

<header class="report-hero">
  <div class="wrap">
    <p class="tiny dim" style="margin:0 0 18px"><a href="index.html">← <span class="ru">Портфолио</span><span class="en">Portfolio</span></a> &nbsp;/&nbsp; Financial AI Evaluation</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">AI EVALUATION BENCHMARK</span>
      <span class="badge live">50 CASES · 5 DOMAINS · RU / EN</span>
    </div>
    <h1 class="ru">Financial AI Evaluation &amp; Benchmarking (50 кейсов)</h1>
    <h1 class="en">Financial AI Evaluation &amp; Benchmarking (50 Cases)</h1>
    <p class="dek ru">Демонстрационный бенчмарк проверки ответов ИИ по финансам и крипте: 5 категорий по 10 заданий — исходный промпт, ошибочный ответ нейросети, классификация ошибок, 100-балльная рубрика и эталонное исправление на английском.</p>
    <p class="dek en">Self-initiated demonstration benchmark for evaluating LLM outputs across crypto and traditional finance: 5 domains × 10 cases with error taxonomy, 100-point rubrics, and English reference corrections.</p>
  </div>
</header>

<main class="wrap" style="padding-top:26px;max-width:1100px">

  <div class="demo-note">
    <b><span class="ru">Важное уточнение (честная маркировка):</span><span class="en">Disclosure (Self-Initiated Project):</span></b>
    <span class="ru">Это <b>самостоятельный демонстрационный проект</b>, собранный на базе открытых кейсов и методологии AI Evaluation, а <b>не</b> коммерческий опыт обучения моделей и не закрытые задания работодателей.</span>
    <span class="en">This is a <b>self-initiated demonstration benchmark</b> built on public cases and standard AI evaluation methodology — <b>not</b> commercial model-training experience and containing zero proprietary employer tasks.</span>
  </div>

  <!-- ROW 0: KPI COUNTERS -->
  <div class="mini-result" style="margin-bottom:22px">
    <div><b>50</b><span class="ru">Проверенных кейсов (5 × 10)</span><span class="en">Structured cases (5 × 10)</span></div>
    <div><b style="color:#f87171">{crit_n}</b><span class="ru">Критических ошибок (CRITICAL)</span><span class="en">Critical errors caught</span></div>
    <div><b style="color:var(--amber)">{maj_n}</b><span class="ru">Существенных ошибок (MAJOR)</span><span class="en">Major errors caught</span></div>
    <div><b style="color:var(--mint)">{avg_score:.0f}/100</b><span class="ru">Средний балл «сырых» ответов ИИ</span><span class="en">Avg flawed model score</span></div>
  </div>

  <!-- RUBRIC + DISTRIBUTION CHART -->
  <div class="grid-2" style="margin-bottom:28px">
    <div class="panel">
      <div class="panel-head"><span class="mono">100-POINT EVALUATION RUBRIC</span><span class="status">STANDARDIZED</span></div>
      <ul class="small" style="margin:12px 0 0;padding-left:18px;line-height:1.65">
        <li><b>30 pts — Arithmetic &amp; Calculations:</b> exact formulas, units, decimals, denominators.</li>
        <li><b>25 pts — Financial Logic:</b> Fees vs Revenue, EV vs MCap, stock vs flow, dilution.</li>
        <li><b>20 pts — Primary Sources &amp; Provenance:</b> RPC / SEC vs aggregator-only labeling.</li>
        <li><b>15 pts — Assumptions &amp; Risks:</b> unlocks, cycles, invalidation triggers, no guarantees.</li>
        <li><b>10 pts — Clarity &amp; Instruction Following:</b> Claim → Evidence → Error → Correction → Impact.</li>
      </ul>
    </div>
    <div class="panel">
      <div class="panel-head"><span class="mono">ERROR SEVERITY DISTRIBUTION</span><span class="status">50 / 50 CASES</span></div>
      <div style="margin-top:12px">{chart_svg}</div>
    </div>
  </div>

  <!-- CATEGORY SUMMARY TABLE -->
  <section style="margin-bottom:28px">
    <h2 class="ru">1. Структура бенчмарка (5 категорий × 10 заданий)</h2>
    <h2 class="en">1. Benchmark Structure (5 Domains × 10 Cases)</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th><span class="ru">Категория</span><span class="en">Domain</span></th>
          <th><span class="ru">Заданий</span><span class="en">Cases</span></th>
          <th><span class="ru">Типовые ошибки ИИ, которые ловятся</span><span class="en">Core LLM Failure Modes Tested</span></th>
        </tr></thead>
        <tbody>
          <tr><td><b>DeFi Economics Evaluation</b></td><td class="mono">10</td><td><span class="ru">Подмена Fees/Revenue, TVL = выручка, обещание доходности от buyback, двойной счёт выкупа и сжигания</span><span class="en">Fees vs Revenue confusion, TVL as revenue, guaranteed buyback yields, double-counting buyback+burn</span></td></tr>
          <tr><td><b>Tokenomics &amp; Valuation Evaluation</b></td><td class="mono">10</td><td><span class="ru">Игнорирование FDV, ошибки формулы размытия, условные выкупы на паузе (LDO), эмиссия > выплат (CRV)</span><span class="en">Ignoring FDV overhang, dilution math errors, idle buyback triggers (LDO), emission-offset traps (CRV)</span></td></tr>
          <tr><td><b>On-chain Data Verification</b></td><td class="mono">10</td><td><span class="ru">Ложный «verified» на агрегаторе, расхождение RPC vs CoinGecko (VVV), decimals 6 vs 18, SQL JOIN-дубликаты, NULL-as-zero</span><span class="en">False 'verified' on aggregators, RPC vs CoinGecko gaps, decimals errors, SQL JOIN explosions, NULL-as-zero</span></td></tr>
          <tr><td><b>Financial Statement Analysis</b></td><td class="mono">10</td><td><span class="ru">Пропуск SBC в Clean FCF, NULL-долг в XBRL (NVO), смешение EV и MCap, налоговый щит WACC, g ≥ WACC</span><span class="en">Omitting SBC in Clean FCF, missing XBRL debt (NVO), EV vs MCap mismatch, WACC tax shield, g ≥ WACC</span></td></tr>
          <tr><td><b>Investment Reasoning Evaluation</b></td><td class="mono">10</td><td><span class="ru">Покупка только по страху против оттока ETF, халвинг вместо тезиса, обрезка графиков, необъявленные сплиты</span><span class="en">Buying fear against outflows, halving ≠ thesis, chart truncation bias, unadjusted splits, 365 vs 252 vol</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <!-- INTERACTIVE 50 CASES EXPLORER -->
  <section style="margin-bottom:44px">
    <h2 class="ru">2. Все 50 заданий (нажмите на любой кейс, чтобы открыть разбор)</h2>
    <h2 class="en">2. All 50 Benchmark Cases (Click Any Case to Expand)</h2>
    <div class="eval-tabs">
      <button class="eval-tab active" data-f="all" onclick="setCat('all')">All (50)</button>
      <button class="eval-tab" data-f="defi" onclick="setCat('defi')">DeFi Economics (10)</button>
      <button class="eval-tab" data-f="tok" onclick="setCat('tok')">Tokenomics &amp; Valuation (10)</button>
      <button class="eval-tab" data-f="onchain" onclick="setCat('onchain')">On-chain Verification (10)</button>
      <button class="eval-tab" data-f="fsa" onclick="setCat('fsa')">Financial Statements (10)</button>
      <button class="eval-tab" data-f="reason" onclick="setCat('reason')">Investment Reasoning (10)</button>
      <button class="eval-tab" data-f="CRITICAL" onclick="setCat('CRITICAL')">🔴 CRITICAL only ({crit_n})</button>
    </div>
    <div id="casesList">
      {''.join(cards)}
    </div>
  </section>

</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Самостоятельный демонстрационный проект AI Evaluation. Не является коммерческим опытом обучения моделей или инвестрекомендацией.</span><span class="en">© 2026 Marina Rebeeva. Self-initiated AI Evaluation demonstration benchmark. Not commercial model-training experience or investment advice.</span></p>
    <div class="links"><a href="index.html">Home</a><a href="services.html">Services</a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
<script>
function setCat(f) {{
  document.querySelectorAll('.eval-tab').forEach(b => b.classList.toggle('active', b.dataset.f === f));
  document.querySelectorAll('.eval-card').forEach(c => {{
    const show = (f === 'all') || (f === 'CRITICAL' && c.dataset.sev === 'CRITICAL') || (c.dataset.cat === f);
    c.style.display = show ? 'block' : 'none';
  }});
}}
</script>
</body>
</html>
"""
    OUT.write_text(page, encoding="utf-8")
    print(f"OK: Generated {OUT} ({len(CASES)} cases, CRITICAL={crit_n}, MAJOR={maj_n}, avg_score={avg_score:.1f})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
