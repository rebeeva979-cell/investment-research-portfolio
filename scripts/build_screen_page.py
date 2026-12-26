#!/usr/bin/env python3
"""Generate bilingual public screening matrix page (docs/screen.html).

Contains ONLY public research metrics (no personal holdings, balances or IPS).
    python3 scripts/build_screen_page.py
"""
from __future__ import annotations

from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"

CATALOG_NOTE = '<aside class="card" id="catalog-context" style="margin-bottom:26px"><p><span class="ru">Эта матрица сохраняет исходный срез 30.11.2026. Более поздние разборы, предварительные кейсы и учебные модели собраны в каталоге. Данные и статусы матрицы при обновлении навигации не пересчитывались.</span><span class="en">This matrix retains its original 30 Nov 2026 snapshot. The catalog includes later research, preliminary cases and learning models. Matrix data and verdicts were not recalculated during this navigation update.</span></p><a class="btn" href="research.html"><span class="ru">Все исследования и модели</span><span class="en">All research and models</span> →</a></aside>'

ROWS = [
    # ticker, link, mcap, fm, hold90_ann, mult, badge_cls, status, note_ru, note_en
    ("SKY", "sky.html", "$1.10B", "1.01", "$87.7M", "12.7× FDV", "live", "ADD · STAGED",
     "Дефляция −18M SKY за 90д (RPC); 74% в стейкинге/Chief; риск — ставка ФРС",
     "Deflationary −18M SKY over 90d (RPC); 74% in staking/Chief; Fed rate risk"),
    ("UNI", "uni.html", "$2.83B", "1.46", "$67.9M*", "42.7× (30d)", "live", "ADD · STAGED",
     "4.81M UNI сожжено за 90д (Archive RPC); темп окт–ноя 1.17M/мес; запас узкий",
     "4.81M UNI burned over 90d (Archive RPC); Oct–Nov pace 1.17M/mo; thin margin"),
    ("LYFT", "lyft.html", "$6.75B", "1.00", "$912M FCF", "6.5× EV", "live", "ADD · CANDIDATE",
     "SEC 10-Q: FCF после SBC $684M за 9M (7.9× без страх. резервов), GB +17%",
     "SEC 10-Q: post-SBC FCF $684M in 9M (7.9× ex-insurance), GB +17%"),
    ("HYPE", None, "$15.86B", "4.00", "$875M", "72.4× FDV", "wait", "WAIT",
     "Сильнейший поток (90/90д), но $63.6B FDV и тяжёлые ежемесячные анлоки команды",
     "Strongest flow (90/90d), but $63.6B FDV and heavy monthly team unlocks"),
    ("AAVE", None, "$1.43B", "1.04", "$0 (90d)", "∞ (90d)", "wait", "WAIT",
     "Выручка протокола $85M/г, но приток AAVE в Collector встал 19.04.2026 (0/90д)",
     "$85M/yr protocol revenue, but AAVE Collector inflows paused on 19 Apr 2026 (0/90d)"),
    ("LDO", None, "$193M", "1.22", "$16.5M", "14.2× FDV", "wait", "WAIT",
     "NEST выкупает только сверх $40M/г выручки; лишь 2 батча за 90 дней",
     "NEST buys back only above a $40M/yr revenue hurdle; just 2 batches in 90d"),
    ("JUP", None, "$820M", "2.07", "$32.8M", "51.7× FDV", "wait", "WAIT",
     "Поток Litterbox живой (89/90д), но F/M 2.07 и разлок ~200M JUP в янв. 2027",
     "Active Litterbox flow (89/90d), but F/M 2.07 and ~200M JUP unlock in Jan 2027"),
    ("SYRUP", None, "$80M", "1.09", "$3.0M", "28.7× FDV", "wait", "WAIT",
     "Дёшево к выручке, но −74% за год, уход сооснователя и COO, вопросы к офчейн-залогам",
     "Cheap on revenue, but −74% YoY, co-founder/COO exits, off-chain collateral scrutiny"),
    ("PENDLE", None, "$206M", "1.62", "$4.6M", "72.8× FDV", "wait", "WAIT",
     "Поток 90/90д, но дорого на FDV и TVL просел до $775M",
     "90/90d flow, but expensive on FDV and TVL contracted to $775M"),
    ("MORPHO", "morpho.html", "$1.09B", "1.42", "$0", "∞", "wait", "WAIT · 0%",
     "TVL $9.59B и $219M комиссий/г, но fee switch выключен ($0 держателям)",
     "$9.59B TVL and $219M/yr fees, but fee switch is off ($0 to holders)"),
    ("ETHFI", "ethfi.html", "$422M", "1.00", "$0 (90d)", "∞ (90d)", "wait", "WAIT",
     "Выкуп $1.98M (3.11M ETHFI) через CoW, но $0 дошло до sETHFI; топ-10 держат 62%",
     "$1.98M (3.11M ETHFI) CoW buybacks, but $0 reached sETHFI; top-10 hold 62%"),
    ("LTC", "ltc.html", "$3.38B", "1.00", "L1 ($0)", "—", "wait", "WAIT",
     "Комиссии 0.20% бюджета майнеров; халвинг ≈07.2027 — событие, не тезис",
     "Fees are 0.20% of miner budget; ≈Jul 2027 halving is an event, not a thesis"),
    ("SNX", "snx.html", "$84M", "1.00*", "$0", "2,538× rev", "def", "DEFENSIVE · 0%",
     "236.5M SNX (+68.6%) на Safe 3-of-5; разрыв выручки к hurdle $10M — 303×",
     "236.5M SNX (+68.6%) in a 3-of-5 Safe; 303× gap to the $10M hurdle"),
    ("ONDO", None, "$1.35B", "2.05", "$0", "∞", "def", "AVOID",
     "18.01.2027 разлок ~1.71–1.94B ONDO (+35–40% обращения) при $0 держателям",
     "18 Jan 2027 cliff unlock (~1.71–1.94B ONDO, +35–40% circ) with $0 to holders"),
    ("AERO", None, "$86M", "8.92", "$124.6M*", "ve(3,3)", "def", "AVOID (spot)",
     "Комиссии идут только 4-летним veAERO; спот-держателя размывает эмиссия (F/M 8.92)",
     "Fees go only to 4-year veAERO lockers; spot holders are diluted (F/M 8.92)"),
    ("COMP", None, "$180M", "1.00", "$0", "∞", "def", "AVOID",
     "Выручка $3.2M/г, $0 держателям; DAO финансирует V4/RWA без fee switch",
     "$3.2M/yr revenue, $0 to holders; DAO funds V4/RWA with no fee switch"),
]

MACRO_ROWS = [
    ("SGOV", "0–3m US T-Bills", "$100.71", "0.0%*", "0.0%", "1.0%", "live", "CORE CASH",
     "Долларовая подушка под ~3.8–4.0% годовых с минимальной волатильностью",
     "USD cash parking at ~3.8–4.0% annualized with minimal volatility"),
    ("VOO", "S&P 500 ETF", "$669.79", "+6.6%", "−6.5%", "14.9%", "live", "CORE DCA",
     "Базовый якорь акций США на горизонт 10 лет",
     "Broad US equity core anchor for a 10-year horizon"),
    ("SCHD", "US Dividend ETF", "$35.67", "+29.3%", "−1.5%", "12.1%", "live", "ADD · STAGED",
     "Защитный денежный поток с низкой волатильностью",
     "Defensive dividend cash flow with low realized volatility"),
    ("GLD", "Gold ETF (SPDR)", "$334.40", "−13.8%", "−32.6%", "29.9%", "live", "ADD · STAGED",
     "Глубокая коррекция −33% от 52w пика; защита от долгов и инфляции",
     "Deep −33% pullback from 52w high; sovereign debt and inflation hedge"),
    ("MOO", "Agribusiness ETF", "$81.01", "+10.8%", "−8.8%", "15.3%", "live", "ADD · STAGED",
     "Реальный сектор (удобрения, техника, еда), низкая волатильность",
     "Real-economy agribusiness (fertilizers, equipment, food), low volatility"),
    ("NTR", "Nutrien (Potash)", "$67.90", "+16.7%", "−19.1%", "32.9%", "wait", "WATCH / SMALL",
     "Мировой лидер удобрений; откат −19% от пика при сильном годовом тренде",
     "Global potash leader; −19% off high within a positive 1y trend"),
    ("COPX", "Copper Miners ETF", "$61.34", "−4.6%", "−36.4%", "50.1%", "wait", "WATCH / SMALL",
     "Ставка на электрификацию и ИИ-инфраструктуру после −36% от пика",
     "Electrification and AI-grid demand thesis after a −36% pullback"),
    ("IEF", "7–10y US Treasury", "$91.66", "−6.0%", "−6.5%", "5.4%", "wait", "WATCH / SMALL",
     "Доходность ~4.9% в USD, хедж от рецессии",
     "~4.9% USD yield, recession hedge"),
    ("OFZ-PD", "RU Govt Bonds (LEAD)", "RGBI ~110.8", "16.7–17.1% YTM", "—", "—", "wait", "RUB SLEEVE",
     "Премия +3 п.п. к ключевой ставке ЦБ РФ 14.0%, но валютный риск RUB/USD",
     "+3pp over the 14.0% CBR key rate, but carries RUB/USD currency risk"),
    ("SLV / URA", "Silver / Uranium", "$39.4 / $29.2", "−23% / −36%", "−63% / −53%", "67% / 52%", "wait", "WAIT",
     "Волатильность на уровне крипты; только малые сателлитные доли после базы",
     "Crypto-level volatility; satellite weights only after base formation"),
]


def bi(ru: str, en: str) -> str:
    return f'<span class="ru">{ru}</span><span class="en">{en}</span>'


def main() -> None:
    tr = []
    for tk, link, mcap, fm, hold, mult, bcls, st, nru, nen in ROWS:
        name = f'<a href="{link}"><b>{tk}</b></a>' if link else f"<b>{tk}</b>"
        tr.append(
            f'<tr><td>{name}</td><td class="num-r">{mcap}</td><td class="num-r">{fm}</td>'
            f'<td class="num-r">{hold}</td><td class="num-r">{mult}</td>'
            f'<td><span class="badge {bcls}">{st}</span></td><td>{bi(nru, nen)}</td></tr>'
        )
    mtr = []
    for tk, name, px, y1, dd, vol, bcls, st, nru, nen in MACRO_ROWS:
        mtr.append(
            f'<tr><td><b>{tk}</b><br><span class="tiny dim">{name}</span></td><td class="num-r">{px}</td>'
            f'<td class="num-r">{y1}</td><td class="num-r">{dd}</td><td class="num-r">{vol}</td>'
            f'<td><span class="badge {bcls}">{st}</span></td><td>{bi(nru, nen)}</td></tr>'
        )
    html = f"""<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Cross-Asset Screening Matrix | Marina Rebeeva</title>
<meta name="description" content="Public screening matrix of 16 DeFi protocols and equities tested on one three-part filter: 90-day holder cash flow, valuation multiple and dilution.">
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
    <div class="lang"><button type="button" data-setlang="ru" aria-pressed="true">RU</button><button type="button" data-setlang="en" aria-pressed="false">EN</button></div>
  </div>
</div></nav>

<header class="report-hero"><div class="wrap">
  <p class="tiny dim" style="margin:0 0 18px"><a href="index.html#work">← {bi('Все кейсы', 'All work')}</a> &nbsp;/&nbsp; Screening Matrix</p>
  <div class="meta"><span class="badge live">16 ASSETS · 30.11.2026</span><span class="mono dim">Archive RPC · SEC EDGAR · DefiLlama · CoinGecko</span></div>
  <h1 class="ru">Единый фильтр для 16 протоколов и акций.</h1>
  <h1 class="en">One filter across 16 protocols and equities.</h1>
  <p class="dek ru">Актив проходит в кандидаты только при трёх условиях одновременно: ① реальный поток денег держателю за последние 90 дней, ② оценка ≤50× к этому потоку и ③ отсутствие размытия, которое его съедает (F/M ≤1.5). Из 16 имён фильтр проходят три.</p>
  <p class="dek en">An asset qualifies only if all three conditions hold at once: ① real cash flow to holders over the last 90 days, ② valuation ≤50× that flow, and ③ no dilution overhang eating it (F/M ≤1.5). Three of 16 pass.</p>
</div></header>

<main class="wrap" style="padding-top:34px">
  {CATALOG_NOTE}
  <div class="table-wrap"><table>
    <thead><tr>
      <th>{bi('Актив', 'Asset')}</th>
      <th class="num-r">Mcap</th>
      <th class="num-r">F/M</th>
      <th class="num-r">{bi('Поток (анн.)', 'Flow (ann.)')}</th>
      <th class="num-r">{bi('Мультипл.', 'Multiple')}</th>
      <th>{bi('Статус', 'Status')}</th>
      <th>{bi('Ключевой вывод', 'Key finding')}</th>
    </tr></thead>
    <tbody>{''.join(tr)}</tbody>
  </table></div>
  <p class="caption ru">* UNI: аннуализирован по текущему темпу окт–ноя 1.17M UNI/мес × $4.77 (Archive RPC). AERO: комиссии распределяются только среди 4-летних держателей veAERO. SNX: 236.5M SNX на Safe не включены в свободное обращение, но создают навес 40.7%. Не индивидуальная инвестиционная рекомендация.</p>
  <p class="caption en">* UNI: annualized from the Oct–Nov pace of 1.17M UNI/mo × $4.77 (Archive RPC). AERO: fees accrue only to 4-year veAERO lockers. SNX: 236.5M SNX in the Safe create a 40.7% overhang. Not individual investment advice.</p>

  <h2 class="ru" style="margin-top:44px">2. Кросс-активный контекст: металлы, облигации, ОФЗ, агробизнес и ETF</h2>
  <h2 class="en" style="margin-top:44px">2. Cross-asset context: metals, bonds, OFZ, agriculture &amp; broad ETFs</h2>
  <p class="dek ru" style="margin-bottom:18px">Сравнение волатильности (252 торговых дня) и просадки от 52-недельного максимума для диверсификации за пределами крипты. Источник: Yahoo Chart API (30.11.2026); ОФЗ РФ — открытые источники (`LEAD`).</p>
  <p class="dek en" style="margin-bottom:18px">Realized volatility (252 trading days) and drawdown from 52-week highs for diversification outside crypto. Source: Yahoo Chart API (30 Nov 2026); Russian OFZ — public sources (`LEAD`).</p>
  <div class="table-wrap"><table>
    <thead><tr>
      <th>{bi('Инструмент', 'Instrument')}</th>
      <th class="num-r">{bi('Цена', 'Price')}</th>
      <th class="num-r">1Y</th>
      <th class="num-r">{bi('От 52w пика', 'vs 52w high')}</th>
      <th class="num-r">{bi('Вол-ть', 'Vol (252d)')}</th>
      <th>{bi('Роль', 'Role')}</th>
      <th>{bi('Комментарий', 'Note')}</th>
    </tr></thead>
    <tbody>{''.join(mtr)}</tbody>
  </table></div>
</main>
<footer class="footer"><div class="wrap"><span>© Marina Rebeeva · independent research</span><span class="mono">SCREEN · 30.11.2026</span></div></footer>
<script src="assets/app.js"></script>
</body></html>
"""
    (DOCS / "screen.html").write_text(html, encoding="utf-8")
    print("wrote", DOCS / "screen.html")


if __name__ == "__main__":
    main()
