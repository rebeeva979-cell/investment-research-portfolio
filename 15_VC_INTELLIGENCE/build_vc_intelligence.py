#!/usr/bin/env python3
"""Build Phase 5 VC_INTELLIGENCE database (10 CSV tables):
1. FUNDS.csv (10 funds)
2. FUND_PEOPLE.csv (key founders & research/investment leads)
3. FUND_THESES.csv (20 published investment theses)
4. FUND_INVESTMENTS.csv (30 historical investments incl. documented failures/write-downs to prevent survivorship bias)
5. SECTOR_SIGNALS.csv (6 high-conviction sectors)
6. EMERGING_COMPANIES.csv (20 companies/protocols for further research)
7. THESIS_BACKTEST.csv (10 ex-ante hypothesis backtests incl. failures)
8. RESEARCH_CONTACTS.csv (public team targets — no fabricated personal emails)
9. CAREER_OPPORTUNITIES.csv (target roles & pilot proposals)
10. OUTREACH_TRACKER.csv (linked to live portfolio cases)

Strict research rule: where entry valuation is undisclosed, write "undisclosed" and never fabricate ROI.
"""
from __future__ import annotations

import csv
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent
OUT_DIR.mkdir(parents=True, exist_ok=True)


def write_csv(name: str, fieldnames: list[str], rows: list[dict]) -> None:
    path = OUT_DIR / name
    with path.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=fieldnames)
        w.writeheader()
        w.writerows(rows)


def main() -> None:
    # 1. FUNDS (10)
    funds = [
        {"fund_id": "F01", "fund_name": "Ribbit Capital", "founders": "Micky Malka", "strategy": "High-conviction FinTech & financial infrastructure equity + selective DeFi", "aum_note": "$10B+ (public filings / estimates)", "stage": "Seed to Growth", "geography": "Global (US, LATAM, EU, India)", "sector_focus": "FinTech, Brokerages, Stablecoins, DeFi Lending, LATAM Banking", "website": "https://www.ribbitcap.com/", "pilot_proposal": "DEX vs CEX IC Memo + Stablecoins & Brazil/Pix margin map"},
        {"fund_id": "F02", "fund_name": "Multicoin Capital", "founders": "Kyle Samani, Tushar Jain", "strategy": "Thesis-driven liquid token & venture fund focused on crypto market structure", "aum_note": "Undisclosed (multi-billion peak)", "stage": "Seed, Series A, Liquid Tokens", "geography": "Global (US HQ)", "sector_focus": "Solana Ecosystem, DePIN, DeFi Market Structure, Payments", "website": "https://multicoin.capital/", "pilot_proposal": "Solana DEX take-rate & value-capture audit (JUP, RAY, ORCA, MET) + UNI burn stress"},
        {"fund_id": "F03", "fund_name": "Paradigm", "founders": "Fred Ehrsam, Matt Huang", "strategy": "Research-first crypto venture & protocol design firm", "aum_note": "$8B+ raised across funds", "stage": "Incubation, Seed, Growth, Liquid", "geography": "Global (US HQ)", "sector_focus": "Market Design, AMMs, MEV, L1/L2 Infra, Prediction Markets", "website": "https://www.paradigm.xyz/", "pilot_proposal": "Archive RPC burn & fee-switch verification (UNI, ETHFI) + MEV intents (COW)"},
        {"fund_id": "F04", "fund_name": "Framework Ventures", "founders": "Vance Spencer, Michael Anderson", "strategy": "Thesis-driven DeFi, RWA & network-economy venture + liquid", "aum_note": "$1.4B+ AUM (public disclosures)", "stage": "Seed, Series A, Liquid Tokens", "geography": "Global (US HQ)", "sector_focus": "DeFi Protocols, Stablecoins, RWA, Tokenomics", "website": "https://framework.ventures/", "pilot_proposal": "SKY vs MORPHO vs AAVE cash-flow & dilution comparison"},
        {"fund_id": "F05", "fund_name": "1kx", "founders": "Christopher Heymann, Lasse Clausen", "strategy": "Early-stage token networks & ecosystem design", "aum_note": "$400M+ across funds", "stage": "Pre-seed, Seed, Token Networks", "geography": "Global (EU / Remote)", "sector_focus": "Token Economics, DeFi, Middleware, Consumer Crypto", "website": "https://1kx.network/", "pilot_proposal": "On-chain buyback forensics (ETHFI vs UNI vs SKY) & unlock overhang audit"},
        {"fund_id": "F06", "fund_name": "Placeholder", "founders": "Chris Burniske, Joel Monegro", "strategy": "Decentralized information networks & Web3 protocol thesis", "aum_note": "Undisclosed", "stage": "Seed, Early Liquid", "geography": "Global (US HQ)", "sector_focus": "Fat Protocols, DeFi Primitives, Open Networks", "website": "https://www.placeholder.vc/", "pilot_proposal": "Value accrual vs dilution across 16 DeFi networks (3-part filter)"},
        {"fund_id": "F07", "fund_name": "Pantera Capital", "founders": "Dan Morehead", "strategy": "Macro digital assets, venture equity & liquid token strategies", "aum_note": "$4B+ AUM (public disclosures)", "stage": "Venture, Early Token, Liquid", "geography": "Global (US HQ)", "sector_focus": "Macro Digital Assets, Exchanges, DeFi, RWA, TON", "website": "https://panteracapital.com/", "pilot_proposal": "Cross-asset 16-protocol screening matrix + BTC/ETH cycle entry rules"},
        {"fund_id": "F08", "fund_name": "Dragonfly", "founders": "Alexander Pack, Bo Feng (Haseeb Qureshi MP)", "strategy": "Global cross-border crypto infrastructure & liquid trading", "aum_note": "$3B+ AUM (public disclosures)", "stage": "Seed to Growth, Liquid", "geography": "US / Asia / Global", "sector_focus": "Trading Infrastructure, Stablecoins, L1/L2, DeFi", "website": "https://www.dragonfly.xyz/", "pilot_proposal": "12-DEX landscape & DEX/CEX Ratio (14.12%) with Hyperliquid CLOB economics"},
        {"fund_id": "F09", "fund_name": "a16z crypto", "founders": "Marc Andreessen, Ben Horowitz (Chris Dixon GP)", "strategy": "Full-stack Web3 venture & institutional research arm", "aum_note": "$7.6B+ crypto funds raised", "stage": "Seed to Growth", "geography": "Global (US HQ)", "sector_focus": "Infra, DeFi, Stablecoins, AI x Crypto, Policy", "website": "https://a16zcrypto.com/", "pilot_proposal": "State of Stablecoins & Payments (Brazil/Pix) + verifiable on-chain pipelines"},
        {"fund_id": "F10", "fund_name": "QED Investors", "founders": "Nigel Morris, Frank Rotman", "strategy": "Operator-led FinTech & credit-model venture capital", "aum_note": "$4B+ AUM (public disclosures)", "stage": "Seed to Growth", "geography": "US, LATAM, UK, EU, India", "sector_focus": "Credit Underwriting, Payments, LATAM FinTech, Marketplace Unit Economics", "website": "https://www.qedinvestors.com/", "pilot_proposal": "LYFT SEC 10-Q FCF bridge + Brazil/LATAM Stablecoins & Pix credit/payment rails"},
    ]
    write_csv("FUNDS.csv", list(funds[0].keys()), funds)

    # 2. FUND_PEOPLE
    people = [
        {"fund_id": "F01", "fund_name": "Ribbit Capital", "person": "Micky Malka", "role": "Founder & Managing Partner", "focus": "FinTech, Crypto, LATAM"},
        {"fund_id": "F01", "fund_name": "Ribbit Capital", "person": "Nick Shalek", "role": "General Partner", "focus": "Consumer FinTech, Crypto Infra"},
        {"fund_id": "F02", "fund_name": "Multicoin Capital", "person": "Kyle Samani", "role": "Co-Founder & Managing Partner", "focus": "Solana, DePIN, Market Structure"},
        {"fund_id": "F02", "fund_name": "Multicoin Capital", "person": "Tushar Jain", "role": "Co-Founder & Managing Partner", "focus": "DeFi, Tokenomics, Trading"},
        {"fund_id": "F03", "fund_name": "Paradigm", "person": "Matt Huang", "role": "Co-Founder & Managing Partner", "focus": "Crypto Infra, Market Design"},
        {"fund_id": "F03", "fund_name": "Paradigm", "person": "Dan Robinson", "role": "General Partner & Head of Research", "focus": "AMM Design, MEV, Protocol Math"},
        {"fund_id": "F04", "fund_name": "Framework Ventures", "person": "Vance Spencer", "role": "Co-Founder", "focus": "DeFi, Stablecoins, RWA"},
        {"fund_id": "F04", "fund_name": "Framework Ventures", "person": "Michael Anderson", "role": "Co-Founder", "focus": "Protocol Economics, Gaming, Infra"},
        {"fund_id": "F05", "fund_name": "1kx", "person": "Lasse Clausen", "role": "Founding Partner", "focus": "Token Networks, DeFi"},
        {"fund_id": "F05", "fund_name": "1kx", "person": "Christopher Heymann", "role": "Founding Partner", "focus": "Protocol Economics, Governance"},
        {"fund_id": "F06", "fund_name": "Placeholder", "person": "Chris Burniske", "role": "Partner", "focus": "Crypto Asset Valuation, L1/DeFi"},
        {"fund_id": "F06", "fund_name": "Placeholder", "person": "Joel Monegro", "role": "Partner", "focus": "Fat Protocols, Network Theory"},
        {"fund_id": "F07", "fund_name": "Pantera Capital", "person": "Dan Morehead", "role": "Founder & Managing Partner", "focus": "Macro Digital Assets"},
        {"fund_id": "F07", "fund_name": "Pantera Capital", "person": "Cosmo Jiang", "role": "General Partner (Liquid)", "focus": "Fundamental Liquid Token Research"},
        {"fund_id": "F08", "fund_name": "Dragonfly", "person": "Haseeb Qureshi", "role": "Managing Partner", "focus": "Crypto Market Structure, Stablecoins"},
        {"fund_id": "F08", "fund_name": "Dragonfly", "person": "Tom Schmidt", "role": "General Partner", "focus": "DeFi, Trading Infra"},
        {"fund_id": "F09", "fund_name": "a16z crypto", "person": "Chris Dixon", "role": "Founder & Managing Partner", "focus": "Web3 Networks, Read-Write-Own"},
        {"fund_id": "F09", "fund_name": "a16z crypto", "person": "Eddy Lazzarin", "role": "CTO & Research Lead", "focus": "Protocol Architecture, Token Design"},
        {"fund_id": "F10", "fund_name": "QED Investors", "person": "Nigel Morris", "role": "Co-Founder & Managing Partner", "focus": "Global FinTech, Credit"},
        {"fund_id": "F10", "fund_name": "QED Investors", "person": "Frank Rotman", "role": "Co-Founder & Chief Investment Officer", "focus": "Underwriting, Unit Economics"},
    ]
    write_csv("FUND_PEOPLE.csv", list(people[0].keys()), people)

    # 3. FUND_THESES (20 published theses)
    theses = [
        {"thesis_id": "T01", "fund_id": "F01", "fund_name": "Ribbit Capital", "thesis_title": "Unbundling Legacy Banks via Mobile-First Distribution", "sector": "FinTech", "core_claim": "Digital challengers with zero branch overhead win LATAM/US retail deposits and cross-sell credit"},
        {"thesis_id": "T02", "fund_id": "F01", "fund_name": "Ribbit Capital", "thesis_title": "Open Financial Rails & Modular On-Chain Lending", "sector": "DeFi / Crypto", "core_claim": "Permissionless lending layers (Morpho) and compliant on-ramps (Coinbase) compress intermediation costs"},
        {"thesis_id": "T03", "fund_id": "F02", "fund_name": "Multicoin Capital", "thesis_title": "High-Throughput Monolithic State Machines (Solana Thesis)", "sector": "L1 / DEX", "core_claim": "Low-latency single-shard execution enables on-chain orderbooks and consumer-scale DeFi"},
        {"thesis_id": "T04", "fund_id": "F02", "fund_name": "Multicoin Capital", "thesis_title": "Decentralized Physical Infrastructure Networks (DePIN)", "sector": "DePIN", "core_claim": "Token incentives bootstrap physical supply networks cheaper than centralized capex"},
        {"thesis_id": "T05", "fund_id": "F03", "fund_name": "Paradigm", "thesis_title": "Concentrated Liquidity & Programmable AMM Hooks", "sector": "DEX", "core_claim": "AMMs evolve from passive constant-product pools into customizable liquidity primitives (Uniswap v3/v4)"},
        {"thesis_id": "T06", "fund_id": "F03", "fund_name": "Paradigm", "thesis_title": "MEV Supply Chain & Intent-Based Execution", "sector": "Market Design", "core_claim": "Order-flow auctions and intents capture and redistribute MEV away from toxic arbitrageurs"},
        {"thesis_id": "T07", "fund_id": "F04", "fund_name": "Framework Ventures", "thesis_title": "Network-Owned DeFi Blue Chips with Cash Flow", "sector": "DeFi", "core_claim": "Protocols with durable fee bases (Sky, Aave, Chainlink) become on-chain financial utilities"},
        {"thesis_id": "T08", "fund_id": "F04", "fund_name": "Framework Ventures", "thesis_title": "Stablecoin Collateralization of Real-World Treasuries", "sector": "Stablecoins / RWA", "core_claim": "Tokenized T-bills anchor decentralized stablecoin balance sheets"},
        {"thesis_id": "T09", "fund_id": "F05", "fund_name": "1kx", "thesis_title": "Token-Incentivized Cold-Start to Organic Fee Sustainability", "sector": "Tokenomics", "core_claim": "Tokens must transition from emission-driven growth to real holder value accrual"},
        {"thesis_id": "T10", "fund_id": "F05", "fund_name": "1kx", "thesis_title": "Solver Networks & Batch Auctions (MEV Protection)", "sector": "DEX / Intents", "core_claim": "Competitive solver networks deliver superior execution vs single-pool AMMs"},
        {"thesis_id": "T11", "fund_id": "F06", "fund_name": "Placeholder", "thesis_title": "Fat Protocols vs. Thin Applications (Evolved)", "sector": "Infra / Value Capture", "core_claim": "Shared data/settlement layers accrue monetary premium, while winning apps must own distribution"},
        {"thesis_id": "T12", "fund_id": "F06", "fund_name": "Placeholder", "thesis_title": "Crypto Valuation via Monetary Velocity & Cash Flows", "sector": "Valuation", "core_claim": "Non-monetary protocol tokens must eventually be valued on cash flows and dilution"},
        {"thesis_id": "T13", "fund_id": "F07", "fund_name": "Pantera Capital", "thesis_title": "Institutional Adoption & Macro Liquidity Cycles", "sector": "Macro Crypto", "core_claim": "Regulated ETFs and sovereign/corporate adoption drive multi-year digital asset re-rating"},
        {"thesis_id": "T14", "fund_id": "F07", "fund_name": "Pantera Capital", "thesis_title": "Fundamental Liquid Token Selection (Revenue Multiples)", "sector": "Liquid DeFi", "core_claim": "Market matures from narrative beta to P/S, P/E and buyback-backed token dispersion"},
        {"thesis_id": "T15", "fund_id": "F08", "fund_name": "Dragonfly", "thesis_title": "Global Cross-Border Stablecoin Dollarization", "sector": "Stablecoins", "core_claim": "Emerging-market USD demand makes stablecoins crypto's first mass-market payment rail"},
        {"thesis_id": "T16", "fund_id": "F08", "fund_name": "Dragonfly", "thesis_title": "Vertical Integration in Crypto Derivatives", "sector": "Perp DEX", "core_claim": "Purpose-built trading chains capture both execution latency and protocol fee retention"},
        {"thesis_id": "T17", "fund_id": "F09", "fund_name": "a16z crypto", "thesis_title": "Read-Write-Own: Progressive Decentralization", "sector": "Web3", "core_claim": "Network ownership aligns users and builders better than extractive Web2 take rates"},
        {"thesis_id": "T18", "fund_id": "F09", "fund_name": "a16z crypto", "thesis_title": "Stablecoins as WhatsApp Moment for Global Payments", "sector": "Payments", "core_claim": "Sub-cent, 24/7 settlement compresses correspondent banking fees globally"},
        {"thesis_id": "T19", "fund_id": "F10", "fund_name": "QED Investors", "thesis_title": "Data-Driven Credit Underwriting in Underbanked LATAM", "sector": "LATAM FinTech", "core_claim": "Alternative data + instant rails (Pix) unlock profitable retail credit at scale"},
        {"thesis_id": "T20", "fund_id": "F10", "fund_name": "QED Investors", "thesis_title": "Embedded Finance & B2B Payment Orchestration", "sector": "Payments", "core_claim": "Software platforms that embed payments and FX capture higher LTV than standalone apps"},
    ]
    write_csv("FUND_THESES.csv", list(theses[0].keys()), theses)

    # 4. FUND_INVESTMENTS (30 historical investments, explicitly including failures/write-downs!)
    investments = [
        {"inv_id": "I01", "fund_id": "F01", "fund_name": "Ribbit Capital", "company": "Coinbase", "sector": "Crypto Exchange", "entry_year": "2013", "entry_valuation": "undisclosed (Series B)", "outcome_status": "MAJOR_WIN", "outcome_note": "IPO (NASDAQ: COIN); dominant US compliant on-ramp & Base L2 owner"},
        {"inv_id": "I02", "fund_id": "F01", "fund_name": "Ribbit Capital", "company": "Nubank", "sector": "LATAM FinTech", "entry_year": "2016", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "IPO (NYSE: NU); 100M+ customers across Brazil/Mexico/Colombia"},
        {"inv_id": "I03", "fund_id": "F01", "fund_name": "Ribbit Capital", "company": "Morpho", "sector": "DeFi Lending", "entry_year": "2024", "entry_valuation": "undisclosed ($50M round)", "outcome_status": "ACTIVE_MIXED", "outcome_note": "$9.46B TVL & $219M/yr fees, but MORPHO token fee switch still OFF ($0 HRev)"},
        {"inv_id": "I04", "fund_id": "F01", "fund_name": "Ribbit Capital", "company": "STON.fi", "sector": "TON DEX", "entry_year": "2025", "entry_valuation": "undisclosed ($9.5M round)", "outcome_status": "ACTIVE_EARLY", "outcome_note": "TVL $19.3M, Rev $0.68M/yr as of Nov 2026; high TON ecosystem dependency"},
        {"inv_id": "I05", "fund_id": "F02", "fund_name": "Multicoin Capital", "company": "Solana", "sector": "L1 Blockchain", "entry_year": "2019", "entry_valuation": "undisclosed (Series A)", "outcome_status": "MAJOR_WIN", "outcome_note": "Top-tier L1 ecosystem, dominant retail DEX activity"},
        {"inv_id": "I06", "fund_id": "F02", "fund_name": "Multicoin Capital", "company": "Helium", "sector": "DePIN", "entry_year": "2019", "entry_valuation": "undisclosed", "outcome_status": "MIXED_CYCLICAL", "outcome_note": "Real carrier data burn, but heavy token volatility and emission risk"},
        {"inv_id": "I07", "fund_id": "F02", "fund_name": "Multicoin Capital", "company": "FTX", "sector": "Crypto Exchange", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "FAILURE_WRITEDOWN", "outcome_note": "Bankruptcy (Nov 2022) + custodial asset exposure; major anti-survivorship lesson on counterparty risk"},
        {"inv_id": "I08", "fund_id": "F03", "fund_name": "Paradigm", "company": "Uniswap", "sector": "Spot DEX", "entry_year": "2019", "entry_valuation": "undisclosed (Seed)", "outcome_status": "MAJOR_WIN", "outcome_note": "22.95% global spot DEX share; verified 4.81M UNI 90d burn at 0xdead"},
        {"inv_id": "I09", "fund_id": "F03", "fund_name": "Paradigm", "company": "Lido", "sector": "Liquid Staking", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "ACTIVE_MIXED", "outcome_note": "Dominant ETH LST market share, but LDO token accrual gated by $40M/yr NEST hurdle"},
        {"inv_id": "I10", "fund_id": "F03", "fund_name": "Paradigm", "company": "FTX", "sector": "Crypto Exchange", "entry_year": "2021", "entry_valuation": "$25B (Series B-1)", "outcome_status": "FAILURE_WRITEDOWN", "outcome_note": "Marked down to $0 after Nov 2022 collapse; governance & custody diligence failure"},
        {"inv_id": "I11", "fund_id": "F04", "fund_name": "Framework Ventures", "company": "Chainlink", "sector": "Oracle Infra", "entry_year": "2019", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "Industry-standard DeFi oracle infrastructure"},
        {"inv_id": "I12", "fund_id": "F04", "fund_name": "Framework Ventures", "company": "Aave", "sector": "DeFi Lending", "entry_year": "2020", "entry_valuation": "undisclosed", "outcome_status": "WIN_ACTIVE", "outcome_note": "$16.6B TVL & $85M/yr protocol revenue; Collector buybacks paused Apr 2026"},
        {"inv_id": "I13", "fund_id": "F04", "fund_name": "Framework Ventures", "company": "Synthetix", "sector": "DeFi Derivatives", "entry_year": "2019", "entry_valuation": "undisclosed", "outcome_status": "DRAW_DOWN_CHALLENGED", "outcome_note": "TVL -99% YoY; SIP-423 minted 236.5M SNX into 3-of-5 Safe with 303x hurdle gap"},
        {"inv_id": "I14", "fund_id": "F05", "fund_name": "1kx", "company": "CoW Protocol / Gnosis", "sector": "Intents DEX", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "ACTIVE_MIXED", "outcome_note": "+57.2% MoM volume growth ($4.9B/30d), 5.5x FDV/Rev, but $0 holder revenue"},
        {"inv_id": "I15", "fund_id": "F05", "fund_name": "1kx", "company": "Lido", "sector": "Liquid Staking", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "WIN_ACTIVE", "outcome_note": "Market leader in ETH staking; token value capture remains constrained"},
        {"inv_id": "I16", "fund_id": "F05", "fund_name": "1kx", "company": "Terra / Anchor Ecosystem", "sector": "Algo Stablecoin", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "FAILURE_WRITEDOWN", "outcome_note": "Algorithmic UST depeg collapse (May 2022); structural reflexive design failure"},
        {"inv_id": "I17", "fund_id": "F06", "fund_name": "Placeholder", "company": "MakerDAO / Sky", "sector": "Decentralized Stablecoin", "entry_year": "2018", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "$10.4B ecosystem TVL, $87.7M/yr holder flow, -18M SKY 90d supply deflation"},
        {"inv_id": "I18", "fund_id": "F06", "fund_name": "Placeholder", "company": "Uniswap", "sector": "Spot DEX", "entry_year": "2020", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "DeFi spot liquidity standard with live fee-switch burns"},
        {"inv_id": "I19", "fund_id": "F06", "fund_name": "Placeholder", "company": "Decred / Early L1s", "sector": "Governance L1", "entry_year": "2018", "entry_valuation": "undisclosed", "outcome_status": "UNDERPERFORMED", "outcome_note": "Strong governance theory failed to win developer or liquidity network effects"},
        {"inv_id": "I20", "fund_id": "F07", "fund_name": "Pantera Capital", "company": "Bitstamp", "sector": "Crypto Exchange", "entry_year": "2014", "entry_valuation": "undisclosed", "outcome_status": "WIN_EXIT", "outcome_note": "Acquired by Robinhood ($200M deal announced 2024); regulated EU/global rails"},
        {"inv_id": "I21", "fund_id": "F07", "fund_name": "Pantera Capital", "company": "Ondo Finance", "sector": "RWA Tokenization", "entry_year": "2022", "entry_valuation": "undisclosed", "outcome_status": "ACTIVE_OVERHANG", "outcome_note": "Strong RWA TVL traction, but $0 holder revenue ahead of Jan 2027 cliff unlock"},
        {"inv_id": "I22", "fund_id": "F07", "fund_name": "Pantera Capital", "company": "Terra / LUNA", "sector": "Algo Stablecoin", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "FAILURE_WRITEDOWN", "outcome_note": "Exited portion pre-crash per public letters, remaining exposure wiped in May 2022 collapse"},
        {"inv_id": "I23", "fund_id": "F08", "fund_name": "Dragonfly", "company": "Ethena Labs", "sector": "Synthetic Dollar", "entry_year": "2023", "entry_valuation": "undisclosed (Seed)", "outcome_status": "ACTIVE_MIXED", "outcome_note": "$4.92B USDe supply, but ENA -64.6% YoY with $0 holder revenue in bear funding regime"},
        {"inv_id": "I24", "fund_id": "F08", "fund_name": "Dragonfly", "company": "Polymarket", "sector": "Prediction Markets", "entry_year": "2024", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "Breakout mainstream crypto consumer product"},
        {"inv_id": "I25", "fund_id": "F08", "fund_name": "Dragonfly", "company": "Three Arrows / CeFi Lending", "sector": "CeFi Credit", "entry_year": "2021", "entry_valuation": "undisclosed", "outcome_status": "SECTOR_FAILURE", "outcome_note": "2022 CeFi credit contagion proved opaque off-chain rehypothecation is uninvestable"},
        {"inv_id": "I26", "fund_id": "F09", "fund_name": "a16z crypto", "company": "Coinbase", "sector": "Crypto Exchange", "entry_year": "2013", "entry_valuation": "undisclosed (Series B)", "outcome_status": "MAJOR_WIN", "outcome_note": "Flagship crypto equity exit (NASDAQ: COIN)"},
        {"inv_id": "I27", "fund_id": "F09", "fund_name": "a16z crypto", "company": "EigenLayer", "sector": "Restaking Infra", "entry_year": "2024", "entry_valuation": "undisclosed ($100M)", "outcome_status": "ACTIVE_CHALLENGED", "outcome_note": "High initial TVL, but restaking yield compression hit downstream LRTs (ETHFI TVL -71%)"},
        {"inv_id": "I28", "fund_id": "F09", "fund_name": "a16z crypto", "company": "OpenSea", "sector": "NFT Marketplace", "entry_year": "2021", "entry_valuation": "$13.3B (Series C, 2022)", "outcome_status": "SEVERE_MARKDOWN", "outcome_note": "NFT volume collapse & Blur competition forced >80% secondary valuation markdowns"},
        {"inv_id": "I29", "fund_id": "F10", "fund_name": "QED Investors", "company": "Nubank", "sector": "LATAM FinTech", "entry_year": "2015", "entry_valuation": "undisclosed", "outcome_status": "MAJOR_WIN", "outcome_note": "Category-defining LATAM digital bank (NYSE: NU)"},
        {"inv_id": "I30", "fund_id": "F10", "fund_name": "QED Investors", "company": "Bitso", "sector": "LATAM Crypto Exchange", "entry_year": "2020", "entry_valuation": "undisclosed", "outcome_status": "ACTIVE_CORE", "outcome_note": "Leading Mexico/Brazil crypto & US-MX stablecoin remittance corridor"},
    ]
    write_csv("FUND_INVESTMENTS.csv", list(investments[0].keys()), investments)

    # 5. SECTOR_SIGNALS (6)
    signals = [
        {"sector": "Vertical Perp CLOB & Spot DEXs", "signal_strength": "Very High", "backing_funds": "Paradigm, Multicoin, Dragonfly, 1kx", "key_evidence": "Spot DEX/CEX 14.12%; Hyperliquid $875M/yr HRev; UNI 4.81M 90d burn", "main_risk": "FDV overhang (HYPE 70x) & AMM LP fee leakage (UNI 88% to LPs)"},
        {"sector": "Stablecoins & Cross-Border Payments", "signal_strength": "Very High", "backing_funds": "Ribbit, QED, Dragonfly, a16z, Framework", "key_evidence": "$281.4B supply (86.2% USDT+USDC); Brazil Pix + USD import rails", "main_risk": "Fed rate cuts compress pure issuer margins by 40-50%"},
        {"sector": "Modular On-Chain Lending", "signal_strength": "High", "backing_funds": "Ribbit, Framework, a16z, Paradigm", "key_evidence": "Morpho $9.46B TVL; Aave $16.6B TVL", "main_risk": "Fee switch OFF (MORPHO) or paused (AAVE) -> $0 to token holders"},
        {"sector": "Institutional RWA & Settlement", "signal_strength": "High", "backing_funds": "Pantera, Framework, Ribbit", "key_evidence": "Sky $10.4B TVL / T-bill yield; Canton Network institutional settlement", "main_risk": "Token unlock cliffs (ONDO Jan 2027) & regulatory wrappers"},
        {"sector": "LATAM FinTech & Embedded Credit", "signal_strength": "High", "backing_funds": "Ribbit, QED", "key_evidence": "Nubank & Mercado Pago scale on Pix; Bitso cross-border corridors", "main_risk": "Macro FX volatility & local credit cycle"},
        {"sector": "Public Equity Turnaround Cash Flows", "signal_strength": "Medium-High", "backing_funds": "Ribbit, QED (public comps)", "key_evidence": "LYFT 6.5-7.9x clean EV/FCF from Q3 2026 SEC 10-Q", "main_risk": "Autonomous vehicle disruption & insurance reserve cycles"},
    ]
    write_csv("SECTOR_SIGNALS.csv", list(signals[0].keys()), signals)

    # 6. EMERGING_COMPANIES (20 companies/protocols for further research)
    emerging = [
        {"rank": 1, "name": "Sky Protocol (SKY)", "sector": "Decentralized Stablecoin", "investability": "Liquid Token", "status": "PASSED_FILTER (12.7x FDV)", "next_step": "Monitor LockstakeEngine outflows & FOMC"},
        {"rank": 2, "name": "Uniswap (UNI)", "sector": "Spot AMM", "investability": "Liquid Token", "status": "PASSED_FILTER (4.81M burn)", "next_step": "Track monthly 0xdead burn vs 850k floor"},
        {"rank": 3, "name": "Lyft (LYFT)", "sector": "Public Mobility Equity", "investability": "Public Equity", "status": "PASSED_FILTER (6.5-7.9x FCF)", "next_step": "Review FY2026 10-K (Feb 2027)"},
        {"rank": 4, "name": "Hyperliquid (HYPE)", "sector": "Perp CLOB L1", "investability": "Liquid Token", "status": "WAIT_VALUATION (70x FDV)", "next_step": "Set entry alert <35x FDV/HRev"},
        {"rank": 5, "name": "CoW Protocol (COW)", "sector": "MEV Intents DEX", "investability": "Liquid Token", "status": "WAIT_CATALYST (5.5x Rev, $0 HRev)", "next_step": "Monitor governance fee-switch vote"},
        {"rank": 6, "name": "PancakeSwap (CAKE)", "sector": "Multi-chain AMM", "investability": "Liquid Token", "status": "DEEP_DIVE (12.5x FDV/HRev, F/M 1.04)", "next_step": "Verify on-chain CAKE burn contract"},
        {"rank": 7, "name": "Raydium (RAY)", "sector": "Solana AMM", "investability": "Liquid Token", "status": "DEEP_DIVE (24.4x FDV/HRev)", "next_step": "Audit Solana buyback wallet & memecoin share"},
        {"rank": 8, "name": "GMX (GMX)", "sector": "Perp Pool DEX", "investability": "Liquid Token", "status": "DEEP_DIVE (2.9x FDV/HRev, F/M 1.00)", "next_step": "Check structural share loss vs Hyperliquid"},
        {"rank": 9, "name": "Morpho (MORPHO)", "sector": "Modular Lending", "investability": "Liquid Token", "status": "WAIT_FEE_SWITCH ($9.46B TVL)", "next_step": "Track DAO fee-switch proposal"},
        {"rank": 10, "name": "Aave (AAVE)", "sector": "DeFi Lending", "investability": "Liquid Token", "status": "WAIT_BUYBACK_RESUME (paused Apr 2026)", "next_step": "Monitor Collector 0x464C71 inflows"},
        {"rank": 11, "name": "Circle (CRCL)", "sector": "Fiat Stablecoin Issuer", "investability": "Public Equity", "status": "SECTOR_WATCH ($69B USDC)", "next_step": "Model Coinbase rev-share vs Fed cuts"},
        {"rank": 12, "name": "Coinbase (COIN)", "sector": "Regulated Exchange / L2", "investability": "Public Equity", "status": "SECTOR_WATCH (USDC + Base)", "next_step": "Compare COIN EV/EBITDA vs DEX basket"},
        {"rank": 13, "name": "Nubank (NU)", "sector": "LATAM Digital Bank", "investability": "Public Equity", "status": "SECTOR_WATCH (Pix + LATAM)", "next_step": "Include in FinTech LATAM deep dive"},
        {"rank": 14, "name": "MercadoLibre (MELI)", "sector": "LATAM Commerce & Payments", "investability": "Public Equity", "status": "SECTOR_WATCH (Mercado Pago)", "next_step": "Analyze fintech credit & Pix take rate"},
        {"rank": 15, "name": "Canton Network (CC)", "sector": "Institutional RWA Settlement", "investability": "Network Token", "status": "GRANT_TRACK (Dec 2026)", "next_step": "Verify BY grant KYC; audit CC burn-mint"},
        {"rank": 16, "name": "Bridge (Stripe)", "sector": "Stablecoin Payment Rails", "investability": "Private (Stripe)", "status": "BENCHMARK", "next_step": "Track B2B cross-border corridor adoption"},
        {"rank": 17, "name": "BVNK", "sector": "B2B Stablecoin Payments", "investability": "Private", "status": "BENCHMARK", "next_step": "Compare enterprise stablecoin take rates"},
        {"rank": 18, "name": "M0", "sector": "Decentralized Stablecoin Infra", "investability": "Private / Protocol", "status": "SECTOR_WATCH", "next_step": "Audit validator collateral & minter economics"},
        {"rank": 19, "name": "Ethena (ENA)", "sector": "Synthetic Dollar", "investability": "Liquid Token", "status": "WAIT ($0 HRev, -65% YoY)", "next_step": "Wait for positive funding cycle + fee switch"},
        {"rank": 20, "name": "STON.fi (STON)", "sector": "TON DEX", "investability": "Liquid Token", "status": "WATCH ($19.3M TVL, $0.68M/yr rev)", "next_step": "Revisit only if TON DEX TVL >$150M"},
    ]
    write_csv("EMERGING_COMPANIES.csv", list(emerging[0].keys()), emerging)

    # 7. THESIS_BACKTEST (10 ex-ante checks incl. failures)
    backtest = [
        {"bt_id": "BT01", "fund": "Ribbit Capital", "company": "Coinbase (2013)", "ex_ante_signal": "Bitcoin had zero compliant US bank-to-crypto UX; developer & retail friction was the core bottleneck", "outcome": "CONFIRMED", "lesson": "Regulated fiat on-ramp moat compounds across cycles"},
        {"bt_id": "BT02", "fund": "Ribbit / QED", "company": "Nubank (2015-16)", "ex_ante_signal": "Brazil's top-5 banks charged extreme credit spreads with terrible mobile UX", "outcome": "CONFIRMED", "lesson": "Distribution + mobile UX + local rail (Pix) creates durable bank-scale profit"},
        {"bt_id": "BT03", "fund": "Paradigm", "company": "Uniswap (2019)", "ex_ante_signal": "Permissionless AMM removed orderbook market-maker bootstrapping problem for long-tail tokens", "outcome": "CONFIRMED", "lesson": "Liquidity standard endures, but token value capture took 6 years to activate"},
        {"bt_id": "BT04", "fund": "Paradigm / Multicoin", "company": "FTX (2021)", "ex_ante_signal": "Fastest-growing derivatives UX and institutional market share gains vs Binance", "outcome": "REFUTED_FAILURE", "lesson": "Governance opacity & commingled custody destroy 100% of equity regardless of growth rate"},
        {"bt_id": "BT05", "fund": "Multicoin", "company": "Solana (2019)", "ex_ante_signal": "Ethereum L1 fees priced out retail trading; parallel execution could win consumer DeFi", "outcome": "CONFIRMED", "lesson": "Surviving existential drawdowns requires real developer & retail product-market fit"},
        {"bt_id": "BT06", "fund": "1kx / Pantera", "company": "Terra / UST (2021)", "ex_ante_signal": "20% Anchor yield drove explosive UST adoption across DeFi", "outcome": "REFUTED_FAILURE", "lesson": "Subsidized yield without exogenous cash flow is a reflexive death spiral"},
        {"bt_id": "BT07", "fund": "a16z crypto", "company": "OpenSea (2022)", "ex_ante_signal": "90%+ NFT marketplace dominance at peak 2021-22 cycle volume", "outcome": "REFUTED_MARKDOWN", "lesson": "Zero switching costs + vampire attacks (Blur) crush marketplace take rates"},
        {"bt_id": "BT08", "fund": "Placeholder", "company": "MakerDAO / Sky (2018)", "ex_ante_signal": "Decentralized USD unit of account backed by overcollateralized crypto & later RWA", "outcome": "CONFIRMED", "lesson": "Balance-sheet spread + token deflation (F/M 1.01) creates rare real DeFi cash flow"},
        {"bt_id": "BT09", "fund": "Ribbit Capital", "company": "Morpho (2024)", "ex_ante_signal": "Modular risk curation solves monolithic lending pool governance bottlenecks", "outcome": "PRODUCT_CONFIRMED_TOKEN_PENDING", "lesson": "$9.46B TVL proves product-market fit, but equity != token while fee switch is OFF"},
        {"bt_id": "BT10", "fund": "Ribbit (rumor)", "company": "TIBBIR (2025-26)", "ex_ante_signal": "Unverified wallet attribution linked to Micky Malka + AI narrative", "outcome": "AVOID_SPECULATIVE", "lesson": "Never substitute unverified wallet rumors for verified cash flow, locked LP and contract hygiene"},
    ]
    write_csv("THESIS_BACKTEST.csv", list(backtest[0].keys()), backtest)

    # 8-10. RESEARCH_CONTACTS, CAREER_OPPORTUNITIES, OUTREACH_TRACKER
    contacts = [{"fund_id": f["fund_id"], "fund_name": f["fund_name"], "target_team": "Head of Research / Investment Team", "public_channel": f["website"], "notes": "Use LinkedIn / warm intro / official research email; no fabricated personal emails"} for f in funds]
    write_csv("RESEARCH_CONTACTS.csv", list(contacts[0].keys()), contacts)

    careers = [{"fund_id": f["fund_id"], "fund_name": f["fund_name"], "target_role": "Investment Research & Digital Assets Analyst (Part-Time / Contract 15-20h/wk)", "pilot_proposal": f["pilot_proposal"], "geo_check": "Verify BY/BR contractor compliance before formal offer"} for f in funds]
    write_csv("CAREER_OPPORTUNITIES.csv", list(careers[0].keys()), careers)

    outreach = [{"fund_id": f["fund_id"], "fund_name": f["fund_name"], "recommended_urls": "https://rebeeva979-cell.github.io/investment-research-portfolio/dex-landscape.html | dex-cex-memo.html | stablecoins.html", "status": "ready_to_send", "last_contact_date": "", "notes": f["pilot_proposal"]} for f in funds]
    write_csv("OUTREACH_TRACKER.csv", list(outreach[0].keys()), outreach)

    print("Built 10 VC_INTELLIGENCE CSV tables in 15_VC_INTELLIGENCE/")


if __name__ == "__main__":
    main()
