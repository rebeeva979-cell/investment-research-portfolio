#!/usr/bin/env python3
"""Unit tests for ETHFI Valuation Model (Phase 3)."""
from __future__ import annotations

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ETHFI = ROOT / "04_ETHFI"


class TestEthfiValuation(unittest.TestCase):
    def test_scenario_probabilities_sum_to_one(self) -> None:
        rows = list(csv.DictReader((ETHFI / "ETHFI_SCENARIOS.csv").open(encoding="utf-8")))
        self.assertEqual(len(rows), 3)
        prob_sum = sum(float(r["probability"]) for r in rows)
        self.assertAlmostEqual(prob_sum, 1.0, places=6)

    def test_valuation_formulas(self) -> None:
        rows = list(csv.DictReader((ETHFI / "ETHFI_SCENARIOS.csv").open(encoding="utf-8")))
        for r in rows:
            rev0 = float(r["rev_base_usd"])
            g = float(r["rev_cagr_3y"])
            acc = float(r["value_accrual_pct_rev"])
            mult = float(r["valuation_multiple_x"])
            sup = float(r["supply_y3_ethfi"])
            rev3 = rev0 * ((1.0 + g) ** 3)
            self.assertAlmostEqual(float(r["rev_y3_usd"]), rev3, delta=5.0)
            acc3 = rev3 * acc
            self.assertAlmostEqual(float(r["value_accrual_y3_usd"]), acc3, delta=5.0)
            p3 = (acc3 * mult) / sup
            self.assertAlmostEqual(float(r["implied_price_y3_usd"]), p3, places=3)

    def test_supply_forecast_monotonic_and_reconciled(self) -> None:
        rows = list(csv.DictReader((ETHFI / "ETHFI_SUPPLY_FORECAST.csv").open(encoding="utf-8")))
        self.assertEqual([int(r["year"]) for r in rows], [2026, 2027, 2028, 2029])
        for r in rows:
            total = int(r["onchain_total_supply_ethfi"])
            burn = int(r["burned_cumulative_ethfi"])
            self.assertEqual(total + burn, 1_000_000_000)

    def test_workbook_exists(self) -> None:
        self.assertTrue((ETHFI / "ETHFI_VALUATION_MODEL.xlsx").exists())


if __name__ == "__main__":
    unittest.main()
