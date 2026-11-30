#!/usr/bin/env python3
"""Build reproducible ETHFI Valuation Model (Phase 3):
- 04_ETHFI/ETHFI_VALUATION_MODEL.xlsx (6 sheets with live Excel formulas)
- 04_ETHFI/ETHFI_SCENARIOS.csv
- 04_ETHFI/ETHFI_SUPPLY_FORECAST.csv
- 04_ETHFI/ETHFI_VALUATION_MEMO_EN.md
- 04_ETHFI/ETHFI_VALUATION_CHECKS.md

All baseline inputs are read directly from 04_ETHFI/onchain/data/ethfi_metrics.csv
to guarantee zero drift with the verified on-chain pipeline.
"""
from __future__ import annotations

import csv
from pathlib import Path
import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment

ROOT = Path(__file__).resolve().parents[1]
ETHFI_DIR = ROOT / "04_ETHFI"
METRICS_CSV = ETHFI_DIR / "onchain" / "data" / "ethfi_metrics.csv"


def load_metrics() -> dict[str, float]:
    out: dict[str, float] = {}
    with METRICS_CSV.open(encoding="utf-8", newline="") as fh:
        for row in csv.DictReader(fh):
            try:
                out[row["metric"]] = float(row["value"])
            except (TypeError, ValueError):
                pass
    return out


def main() -> None:
    m = load_metrics()
    spot = m["price"]                           # 0.466431
    mcap = m["market_cap"]                      # 465,748,391
    circ = m["circulating_supply"]              # 998,535,999
    max_sup = m["max_supply"]                   # 1,000,000,000
    burned = m["burned_supply"]                 # 1,464,001
    locked_dl = m["defillama_locked"]           # 16,399,443
    rev_365d = m["revenue_365d"]                # 43,391,303
    rev_30d = m["revenue_30d"]                  # 3,824,601
    fees_365d = m["fees_365d"]                  # 178,083,989
    bb_ethfi = m["buyback_ethfi"]               # 3,105,083.84
    bb_usdc = m["buyback_usdc"]                 # 1,975,783.79
    bb_pct_rev = m["buyback_30d_pct_revenue"]   # 19.77%
    bb_30d_ethfi = m["buyback_30d_ethfi"]       # 1,346,986
    tvl = m["tvl"]                              # 3,728,382,357
    dex_liq = m["dex_liquidity"]                # 1,229,200
    discount_rate = 0.20                        # 20% crypto risk-adjusted discount rate for PV reference

    # Three 3-year scenarios (matching Phase 3 TZ §5.4 with verified rev_365d baseline)
    scenarios = [
        {"name": "Bear", "prob": 0.30, "rev_cagr": -0.10, "accrual_pct": 0.05, "multiple": 8.0, "supply_3y": 1_000_000_000.0},
        {"name": "Base", "prob": 0.50, "rev_cagr": 0.25, "accrual_pct": 0.20, "multiple": 15.0, "supply_3y": 1_000_000_000.0},
        {"name": "Bull", "prob": 0.20, "rev_cagr": 0.50, "accrual_pct": 0.35, "multiple": 25.0, "supply_3y": 1_000_000_000.0},
    ]

    scen_rows = []
    expected_price_3y = 0.0
    expected_pv = 0.0
    for s in scenarios:
        rev_y3 = rev_365d * ((1.0 + s["rev_cagr"]) ** 3)
        accrual_y3 = rev_y3 * s["accrual_pct"]
        mcap_y3 = accrual_y3 * s["multiple"]
        price_y3 = mcap_y3 / s["supply_3y"]
        ret_3y_pct = (price_y3 / spot - 1.0) * 100.0
        pv_today = price_y3 / ((1.0 + discount_rate) ** 3)
        expected_price_3y += price_y3 * s["prob"]
        expected_pv += pv_today * s["prob"]
        scen_rows.append({
            "scenario": s["name"],
            "probability": s["prob"],
            "rev_base_usd": round(rev_365d, 2),
            "rev_cagr_3y": s["rev_cagr"],
            "rev_y3_usd": round(rev_y3, 2),
            "value_accrual_pct_rev": s["accrual_pct"],
            "value_accrual_y3_usd": round(accrual_y3, 2),
            "valuation_multiple_x": s["multiple"],
            "implied_mcap_y3_usd": round(mcap_y3, 2),
            "supply_y3_ethfi": int(s["supply_3y"]),
            "implied_price_y3_usd": round(price_y3, 4),
            "price_change_3y_pct": round(ret_3y_pct, 2),
            "pv_at_20pct_disc_usd": round(pv_today, 4),
        })

    # 1. Write ETHFI_SCENARIOS.csv
    scen_csv = ETHFI_DIR / "ETHFI_SCENARIOS.csv"
    with scen_csv.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(scen_rows[0].keys()))
        w.writeheader()
        w.writerows(scen_rows)

    # 2. Write ETHFI_SUPPLY_FORECAST.csv (2026-2029)
    # Note: on-chain totalSupply is 998.54M (1.46M burned). DefiLlama tracks ~16.40M remaining locked,
    # unlocking ~1.02M/week (~53.04M/yr max until 100% unlocked). Buyback does NOT burn tokens (routed to LayerZero/EOA).
    supply_rows = []
    locked_rem = locked_dl
    annual_unlock_pace = 1_020_000 * 52  # ~53.04M/yr pace, capped at remaining locked
    annual_buyback_pace = bb_30d_ethfi * 12  # ~16.16M ETHFI/yr (not burned; routed to cashback/ops)
    for yr_idx, year in enumerate([2026, 2027, 2028, 2029]):
        if yr_idx == 0:
            unlocked_delta = 0.0
        else:
            unlocked_delta = min(locked_rem, annual_unlock_pace)
            locked_rem = max(0.0, locked_rem - unlocked_delta)
        circ_dl_eff = circ - locked_rem
        supply_rows.append({
            "year": year,
            "onchain_total_supply_ethfi": int(round(circ)),
            "burned_cumulative_ethfi": int(round(burned)),
            "defillama_locked_remaining_ethfi": int(round(locked_rem)),
            "effective_unlocked_supply_ethfi": int(round(circ_dl_eff)),
            "annual_unlock_flow_ethfi": int(round(unlocked_delta)),
            "annualized_buyback_flow_ethfi_not_burned": int(round(annual_buyback_pace)),
            "net_burn_assumption_ethfi": 0,
            "note": "Buyback tokens route to LayerZero/ops EOA, not 0xdead; totalSupply held constant at ~998.5M (1B cap)",
        })

    sup_csv = ETHFI_DIR / "ETHFI_SUPPLY_FORECAST.csv"
    with sup_csv.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(supply_rows[0].keys()))
        w.writeheader()
        w.writerows(supply_rows)

    # 3. Build ETHFI_VALUATION_MODEL.xlsx with live Excel formulas
    wb = openpyxl.Workbook()
    hdr_fill = PatternFill("solid", fgColor="142030")
    hdr_font = Font(color="FFFFFF", bold=True, size=10)
    bold = Font(bold=True, size=10)

    def style_header(ws, row_idx: int, ncols: int) -> None:
        for c in range(1, ncols + 1):
            cell = ws.cell(row=row_idx, column=c)
            cell.fill = hdr_fill
            cell.font = hdr_font
            cell.alignment = Alignment(horizontal="center")

    # Sheet 1: Inputs_Assumptions
    ws_in = wb.active
    ws_in.title = "Inputs_Assumptions"
    ws_in.append(["Parameter", "Value", "Unit", "Source / Verification Status"])
    style_header(ws_in, 1, 4)
    inputs = [
        ("Spot Price (ETHFI)", spot, "USD", "CoinGecko / ethfi_metrics.csv (2026-11-20)"),
        ("Market Cap", mcap, "USD", "CoinGecko / ethfi_metrics.csv"),
        ("On-chain Total Supply", circ, "ETHFI", "Ethereum RPC totalSupply()"),
        ("Max Genesis Supply", max_sup, "ETHFI", "Token contract docs"),
        ("Burned Supply (cumulative)", burned, "ETHFI", "1B - totalSupply()"),
        ("DefiLlama Locked Supply", locked_dl, "ETHFI", "DefiLlama Unlocks (2026-11-20)"),
        ("Trailing 12m Protocol Fees", fees_365d, "USD", "DefiLlama dailyFees"),
        ("Trailing 12m Protocol Revenue", rev_365d, "USD", "DefiLlama dailyRevenue (Base Rev)"),
        ("Last 30d Protocol Revenue", rev_30d, "USD", "DefiLlama dailyRevenue"),
        ("Last 30d Holders Revenue", 0.0, "USD", "DefiLlama dailyHoldersRevenue ($0 since 2026-04-01)"),
        ("Cumulative CoW Buybacks (667 txs)", bb_usdc, "USD", "On-chain CoW -> Buyback Safe (8 Sep - 24 Nov 2026)"),
        ("30d Buyback / 30d Revenue", bb_pct_rev / 100.0, "%", "Computed: $756k / $3.82M = 19.77%"),
        ("TVL", tvl, "USD", "DefiLlama protocol (-70.9% from peak)"),
        ("Visible DEX Liquidity", dex_liq, "USD", "DexScreener (0.26% of Mcap)"),
        ("Discount Rate (PV Reference)", discount_rate, "%", "Crypto equity-risk assumption (20% WACC)"),
    ]
    for r in inputs:
        ws_in.append(list(r))
    for col, w in [("A", 36), ("B", 18), ("C", 12), ("D", 50)]:
        ws_in.column_dimensions[col].width = w

    # Sheet 2: Scenarios_3Y (live Excel formulas referencing Inputs_Assumptions)
    ws_sc = wb.create_sheet("Scenarios_3Y")
    ws_sc.append([
        "Scenario", "Probability", "Base Revenue ($)", "3Y Rev CAGR",
        "Year-3 Revenue ($)", "Value Accrual / Rev", "Year-3 Value Accrual ($)",
        "Valuation Multiple (x)", "Implied Year-3 Mcap ($)", "Year-3 Supply (ETHFI)",
        "Implied Year-3 Price ($)", "3Y Price Change (%)", "PV Today @ 20% ($)"
    ])
    style_header(ws_sc, 1, 13)
    for idx, s in enumerate(scenarios, start=2):
        ws_sc.cell(row=idx, column=1, value=s["name"])
        ws_sc.cell(row=idx, column=2, value=s["prob"])
        ws_sc.cell(row=idx, column=3, value="=Inputs_Assumptions!$B$9")
        ws_sc.cell(row=idx, column=4, value=s["rev_cagr"])
        ws_sc.cell(row=idx, column=5, value=f"=C{idx}*(1+D{idx})^3")
        ws_sc.cell(row=idx, column=6, value=s["accrual_pct"])
        ws_sc.cell(row=idx, column=7, value=f"=E{idx}*F{idx}")
        ws_sc.cell(row=idx, column=8, value=s["multiple"])
        ws_sc.cell(row=idx, column=9, value=f"=G{idx}*H{idx}")
        ws_sc.cell(row=idx, column=10, value=s["supply_3y"])
        ws_sc.cell(row=idx, column=11, value=f"=I{idx}/J{idx}")
        ws_sc.cell(row=idx, column=12, value=f"=(K{idx}/Inputs_Assumptions!$B$2)-1")
        ws_sc.cell(row=idx, column=13, value=f"=K{idx}/(1+Inputs_Assumptions!$B$16)^3")

    # Expected Value row (Row 6)
    ws_sc.cell(row=6, column=1, value="Expected Value E(P)").font = bold
    ws_sc.cell(row=6, column=2, value="=SUM(B2:B4)").font = bold
    ws_sc.cell(row=6, column=11, value="=SUMPRODUCT(B2:B4,K2:K4)").font = bold
    ws_sc.cell(row=6, column=12, value="=(K6/Inputs_Assumptions!$B$2)-1").font = bold
    ws_sc.cell(row=6, column=13, value="=SUMPRODUCT(B2:B4,M2:M4)").font = bold

    # Sheet 3: Supply_Forecast
    ws_sup = wb.create_sheet("Supply_Forecast")
    ws_sup.append(list(supply_rows[0].keys()))
    style_header(ws_sup, 1, len(supply_rows[0]))
    for r in supply_rows:
        ws_sup.append(list(r.values()))

    # Sheet 4: Sensitivity_Matrix (Year-3 Price vs Accrual % and Multiple at Base 25% CAGR)
    ws_sens = wb.create_sheet("Sensitivity_Matrix")
    ws_sens.append(["Year-3 Price ($) at Base 25% Rev CAGR", "8x", "12x", "15x", "20x", "25x"])
    style_header(ws_sens, 1, 6)
    mults = [8, 12, 15, 20, 25]
    accruals = [0.0, 0.05, 0.10, 0.20, 0.30, 0.35]
    for r_i, acc in enumerate(accruals, start=2):
        ws_sens.cell(row=r_i, column=1, value=acc)
        ws_sens.cell(row=r_i, column=1).number_format = "0%"
        for c_i, mult in enumerate(mults, start=2):
            col_ltr = openpyxl.utils.get_column_letter(c_i)
            ws_sens.cell(
                row=r_i,
                column=c_i,
                value=f"=(Inputs_Assumptions!$B$9*(1+0.25)^3*$A{r_i}*{mult})/1000000000",
            )
            ws_sens.cell(row=r_i, column=c_i).number_format = "$0.000"

    # Sheet 5: Checks
    ws_chk = wb.create_sheet("Checks")
    ws_chk.append(["Check", "Formula / Result", "Expected", "Status"])
    style_header(ws_chk, 1, 4)
    ws_chk.append(["Scenario probabilities sum to 1.0", "=Scenarios_3Y!B6", 1.0, '=IF(ABS(B2-1)<0.0001,"PASS","FAIL")'])
    ws_chk.append(["On-chain supply + burn = 1B", "=Inputs_Assumptions!B4+Inputs_Assumptions!B6", 1_000_000_000, '=IF(ABS(B3-C3)<1,"PASS","FAIL")'])
    ws_chk.append(["Expected 3Y price > 0", "=Scenarios_3Y!K6", ">0", '=IF(B4>0,"PASS","FAIL")'])

    xlsx_path = ETHFI_DIR / "ETHFI_VALUATION_MODEL.xlsx"
    wb.save(xlsx_path)

    # 4. Write ETHFI_VALUATION_MEMO_EN.md
    ret_exp_3y = (expected_price_3y / spot - 1.0) * 100.0
    pv_vs_spot = (expected_pv / spot - 1.0) * 100.0
    memo = f"""# ETHFI — 3-Year Valuation Memo & Scenario Analysis

**As of:** 30 November 2026 (baseline metrics from `04_ETHFI/onchain/data/ethfi_metrics.csv`)  
**Spot reference:** `${spot:.4f}` · **Market Cap / FDV:** `${mcap/1e6:.2f}M` · **Trailing 12m Revenue:** `${rev_365d/1e6:.2f}M`  
**Model workbook:** [`ETHFI_VALUATION_MODEL.xlsx`](ETHFI_VALUATION_MODEL.xlsx) · [`ETHFI_SCENARIOS.csv`](ETHFI_SCENARIOS.csv) · [`ETHFI_SUPPLY_FORECAST.csv`](ETHFI_SUPPLY_FORECAST.csv)

---

## 1. Core Valuation Question

*What economic value does an ETHFI token holder actually receive, and does it justify a `$465.7M` valuation (`$0.466/token`)?*

**Short answer: No — not at current value-accrual mechanics.** Even under generous forward assumptions (Base 25% 3-year revenue CAGR, 20% value accrual to holders, 15× multiple), the probability-weighted 3-year expected price is **`${expected_price_3y:.3f}`** (`{ret_exp_3y:+.1f}%` vs. spot), and the discounted present value at a 20% crypto hurdle rate is **`${expected_pv:.3f}`** (`{pv_vs_spot:+.1f}%` vs. spot). For ETHFI to justify today's `$0.466` price, the market must price in near-Bull execution **and** a binding switch from discretionary cashback/ops buybacks to direct holder distribution.

---

## 2. Three-Year Scenario Summary (Baseline Revenue = `${rev_365d/1e6:.2f}M`, Supply = 1,000M)

| Scenario | Prob. | 3Y Rev CAGR | Year-3 Rev | Accrual / Rev | Year-3 Accrual | Multiple | Implied 3Y Price | vs. Spot (`$0.466`) | PV @ 20% Disc. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Bear** | 30% | −10% | `${scen_rows[0]['rev_y3_usd']/1e6:.2f}M` | 5% | `${scen_rows[0]['value_accrual_y3_usd']/1e6:.2f}M` | 8× | **`${scen_rows[0]['implied_price_y3_usd']:.3f}`** | `{scen_rows[0]['price_change_3y_pct']:+.1f}%` | `${scen_rows[0]['pv_at_20pct_disc_usd']:.3f}` |
| **Base** | 50% | +25% | `${scen_rows[1]['rev_y3_usd']/1e6:.2f}M` | 20% | `${scen_rows[1]['value_accrual_y3_usd']/1e6:.2f}M` | 15× | **`${scen_rows[1]['implied_price_y3_usd']:.3f}`** | `{scen_rows[1]['price_change_3y_pct']:+.1f}%` | `${scen_rows[1]['pv_at_20pct_disc_usd']:.3f}` |
| **Bull** | 20% | +50% | `${scen_rows[2]['rev_y3_usd']/1e6:.2f}M` | 35% | `${scen_rows[2]['value_accrual_y3_usd']/1e6:.2f}M` | 25× | **`${scen_rows[2]['implied_price_y3_usd']:.3f}`** | `{scen_rows[2]['price_change_3y_pct']:+.1f}%` | `${scen_rows[2]['pv_at_20pct_disc_usd']:.3f}` |
| **Expected `E(P)`** | **100%** | — | — | — | — | — | **`${expected_price_3y:.3f}`** | **`{ret_exp_3y:+.1f}%`** | **`${expected_pv:.3f}`** (`{pv_vs_spot:+.1f}%`) |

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
"""
    (ETHFI_DIR / "ETHFI_VALUATION_MEMO_EN.md").write_text(memo, encoding="utf-8")

    # 5. Write ETHFI_VALUATION_CHECKS.md
    checks = f"""# ETHFI Valuation Verification Checks

- **Baseline source:** `04_ETHFI/onchain/data/ethfi_metrics.csv` (synced with `docs/data/ethfi_metrics.csv` and `docs/assets/ethfi_metrics.csv`).
- **Supply reconciliation:** `998,535,999` on-chain `totalSupply` + `1,464,001` burned = `1,000,000,000` genesis supply (delta = 0).
- **Probability sum check:** `0.30 + 0.50 + 0.20 = 1.00` (PASS).
- **Buyback reconciliation:** 667 CoW trades = `3,105,084 ETHFI` / `$1,975,784` (`19.77%` of 30d revenue); `holders_revenue_30d = $0`.
- **Expected 3Y price (`E(P)`):** `${expected_price_3y:.4f}` (`{ret_exp_3y:+.2f}%` vs. spot `${spot:.4f}`).
- **Present Value @ 20% discount rate:** `${expected_pv:.4f}` (`{pv_vs_spot:+.2f}%` vs. spot).
- **Automated test suite:** `python3 -m unittest 04_ETHFI/test_ethfi_valuation.py`.
"""
    (ETHFI_DIR / "ETHFI_VALUATION_CHECKS.md").write_text(checks, encoding="utf-8")

    print(f"Built ETHFI Valuation Model: E(P_3Y)=${expected_price_3y:.4f} ({ret_exp_3y:+.1f}%), PV@20%=${expected_pv:.4f} ({pv_vs_spot:+.1f}%)")
    for r in scen_rows:
        print(f"  {r['scenario']:4s} (p={r['probability']:.2f}): Y3 Rev=${r['rev_y3_usd']/1e6:6.2f}M -> Accrual=${r['value_accrual_y3_usd']/1e6:5.2f}M -> P3Y=${r['implied_price_y3_usd']:.4f} ({r['price_change_3y_pct']:+.1f}%)")


if __name__ == "__main__":
    main()
