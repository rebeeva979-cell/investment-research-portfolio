# ETHFI Valuation Verification Checks

- **Baseline source:** `04_ETHFI/onchain/data/ethfi_metrics.csv` (synced with `docs/data/ethfi_metrics.csv` and `docs/assets/ethfi_metrics.csv`).
- **Supply reconciliation:** `998,535,999` on-chain `totalSupply` + `1,464,001` burned = `1,000,000,000` genesis supply (delta = 0).
- **Probability sum check:** `0.30 + 0.50 + 0.20 = 1.00` (PASS).
- **Buyback reconciliation:** 667 CoW trades = `3,105,084 ETHFI` / `$1,975,784` (`19.77%` of 30d revenue); `holders_revenue_30d = $0`.
- **Expected 3Y price (`E(P)`):** `$0.3872` (`-16.99%` vs. spot `$0.4664`).
- **Present Value @ 20% discount rate:** `$0.2241` (`-51.96%` vs. spot).
- **Automated test suite:** `python3 -m unittest 04_ETHFI/test_ethfi_valuation.py`.
