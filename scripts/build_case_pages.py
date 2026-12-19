#!/usr/bin/env python3
"""Generate bilingual public case pages (docs/*.html) for UNI, SKY, LYFT and MORPHO.

All numbers are copied from the verified case files and snapshots listed in each
page's "Sources" block. Re-run after updating the numbers below:

    python3 scripts/build_case_pages.py
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
GH = "https://github.com/rebeeva979-cell/investment-research-portfolio/blob/main/"


def bi(ru: str, en: str) -> str:
    return f'<span class="ru">{ru}</span><span class="en">{en}</span>'


def table(rows: list[tuple[str, str, str, str]]) -> str:
    head = (
        "<thead><tr>"
        f"<th>{bi('Метрика', 'Metric')}</th>"
        f'<th class="num-r">{bi("Значение", "Value")}</th>'
        f"<th>{bi('Как читать', 'Interpretation')}</th>"
        "</tr></thead>"
    )
    body = "".join(
        f'<tr><td>{m}</td><td class="num-r">{v}</td><td>{bi(ru, en)}</td></tr>' for m, v, ru, en in rows
    )
    return f'<div class="table-wrap"><table>{head}<tbody>{body}</tbody></table></div>'


def decision(rows: list[tuple[str, str, str, str]]) -> str:
    body = "".join(
        f"<tr><th>{bi(kru, ken)}</th><td>{bi(vru, ven) if vru != ven else vru}</td></tr>"
        for kru, ken, vru, ven in rows
    )
    return f'<div class="table-wrap"><table><tbody>{body}</tbody></table></div>'


def page(c: dict) -> str:
    kpis = "".join(
        f'<div{" class=\"warn\"" if k.get("warn") else ""}><b>{k["v"]}</b>{bi(k["ru"], k["en"])}</div>' for k in c["kpi"]
    )
    sections = []
    n = 1
    for s in c["sections"]:
        sections.append(f'<h2 class="ru">{n}. {s["ru"]}</h2><h2 class="en">{n}. {s["en"]}</h2>')
        sections.append(s["html"])
        n += 1
    sources = "".join(f'<li><a href="{GH}{p}" target="_blank" rel="noopener">{label}</a></li>' for label, p in c["sources"])
    chart_html = (
        f'<figure style="margin:0 0 28px"><img src="assets/{c["chart"]}" alt="{c["chart_alt"]}" style="width:100%;height:auto;border-radius:10px" loading="lazy"></figure>'
        if c.get("chart") else ""
    )
    return f"""<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['ticker']} — {c['title_en']} | Marina Rebeeva</title>
<meta name="description" content="{c['desc']}">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="nav"><div class="wrap">
  <a class="brand" href="index.html"><span class="monogram">MR</span><span>Marina Rebeeva<small>on-chain research</small></span></a>
  <div class="navlinks">
    <a href="index.html#work">{bi('Кейсы', 'Work')}</a>
    <a href="screen.html">{bi('Скрининг', 'Screen')}</a>
    <a href="method.html">{bi('Методика', 'Method')}</a>
    <a class="keep" href="cv.html">CV</a>
    <a href="index.html#contact">{bi('Контакты', 'Contact')}</a>
    <div class="lang"><button type="button" data-setlang="ru" aria-pressed="true">RU</button><button type="button" data-setlang="en" aria-pressed="false">EN</button></div>
  </div>
</div></nav>

<header class="report-hero"><div class="wrap">
  <p class="tiny dim" style="margin:0 0 18px"><a href="index.html#work">← {bi('Все кейсы', 'All work')}</a> &nbsp;/&nbsp; Case {c['case_no']}</p>
  <div class="meta"><span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">{c['ticker']}</span><span class="badge {c['badge_cls']}">{c['badge']}</span><span class="mono dim">{c['name']} · as of {c['as_of']}</span><span class="mono dim">{c['read']} min read</span></div>
  <h1 class="ru">{c['h1_ru']}</h1>
  <h1 class="en">{c['h1_en']}</h1>
  <p class="dek ru">{c['dek_ru']}</p>
  <p class="dek en">{c['dek_en']}</p>
  <div class="kpi">{kpis}</div>
</div></header>

<main class="wrap" style="padding-top:38px"><div class="report-grid"><article class="report-body">
  {chart_html}
  {''.join(sections)}
  <h2 class="ru">{n}. Источники и ограничения</h2><h2 class="en">{n}. Sources and limits</h2>
  <p class="ru">{c['limits_ru']}</p>
  <p class="en">{c['limits_en']}</p>
  <ul>{sources}</ul>
  <div class="callout"><p class="ru" style="margin:0">Это исследовательский кейс на дату среза, а не индивидуальная инвестиционная рекомендация. Размер позиции указан как доля риск-бюджета в рамках единого стандарта Decision Card.</p><p class="en" style="margin:0">This is point-in-time research, not individual investment advice. Position size is expressed as a share of a risk budget under the common Decision Card standard.</p></div>
</article></div></main>
<footer class="footer"><div class="wrap"><span>© Marina Rebeeva · independent research</span><span class="mono">{c['ticker']} · {c['as_of']}</span></div></footer>
<script src="assets/app.js"></script>
</body></html>
"""


CASES = [
    {
        "file": "uni.html", "ticker": "UNI", "name": "Uniswap", "case_no": "04", "as_of": "30.11.2026", "read": 6,
        "chart": "uni_burn_scenarios.svg", "chart_alt": "UNI monthly on-chain burns and volume stress scenarios",
        "badge": "ADD · STAGED", "badge_cls": "live",
        "title_en": "fee switch and on-chain burn",
        "desc": "Uniswap UNI research: supply reconciliation, on-chain burn at 0xdead, holder concentration and holder revenue over 90 days.",
        "h1_ru": "Комиссии наконец доходят до держателя — через сжигание.",
        "h1_en": "Fees finally reach the holder — through burns.",
        "dek_ru": "Проверяю не объём торгов, а маршрут денег: комиссии → TokenJar → Firepit → <code>0xdead</code>. Сжигание подтверждено RPC, предложение сведено до токена, концентрация разобрана без казны.",
        "dek_en": "I test the money route rather than volume: fees → TokenJar → Firepit → <code>0xdead</code>. The burn is confirmed by RPC, supply is reconciled to the token, and concentration is shown ex-treasury.",
        "kpi": [
            {"v": "114.69M", "ru": "UNI сожжено (RPC)", "en": "UNI burned (RPC)"},
            {"v": "$31.0M", "ru": "держателям за 90д", "en": "to holders, 90d"},
            {"v": "23×", "ru": "mcap / темп burn", "en": "mcap / burn run-rate"},
            {"v": "ADD", "ru": "прошёл фильтр · частями", "en": "passed filter · staged"},
        ],
        "sections": [
            {"ru": "Вопрос: получает ли держатель UNI что-то от комиссий?", "en": "The question: does the UNI holder get anything from fees?",
             "html": '<p class="ru">Высокий объём DEX сам по себе не создаёт стоимость токена. После UNIfication (25.12.2025) комиссии v2/v3/v4 копятся в TokenJar и выкупаются за UNI, который отправляется на <code>0xdead</code>.</p><p class="en">High DEX volume alone does not create token value. After UNIfication (25 Dec 2025), v2/v3/v4 fees accumulate in TokenJar and are redeemed for UNI that is sent to <code>0xdead</code>.</p>'
                     '<div class="callout"><p class="ru" style="margin:0"><b>Короткий ответ.</b> Да — подтверждено архивным RPC: за 90 дней (31.08–30.11.2026) на <code>0xdead</code> поступило ровно <strong>4.81M UNI</strong> (сентябрь 2.48M, октябрь 1.16M, ноябрь 1.17M). Но темп сжигания уже упал вдвое от сентября: при текущем темпе (1.17M UNI/мес, $67.9M/год по $4.77) мультипликатор 43×, а при падении объёмов ещё на 30–50% — 62–87×.</p><p class="en" style="margin:0"><b>Short answer.</b> Yes — confirmed by archive RPC: over 90 days (31 Aug–30 Nov 2026) exactly <strong>4.81M UNI</strong> moved to <code>0xdead</code> (Sep 2.48M, Oct 1.16M, Nov 1.17M). Burn pace already halved from September: at the current pace (1.17M UNI/mo, $67.9M/yr at $4.77) the multiple is 43×, rising to 62–87× if volumes fall another 30–50%.</p></div>'},
            {"ru": "Сверка предложения", "en": "Supply reconciliation",
             "html": table([
                 ("RPC totalSupply()", "1,000,000,000", "неизменный genesis", "fixed genesis"),
                 ("balanceOf(0xdead)", "−114,689,581", "100M разово + 14.69M из комиссий", "100M one-off + 14.69M from fees"),
                 ("Live supply", "885,310,419", "= CoinGecko total 885.36M (&lt;0.01%)", "= CoinGecko total 885.36M (&lt;0.01%)"),
                 ("Governance Timelock", "−262,247,996", "казна DAO, не free float", "DAO treasury, not free float"),
                 ("Circulating (CoinGecko)", "607,095,896", "знаменатель Mcap $2.90B", "denominator of $2.90B mcap"),
             ])
             + '<p class="ru">Валовая доля топ-10 (85.6%) почти целиком — казна и burn-адрес. Без них держатели #3–#10 владеют <strong>23.5%</strong> обращения.</p><p class="en">The gross top-10 share (85.6%) is mostly treasury and the burn address. Excluding them, holders #3–#10 own <strong>23.5%</strong> of circulating supply.</p>'},
            {"ru": "Экономика", "en": "Economics",
             "html": table([
                 ("Fees, 1y", "$903.7M", "валовые комиссии LP + протокол", "gross LP + protocol fees"),
                 ("Holder revenue, 90d", "$30.99M", "90/90 дней; ≈$125.7M/год", "90/90 days; ≈$125.7M/yr"),
                 ("Holder revenue, 1y", "$67.0M", "до расширения fee switch", "before fee-switch expansion"),
                 ("Mcap / FDV", "$2.90B / $4.22B", "F/M 1.46 — казна Timelock", "F/M 1.46 — Timelock treasury"),
                 ("Mcap / run-rate burn", "23×", "43× к trailing 1y", "43× on trailing 1y"),
             ])},
            {"ru": "Decision Card", "en": "Decision Card",
             "html": decision([
                 ("Статус", "Status", "add — частями", "add — staged"),
                 ("Уверенность", "Confidence", "high в supply и burn; medium в устойчивости комиссий", "high on supply and burn; medium on fee durability"),
                 ("Модельный лимит (иллюстративный)", "Illustrative model cap", "высокорисковый слот, поэтапный вход", "high-risk slot, staged entry"),
                 ("Главный риск", "Main risk", "траты казны Timelock (262M UNI) перекрывают burn", "Timelock spending (262M UNI) offsets the burn"),
                 ("Отмена тезиса", "Invalidation", "30д holder revenue &lt;$4M два месяца подряд или отключение fee switch", "30d holder revenue &lt;$4M two months in a row, or fee switch disabled"),
                 ("Пересмотр", "Review", "28.12.2026", "28.12.2026"),
             ])},
        ],
        "limits_ru": "Комиссии и holder revenue — DefiLlama (агрегатор); сжигание и supply — Ethereum RPC. Метки адресов в топ-10 — эвристика Blockscout.",
        "limits_en": "Fees and holder revenue are DefiLlama aggregator data; burn and supply are Ethereum RPC. Top-10 address labels are Blockscout heuristics.",
        "sources": [("UNI Decision Card", "09_UNI/UNI_DECISION_CARD_2026-11-28.md"), ("UNI claims ledger", "09_UNI/UNI_CLAIMS_LEDGER.csv"), ("UNI v0 dashboard", "09_UNI/UNI_Dashboard.html")],
    },
    {
        "file": "sky.html", "ticker": "SKY", "name": "Sky Protocol (ex-MakerDAO)", "case_no": "05", "as_of": "30.11.2026", "read": 6,
        "chart": "sky_onchain_90d.svg", "chart_alt": "SKY 90-day supply deflation and DSPauseProxy buyback sink",
        "badge": "ADD · STAGED", "badge_cls": "live",
        "title_en": "cash flow to holders at 12.8× FDV",
        "desc": "Sky Protocol SKY research: RPC supply reconciliation, staking concentration, holder revenue over 90 days and rate risk.",
        "h1_ru": "Стейблкоин-баланс, который платит держателю токена.",
        "h1_en": "A stablecoin balance sheet that pays the token holder.",
        "dek_ru": "Самый дешёвый поток держателям в выборке: $87.7M в год при FDV $1.12B. Разводнения почти нет, 74% выпуска заблокировано в протокольных контрактах. Главный риск — ставка ФРС.",
        "dek_en": "The cheapest holder cash flow in the sample: $87.7M a year at a $1.12B FDV. Dilution is negligible and 74% of supply is locked in protocol contracts. The main risk is the Fed rate.",
        "kpi": [
            {"v": "12.8×", "ru": "FDV / поток держателям", "en": "FDV / holder flow"},
            {"v": "1.01", "ru": "FDV / Mcap", "en": "FDV / mcap"},
            {"v": "74%", "ru": "в Chief + стейкинге", "en": "in Chief + staking"},
            {"v": "ADD", "ru": "прошёл фильтр · частями", "en": "passed filter · staged"},
        ],
        "sections": [
            {"ru": "Вопрос: оплачен ли токен реальной выручкой?", "en": "The question: is the token backed by real revenue?",
             "html": '<p class="ru">Sky зарабатывает на спреде между доходностью обеспечения USDS (включая T-bills/RWA) и ставкой сбережений. Часть профицита идёт на выкуп SKY через Smart Burn Engine и вознаграждения стейкерам.</p><p class="en">Sky earns the spread between the yield on USDS collateral (including T-bills/RWA) and the savings rate. Part of the surplus funds SKY buybacks via the Smart Burn Engine and staker rewards.</p>'
                     '<div class="callout"><p class="ru" style="margin:0"><b>Короткий ответ.</b> Да: $21.62M держателям за 90 дней (89 из 90 дней). При F/M 1.01 этот поток не съедается эмиссией.</p><p class="en" style="margin:0"><b>Short answer.</b> Yes: $21.62M to holders over 90 days (89 of 90 days). With F/M at 1.01, the flow is not eaten by issuance.</p></div>'},
            {"ru": "Срез данных", "en": "Data snapshot",
             "html": table([
                 ("RPC totalSupply()", "23,444,661,704.61", "точно совпадает с CoinGecko", "exact match with CoinGecko"),
                 ("Mcap / FDV", "$1,113M / $1,121M", "F/M 1.01 — разводнения нет", "F/M 1.01 — no dilution overhang"),
                 ("Revenue, 90d", "$40.52M", "≈$164.3M/год", "≈$164.3M/yr"),
                 ("Holder revenue, 90d", "$21.62M", "89/90 дней; ≈$87.7M/год", "89/90 days; ≈$87.7M/yr"),
                 ("Ecosystem TVL", "$10.42B", "официальный API Sky", "official Sky API"),
                 ("SSR / SKY staking APY", "3.80% / 4.89%", "ставки протокола", "protocol rates"),
                 ("Price, 1y", "−14.1%", "BTC −34%, ETH −44% за тот же период", "BTC −34%, ETH −44% over the same period"),
             ])},
            {"ru": "Распределение", "en": "Distribution",
             "html": table([
                 ("Chief (governance)", "40.25%", "протокольный контракт", "protocol contract"),
                 ("LockstakeEngine", "33.73%", "стейкинг SKY", "SKY staking"),
                 ("MkrSky converter", "8.63%", "конвертер MKR↔SKY", "MKR↔SKY converter"),
                 ("Largest external wallet", "1.62%", "навеса инсайдеров не видно", "no insider overhang visible"),
             ])},
            {"ru": "Decision Card", "en": "Decision Card",
             "html": decision([
                 ("Статус", "Status", "add — частями", "add — staged"),
                 ("Уверенность", "Confidence", "high в supply и распределении; medium в ставке ФРС", "high on supply and distribution; medium on the Fed path"),
                 ("Модельный лимит (иллюстративный)", "Illustrative model cap", "среднерисковый DeFi-слот, поэтапный вход", "mid-risk DeFi slot, staged entry"),
                 ("Главный риск", "Main risk", "снижение ставок сжимает маржу; стресс в пулах stUSDS", "rate cuts compress margin; stress in stUSDS pools"),
                 ("Отмена тезиса", "Invalidation", "30д holder revenue &lt;$3M два месяца подряд или TVL &lt;$6B", "30d holder revenue &lt;$3M two months in a row, or TVL &lt;$6B"),
                 ("Пересмотр", "Review", "30.12.2026 и после заседания ФРС 09.12", "30.12.2026 and after the 9 Dec FOMC"),
             ])},
        ],
        "limits_ru": "Отдельные tx-хэши выкупа Smart Burn Engine за 90 дней не выгружены: публичный RPC вернул 403 на eth_getLogs. Поток подтверждён DefiLlama (89/90 дней) и официальным API Sky; помечен как aggregator-backed.",
        "limits_en": "Individual Smart Burn Engine buyback tx hashes for 90 days were not exported: the public RPC returned 403 on eth_getLogs. The flow is backed by DefiLlama (89/90 days) and the official Sky API and is labelled aggregator-backed.",
        "sources": [("SKY Decision Card", "11_SKY/SKY_DECISION_CARD_2026-11-30.md"), ("SKY snapshot JSON", "11_SKY/SKY_SNAPSHOT_2026-11-30.json")],
    },
    {
        "file": "lyft.html", "ticker": "LYFT", "name": "Lyft, Inc.", "case_no": "06", "as_of": "28.11.2026", "read": 6,
        "chart": "lyft_fcf_bridge.svg", "chart_alt": "LYFT 9M 2026 cash flow bridge from OCF to ultra-clean FCF",
        "badge": "ADD · CANDIDATE", "badge_cls": "live",
        "title_en": "clean free cash flow bridge",
        "desc": "Lyft equity research: FCF bridge from the Q3 2026 10-Q net of capex, stock-based compensation and insurance reserves.",
        "h1_ru": "Дешёвый FCF, если его честно почистить.",
        "h1_en": "Cheap free cash flow, once honestly cleaned.",
        "dek_ru": "Отчётный FCF выглядит как 4.9× EV. Вычитаю SBC и прирост страховых резервов — остаётся 6.5–7.9×. Бизнес растёт: Gross Bookings +17%, поездки +10%, выкуп акций $450M за 9 месяцев.",
        "dek_en": "Reported FCF looks like 4.9× EV. Net of SBC and insurance reserve build it is still 6.5–7.9×. The business is growing: Gross Bookings +17%, rides +10%, $450M buybacks in nine months.",
        "kpi": [
            {"v": "6.5×", "ru": "EV / FCF после SBC", "en": "EV / FCF after SBC"},
            {"v": "+17%", "ru": "Gross Bookings Q3", "en": "Gross Bookings Q3"},
            {"v": "$5.89B", "ru": "EV", "en": "EV"},
            {"v": "ADD", "ru": "прошёл фильтр · акция", "en": "passed filter · equity"},
        ],
        "sections": [
            {"ru": "Вопрос: сколько из OCF — реальный денежный поток акционеру?", "en": "The question: how much of OCF is real cash flow to shareholders?",
             "html": '<p class="ru">У платформ поездок OCF раздувают оборотный капитал и страховые резервы, а SBC маскирует размывание. Поэтому строю мост от OCF к «чистому» FCF по строкам 10-Q.</p><p class="en">For ride-hailing platforms, working capital and insurance reserves inflate OCF while SBC hides dilution. So I bridge OCF to “clean” FCF line by line from the 10-Q.</p>'},
            {"ru": "FCF-мост, 9M 2026", "en": "FCF bridge, 9M 2026",
             "html": table([
                 ("Operating cash flow", "$986.0M", "9M 2025: $922.2M", "9M 2025: $922.2M"),
                 ("− Capex (PP&amp;E + fleet)", "−$84.5M", "9M 2025: −$34.2M", "9M 2025: −$34.2M"),
                 ("= Reported FCF", "$901.6M", "≈$1.20B/год → 4.9× EV", "≈$1.20B/yr → 4.9× EV"),
                 ("− SBC", "−$217.3M", "реальная цена размывания", "the real cost of dilution"),
                 ("= FCF after SBC", "$684.3M", "≈$912M/год → 6.5× EV", "≈$912M/yr → 6.5× EV"),
                 ("− Insurance reserve build", "−$122.4M", "стресс: убираем 100% эффекта", "stress: remove 100% of the effect"),
                 ("= Ultra-clean FCF", "$561.9M", "≈$749M/год → 7.9× EV", "≈$749M/yr → 7.9× EV"),
             ])},
            {"ru": "Операционная динамика, Q3 2026", "en": "Operating trend, Q3 2026",
             "html": table([
                 ("Active riders", "31.6M", "+10% г/г", "+10% YoY"),
                 ("Rides", "273.5M", "+10% г/г", "+10% YoY"),
                 ("Gross Bookings", "$5,616.9M", "+17% г/г", "+17% YoY"),
                 ("Adjusted EBITDA", "$203.9M", "+47% г/г; 3.6% от GB", "+47% YoY; 3.6% of GB"),
                 ("Shares outstanding", "377.9M", "выкуп $450M за 9M", "$450M bought back in 9M"),
             ])},
            {"ru": "Decision Card", "en": "Decision Card",
             "html": decision([
                 ("Статус", "Status", "add — кандидат", "add — candidate"),
                 ("Уверенность", "Confidence", "medium: цифры первичные, риск оборотного капитала остаётся", "medium: primary numbers, working-capital risk remains"),
                 ("Сценарный диапазон", "Scenario range", "$13 bear / $22–26 base / $32+ bull", "$13 bear / $22–26 base / $32+ bull"),
                 ("Модельный лимит (иллюстративный)", "Illustrative model cap", "спутниковый слот акций (single-stock cap)", "satellite equity slot (single-stock cap)"),
                 ("Главный риск", "Main risk", "ценовая война с Uber, страховые выплаты, роботакси", "price war with Uber, insurance claims, robotaxis"),
                 ("Отмена тезиса", "Invalidation", "GB &lt;5% г/г два квартала и FCF после SBC &lt;$400M/год", "GB &lt;5% YoY for two quarters and FCF after SBC &lt;$400M/yr"),
                 ("Пересмотр", "Review", "после 10-K за FY2026 (февраль 2027)", "after the FY2026 10-K (February 2027)"),
             ])},
        ],
        "limits_ru": "Цена — Yahoo chart API (вторичный источник) на 27.11.2026; все строки cash flow — SEC 10-Q за Q3 2026 и SEC Company Facts. Accrued liabilities (+$461.4M) в мосте не вычитаются отдельно.",
        "limits_en": "Price is from the Yahoo chart API (secondary) as of 27 Nov 2026; all cash-flow lines are from the Q3 2026 SEC 10-Q and SEC Company Facts. Accrued liabilities (+$461.4M) are not separately deducted in the bridge.",
        "sources": [("LYFT FCF bridge", "05_OTHER_ASSETS/LYFT_FCF_BRIDGE_2026-11-28.md"), ("LYFT quarterly series", "05_OTHER_ASSETS/LYFT_QUARTERLY_OPERATING_SERIES_2026-11-23.csv"), ("LYFT verification update", "05_OTHER_ASSETS/LYFT_VERIFICATION_UPDATE_2026-11-23.md")],
    },
    {
        "file": "morpho.html", "ticker": "MORPHO", "name": "Morpho", "case_no": "07", "as_of": "30.11.2026", "read": 5,
        "badge": "WAIT · 0%", "badge_cls": "wait",
        "title_en": "strong protocol, no token cash flow",
        "desc": "Morpho research: multi-chain supply reconciliation, fees vs protocol revenue, fee switch status and decision card.",
        "h1_ru": "Сильный кредитный протокол, токену пока не достаётся ничего.",
        "h1_en": "A strong lending protocol whose token still gets nothing.",
        "dek_ru": "TVL $9.59B и $219M комиссий в год — но выручка протокола и держателя равна нулю: fee switch выключен. Конфликт предложения между Ethereum и Base сведён.",
        "dek_en": "$9.59B TVL and $219M of annual fees — but protocol and holder revenue are zero: the fee switch is off. The Ethereum vs Base supply conflict is reconciled.",
        "kpi": [
            {"v": "$9.59B", "ru": "TVL", "en": "TVL"},
            {"v": "$219M", "ru": "комиссии за год", "en": "fees, 1y"},
            {"v": "$0", "ru": "держателям за 90д", "en": "to holders, 90d"},
            {"v": "WAIT", "ru": "решение · 0%", "en": "decision · 0%", "warn": True},
        ],
        "sections": [
            {"ru": "Вопрос: что получает держатель MORPHO?", "en": "The question: what does the MORPHO holder receive?",
             "html": '<p class="ru">Комиссии заёмщиков уходят кредиторам и кураторам. Архитектура позволяет DAO включить долю протокола до 25% процентов, но голосования нет.</p><p class="en">Borrower fees go to lenders and curators. The architecture lets the DAO switch on a protocol share of up to 25% of interest, but no vote has passed.</p>'
                     '<div class="callout amber"><p class="ru" style="margin:0"><b>Короткий ответ.</b> Пока ничего: $0 выручки протокола за 30, 90 и 365 дней. Это governance-опцион с разлоками, а не поток.</p><p class="en" style="margin:0"><b>Short answer.</b> Nothing yet: $0 protocol revenue over 30, 90 and 365 days. It is a governance option with unlocks, not a cash flow.</p></div>'},
            {"ru": "Сверка предложения", "en": "Supply reconciliation",
             "html": table([
                 ("Ethereum RPC totalSupply()", "999,999,999.80", "канонический токен", "canonical token"),
                 ("Base RPC totalSupply()", "26,092,570.64", "часть, переведённая мостом", "bridged subset"),
                 ("Circulating (CoinGecko)", "≈706M", "совпадает с Ethereum 1.0B total", "consistent with 1.0B on Ethereum"),
                 ("Mcap / FDV", "$1,093M / $1,547M", "F/M 1.42 — впереди разлоки", "F/M 1.42 — unlocks ahead"),
             ])
             + '<p class="ru">Флаг <code>SUPPLY_SCOPE_CONFLICT</code> в v0-дашборде возник из-за сравнения подмножества на Base с полным выпуском. Знаменатель оценки корректен.</p><p class="en">The <code>SUPPLY_SCOPE_CONFLICT</code> flag in the v0 dashboard came from comparing the Base subset with total issuance. The valuation denominator is correct.</p>'},
            {"ru": "Decision Card", "en": "Decision Card",
             "html": decision([
                 ("Статус", "Status", "wait", "wait"),
                 ("Уверенность", "Confidence", "high в росте протокола; low в сроках fee switch", "high on protocol growth; low on fee-switch timing"),
                 ("Оценка", "Valuation", "∞ сейчас; ~74× FDV даже при доле 10% комиссий", "∞ today; ~74× FDV even at a 10% fee share"),
                 ("Максимальная доля", "Maximum weight", "0% до включения fee switch", "0% until the fee switch is on"),
                 ("Главный риск", "Main risk", "governance-токен без потока под давлением разлоков", "governance token without cash flow under unlock pressure"),
                 ("Триггер пересмотра", "Re-rating trigger", "принятое предложение о fee switch и FDV &lt;$800M", "an approved fee-switch proposal and FDV &lt;$800M"),
                 ("Пересмотр", "Review", "30.12.2026", "30.12.2026"),
             ])},
        ],
        "limits_ru": "Холдеры на Base не собраны (Blockscout 403). Точный график вестинга требует документации Morpho: DefiLlama /emission закрыт платным API.",
        "limits_en": "Base holders were not collected (Blockscout 403). The exact vesting schedule needs Morpho documentation: DefiLlama /emission is behind a paid API.",
        "sources": [("MORPHO Decision Card", "08_MORPHO/MORPHO_DECISION_CARD_2026-11-28.md"), ("MORPHO claims ledger", "08_MORPHO/MORPHO_CLAIMS_LEDGER.csv"), ("MORPHO verification note", "08_MORPHO/MORPHO_VERIFICATION_NOTE_2026-11-27.md")],
    },
    {
        "file": "snx.html", "ticker": "SNX", "name": "Synthetix", "case_no": "02", "as_of": "28.11.2026", "read": 5,
        "badge": "DEFENSIVE · 0%", "badge_cls": "def",
        "title_en": "SIP-423 supply overhang and Safe custody",
        "desc": "Synthetix SNX research: SIP-423 mint of 236.46M SNX, Safe 3-of-5 custody verification, protocol revenue vs $10M hurdle.",
        "h1_ru": "Lock — это не burn.",
        "h1_en": "A lock is not a burn.",
        "dek_ru": "SIP-423 выпустил 236.46M SNX (+68.6% к предложению) на мультисиг Safe 3-of-5. Исходящих переводов нет, но это обещание custody, а не on-chain вестинг — при выручке протокола $33k/год против порога $10M.",
        "dek_en": "SIP-423 minted 236.46M SNX (+68.6% to supply) into a 3-of-5 Safe multisig. No outflows as of 28 Nov 2026, but it is a custody promise rather than immutable vesting — while protocol revenue is $33k/yr against a $10M hurdle.",
        "kpi": [
            {"v": "236.5M", "ru": "SNX на Safe (RPC)", "en": "SNX in Safe (RPC)"},
            {"v": "40.7%", "ru": "от post-mint supply", "en": "of post-mint supply"},
            {"v": "303×", "ru": "разрыв до hurdle $10M", "en": "gap to $10M hurdle"},
            {"v": "DEFENSIVE", "ru": "решение · 0%", "en": "decision · 0%", "warn": True},
        ],
        "sections": [
            {"ru": "Вопрос: снимает ли SIP-423 риск навеса предложения?", "en": "The question: does SIP-423 remove the supply overhang?",
             "html": '<p class="ru">На Ethereum RPC баланс Safe <code>0x3265…cf6d</code> (версия 1.4.1, порог 3-of-5, без модулей и guard) на 28.11.2026 составляет ровно <strong>236,464,356.00 SNX</strong> из 581.40M totalSupply. Исходящих переводов не было с 06.07.2026.</p><p class="en">On Ethereum RPC, Safe <code>0x3265…cf6d</code> (v1.4.1, 3-of-5 threshold, no modules or guard) holds exactly <strong>236,464,356.00 SNX</strong> out of 581.40M totalSupply as of 28 Nov 2026, with zero outflows since 6 Jul 2026.</p>'
                     '<div class="callout amber"><p class="ru" style="margin:0"><b>Короткий ответ.</b> Нет: Safe без модулей и receipt-контракта — это политика владения, а не неизменяемый вестинг. При выручке $33k/год условие $10M практически недостижимо (разрыв 303×).</p><p class="en" style="margin:0"><b>Short answer.</b> No: a plain Safe without modules or a receipt contract is a custody policy, not trustless vesting. At $33k/yr revenue, the $10M hurdle is 303× away.</p></div>'},
            {"ru": "Срез данных", "en": "Data snapshot",
             "html": table([
                 ("RPC totalSupply()", "581,404,224 SNX", "Ethereum mainnet", "Ethereum mainnet"),
                 ("Safe balance (RPC)", "236,464,356 SNX", "40.67% выпуска, 0 оттоков", "40.67% of supply, 0 outflows"),
                 ("Protocol TVL", "$858k", "−99% г/г (DefiLlama)", "−99% YoY (DefiLlama)"),
                 ("Protocol revenue, 1y", "$33k", "Mcap/Rev ≈ 2,538×", "Mcap/Rev ≈ 2,538×"),
                 ("SIP-423 revenue hurdle", "$10.0M", "разрыв 303× к текущему темпу", "303× above current run-rate"),
             ])},
            {"ru": "Decision Card", "en": "Decision Card",
             "html": decision([
                 ("Статус", "Status", "defensive / 0% новых покупок", "defensive / 0% new buys"),
                 ("Уверенность", "Confidence", "high в балансе Safe и разрыве выручки", "high on Safe balance and revenue gap"),
                 ("Главный риск", "Main risk", "размытие 40.7% предложения при слабой ликвидности и отсутствии выручки", "40.7% supply overhang with weak liquidity and near-zero revenue"),
                 ("Триггер пересмотра", "Re-rating trigger", "развёртывание неизменяемого receipt-контракта и рост выручки >$5M/год", "deployment of an immutable receipt contract and revenue >$5M/yr"),
                 ("Пересмотр", "Review", "ежемесячно или при любом исходящем переводе из Safe", "monthly or on any Safe outflow"),
             ])},
        ],
        "limits_ru": "Конфигурация Safe проверялась на 23–28.11.2026 и может быть изменена подписантами 3-of-5. Отсутствие текущих оттоков не доказывает невозможность перевода в будущем.",
        "limits_en": "Safe configuration was verified on 23–28 Nov 2026 and can be changed by 3-of-5 signers. Absence of current outflows does not prove immutability.",
        "sources": [("SNX verification report (28.11)", "02_SNX/SNX_VERIFICATION_REPORT_2026-11-28.md"), ("SNX claims ledger", "02_SNX/SNX_CLAIMS_LEDGER.csv"), ("SNX Safe JSON", "02_SNX/SNX_SAFE_VERIFICATION_2026-11-23.json"), ("SNX full report PDF", "docs/assets/SNX_SIP423_Report.pdf")],
    },
]


def main() -> None:
    for c in CASES:
        if c["ticker"] == "LYFT":
            content = (ROOT / "scripts" / "templates" / "lyft-current.html").read_text(encoding="utf-8")
        else:
            content = page(c)
        (DOCS / c["file"]).write_text(content, encoding="utf-8")
        print("wrote", DOCS / c["file"])


if __name__ == "__main__":
    main()
