#!/usr/bin/env python3
"""Build bilingual docs/vc-intelligence.html directly from 15_VC_INTELLIGENCE/*.csv
and 14_RIBBIT_WATCHLIST/RIBBIT_5_SCREEN_2026-11-30.csv.
"""
from __future__ import annotations

import csv
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VC_DIR = ROOT / "15_VC_INTELLIGENCE"
RIB_CSV = ROOT / "14_RIBBIT_WATCHLIST" / "RIBBIT_5_SCREEN_2026-11-30.csv"
DOCS = ROOT / "docs"


def load_csv(path: Path) -> list[dict]:
    with path.open(encoding="utf-8", newline="") as fh:
        return list(csv.DictReader(fh))


def main() -> None:
    funds = load_csv(VC_DIR / "FUNDS.csv")
    backtests = load_csv(VC_DIR / "THESIS_BACKTEST.csv")
    emerging = load_csv(VC_DIR / "EMERGING_COMPANIES.csv")
    ribbit5 = load_csv(RIB_CSV)

    fund_rows_html = []
    for f in funds:
        fund_rows_html.append(
            f'<tr><td><a href="{escape(f["website"])}" target="_blank" rel="noopener"><b>{escape(f["fund_name"])}</b></a>'
            f'<br><span class="tiny dim">{escape(f["founders"])}</span></td>'
            f'<td>{escape(f["stage"])}<br><span class="tiny dim">{escape(f["geography"])}</span></td>'
            f'<td>{escape(f["sector_focus"])}</td>'
            f'<td>{escape(f["pilot_proposal"])}</td></tr>'
        )

    bt_rows_html = []
    for b in backtests:
        cls = "def" if ("FAIL" in b["outcome"] or "MARKDOWN" in b["outcome"] or "AVOID" in b["outcome"]) else ("live" if b["outcome"] == "CONFIRMED" else "wait")
        bt_rows_html.append(
            f'<tr><td><b>{escape(b["company"])}</b><br><span class="tiny dim">{escape(b["fund"])}</span></td>'
            f'<td>{escape(b["ex_ante_signal"])}</td>'
            f'<td><span class="badge {cls}">{escape(b["outcome"])}</span></td>'
            f'<td>{escape(b["lesson"])}</td></tr>'
        )

    rib_rows_html = []
    verdict_map = {
        "UNI": ("live", "ADD · STAGED"),
        "MORPHO": ("wait", "WAIT (FEE SWITCH OFF)"),
        "ENA": ("wait", "WAIT ($0 HREV, -65% YoY)"),
        "STON": ("wait", "WATCH ($19.3M TVL)"),
        "TIBBIR": ("def", "AVOID (RUMOR / $0 REV)"),
    }
    for r in ribbit5:
        tk = r["ticker"]
        cls, lbl = verdict_map.get(tk, ("wait", "WATCH"))
        mcap_str = f"${float(r['mcap_m']):,.0f}M" if float(r["mcap_m"]) > 0 else "—"
        fdv_str = f"${float(r['fdv_m']):,.0f}M" if float(r["fdv_m"]) > 0 else "—"
        tvl_str = f"${float(r['tvl_m']):,.1f}M" if float(r["tvl_m"]) > 0 else "$0"
        hrev_str = f"${float(r['hrev_ann_90d_m']):,.1f}M ({r['hrev_90d_days']}/90d)"
        rib_rows_html.append(
            f'<tr><td><b>{escape(tk)}</b><br><span class="tiny dim">{escape(r["name"])}</span></td>'
            f'<td>{escape(r["investor_link"])}</td>'
            f'<td class="num-r">{mcap_str} / {fdv_str}<br><span class="tiny dim">F/M {escape(r["fm_ratio"])}×</span></td>'
            f'<td class="num-r">{tvl_str}</td>'
            f'<td class="num-r">{hrev_str}</td>'
            f'<td><span class="badge {cls}">{lbl}</span></td></tr>'
        )

    em_rows_html = []
    for e in emerging:
        em_rows_html.append(
            f'<tr><td class="mono">{escape(e["rank"])}</td>'
            f'<td><b>{escape(e["name"])}</b></td>'
            f'<td>{escape(e["sector"])}</td>'
            f'<td>{escape(e["investability"])}</td>'
            f'<td>{escape(e["status"])}</td>'
            f'<td>{escape(e["next_step"])}</td></tr>'
        )

    html = f"""<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>VC Intelligence: 10 Funds, 30 Deals &amp; Ribbit On-Chain Audit | Marina Rebeeva</title>
<meta name="description" content="Phase 5 VC Intelligence: 10 top crypto &amp; fintech funds, 30 historical investments including failures, 20 published theses, Ribbit 5-token on-chain audit and 20 emerging research targets.">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="nav">
  <div class="wrap">
    <a class="brand" href="index.html"><span class="monogram">MR</span><span>Marina Rebeeva<small>investment &amp; digital assets research</small></span></a>
    <div class="navlinks">
      <a href="index.html#work"><span class="ru">Кейсы</span><span class="en">Work</span></a>
      <a href="screen.html"><span class="ru">Скрининг</span><span class="en">Screen</span></a>
      <a href="dex-landscape.html"><span class="ru">Секторы</span><span class="en">Sectors</span></a>
      <a class="keep" href="vc-intelligence.html"><span class="ru">VC-база</span><span class="en">VC Intel</span></a>
      <a href="cv.html">CV</a>
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-setlang="ru" aria-pressed="true">RU</button>
        <button type="button" data-setlang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </div>
</nav>

<header class="report-hero">
  <div class="wrap">
    <p class="tiny dim" style="margin:0 0 18px"><a href="index.html#work">← <span class="ru">Портфолио</span><span class="en">Portfolio</span></a> &nbsp;/&nbsp; Phase 5 · VC Intelligence</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">VC INTELLIGENCE</span>
      <span class="badge live">10 FUNDS · 30 DEALS · 20 THESES</span>
      <span class="mono dim">as of 30.11.2026</span>
    </div>
    <h1 class="ru">VC Intelligence: как 10 фондов формируют тезисы — и почему нельзя покупать «вслепую за фондом»</h1>
    <h1 class="en">VC Intelligence: How 10 Funds Form Theses — and Why Blind VC-Following Fails</h1>
    <p class="dek ru">Разбор 10 ведущих крипто- и финтех-фондов (Ribbit, Multicoin, Paradigm, Framework, 1kx, Placeholder, Pantera, Dragonfly, a16z crypto, QED), 30 исторических сделок включая провалы против survivorship bias, и живой on-chain аудит 5 токенов линии Ribbit Capital.</p>
    <p class="dek en">A structured database of 10 top crypto and fintech funds (Ribbit, Multicoin, Paradigm, Framework, 1kx, Placeholder, Pantera, Dragonfly, a16z crypto, QED), 30 historical deals including documented write-downs to avoid survivorship bias, and a live 5-token on-chain audit of the Ribbit Capital ecosystem.</p>
    <div class="kpi">
      <div><b>10</b><span class="ru">профилей фондов (10 таблиц CSV)</span><span class="en">fund profiles (10 CSV tables)</span></div>
      <div><b>30 / 20</b><span class="ru">сделок (с провалами) / тезисов</span><span class="en">deals (incl. failures) / theses</span></div>
      <div><b>1 of 5</b><span class="ru">токенов линии Ribbit прошёл фильтр</span><span class="en">Ribbit-linked tokens passes today</span></div>
      <div><b>20</b><span class="ru">перспективных компаний в пайплайне</span><span class="en">emerging targets in pipeline</span></div>
    </div>
  </div>
</header>

<main class="wrap" style="padding-top:34px;max-width:1080px">

  <section style="margin-bottom:36px">
    <h2 class="ru">1. Практический кейс: «Следовать за Ribbit Capital, но покупать только после on-chain проверки»</h2>
    <h2 class="en">1. Live Case Study: Follow Ribbit Capital, Buy Only After On-Chain Verification</h2>
    <p class="small muted"><span class="ru">Проверка 5 токенов, связанных с Ribbit Capital / Мики Малкой (прямые раунды vs слухи по кошелькам), по реальным данным на 30.11.2026: только <b>UNI</b> проходит фильтр cash flow + dilution; <b>MORPHO</b>, <b>ENA</b> и <b>STON</b> имеют $0 выплат держателю токена; <b>TIBBIR</b> — спекулятивный актив с $0 выручки и неподтверждённой связью.</span><span class="en">Live 5-token audit across Ribbit Capital / Micky Malka links (verified VC rounds vs. wallet rumors) as of 30 Nov 2026: only <b>UNI</b> clears the cash-flow &amp; dilution bar; <b>MORPHO</b>, <b>ENA</b> and <b>STON</b> distribute $0 to token holders; <b>TIBBIR</b> carries $0 revenue and unverified attribution.</span></p>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Token</th>
          <th><span class="ru">Связь с фондом</span><span class="en">Investor Link</span></th>
          <th class="num-r">Mcap / FDV</th>
          <th class="num-r">TVL</th>
          <th class="num-r">Holder Rev (Ann.)</th>
          <th><span class="ru">Вердикт</span><span class="en">Verdict</span></th>
        </tr></thead>
        <tbody>{''.join(rib_rows_html)}</tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">2. Профили 10 венчурных и ликвидных фондов</h2>
    <h2 class="en">2. Ten Venture &amp; Liquid Fund Profiles</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Fund &amp; Founders</th>
          <th>Stage &amp; Geo</th>
          <th>Sector Focus</th>
          <th>Tailored Research Pilot Proposal</th>
        </tr></thead>
        <tbody>{''.join(fund_rows_html)}</tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">3. Ретроспективный тест гипотез (включая провалы — против survivorship bias)</h2>
    <h2 class="en">3. Ex-Ante Thesis Backtest (Including Failures to Prevent Survivorship Bias)</h2>
    <p class="small muted"><span class="ru">Где цена входа фонда не раскрыта, вымышленная доходность не рассчитывается. Провалы (FTX, Terra/UST, OpenSea markdown, CeFi credit) включены обязательно, чтобы видеть, что ломает тезисы даже у лучших фондов.</span><span class="en">Where entry valuation is undisclosed, no ROI is fabricated. Documented failures (FTX, Terra/UST, OpenSea markdowns) are included alongside winners to isolate thesis-breaking failure modes.</span></p>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Deal &amp; Fund</th>
          <th>Ex-Ante Signal at Entry</th>
          <th>Outcome</th>
          <th>Analytical Lesson</th>
        </tr></thead>
        <tbody>{''.join(bt_rows_html)}</tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">4. Карта из 20 компаний и протоколов для дальнейшего исследования</h2>
    <h2 class="en">4. Twenty Emerging Companies &amp; Protocols Pipeline</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>#</th>
          <th>Entity</th>
          <th>Sector</th>
          <th>Investability</th>
          <th>Current Status</th>
          <th>Next Research Step</th>
        </tr></thead>
        <tbody>{''.join(em_rows_html)}</tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:44px;border-top:1px solid var(--line);padding-top:20px">
    <div class="kicker"><span class="ru">База данных и тесты</span><span class="en">Database &amp; tests</span></div>
    <p class="small muted"><span class="ru">Модуль <code>15_VC_INTELLIGENCE/</code> содержит все 10 таблиц CSV (<code>FUNDS</code>, <code>FUND_PEOPLE</code>, <code>FUND_THESES</code>, <code>FUND_INVESTMENTS</code>, <code>SECTOR_SIGNALS</code>, <code>EMERGING_COMPANIES</code>, <code>THESIS_BACKTEST</code>, <code>RESEARCH_CONTACTS</code>, <code>CAREER_OPPORTUNITIES</code>, <code>OUTREACH_TRACKER</code>) и автотесты <code>test_vc_intelligence.py</code>.</span><span class="en">Module <code>15_VC_INTELLIGENCE/</code> ships all 10 normalized CSV tables and automated unit tests (<code>test_vc_intelligence.py</code>).</span></p>
  </section>
</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Независимое исследование, не инвестиционная рекомендация.</span><span class="en">© 2026 Marina Rebeeva. Independent research, not investment advice.</span></p>
    <div class="links"><a href="dex-landscape.html">DEX Landscape</a><a href="stablecoins.html">Stablecoins</a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
    out = DOCS / "vc-intelligence.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
