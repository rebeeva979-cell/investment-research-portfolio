#!/usr/bin/env python3
"""Arithmetic and sync checks for the ZRX / 0x research package (28 Dec 2026)."""
import csv
import unittest
from pathlib import Path

ZRX_DIR = Path(__file__).resolve().parent
DOCS_DATA = ZRX_DIR.parent / "docs" / "data"
PRICE = 0.061
CIRC = 848_396_563
MAX = 1_000_000_000


class TestZrxScenarioModel(unittest.TestCase):
    def setUp(self) -> None:
        with (ZRX_DIR / "scenario_model.csv").open(encoding="utf-8") as f:
            self.rows = list(csv.DictReader(f))

    def test_scenario_arithmetic(self) -> None:
        self.assertEqual([int(r["multiple"]) for r in self.rows], [1, 2, 5, 10])
        for r in self.rows:
            m = int(r["multiple"])
            self.assertAlmostEqual(float(r["implied_price_usd"]), PRICE * m, places=6)
            self.assertEqual(int(r["circulating_supply_zrx"]), CIRC)
            self.assertEqual(int(r["max_supply_zrx"]), MAX)
            self.assertAlmostEqual(float(r["circulating_market_cap_usd"]), PRICE * m * CIRC, delta=0.01)
            self.assertAlmostEqual(float(r["fdv_usd"]), PRICE * m * MAX, delta=0.01)

    def test_circulating_share(self) -> None:
        self.assertAlmostEqual(CIRC / MAX * 100, 84.84, places=2)

    def test_docs_sync(self) -> None:
        self.assertEqual(
            (ZRX_DIR / "scenario_model.csv").read_text(encoding="utf-8"),
            (DOCS_DATA / "zrx_scenario_model.csv").read_text(encoding="utf-8"),
        )
        self.assertEqual(
            (ZRX_DIR / "investment_memo.md").read_text(encoding="utf-8"),
            (DOCS_DATA / "ZRX_Investment_Memo_2026-12-28.md").read_text(encoding="utf-8"),
        )
        memo = (ZRX_DIR / "investment_memo.md").read_text(encoding="utf-8")
        self.assertIn("$258.76M", memo)
        self.assertNotIn("$258.26M", memo)


if __name__ == "__main__":
    unittest.main()
