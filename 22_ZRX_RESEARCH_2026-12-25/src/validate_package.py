from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]

def read_csv(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def validate():
    claims = read_csv(ROOT / "data/claims_ledger.csv")
    sources = read_csv(ROOT / "data/source_register.csv")
    market = read_csv(ROOT / "data/market_snapshot.csv")
    scenarios = read_csv(ROOT / "data/scenario_framework.csv")
    assert len(claims) >= 6
    assert len(sources) >= 6
    assert len(market) == 4
    assert len(scenarios) == 3
    assert all(row["url"].startswith("https://") for row in sources)
    assert all(float(row["value"]) >= 0 for row in market)
    assert any(row["verification_status"] == "Not_verified" for row in claims)
    return {"claims": len(claims), "sources": len(sources), "market_rows": len(market), "scenarios": len(scenarios)}

if __name__ == "__main__":
    print("VALIDATION PASSED", validate())
