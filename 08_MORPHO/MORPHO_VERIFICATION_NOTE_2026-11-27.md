# MORPHO dashboard verification — 27 November 2026

**Verdict: BLOCKED for investment publication.** The dashboard can remain a research prototype, but its supply denominator, holder coverage and protocol revenue need primary-source reconciliation.

## Findings

1. The Base contract `0xBAa5...a0842` is the official wrapped MORPHO address according to [Morpho's contract registry](https://docs.morpho.org/developers/contracts/addresses/) and [Morpho's token announcement](https://morpho.org/blog/the-morpho-dao-to-enable-transferability-for-morpho/). The contract identity itself is not the error.
2. Base RPC `totalSupply()` returns **26.09M MORPHO**, while CoinGecko reports **706.30M circulating** and **1.0B total**. This is a multi-chain versus single-chain scope conflict, not a usable FDV denominator.
3. Base Blockscout holders returned HTTP 403, so concentration and free float are not verified.
4. DefiLlama reports **$37.93M fees / 30d** but **$0 revenue / 30d**. The zero is flagged as `REVENUE_NOT_REPORTED`; it must not be interpreted as proven zero economics.
5. Status remains `WAIT`; maximum position remains `0% until verification`, not a trading instruction.

## Required next evidence

- official multi-chain supply bridge and circulating-supply methodology;
- holder data from an accessible explorer/RPC indexer;
- governance/vesting/unlock schedule;
- explicit fee switch and token value-accrual path.

Claims are recorded in `MORPHO_CLAIMS_LEDGER.csv`.
