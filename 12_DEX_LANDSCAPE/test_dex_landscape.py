#!/usr/bin/env python3
"""Unit tests for 12-protocol DEX Investment Landscape & DEX/CEX Ratio."""
from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEX_DIR = ROOT / "12_DEX_LANDSCAPE"


class TestDexLandscape(unittest.TestCase):
    def test_twelve_unique_protocols(self) -> None:
        rows = list(csv.DictReader((DEX_DIR / "DEX_LANDSCAPE_DATA_2026-11-30.csv").open(encoding="utf-8")))
        self.assertEqual(len(rows), 12)
        tickers = [r["ticker"] for r in rows]
        self.assertEqual(len(tickers), len(set(tickers)))

    def test_no_double_counting_aggregators_in_underlying_share(self) -> None:
        rows = list(csv.DictReader((DEX_DIR / "DEX_LANDSCAPE_DATA_2026-11-30.csv").open(encoding="utf-8")))
        underlying_share = sum(
            float(r["market_share_30d_pct"])
            for r in rows
            if r["is_aggregator"] == "False" and r["share_basis"] == "Underlying Spot AMM"
        )
        self.assertGreater(underlying_share, 40.0)
        self.assertLessEqual(underlying_share, 100.0)
        for r in rows:
            if r["is_aggregator"] == "True":
                self.assertIn("non-additive", r["share_basis"])

    def test_dex_cex_ratio_in_bounds(self) -> None:
        snap = json.loads((DEX_DIR / "raw" / "dex_landscape_snapshot_2026-11-30.json").read_text(encoding="utf-8"))
        ratio = snap["tam"]["dex_share_of_spot_30d_avg_pct"]
        self.assertGreater(ratio, 5.0)
        self.assertLess(ratio, 50.0)


if __name__ == "__main__":
    unittest.main()
