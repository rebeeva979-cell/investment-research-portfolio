#!/usr/bin/env python3
"""Unit verification suite for GetCourse FY2025 research & FCFF DCF model."""
import csv
import unittest
from pathlib import Path

GC_DIR = Path(__file__).resolve().parent
DOCS_DATA = GC_DIR.parent / "docs" / "data"


class TestGetCourseResearch(unittest.TestCase):
    def test_financials_reconciliation(self) -> None:
        with (GC_DIR / "data" / "financials_2025.csv").open(encoding="utf-8") as f:
            rows = {(r["entity"], r["metric"]): r for r in csv.DictReader(f)}

        rev = float(rows[("Sistema GetCourse", "revenue")]["2025_RUB_m"])
        cogs = float(rows[("Sistema GetCourse", "cost_of_sales")]["2025_RUB_m"])
        gp = float(rows[("Sistema GetCourse", "gross_profit")]["2025_RUB_m"])
        sell = float(rows[("Sistema GetCourse", "selling_expenses")]["2025_RUB_m"])
        adm = float(rows[("Sistema GetCourse", "administrative_expenses")]["2025_RUB_m"])
        ebit = float(rows[("Sistema GetCourse", "profit_from_sales_EBIT_proxy")]["2025_RUB_m"])
        contrib = float(rows[("Sistema GetCourse", "subsidiary_property_contribution_expense")]["2025_RUB_m"])
        cash_contrib = float(rows[("Sistema GetCourse", "cash_contribution_to_subsidiary")]["2025_RUB_m"])

        self.assertAlmostEqual(rev - cogs, gp, places=3)
        self.assertAlmostEqual(gp - sell - adm, ebit, places=3)
        self.assertAlmostEqual(contrib - cash_contrib, 2122.838, places=3)

    def test_dcf_scenarios_csv(self) -> None:
        with (GC_DIR / "model" / "dcf_scenarios.csv").open(encoding="utf-8") as f:
            ev_rows = {r["scenario"]: r for r in csv.DictReader(f) if r["year"] == "EV"}

        self.assertAlmostEqual(float(ev_rows["Bear"]["EV_RUB_bn"]), 4.001, places=3)
        self.assertAlmostEqual(float(ev_rows["Base"]["EV_RUB_bn"]), 7.195, places=3)
        self.assertAlmostEqual(float(ev_rows["Bull"]["EV_RUB_bn"]), 11.428, places=3)

    def test_docs_data_sync(self) -> None:
        self.assertEqual(
            (GC_DIR / "data" / "financials_2025.csv").read_text(encoding="utf-8"),
            (DOCS_DATA / "getcourse_financials_2025.csv").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            (GC_DIR / "model" / "dcf_scenarios.csv").read_text(encoding="utf-8"),
            (DOCS_DATA / "getcourse_dcf_scenarios.csv").read_text(encoding="utf-8"),
        )


if __name__ == "__main__":
    unittest.main()
