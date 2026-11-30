# UNI dashboard verification — 27 November 2026

**Verdict: BLOCKED for investment publication; PASS WITH NOTES as a research prototype.**

## Findings

1. The Ethereum token address matches the [official Uniswap developer documentation](https://developers.uniswap.org/docs/ecosystem/governance/uni).
2. RPC total supply is **1.0B UNI**, while CoinGecko reports **885.36M total** and **607.10M circulating**. The dashboard must keep total, circulating and burned/locked scopes separate; it must not silently choose one denominator.
3. Blockscout reports **432,155 holders**. The calculated top-10 share is **85.53%**, but this is gross concentration and may include treasury, bridge and protocol contracts; it is not a free-float estimate.
4. DefiLlama reports **$68.92M fees** and **$8.29M revenue** over 30 days. Official Uniswap documentation describes fee-driven UNI burn and explicitly says holders do not have an individual pro-rata revenue claim; value accrual must therefore be modelled through burn/governance mechanics, not revenue divided by supply.
5. Status remains `WAIT` until the supply denominator, burn flow and governance controls are independently verified.

Claims are recorded in `UNI_CLAIMS_LEDGER.csv`.
