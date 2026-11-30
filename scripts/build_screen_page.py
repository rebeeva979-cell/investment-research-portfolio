#!/usr/bin/env python3
"""Generate bilingual public screening matrix page (docs/screen.html).

Contains ONLY public research metrics (no personal holdings, balances or IPS).
    python3 scripts/build_screen_page.py
"""
from __future__ import annotations

from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"

ROWS = [
    # ticker, link, mcap, fm, hold90_ann, mult, badge_cls, status, note_ru, note_en
    ("SKY", "sky.html", "$1.10B", "1.01", "$87.7M", "12.7× FDV", "live", "ADD · STAGED",
     "Дефляция −18M SKY за 90д (RPC); 74% в стейкинге/Chief; риск — ставка ФРС",
     "Deflationary −18M SKY over 90d (RPC); 74% in staking/Chief; Fed rate risk"),
    ("UNI", "uni.html", "$2.83B", "1.46", "$67.9M*", "42.7× (30d)", "live", "ADD · STAGED",
     "4.81M UNI сожжено за 90д (Archive RPC); темп окт–ноя 1.17M/мес; запас узкий",
     "4.81M UNI burned over 90d (Archive RPC); Oct–Nov pace 1.17M/mo; thin margin"),
    ("LYFT", "lyft.html", "$6.75B", "1.00", "$912M FCF", "6.5× EV", "live", "ADD · ≤3%",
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
    ("ETHFI", "ethfi.html", "$422M", "1.00", "$0 (90d)", "∞ (90d)", "wait", "WAIT · ≤2%",
     "Выкуп $1.65M через CoW, но $0 дошло до sETHFI; топ-10 держат 62%",
     "$1.65M CoW buybacks, but $0 reached sETHFI; top-10 hold 62%"),
    ("LTC", "ltc.html", "$3.38B", "1.00", "L1 ($0)", "—", "wait", "WAIT · ≤3%",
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
</main>
<footer class="footer"><div class="wrap"><span>© Marina Rebeeva · independent research</span><span class="mono">SCREEN · 30.11.2026</span></div></footer>
<script src="assets/app.js"></script>
</body></html>
"""
    (DOCS / "screen.html").write_text(html, encoding="utf-8")
    print("wrote", DOCS / "screen.html")


if __name__ == "__main__":
    main()
