# Sources and evidence register

Research snapshot: 28 December 2026. Primary sources are prioritized for protocol mechanics; market data is explicitly treated as third-party and time-sensitive.

## Primary sources

1. **0x Protocol — Protocol Fees documentation**  
   https://docs.0xprotocol.org/en/latest/basics/protocol_fees.html  
   Evidence: V3/V4 protocol fees removed on 29 September 2021 under ZEIP-91; current documented fee formula `0 * tx.gasprice`; RFQ orders have no protocol fee under the described mechanism.

2. **0x Help Center — Governance / staking support, updated 18 June 2026**  
   https://help.0x.org/articles/3953981845-how-to-get-support-for-0x-protocol-0x-governance-or-zrx-staking-questions  
   Evidence: governance described as dormant after Settler deployment in mid-2024; provides an unstaking guide and safety warning.

3. **0x — Current API Pricing**  
   https://0x.org/pricing  
   Evidence: Standard plan lists 0.15% transaction fee on EVM, monetization support, Trade Surplus collection; page lists 370+ liquidity sources and 17+ supported chains. This is product pricing, not audited revenue or ZRX-holder cash flow.

4. **0x Help Center — Account tiers and pricing explanation, updated 18 June 2026**  
   https://help.0x.org/articles/9306321749-account-tiers-and-how-to-upgrade  
   Evidence: Standard plan fee details, monetization options and Custom plan features.

5. **0x Governance — Staking dashboard**  
   https://governance.0xprotocol.org/staking  
   Evidence: page currently displays weekly rewards of 0.00 ETH and no reported total ZRX staked / next rewards. Dynamic dashboard; capture a dated screenshot before publication if required.

6. **0x Protocol — Contract addresses**  
   https://docs.0xprotocol.org/en/latest/basics/addresses.html  
   Evidence: official ZRX token contract address `0xe41d2489571d322189246dafa5ebde1f4699f498`, staking, staking proxy and vault contract addresses.

7. **0x Protocol — Historical staking specification**  
   https://github.com/0xProject/0x-protocol-specification/blob/master/staking/staking-specification.md  
   Evidence: historical design of ZRX staking, liquidity rewards and governance voting. Use as historical architecture, not evidence that rewards currently accrue.

## Market data references

8. **CryptoSlate — ZRX market snapshot, 28 December 2026**  
   https://cryptoslate.com/coins/0x/  
   Evidence: approximate price $0.061, circulating supply 848.4M ZRX, market capitalization ~$51.54M. Third-party snapshot.

9. **Etherscan — ZRX token contract**  
   https://etherscan.io/token/0xe41d2489571d322189246dafa5ebde1f4699f498  
   Evidence: token contract and max total supply of 1B ZRX; use live explorer data for refreshed on-chain checks.

## Source hierarchy and caveats

- Protocol fee mechanics, governance status and staking dashboard: primary 0x sources.
- Product fee schedule: 0x pricing/help center; does not disclose realized revenue.
- Price and circulating supply: third-party snapshot, not a primary source.
- Wallet labels and beneficial ownership: not independently confirmed in this final pass; excluded from conclusive claims.
