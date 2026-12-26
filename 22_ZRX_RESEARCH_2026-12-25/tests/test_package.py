import sys
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from validate_package import validate

class PackageTests(unittest.TestCase):
    def test_package_structure_and_counts(self):
        result = validate()
        self.assertEqual(result["market_rows"], 4)
        self.assertEqual(result["scenarios"], 3)
        self.assertGreaterEqual(result["sources"], 6)

    def test_report_exists(self):
        self.assertTrue((ROOT / "ZRX_Token_Research_2026-12-25.md").exists())

if __name__ == "__main__":
    unittest.main()
