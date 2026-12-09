#!/usr/bin/env python3
"""
Classifies all 100 tokens from live CoinGecko Top-100 (2026-12-06) + DefiLlama + RPC audits
into honest Buyback & Burn groups (A, B, C, CEX, D) and generates:
1. 19_TOP100_BUYBACK_AUDIT/TOP100_BUYBACK_AUDIT_2026-12-06.csv
2. 19_TOP100_BUYBACK_AUDIT/TOP100_BUYBACK_AUDIT_2026-12-06.md
3. docs/buybacks-top100.html (bilingual RU/EN, Dashboard Quality Standard, inline SVG charts, OG tags)
"""

import csv
import html
import json
import pathlib

REPO_DIR = pathlib.Path("/home/nikolay/Documents/codex/00-UPRAVLENIE/PUBLIC_EXPORT_2026-11-30")
AUDIT_DIR = REPO_DIR / "19_TOP100_BUYBACK_AUDIT"
DOCS_DIR = REPO_DIR / "docs"
RAW_JSON = AUDIT_DIR / "top100_raw_2026-12-06.json"
TODAY = "2026-12-06"

# Curated classification overrides backed by our RPC audits, memos, and DefiLlama data.
# Groups:
#   A   = Real on-chain buyback / burn funded by real fees (net deflationary or meaningful supply sink)
#   B   = Buyback / burn exists, BUT trap (inflation/unlocks > burn, or Safe/Treasury, or RPC red flag)
#   CEX = Centralized exchange token buyback/burn (off-chain exchange profit, not verifiable via DeFi fees)
#   C   = Real protocol revenue / TVL, but $0 (or negligible) flows to token holders
#   D1  = Stablecoins, tokenized gold & RWA money-market funds (no buyback model by design)
#   D2  = L1 / PoW / Infra / Utility without material buyback or burn
#   D3  = Memecoins (no revenue / no real buyback)

OVERRIDES = {
    # --- GROUP A: REAL ON-CHAIN BUYBACK / BURN FROM REAL FEES ---
    "hyperliquid": {
        "group": "A",
        "fees_m": 950.0,
        "rev_m": 950.0,
        "hrev_m": 937.3,
        "mech_ru": "97–99% комиссий автоматически идут в Assistance Fund на выкуп HYPE",
        "mech_en": "97–99% of trading fees auto-routed to Assistance Fund for HYPE buybacks",
        "note_ru": "Самый мощный выкуп на рынке ($937M/г), но дорого: 62× FDV (WAIT, интересно < $30)",
        "note_en": "Largest real buyback in crypto ($937M/yr), but priced at 62× FDV (WAIT, target < $30)",
        "src": "Memo 06.12 + API",
    },
    "tron": {
        "group": "A",
        "mech_ru": "100% сетевых комиссий за энергию/газ сжигаются ончейн",
        "mech_en": "100% of network gas/energy fees burned on-chain",
        "note_ru": "Данные агрегатора DefiLlama ($258M/г сжигания, F/M 1.0×) — стабильное сжатие предложения (требует RPC-сверки)",
        "note_en": "Per DefiLlama aggregator ($258M/yr burned, F/M 1.0×) — steady supply contraction (aggregator only)",
        "src": "DefiLlama API (agg.)",
    },
    "binancecoin": {
        "group": "A",
        "mech_ru": "BEP-95 сжигание газа ($13.7M/г) + квартальный Auto-Burn",
        "mech_en": "BEP-95 real-time gas burn ($13.7M/yr) + quarterly Auto-Burn",
        "note_ru": "Реальное сокращение предложения (F/M 1.0×), но Auto-Burn зависит от формулы экосистемы",
        "note_en": "Real supply reduction (F/M 1.0×); quarterly Auto-Burn supplements on-chain gas burn",
        "src": "DefiLlama + BNB",
    },
    "sky": {
        "group": "A",
        "fees_m": 280.0,
        "rev_m": 133.1,
        "hrev_m": 133.1,
        "mech_ru": "Smart Burn Engine: выкуп и сжигание SKY из излишков USDS/RWA",
        "mech_en": "Smart Burn Engine: automated SKY buyback & burn from USDS/RWA surplus",
        "note_ru": "Окупаемость ~8× FDV, F/M 1.01×; риск: 14% SKY выкупили фонды со скидкой −38% (лок до 08.2027)",
        "note_en": "~8× FDV/HRev, F/M 1.01×; governance risk: 14% bought by Galaxy/Hermeneutic at −38% (locked to 08.2027)",
        "src": "DefiLlama + PR 30.11",
    },
    "uniswap": {
        "group": "A",
        "fees_m": 820.0,
        "rev_m": 74.8,
        "hrev_m": 74.8,
        "mech_ru": "Сжигание UNI на адрес 0xdead (4.81M UNI за 90д ≈ $18.7M/90д × 4 = $74.8M/г)",
        "mech_en": "On-chain UNI burn to 0xdead (4.81M UNI in 90d ≈ $18.7M/90d × 4 = $74.8M/yr)",
        "note_ru": "Сжигание подтверждено по блокчейну (~1.15 bps), но темп в окт–ноя просел вдвое против сентября",
        "note_en": "Burn verified on-chain (~1.15 bps), though Oct–Nov burn pace halved vs September",
        "src": "RPC Audit 30.11",
    },
    "pancakeswap-token": {
        "group": "A",
        "fees_m": 180.0,
        "rev_m": 25.1,
        "hrev_m": 25.1,
        "mech_ru": "Еженедельный выкуп и сжигание CAKE на 0xdead из комиссий DEX",
        "mech_en": "Weekly CAKE buyback & permanent burn to 0xdead from DEX fees",
        "note_ru": "RPC-проверка 01.12: 5.64B CAKE на 0xdead, чистое предложение 334.3M, F/M 1.03×, ~19× FDV",
        "note_en": "RPC-verified 01.12: 5.64B CAKE at 0xdead, 334.3M net supply, F/M 1.03×, ~19× FDV",
        "src": "RPC Audit 01.12",
    },

    # --- GROUP B: BUYBACK/BURN EXISTS, BUT TRAP (INFLATION / UNLOCKS / SAFE / RED FLAG) ---
    "ethereum": {
        "group": "B",
        "mech_ru": "EIP-1559 сжигание базовых комиссий ($127M/г)",
        "mech_en": "EIP-1559 base fee burn ($127M/yr)",
        "note_ru": "Сжигание реальное, но при текущем дешёвом газе эмиссия стейкинга (~0.7%/г) выше сжигания — чистой дефляции сейчас нет",
        "note_en": "Real burn, but at current low gas fees staking issuance (~0.7%/yr) exceeds burn — currently mildly inflationary",
        "src": "DefiLlama API",
    },
    "solana": {
        "group": "B",
        "mech_ru": "Сжигание 50% базовых комиссий ($10.7M/г)",
        "mech_en": "50% of base transaction fees burned ($10.7M/yr)",
        "note_ru": "Сжигание символическое против стейкинг-инфляции (~4–5%/г, >$1.5B/г новых SOL)",
        "note_en": "Burn ($10.7M/yr) is tiny compared to staking inflation (~4–5%/yr, >$1.5B/yr new SOL)",
        "src": "DefiLlama API",
    },
    "pump-fun": {
        "group": "B",
        "mech_ru": "Крупный выкуп PUMP из комиссий ($185.7M/г из $430M комиссий)",
        "mech_en": "Large PUMP buybacks ($185.7M/yr from $430M fees)",
        "note_ru": "Мощный поток, НО высокий навес F/M 2.33× и экстремальная зависимость от цикла мемкоинов",
        "note_en": "Strong cash flow, BUT heavy F/M 2.33× unlock overhang and high memecoin cycle risk",
        "src": "DefiLlama API",
    },
    "jupiter-exchange-solana": {
        "group": "B",
        "mech_ru": "Программа выкупа JUP (~$49.2M/г по DefiLlama)",
        "mech_en": "JUP buyback program (~$49.2M/yr per DefiLlama)",
        "note_ru": "Ловушка разлоков (F/M 2.07×) + аномалия агрегатора DefiLlama (HRev $49.2M > Fees $13.9M — рассинхрон слагов)",
        "note_en": "Unlock trap (F/M 2.07×) + DefiLlama aggregator anomaly (HRev $49.2M > Fees $13.9M — slug mismatch)",
        "src": "DefiLlama API",
    },
    "venice-token": {
        "group": "B",
        "mech_ru": "Заявлен выкуп/сжигание ($14.5M/г по DefiLlama)",
        "mech_en": "Claimed buyback/burn ($14.5M/yr per DefiLlama)",
        "note_ru": "КРАСНЫЙ ФЛАГ (Base RPC 01.12): в блокчейне 115.3M VVV против 81.3M на CoinGecko ($807M расхождение), 0xdead почти пуст",
        "note_en": "RED FLAG (Base RPC 01.12): 115.3M on-chain vs 81.3M CoinGecko ($807M gap), 0xdead nearly empty",
        "src": "RPC Audit 01.12",
    },
    "avalanche-2": {
        "group": "B",
        "mech_ru": "100% комиссий сети сжигается ($6.1M/г)",
        "mech_en": "100% of network fees burned ($6.1M/yr)",
        "note_ru": "Эмиссия наград валидаторам в десятки раз превышает объём сжигания",
        "note_en": "Validator staking emissions vastly exceed fee burn ($6.1M/yr)",
        "src": "DefiLlama API",
    },
    "polygon-ecosystem-token": {
        "group": "B",
        "mech_ru": "EIP-1559 сжигание комиссий ($10.4M/г)",
        "mech_en": "EIP-1559 fee burn ($10.4M/yr)",
        "note_ru": "Инфляция токена POL (~2%/г) превышает текущее сжигание",
        "note_en": "POL annual token inflation (~2%/yr) exceeds current fee burn",
        "src": "DefiLlama API",
    },
    "near": {
        "group": "B",
        "mech_ru": "Сжигание 70% комиссий за газ ($1.0M/г)",
        "mech_en": "70% of gas fees burned ($1.0M/yr)",
        "note_ru": "Сжигание $1M/г полностью перекрывается инфляцией ~5%/г (~$188M/г)",
        "note_en": "$1M/yr burn is dwarfed by ~5%/yr staking inflation (~$188M/yr)",
        "src": "DefiLlama API",
    },
    "render-token": {
        "group": "B",
        "mech_ru": "Модель Burn-Mint Equilibrium ($3.6M/г сжигания)",
        "mech_en": "Burn-Mint Equilibrium ($3.6M/yr burned)",
        "note_ru": "Эмиссия нодам и создателям сейчас превышает сжигание",
        "note_en": "Node/creator emissions currently exceed burn volume",
        "src": "DefiLlama API",
    },
    "injective-protocol": {
        "group": "B",
        "mech_ru": "Еженедельный Burn Auction ($3.05M/г)",
        "mech_en": "Weekly Burn Auction ($3.05M/yr)",
        "note_ru": "Аукцион работает честно, но стейкинг-инфляция превышает $3M/г сжигания",
        "note_en": "Burn auction is real, but staking inflation exceeds $3.05M/yr burn",
        "src": "DefiLlama API",
    },
    "aster-2": {
        "group": "B",
        "mech_ru": "Заявлена программа выкупа из комиссий Perp DEX",
        "mech_en": "Announced Perp DEX fee buyback program",
        "note_ru": "Огромный навес разлоков: F/M 3.02× ($3.0B FDV vs $1.0B MCap)",
        "note_en": "Heavy unlock overhang: F/M 3.02× ($3.0B FDV vs $1.0B MCap)",
        "src": "CoinGecko API",
    },

    # --- CEX TOKENS (OFF-CHAIN BUYBACK/BURN — TRUST EXCHANGE) ---
    "leo-token": {"group": "CEX", "mech_ru": "Выкуп и сжигание из 27% выручки Bitfinex (off-chain)", "mech_en": "Buyback & burn from 27% of Bitfinex revenue (off-chain)", "note_ru": "Зависит от отчётности биржи, не проверяется по DeFi-комиссиям", "note_en": "Depends on CEX disclosures; not verifiable via on-chain DeFi fees", "src": "CEX Policy"},
    "whitebit": {"group": "CEX", "mech_ru": "Еженедельное сжигание токена биржи WhiteBIT (off-chain)", "mech_en": "Weekly CEX token burn by WhiteBIT (off-chain)", "note_ru": "Централизованный токен биржи; высокий навес F/M 2.47×", "note_en": "Centralized exchange token; elevated F/M 2.47× overhang", "src": "CEX Policy"},
    "okb": {"group": "CEX", "mech_ru": "Квартальный Buy-Back & Burn из комиссий OKX (off-chain)", "mech_en": "Quarterly Buy-Back & Burn from OKX spot fees (off-chain)", "note_ru": "F/M 1.0×, но объёмы прибыли биржи не проверяются ончейн", "note_en": "F/M 1.0×, but underlying CEX profit is not verifiable on-chain", "src": "CEX Policy"},
    "htx-dao": {"group": "CEX", "mech_ru": "Квартальное сжигание 50% выручки HTX (off-chain)", "mech_en": "Quarterly burn funded by 50% of HTX revenue (off-chain)", "note_ru": "Централизованный учёт, высокая зависимость от биржи", "note_en": "Centralized accounting; high exchange counterparty risk", "src": "CEX Policy"},
    "bitget-token": {"group": "CEX", "mech_ru": "Квартальное сжигание BGB из 20% прибыли Bitget (off-chain)", "mech_en": "Quarterly BGB burn from 20% of Bitget profits (off-chain)", "note_ru": "Реальные транзакции сжигания есть, но источник прибыли — off-chain", "note_en": "Burn txs exist on-chain, but revenue source is off-chain", "src": "CEX Policy"},
    "gatechain-token": {"group": "CEX", "mech_ru": "Ежеквартальное сжигание GT биржей Gate.io (off-chain)", "mech_en": "Quarterly GT burn by Gate.io (off-chain)", "note_ru": "F/M 1.0×, но централизованная отчётность биржи", "note_en": "F/M 1.0×, centralized exchange reporting", "src": "CEX Policy"},
    "kucoin-shares": {"group": "CEX", "mech_ru": "Ежемесячный выкуп и сжигание 10% прибыли KuCoin (off-chain)", "mech_en": "Monthly buyback & burn of 10% of KuCoin profit (off-chain)", "note_ru": "F/M 1.02×, off-chain отчётность биржи", "note_en": "F/M 1.02×, off-chain exchange reporting", "src": "CEX Policy"},
    "nexo": {"group": "CEX", "mech_ru": "Периодические программы выкупа платформы Nexo (off-chain)", "mech_en": "Periodic discretionary buybacks by Nexo (off-chain)", "note_ru": "Нерегулярные выкупы по решению компании", "note_en": "Discretionary corporate buybacks", "src": "CEX Policy"},

    # --- GROUP C: HIGH PROTOCOL REVENUE / TVL, BUT $0 TO TOKEN HOLDERS ---
    "aave": {
        "group": "C",
        "fees_m": 620.0,
        "rev_m": 193.9,
        "hrev_m": 0.0,
        "mech_ru": "Выручка протокола ~$194M/г оседает в казне DAO; держателям сейчас $0",
        "mech_en": "~$194M/yr protocol revenue accrues to DAO Treasury; $0 direct holder flow",
        "note_ru": "Отличный бизнес ($21.2B депозитов, прошёл стресс-тест 06.12), но стабильного выкупа нет (WAIT)",
        "note_en": "Strong lending business ($21.2B supplied, passed 06.12 stress test), but $0 steady holder payout (WAIT)",
        "src": "Memo 06.12",
    },
    "ethena": {
        "group": "C",
        "fees_m": 237.2,
        "rev_m": 2.3,
        "hrev_m": 0.0,
        "mech_ru": "USDe генерирует $237M/г дохода, но fee switch для ENA выключен ($0)",
        "mech_en": "USDe generates $237M/yr yield, but ENA fee switch is off ($0)",
        "note_ru": "Весь доход идёт держателям sUSDe и в резервный фонд, а не держателям ENA",
        "note_en": "Yield goes to sUSDe holders and reserve fund, not ENA token holders",
        "src": "DefiLlama API",
    },
    "morpho": {
        "group": "C",
        "fees_m": 180.0,
        "rev_m": 0.0,
        "hrev_m": 0.0,
        "mech_ru": "Огромный лендинг (~$9.5B TVL), но fee switch выключен — $0 держателям",
        "mech_en": "Major lending protocol (~$9.5B TVL), fee switch off — $0 to holders",
        "note_ru": "Сильные фонды (Ribbit), но пока нет прямого потока на токен (WAIT)",
        "note_en": "Strong backers (Ribbit), awaiting governance fee switch activation (WAIT)",
        "src": "DefiLlama API",
    },
    "ondo-finance": {
        "group": "C",
        "fees_m": 45.0,
        "rev_m": 15.0,
        "hrev_m": 0.0,
        "mech_ru": "Крупный RWA-протокол, но токен ONDO — только управление ($0 выплат)",
        "mech_en": "Leading RWA issuer, but ONDO is governance-only ($0 payout)",
        "note_ru": "Навес F/M 2.05× при нулевом распределении дохода на токен",
        "note_en": "F/M 2.05× unlock overhang with zero fee accrual to token",
        "src": "DefiLlama API",
    },
    "arbitrum": {
        "group": "C",
        "mech_ru": "Выручка секвенсора ($7.2M/г) идёт в казну DAO; держателям ARB — $0",
        "mech_en": "Sequencer revenue ($7.2M/yr) accrues to DAO Treasury; $0 to ARB holders",
        "note_ru": "Токен управления без выкупа и сжигания (F/M 1.43×)",
        "note_en": "Governance-only L2 token with no buyback/burn (F/M 1.43×)",
        "src": "DefiLlama API",
    },
    "starknet": {
        "group": "C",
        "mech_ru": "Комиссии L2 ($1.0M/г) не распределяются на токен ($0)",
        "mech_en": "L2 fees ($1.0M/yr) do not accrue to STRK holders ($0)",
        "note_ru": "Нет механизма выкупа/сжигания",
        "note_en": "No buyback or burn mechanism",
        "src": "DefiLlama API",
    },
    "mantle": {
        "group": "C",
        "mech_ru": "Крупная казна экосистемы, но $0 системного сжигания MNT",
        "mech_en": "Large ecosystem treasury, but $0 systematic MNT burn",
        "note_ru": "F/M 1.88×; нет автоматического выкупа из комиссий",
        "note_en": "F/M 1.88×; no automated fee buyback",
        "src": "DefiLlama API",
    },
    "chainlink": {
        "group": "C",
        "mech_ru": "Инфраструктурный оракул; нет сжигания токена ($0 burn)",
        "mech_en": "Core oracle infrastructure; no token burn ($0 burn)",
        "note_ru": "Критически важный продукт, но прямой модели buyback & burn нет (F/M 1.3×)",
        "note_en": "Mission-critical product, but no buyback & burn model (F/M 1.3×)",
        "src": "CoinGecko API",
    },
}

STABLES_AND_RWA = {
    "tether", "usd-coin", "figure-heloc", "usds", "ethena-usde", "dai", "tether-gold",
    "ripple-usd", "global-dollar", "ondo-us-dollar-yield", "paypal-usd", "hashnote-usyc",
    "eursafo", "usd1-wlfi", "pax-gold", "blackrock-usd-institutional-digital-liquidity-fund",
    "united-stables", "open-usd", "falcon-finance", "usdd", "bfusd", "usdgo",
    "superstate-short-duration-us-government-securities-fund-ustb", "gho",
    "janus-henderson-anemoy-aaa-clo-fund", "usual-usd", "euro-coin", "true-usd", "eutbl", "a7a5",
}

MEMECOINS = {"dogecoin", "shiba-inu", "pepe", "memecore", "bianrensheng"}


def classify_row(r: dict) -> dict:
    cg_id = r["cg_id"]
    ov = OVERRIDES.get(cg_id)
    out = dict(r)
    if ov:
        out["group"] = ov["group"]
        if "fees_m" in ov:
            out["fees_ann_m"] = ov["fees_m"]
        if "rev_m" in ov:
            out["rev_ann_m"] = ov["rev_m"]
        if "hrev_m" in ov:
            out["hrev_ann_m"] = ov["hrev_m"]
        out["mech_ru"] = ov["mech_ru"]
        out["mech_en"] = ov["mech_en"]
        out["note_ru"] = ov["note_ru"]
        out["note_en"] = ov["note_en"]
        out["src"] = ov["src"]
    elif cg_id in STABLES_AND_RWA or "usd" in r["symbol"].lower() or "eur" in r["symbol"].lower():
        out["group"] = "D1"
        out["mech_ru"] = "Стейблкоин / золото / токенизированный RWA-фонд"
        out["mech_en"] = "Stablecoin / tokenized gold / RWA money-market fund"
        out["note_ru"] = "Привязан к фиату или активу — механика выкупа токена не применима"
        out["note_en"] = "Pegged to fiat/asset — token buyback model not applicable"
        out["src":] if False else None
        out["src"] = "CoinGecko"
    elif cg_id in MEMECOINS:
        out["group"] = "D3"
        out["mech_ru"] = "Мемкоин — нет выручки протокола и реального выкупа"
        out["mech_en"] = "Memecoin — no protocol revenue or real buyback"
        out["note_ru"] = "Цена зависит только от внимания и ликвидности"
        out["note_en"] = "Price driven solely by attention and liquidity"
        out["src"] = "CoinGecko"
    else:
        out["group"] = "D2"
        if cg_id == "bitcoin":
            out["mech_ru"] = "PoW-сеть, жёсткий лимит 21M BTC (выкупа нет, комиссия идёт майнерам)"
            out["mech_en"] = "PoW network, hard 21M cap (no buyback; fees go to miners)"
            out["note_ru"] = "Цифровое золото — ценность через фиксированное предложение, не через buyback"
            out["note_en"] = "Digital store of value — scarcity via hard cap, not buyback"
        elif cg_id == "ripple":
            out["mech_ru"] = "Микро-сжигание комиссий XRPL ($0.4M/г против $47.5B MCap)"
            out["mech_en"] = "Micro fee burn on XRPL ($0.4M/yr vs $47.5B MCap)"
            out["note_ru"] = "Экономически незначимо (0.0008%/г), при этом F/M 1.57×"
            out["note_en"] = "Economically negligible (0.0008%/yr) with F/M 1.57×"
        else:
            out["mech_ru"] = "L1 / инфраструктура / утилити-токен без значимого выкупа/сжигания"
            out["mech_en"] = "L1 / infrastructure / utility token with no material buyback/burn"
            out["note_ru"] = f"Комиссии/выплаты держателям близки к $0 (F/M {out['fdv_mcap']}×)"
            out["note_en"] = f"Holder revenue near $0 (F/M {out['fdv_mcap']}×)"
        out["src"] = "CoinGecko + DefiLlama"

    # Compute FDV / HRev if HRev >= $1M
    if out["hrev_ann_m"] >= 1.0:
        out["fdv_hrev"] = round(out["fdv_m"] / out["hrev_ann_m"], 1)
    else:
        out["fdv_hrev"] = None
    return out


def build_donut_bar_svg(counts: dict[str, int]) -> str:
    """Horizontal stacked/breakdown bar chart of all 100 tokens."""
    items = [
        ("Группа A · Реальный выкуп/сжигание", counts["A"], "#16a34a"),
        ("Группа B · Выкуп есть, но ловушка (инфляция/разлоки)", counts["B"], "#d97706"),
        ("CEX-токены · Выкуп биржи off-chain", counts["CEX"], "#6366f1"),
        ("Группа C · Выручка есть, держателям $0", counts["C"], "#dc2626"),
        ("Стейблкоины, золото и RWA-фонды", counts["D1"], "#0ea5e9"),
        ("L1 / PoW / Инфра без сжигания", counts["D2"], "#64748b"),
        ("Мемкоины", counts["D3"], "#94a3b8"),
    ]
    w, row_h, top = 540, 38, 22
    h = top + len(items) * row_h + 10
    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Структура CoinGecko Top-100 по механике выкупа">',
        '<text x="0" y="13" font-size="11" fill="var(--muted)">Из 100 крупнейших активов по капитализации (06.12.2026)</text>',
    ]
    for i, (lbl, cnt, col) in enumerate(items):
        y = top + i * row_h
        bw = max(cnt / 40.0 * 220.0, 6.0)
        parts.append(f'<text x="0" y="{y+16}" font-size="12" font-weight="600" fill="var(--text)">{html.escape(lbl)}</text>')
        parts.append(f'<rect x="280" y="{y+5}" width="210" height="14" rx="4" fill="var(--track)"/>')
        parts.append(f'<rect x="280" y="{y+5}" width="{min(bw, 210):.1f}" height="14" rx="4" fill="{col}"/>')
        parts.append(f'<text x="498" y="{y+16}" font-size="12" font-weight="800" fill="var(--text)">{cnt}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def build_top_burn_svg(rows: list[dict]) -> str:
    """Top protocols in Top-100 by annualized Holder Revenue / Burn ($M)."""
    top = sorted([r for r in rows if r["hrev_ann_m"] >= 3.0], key=lambda x: x["hrev_ann_m"], reverse=True)[:10]
    w, row_h, top_pad = 540, 32, 22
    h = top_pad + len(top) * row_h + 10
    max_v = max(r["hrev_ann_m"] for r in top)

    def scale(v: float) -> float:
        return (v ** 0.5) / (max_v ** 0.5) * 280.0

    col_map = {"A": "#16a34a", "B": "#d97706", "C": "#dc2626"}
    parts = [
        f'<svg viewBox="0 0 {w} {h}" width="100%" role="img" aria-label="Топ-10 протоколов Top-100 по годовому сжиганию и выкупу">',
        '<text x="0" y="13" font-size="11" fill="var(--muted)">Нелинейная шкала √ (для читаемости малых протоколов) · Зелёный = Группа A · Жёлтый = Группа B</text>',
    ]
    for i, r in enumerate(top):
        y = top_pad + i * row_h
        bw = max(scale(r["hrev_ann_m"]), 6.0)
        col = col_map.get(r["group"], "#64748b")
        parts.append(f'<text x="0" y="{y+16}" font-size="12" font-weight="700" fill="var(--text)">#{r["rank"]} {html.escape(r["symbol"])}</text>')
        parts.append(f'<rect x="92" y="{y+5}" width="280" height="14" rx="4" fill="var(--track)"/>')
        parts.append(f'<rect x="92" y="{y+5}" width="{bw:.1f}" height="14" rx="4" fill="{col}"/>')
        fm_txt = f" · F/M {r['fdv_mcap']}×" if r["fdv_mcap"] > 1.1 else ""
        parts.append(f'<text x="{92 + bw + 8:.1f}" y="{y+16}" font-size="11.5" font-weight="700" fill="var(--text)">${r["hrev_ann_m"]:,.1f}M/г{fm_txt}</text>')
    parts.append("</svg>")
    return "\n".join(parts)


def main() -> int:
    raw = json.loads(RAW_JSON.read_text(encoding="utf-8"))
    rows = [classify_row(r) for r in raw]
    assert len(rows) == 100, f"Expected 100 rows, got {len(rows)}"

    counts = {k: sum(1 for r in rows if r["group"] == k) for k in ("A", "B", "CEX", "C", "D1", "D2", "D3")}
    assert sum(counts.values()) == 100

    total_hrev_a = sum(r["hrev_ann_m"] for r in rows if r["group"] == "A")
    total_hrev_b = sum(r["hrev_ann_m"] for r in rows if r["group"] == "B")

    # 1. Write CSV
    csv_path = AUDIT_DIR / f"TOP100_BUYBACK_AUDIT_{TODAY}.csv"
    fields = ["rank", "symbol", "name", "group", "price", "mcap_m", "fdv_m", "fdv_mcap", "fees_ann_m", "rev_ann_m", "hrev_ann_m", "fdv_hrev", "src", "mech_en", "note_en"]
    with csv_path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)

    # 2. Write Markdown Report
    md_lines = [
        f"# Top-100 Crypto Buyback & Burn Audit ({TODAY})",
        "",
        f"*Live CoinGecko Top-100 snapshot + DefiLlama fees/revenue/holdersRevenue + primary RPC audits (`CAKE`, `UNI`, `VVV`, `CRV`, `ETHFI`). Independent research — not investment advice.*",
        "",
        "## Executive Summary (100 of 100 Assets Accounted For)",
        f"- **Group A (Real On-Chain Buyback / Burn from Real Fees):** **{counts['A']}** tokens (`${total_hrev_a:,.1f}M/yr` combined annualized flow) — `HYPE`, `TRX`, `BNB`, `SKY`, `UNI`, `CAKE`.",
        f"- **Group B (Buyback/Burn Trap — Inflation, Unlocks, or RPC Red Flag):** **{counts['B']}** tokens (`${total_hrev_b:,.1f}M/yr` gross burn/buyback offset by issuance/unlocks) — `ETH`, `SOL`, `PUMP`, `JUP`, `VVV`, `AVAX`, `POL`, `NEAR`, `RENDER`, `INJ`, `ASTER`.",
        f"- **CEX Tokens (Off-Chain Exchange Buyback/Burn):** **{counts['CEX']}** tokens (`LEO`, `WBT`, `OKB`, `HTX`, `BGB`, `GT`, `KCS`, `NEXO`).",
        f"- **Group C (High Revenue/TVL, but $0 to Token Holders):** **{counts['C']}** tokens (`AAVE`, `ENA`, `MORPHO`, `ONDO`, `ARB`, `STRK`, `MNT`, `LINK`).",
        f"- **Group D (Non-Buyback Universe):** **{counts['D1'] + counts['D2'] + counts['D3']}** tokens ({counts['D1']} stablecoins/gold/RWA funds, {counts['D2']} L1/PoW/utility without material burn, {counts['D3']} memecoins).",
        "",
        "## Key Group A & Group B Table",
        "| Rank | Ticker | Group | MCap ($M) | FDV/MCap | HRev/Burn ($M/yr) | FDV/HRev | Source | Reality Check |",
        "|---:|---|---|---:|---:|---:|---:|---|---|",
    ]
    for r in rows:
        if r["group"] in ("A", "B", "C"):
            fh = f"{r['fdv_hrev']}×" if r["fdv_hrev"] else "—"
            md_lines.append(
                f"| #{r['rank']} | **{r['symbol']}** | {r['group']} | ${r['mcap_m']:,.1f} | {r['fdv_mcap']}× | ${r['hrev_ann_m']:,.1f} | {fh} | {r['src']} | {r['note_en']} |"
            )
    md_path = AUDIT_DIR / f"TOP100_BUYBACK_AUDIT_{TODAY}.md"
    md_path.write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    # 3. Build Bilingual HTML Page (docs/buybacks-top100.html)
    svg_struct = build_donut_bar_svg(counts)
    svg_top = build_top_burn_svg(rows)

    group_badges = {
        "A": ("b-a", "Группа A · Реальный выкуп", "Group A · Real Buyback"),
        "B": ("b-b", "Группа B · Ловушка", "Group B · Trap / Offset"),
        "CEX": ("b-cex", "CEX · Off-chain", "CEX · Off-chain"),
        "C": ("b-c", "Группа C · $0 держателям", "Group C · $0 to Holders"),
        "D1": ("b-d", "Стейблкоин / RWA", "Stable / RWA"),
        "D2": ("b-d", "L1 / Инфра (нет burn)", "L1 / Infra (no burn)"),
        "D3": ("b-d", "Мемкоин", "Memecoin"),
    }

    table_rows = []
    for r in rows:
        bcls, bru, ben = group_badges[r["group"]]
        fh = f"{r['fdv_hrev']}×" if r["fdv_hrev"] else "—"
        hrev_str = f"${r['hrev_ann_m']:,.1f}M" if r["hrev_ann_m"] > 0 else "$0"
        table_rows.append(
            f"""<tr data-grp="{r['group']}">
  <td>#{r['rank']}</td>
  <td><b>{html.escape(r['symbol'])}</b><br><span class="muted">{html.escape(r['name'])}</span></td>
  <td><span class="badge {bcls}"><span class="ru">{bru}</span><span class="en">{ben}</span></span></td>
  <td>${r['mcap_m']:,.1f}M<br><span class="muted">F/M {r['fdv_mcap']}×</span></td>
  <td><b>{hrev_str}</b><br><span class="muted">FDV/HRev: {fh}</span></td>
  <td><span class="ru">{html.escape(r['mech_ru'])}</span><span class="en">{html.escape(r['mech_en'])}</span></td>
  <td><span class="ru">{html.escape(r['note_ru'])}</span><span class="en">{html.escape(r['note_en'])}</span><br><span class="muted">{html.escape(r['src'])}</span></td>
</tr>"""
        )

    page = f"""<!doctype html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Top-100 Crypto Buyback &amp; Burn Audit ({TODAY}) — Marina Rebeeva</title>
<meta name="description" content="Honest audit of all 100 largest crypto assets by market cap: real on-chain buyback &amp; burn vs inflation/unlock traps vs $0 holder revenue (as of {TODAY}).">
<meta property="og:title" content="Top-100 Crypto Buyback &amp; Burn Audit ({TODAY})">
<meta property="og:description" content="Only {counts['A']} of Top-100 crypto assets have real on-chain buybacks/burns funded by real fees. Full 100-token audit with DefiLlama + RPC verification.">
<meta property="og:type" content="article">
<meta property="og:url" content="https://rebeeva979-cell.github.io/investment-research-portfolio/buybacks-top100.html">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Top-100 Crypto Buyback &amp; Burn Audit ({TODAY})">
<meta name="twitter:description" content="Only {counts['A']} of Top-100 tokens pass the real buyback/burn test. Full 100-token audit by Marina Rebeeva.">
<style>
:root {{
  --bg: #f6f8fb; --card: #ffffff; --text: #0f172a; --muted: #64748b; --border: #e2e8f0;
  --track: #f1f5f9; --accent: #1d4ed8;
  --a-bg: #dcfce7; --a-tx: #166534;
  --b-bg: #fef3c7; --b-tx: #92400e;
  --c-bg: #fee2e2; --c-tx: #991b1b;
  --cex-bg: #e0e7ff; --cex-tx: #3730a3;
  --d-bg: #f1f5f9; --d-tx: #475569;
}}
body.dark {{
  --bg: #0b1120; --card: #111827; --text: #f1f5f9; --muted: #94a3b8; --border: #1e293b;
  --track: #1e293b; --accent: #60a5fa;
  --a-bg: #052e16; --a-tx: #4ade80;
  --b-bg: #451a03; --b-tx: #fbbf24;
  --c-bg: #450a0a; --c-tx: #f87171;
  --cex-bg: #1e1b4b; --cex-tx: #a5b4fc;
  --d-bg: #1e293b; --d-tx: #94a3b8;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif; background: var(--bg); color: var(--text); line-height: 1.5; }}
body.lang-en .ru {{ display: none; }}
body:not(.lang-en) .en {{ display: none; }}
.wrap {{ max-width: 1200px; margin: 0 auto; padding: 24px 16px 64px; }}
.nav {{ display: flex; justify-content: space-between; align-items: center; gap: 12px; flex-wrap: wrap; margin-bottom: 20px; }}
.nav a {{ color: var(--accent); text-decoration: none; font-weight: 600; font-size: 14px; }}
.controls {{ display: flex; gap: 8px; }}
.btn {{ border: 1px solid var(--border); background: var(--card); color: var(--text); padding: 6px 12px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer; }}
h1 {{ margin: 0 0 8px; font-size: 28px; }}
.sub {{ color: var(--muted); font-size: 14.5px; margin: 0 0 20px; max-width: 880px; }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(220px, 1fr)); gap: 12px; margin-bottom: 20px; }}
.kpi {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px; }}
.kpi .lbl {{ font-size: 11.5px; text-transform: uppercase; letter-spacing: .04em; color: var(--muted); font-weight: 700; }}
.kpi .val {{ font-size: 28px; font-weight: 800; margin: 4px 0 2px; }}
.kpi .hint {{ font-size: 12.5px; color: var(--muted); }}
.charts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(340px, 1fr)); gap: 16px; margin-bottom: 24px; }}
.box {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 18px; overflow-x: auto; }}
.box h2, .box h3 {{ margin: 0 0 8px; font-size: 17px; }}
.rules {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(260px, 1fr)); gap: 12px; margin-bottom: 24px; }}
.rule {{ background: var(--card); border: 1px solid var(--border); border-left: 4px solid var(--accent); border-radius: 10px; padding: 14px 16px; font-size: 13.5px; }}
.tabs {{ display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }}
.tab {{ border: 1px solid var(--border); background: var(--card); color: var(--text); padding: 7px 14px; border-radius: 999px; font-size: 13.5px; font-weight: 600; cursor: pointer; }}
.tab.active {{ background: var(--accent); color: #fff; border-color: var(--accent); }}
table {{ width: 100%; border-collapse: collapse; font-size: 13px; }}
th, td {{ text-align: left; padding: 10px 8px; border-bottom: 1px solid var(--border); vertical-align: top; }}
th {{ color: var(--muted); font-size: 11px; text-transform: uppercase; font-weight: 700; }}
.badge {{ display: inline-block; padding: 3px 9px; border-radius: 999px; font-size: 11.5px; font-weight: 700; white-space: nowrap; }}
.b-a {{ background: var(--a-bg); color: var(--a-tx); }}
.b-b {{ background: var(--b-bg); color: var(--b-tx); }}
.b-c {{ background: var(--c-bg); color: var(--c-tx); }}
.b-cex {{ background: var(--cex-bg); color: var(--cex-tx); }}
.b-d {{ background: var(--d-bg); color: var(--d-tx); }}
.muted {{ color: var(--muted); font-size: 11.5px; }}
.callout {{ background: var(--card); border: 1px solid var(--border); border-radius: 12px; padding: 16px 18px; margin: 20px 0; font-size: 13.5px; }}
</style>
</head>
<body>
<div class="wrap">
  <nav class="nav">
    <a href="index.html">← <span class="ru">На главную портфолио</span><span class="en">Back to Portfolio</span></a>
    <div class="controls">
      <button class="btn" id="langBtn" onclick="toggleLang()">EN / RU</button>
      <button class="btn" id="themeBtn" onclick="toggleTheme()">🌙 Dark (Dune)</button>
    </div>
  </nav>

  <h1>
    <span class="ru">Аудит Top-100 криптоактивов: у кого реально есть выкуп и сжигание</span>
    <span class="en">Top-100 Crypto Buyback &amp; Burn Audit: Reality vs Marketing</span>
  </h1>
  <p class="sub">
    <span class="ru">Срез CoinGecko Top-100 на <b>{TODAY}</b> + данные DefiLlama (Fees / Revenue / Holders Revenue) + прямые RPC-аудиты контрактов сжигания (<code>0xdead</code>). Независимое исследование, не инвестрекомендация.</span>
    <span class="en">Live CoinGecko Top-100 snapshot as of <b>{TODAY}</b> + DefiLlama (Fees / Revenue / Holders Revenue) + primary on-chain RPC audits (<code>0xdead</code>). Independent research, not investment advice.</span>
  </p>

  <!-- ROW 0: KPI COUNTERS -->
  <div class="kpis">
    <div class="kpi">
      <div class="lbl"><span class="ru">Группа A · Реальный выкуп/сжигание</span><span class="en">Group A · Real Buyback / Burn</span></div>
      <div class="val" style="color:var(--a-tx)">{counts['A']} / 100</div>
      <div class="hint"><span class="ru">${total_hrev_a:,.0f}M/год (HYPE, TRX, BNB, SKY, UNI, CAKE)</span><span class="en">${total_hrev_a:,.0f}M/yr combined (HYPE, TRX, BNB, SKY, UNI, CAKE)</span></div>
    </div>
    <div class="kpi">
      <div class="lbl"><span class="ru">Группа B · Ловушка (разлоки/инфляция)</span><span class="en">Group B · Inflation / Unlock Trap</span></div>
      <div class="val" style="color:var(--b-tx)">{counts['B']} / 100</div>
      <div class="hint"><span class="ru">Сжигание есть, но эмиссия/разлоки выше (ETH, SOL, PUMP, JUP, VVV…)</span><span class="en">Burn exists, but issuance/unlocks dominate (ETH, SOL, PUMP, JUP, VVV…)</span></div>
    </div>
    <div class="kpi">
      <div class="lbl"><span class="ru">Группа C · Выручка есть, держателям $0</span><span class="en">Group C · Revenue, $0 to Holders</span></div>
      <div class="val" style="color:var(--c-tx)">{counts['C']} / 100</div>
      <div class="hint"><span class="ru">Деньги в казне или у стейкеров стейбла (AAVE, ENA, MORPHO, ONDO, ARB)</span><span class="en">Treasury or governance-only (AAVE, ENA, MORPHO, ONDO, ARB)</span></div>
    </div>
    <div class="kpi">
      <div class="lbl"><span class="ru">CEX + Стейблы/RWA + L1/Мемы</span><span class="en">CEX + Stables/RWA + L1/Memes</span></div>
      <div class="val">{counts['CEX'] + counts['D1'] + counts['D2'] + counts['D3']} / 100</div>
      <div class="hint"><span class="ru">{counts['CEX']} CEX off-chain · {counts['D1']} стейблы/RWA · {counts['D2']} L1 · {counts['D3']} мемы</span><span class="en">{counts['CEX']} CEX off-chain · {counts['D1']} stables/RWA · {counts['D2']} L1 · {counts['D3']} memes</span></div>
    </div>
  </div>

  <!-- ROW 1: INLINE SVG CHARTS -->
  <div class="charts">
    <div class="box">
      <h3><span class="ru">1. Структура CoinGecko Top-100 (100 из 100)</span><span class="en">1. CoinGecko Top-100 Breakdown (100 of 100)</span></h3>
      {svg_struct}
    </div>
    <div class="box">
      <h3><span class="ru">2. Топ-10 по годовому выкупу / сжиганию ($M/год)</span><span class="en">2. Top-10 by Annualized Buyback / Burn ($M/yr)</span></h3>
      {svg_top}
    </div>
  </div>

  <!-- 3-QUESTION ANTI-FAKE FILTER -->
  <div class="rules">
    <div class="rule">
      <b>1. <span class="ru">Куда ушли токены?</span><span class="en">Where did tokens go?</span></b><br>
      <span class="ru">На <code>0xdead</code> = уничтожены навсегда (CAKE, UNI). На кошелёк команды/Safe = могут вернуться на рынок (ETHFI, VVV).</span>
      <span class="en">Sent to <code>0xdead</code> = permanently burned (CAKE, UNI). Held in a Safe/Treasury = can be resold (ETHFI, VVV).</span>
    </div>
    <div class="rule">
      <b>2. <span class="ru">Выкуп больше разлоков и эмиссии?</span><span class="en">Does burn exceed unlocks &amp; issuance?</span></b><br>
      <span class="ru">Если сжигают на $10M, а разлоки/стейкинг печатают на $100M (SOL, AVAX, JUP, CRV) — это инфляция, а не дефляция.</span>
      <span class="en">If $10M is burned while $100M is issued/unlocked (SOL, AVAX, JUP, CRV), net supply still inflates.</span>
    </div>
    <div class="rule">
      <b>3. <span class="ru">Откуда деньги на выкуп?</span><span class="en">What funds the buyback?</span></b><br>
      <span class="ru">Из реальных торговых комиссий (HYPE, TRX, CAKE) или из off-chain обещаний биржи без ончейн-проверки (CEX-токены).</span>
      <span class="en">Recurring on-chain fees (HYPE, TRX, CAKE) vs off-chain exchange disclosures (CEX tokens).</span>
    </div>
  </div>

  <!-- BEYOND TOP-100 RPC CASES -->
  <div class="callout">
    <b><span class="ru">Важные кейсы за пределами Top-100 (из наших прямых RPC-аудитов):</span><span class="en">Notable Cases Outside Top-100 (From Our Direct RPC Audits):</span></b>
    <ul style="margin:8px 0 0;padding-left:18px;">
      <li><b>ETHFI (ether.fi):</b> <span class="ru">выкуп на $1.65M прошёл через CoW Swap, но токены осели на <code>buyback Safe</code> — до стейкеров <code>sETHFI</code> дошло <b>$0</b>.</span><span class="en">$1.65M bought via CoW Swap, but tokens stayed in <code>buyback Safe</code> — <b>$0</b> reached <code>sETHFI</code> stakers.</span></li>
      <li><b>RAY (Raydium):</b> <span class="ru">12% комиссий идёт на выкуп, но <code>FDV/MCap = 2.06×</code> и доход просел на −27% MoM (статус WAIT).</span><span class="en">12% of fees go to buybacks, but <code>FDV/MCap = 2.06×</code> and revenue fell −27% MoM (WAIT).</span></li>
      <li><b>CRV (Curve):</b> <span class="ru">RPC-аудит <code>FeeDistributor</code>: реальные выплаты всего <b>$6.4M/г</b> (в 3× ниже DefiLlama), эмиссия <b>$15.3M/г</b> (−$8.9M чистых), 81% <code>veCRV</code> у Convex/StakeDAO/Yearn.</span><span class="en">RPC audit of <code>FeeDistributor</code>: actual payouts only <b>$6.4M/yr</b> (3× below DefiLlama), emissions <b>$15.3M/yr</b> (−$8.9M net), 81% <code>veCRV</code> held by Convex/StakeDAO/Yearn.</span></li>
    </ul>
  </div>

  <!-- ROW 2: FULL 100-TOKEN INTERACTIVE TABLE -->
  <div class="box">
    <h2><span class="ru">Полная таблица всех 100 активов CoinGecko Top-100 ({TODAY})</span><span class="en">Full 100-Asset Audit Table — CoinGecko Top-100 ({TODAY})</span></h2>
    <div class="tabs">
      <button class="tab active" data-f="ABC" onclick="filterGrp('ABC')"><span class="ru">Фокус: Группы A + B + C ({counts['A']+counts['B']+counts['C']})</span><span class="en">Focus: Groups A + B + C ({counts['A']+counts['B']+counts['C']})</span></button>
      <button class="tab" data-f="A" onclick="filterGrp('A')"><span class="ru">🟢 Группа A ({counts['A']})</span><span class="en">🟢 Group A ({counts['A']})</span></button>
      <button class="tab" data-f="B" onclick="filterGrp('B')"><span class="ru">🟡 Группа B ({counts['B']})</span><span class="en">🟡 Group B ({counts['B']})</span></button>
      <button class="tab" data-f="C" onclick="filterGrp('C')"><span class="ru">🔴 Группа C ({counts['C']})</span><span class="en">🔴 Group C ({counts['C']})</span></button>
      <button class="tab" data-f="CEX" onclick="filterGrp('CEX')">CEX ({counts['CEX']})</button>
      <button class="tab" data-f="ALL" onclick="filterGrp('ALL')"><span class="ru">Все 100 активов</span><span class="en">All 100 Assets</span></button>
    </div>
    <table>
      <thead>
        <tr>
          <th>#</th>
          <th><span class="ru">Актив</span><span class="en">Asset</span></th>
          <th><span class="ru">Группа</span><span class="en">Group</span></th>
          <th>MCap / F/M</th>
          <th><span class="ru">Выкуп / Burn (год)</span><span class="en">Buyback / Burn (Ann.)</span></th>
          <th><span class="ru">Механика</span><span class="en">Mechanism</span></th>
          <th><span class="ru">Честный вывод</span><span class="en">Reality Check</span></th>
        </tr>
      </thead>
      <tbody id="tblBody">
        {''.join(table_rows)}
      </tbody>
    </table>
  </div>
</div>

<script>
function filterGrp(f) {{
  document.querySelectorAll('.tab').forEach(b => b.classList.toggle('active', b.dataset.f === f));
  document.querySelectorAll('#tblBody tr').forEach(tr => {{
    const g = tr.dataset.grp;
    const show = (f === 'ALL') || (f === 'ABC' && (g === 'A' || g === 'B' || g === 'C')) || (g === f);
    tr.style.display = show ? '' : 'none';
  }});
}}
function toggleLang() {{
  document.body.classList.toggle('lang-en');
}}
function toggleTheme() {{
  const isDark = document.body.classList.toggle('dark');
  document.getElementById('themeBtn').textContent = isDark ? '☀️ Light' : '🌙 Dark (Dune)';
}}
filterGrp('ABC');
</script>
</body>
</html>
"""

    html_path = DOCS_DIR / "buybacks-top100.html"
    html_path.write_text(page, encoding="utf-8")
    print(f"OK: CSV -> {csv_path}")
    print(f"OK: MD  -> {md_path}")
    print(f"OK: HTML -> {html_path}")
    print(f"Counts: {counts} (sum={sum(counts.values())})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
