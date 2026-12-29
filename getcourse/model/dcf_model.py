"""Illustrative normalized FCFF DCF for GetCourse FY2025.

Run from getcourse/ directory: python3 model/dcf_model.py
Outputs model/dcf_scenarios.csv. Uses only Python standard library.
This model estimates EV only; it does not calculate equity value.
"""
import csv
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path(__file__).with_name("dcf_scenarios.csv")
BASE_REVENUE = 6290.875  # RUB million, FY2025 standalone
TAX = 0.25
YEARS = 5
SCENARIOS = {
    "Bear": {"growth": 0.00, "ebit_margin": 0.28, "reinvestment": 0.30, "wacc": 0.24, "terminal_growth": 0.02},
    "Base": {"growth": 0.05, "ebit_margin": 0.31, "reinvestment": 0.20, "wacc": 0.21, "terminal_growth": 0.03},
    "Bull": {"growth": 0.08, "ebit_margin": 0.33, "reinvestment": 0.15, "wacc": 0.18, "terminal_growth": 0.04},
}

rows = []
for scenario, p in SCENARIOS.items():
    revenue = BASE_REVENUE
    pv_fcff = 0.0
    fcff_year5 = 0.0
    for year in range(1, YEARS + 1):
        revenue *= 1 + p["growth"]
        ebit = revenue * p["ebit_margin"]
        nopat = ebit * (1 - TAX)
        fcff = nopat * (1 - p["reinvestment"])
        pv = fcff / ((1 + p["wacc"]) ** year)
        pv_fcff += pv
        if year == YEARS:
            fcff_year5 = fcff
        rows.append({
            "scenario": scenario, "year": year, "revenue_RUB_m": round(revenue, 3),
            "EBIT_RUB_m": round(ebit, 3), "NOPAT_RUB_m": round(nopat, 3),
            "FCFF_RUB_m": round(fcff, 3), "PV_FCFF_RUB_m": round(pv, 3),
            "WACC": p["wacc"], "terminal_growth": p["terminal_growth"],
        })
    terminal_value = fcff_year5 * (1 + p["terminal_growth"]) / (p["wacc"] - p["terminal_growth"])
    pv_terminal = terminal_value / ((1 + p["wacc"]) ** YEARS)
    ev = pv_fcff + pv_terminal
    rows.append({
        "scenario": scenario, "year": "EV", "revenue_RUB_m": "", "EBIT_RUB_m": "",
        "NOPAT_RUB_m": "", "FCFF_RUB_m": round(fcff_year5, 3),
        "PV_FCFF_RUB_m": round(pv_fcff, 3), "WACC": p["wacc"],
        "terminal_growth": p["terminal_growth"], "PV_terminal_RUB_m": round(pv_terminal, 3),
        "EV_RUB_m": round(ev, 3), "EV_RUB_bn": round(ev / 1000, 3),
    })

fields = sorted({key for row in rows for key in row})
with OUTPUT.open("w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)

for scenario in SCENARIOS:
    result = next(r for r in rows if r["scenario"] == scenario and r["year"] == "EV")
    print(f"{scenario}: EV RUB {result['EV_RUB_bn']}bn")
print(f"Wrote {OUTPUT}")
