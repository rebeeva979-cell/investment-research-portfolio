# ETHFI — 3-Year Valuation Memo & Scenario Analysis

**As of:** 30 November 2026 (baseline metrics from `04_ETHFI/onchain/data/ethfi_metrics.csv`)  
**Spot reference:** `$0.4664` · **Market Cap / FDV:** `$465.75M` · **Trailing 12m Revenue:** `$43.39M`  
**Model workbook:** [`ETHFI_VALUATION_MODEL.xlsx`](ETHFI_VALUATION_MODEL.xlsx) · [`ETHFI_SCENARIOS.csv`](ETHFI_SCENARIOS.csv) · [`ETHFI_SUPPLY_FORECAST.csv`](ETHFI_SUPPLY_FORECAST.csv)

---

## 1. Core Valuation Question

*What economic value does an ETHFI token holder actually receive, and does it justify a `$465.7M` valuation (`$0.466/token`)?*

**Short answer: No — not at current value-accrual mechanics.** Even under generous forward assumptions (Base 25% 3-year revenue CAGR, 20% value accrual to holders, 15× multiple), the probability-weighted 3-year expected price is **`$0.387`** (`-17.0%` vs. spot), and the discounted present value at a 20% crypto hurdle rate is **`$0.224`** (`-52.0%` vs. spot). For ETHFI to justify today's `$0.466` price, the market must price in near-Bull execution **and** a binding switch from discretionary cashback/ops buybacks to direct holder distribution.

---

## 2. Three-Year Scenario Summary (Baseline Revenue = `$43.39M`, Supply = 1,000M)

| Scenario | Prob. | 3Y Rev CAGR | Year-3 Rev | Accrual / Rev | Year-3 Accrual | Multiple | Implied 3Y Price | vs. Spot (`$0.466`) | PV @ 20% Disc. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Bear** | 30% | −10% | `$31.63M` | 5% | `$1.58M` | 8× | **`$0.013`** | `-97.3%` | `$0.007` |
| **Base** | 50% | +25% | `$84.75M` | 20% | `$16.95M` | 15× | **`$0.254`** | `-45.5%` | `$0.147` |
| **Bull** | 20% | +50% | `$146.45M` | 35% | `$51.26M` | 25× | **`$1.281`** | `+174.7%` | `$0.742` |
| **Expected `E(P)`** | **100%** | — | — | — | — | — | **`$0.387`** | **`-17.0%`** | **`$0.224`** (`-52.0%`) |

*Formula:* `E(P) = P_bear × 0.30 + P_base × 0.50 + P_bull × 0.20`. Note that `Implied 3Y Price` is a terminal Year-3 scenario price, not today's discounted fair value; `PV @ 20%` illustrates present value before interim cash flows.

---

## 3. Six Mandatory Due-Diligence Checks (TZ §5.5)

1. **Is the buyback mandatory or discretionary?** **Discretionary.** It is a governance/foundation policy (40/30/30 split), not a hard-coded immutable smart contract right.
2. **What happens to bought-back tokens?** **Not burned and not sent to sETHFI.** On-chain tracing of 667 CoW trades (`3.11M ETHFI / $1.98M`, 8 Sep – 24 Nov 2026) shows tokens route from Buyback Safe `0x43f4…408c` to an ops EOA and LayerZero (`LZMultiCall` → Optimism cashback leg).
3. **Do buybacks offset unlocks and emissions?** **No — only ~30.8%.** Last-30d buybacks (`1.347M ETHFI/mo`) cover less than one-third of continuous Core Contributor unlocks (`~1.02M ETHFI/week`, `~4.43M/mo`).
4. **How much revenue is organic vs. incentive-driven?** Staking/restaking fees (`$178.1M/yr` gross, `$43.4M/yr` protocol revenue) are real, but TVL has already compressed **−70.9% from peak** (`$12.79B` → `$3.73B`), proving yield-chasing capital leaves quickly when points/incentives fade.
5. **What happens if TVL and revenue fall further?** In the Bear case (−10% CAGR, 5% effective accrual, 8× multiple), implied 3Y value drops to **`$0.013/token`**, compounded by thin DEX depth (`$1.23M` total; ~38.8% slippage on a `$250k` sale).
6. **Can the team alter revenue distribution?** **Yes.** Holder revenue already dropped to `$0` after 1 April 2026 without breaking any on-chain covenant.

---

## 4. Valuation Verdict & Invalidation Triggers

- **Verdict:** `WAIT` — current market cap (`$465.7M`) prices in a much stronger value-accrual regime than exists on-chain today (`$0` holder revenue).
- **Upgrade trigger:** On-chain verified sETHFI distributions or `0xdead` burns exceeding `$12M/yr` for 60+ consecutive days **and** TVL stabilization above `$4.5B`.
- **Invalidation / downgrade:** Buyback funding from Funding Safe halts for >30 days or TVL breaks below `$2.5B`.

*Disclaimer: Independent research and portfolio case study, not individual investment advice.*
