#!/usr/bin/env python3
"""Unit tests for Phase 4: Stablecoins & Payments Investment Landscape."""
from __future__ import annotations

import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STB_DIR = ROOT / "13_STABLECOINS_PAYMENTS"


class TestStablecoinsLandscape(unittest.TestCase):
    def test_supply_shares_and_duopoly(self) -> None:
        with (STB_DIR / "STABLECOINS_SUPPLY_2026-11-30.csv").open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        self.assertGreaterEqual(len(rows), 10)
        by_sym = {r["symbol"]: float(r["share_pct"]) for r in rows}
        self.assertIn("USDT", by_sym)
        self.assertIn("USDC", by_sym)
        self.assertGreater(by_sym["USDT"] + by_sym["USDC"], 75.0)
        self.assertLessEqual(sum(float(r["share_pct"]) for r in rows), 100.5)

    def test_chains_cover_ethereum_tron_solana_base(self) -> None:
        with (STB_DIR / "STABLECOIN_CHAINS_2026-11-30.csv").open(encoding="utf-8") as fh:
            rows = list(csv.DictReader(fh))
        chains = {r["chain"]: float(r["stablecoin_mcap_b"]) for r in rows}
        for req in ("Ethereum", "Tron", "Solana", "Base"):
            self.assertIn(req, chains)
            self.assertGreater(chains[req], 1.0)

    def test_snapshot_total_positive(self) -> None:
        snap = json.loads((STB_DIR / "raw" / "stablecoins_snapshot_2026-11-30.json").read_text(encoding="utf-8"))
        self.assertGreater(snap["total_stablecoin_mcap_b"], 200.0)


if __name__ == "__main__":
    unittest.main()
