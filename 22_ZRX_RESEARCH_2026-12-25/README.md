# ZRX — 0x Protocol Research Package

**Research date:** 2026-12-25  
**Status:** Preliminary research package; not a completed on-chain audit or final valuation.  
**Asset:** ZRX (Ethereum ERC-20)  
**Contract:** `0xe41d2489571d322189246dafa5ebde1f4699f498`

## Contents
- `ZRX_Token_Research_2026-12-25.md` — investment memo and evidence-based preliminary thesis.
- `data/market_snapshot.csv` — dated market-usage snapshot from DefiLlama.
- `data/claims_ledger.csv` — claims, evidence, and verification status.
- `data/scenario_framework.csv` — transparent scenario framework; intentionally does not invent revenue or token cash flows.
- `data/source_register.csv` — source register and URLs.
- `src/validate_package.py` — standard-library data validation.
- `tests/test_package.py` — unit tests.
- `MANIFEST.csv` — SHA-256 hashes for package files (excluding the manifest itself and ZIP).

## Reproduction
Run from this directory:

```bash
python src/validate_package.py
python -m unittest discover -s tests -v
```

## Important limitations
1. DefiLlama aggregator volume is not protocol revenue, gross profit, or ZRX-holder cash flow.
2. The package does not claim a verified circulating supply, current market capitalization, holder concentration, unlock schedule, treasury valuation, or live liquidity depth.
3. Official documentation contains legacy staking/fee descriptions. Current 0x support documentation says governance is dormant; the staking interface reports protocol fees paused and zero weekly rewards.
4. No DCF is presented because a defensible, currently active ZRX-holder cash-flow stream has not been established.

All quantitative claims must be rechecked against the linked source before publication.
