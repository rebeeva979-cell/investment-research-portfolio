#!/usr/bin/env python3
"""Unit tests for Phase 5 VC_INTELLIGENCE database (10 tables)."""
from __future__ import annotations

import csv
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VC_DIR = ROOT / "15_VC_INTELLIGENCE"


def load_rows(name: str) -> list[dict]:
    with (VC_DIR / name).open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


class TestVcIntelligence(unittest.TestCase):
    def test_all_ten_tables_exist(self) -> None:
        expected = [
            "FUNDS.csv", "FUND_PEOPLE.csv", "FUND_THESES.csv", "FUND_INVESTMENTS.csv",
            "SECTOR_SIGNALS.csv", "EMERGING_COMPANIES.csv", "THESIS_BACKTEST.csv",
            "RESEARCH_CONTACTS.csv", "CAREER_OPPORTUNITIES.csv", "OUTREACH_TRACKER.csv",
        ]
        for name in expected:
            self.assertTrue((VC_DIR / name).exists(), f"Missing {name}")

    def test_minimum_counts_per_tz(self) -> None:
        self.assertEqual(len(load_rows("FUNDS.csv")), 10)
        self.assertGreaterEqual(len(load_rows("FUND_INVESTMENTS.csv")), 30)
        self.assertGreaterEqual(len(load_rows("FUND_THESES.csv")), 20)
        self.assertEqual(len(load_rows("EMERGING_COMPANIES.csv")), 20)

    def test_anti_survivorship_bias_failures_included(self) -> None:
        invs = load_rows("FUND_INVESTMENTS.csv")
        failures = [r for r in invs if "FAILURE" in r["outcome_status"] or "MARKDOWN" in r["outcome_status"]]
        self.assertGreaterEqual(len(failures), 4)


if __name__ == "__main__":
    unittest.main()
