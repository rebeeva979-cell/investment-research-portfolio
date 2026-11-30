#!/usr/bin/env python3
"""Build bilingual docs/services.html — Independent Research Services & Demo Portfolio Risk Monitor."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"


def main() -> None:
    html = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Research Services &amp; Portfolio Risk Monitor | Marina Rebeeva</title>
<meta name="description" content="Independent digital assets and equity research services: Research Pilot, Portfolio Audit, and Weekly Portfolio Risk &amp; Tokenomics Monitor.">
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
      <a class="keep" href="services.html"><span class="ru">Услуги</span><span class="en">Services</span></a>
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
    <p class="tiny dim" style="margin:0 0 18px"><a href="index.html">← <span class="ru">Портфолио</span><span class="en">Portfolio</span></a> &nbsp;/&nbsp; Services</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">RESEARCH SERVICES</span>
      <span class="badge live">REMOTE CONTRACT · 15–20H/WK</span>
    </div>
    <h1 class="ru">Независимая верификация активов и мониторинг рисков портфеля</h1>
    <h1 class="en">Independent Asset Verification &amp; Portfolio Risk Monitoring</h1>
    <p class="dek ru">Для инвестиционных фондов, исследовательских команд и криптобирж, которым нужна воспроизводимая проверка токеномики, supply, treasury и денежных потоков без найма штатного аналитика.</p>
    <p class="dek en">For investment funds, research teams and exchanges that need reproducible primary-source verification of tokenomics, supply, treasury flows and cash-flow bridges without hiring a full-time analyst.</p>
  </div>
</header>

<main class="wrap" style="padding-top:34px;max-width:1020px">

  <section style="margin-bottom:36px">
    <h2 class="ru">1. Форматы сотрудничества (коммерческий тест)</h2>
    <h2 class="en">1. Engagement Formats (Pilot &amp; Retainer)</h2>
    <div class="grid-3">
      <article class="card">
        <div class="num">TIER 01 · PILOT</div>
        <p class="q">Research Pilot · $300–500</p>
        <p class="ru">Аудит одного токена или акции: сверка supply (RPC vs агрегаторы), проверка treasury, выкупов, разлоков, ликвидности и Decision Card с claims ledger.</p>
        <p class="en">Single-asset verification: supply reconciliation (RPC vs. aggregators), treasury &amp; buyback check, liquidity/unlock review, Decision Card and claims ledger.</p>
      </article>
      <article class="card">
        <div class="num">TIER 02 · AUDIT</div>
        <p class="q">Portfolio Audit · $750–1,000</p>
        <p class="ru">Независимая проверка 5 активов из портфеля или watchlist по единому стандарту: сравнительная матрица, флаги риска и воспроизводимые скрипты.</p>
        <p class="en">Uniform primary-source audit of 5 portfolio or watchlist assets: comparative matrix, red-flag summary, reproducible scripts and claims ledger.</p>
      </article>
      <article class="card">
        <div class="num">TIER 03 · RETAINER</div>
        <p class="q">Monthly Monitor · $1,500–2,500/mo</p>
        <p class="ru">Еженедельный автоматизированный мониторинг 10–15 активов: контроль расхождений supply, движений treasury, регулярности buyback и триггеров отмены тезиса.</p>
        <p class="en">Weekly automated monitoring of 10–15 portfolio assets: supply drift checks, treasury-balance tracking, buyback cadence verification and invalidation alerts.</p>
      </article>
    </div>
    <p class="tiny dim" style="margin-top:10px"><span class="ru">Указанные диапазоны — ориентировочные условия коммерческого теста. Работа носит характер независимых исследований и проверки данных, не является управлением активами или индивидуальной инвестрекомендацией.</span><span class="en">Pricing ranges are indicative commercial test tiers. All engagements provide independent research and data verification, not asset management or investment advice.</span></p>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">2. Пример еженедельного отчёта: Portfolio Risk Monitor</h2>
    <h2 class="en">2. Sample Weekly Deliverable: Portfolio Risk Monitor</h2>
    <div class="panel">
      <div class="panel-head">
        <span class="mono">Portfolio Risk Monitor · Demo Format (Illustrative Data)</span>
        <span class="status">15 ASSETS · 45 CHECKS · 3 FLAGS</span>
      </div>
      <div class="mini-result" style="margin:14px 0 18px">
        <div><b>15</b><span class="ru">Активов под наблюдением</span><span class="en">Monitored assets</span></div>
        <div><b>45</b><span class="ru">Автоматических проверок</span><span class="en">Automated checks</span></div>
        <div><b style="color:var(--amber)">3</b><span class="ru">Аномалии требуют ревью</span><span class="en">Flags for review</span></div>
        <div><b style="color:var(--mint)">PASS</b><span class="ru">SHA-256 целостность данных</span><span class="en">SHA-256 data integrity</span></div>
      </div>
      <div class="table-wrap">
        <table>
          <thead><tr>
            <th><span class="ru">Контур проверки</span><span class="en">Verification Track</span></th>
            <th><span class="ru">Что проверяется</span><span class="en">What Is Checked</span></th>
            <th><span class="ru">Статус (демо)</span><span class="en">Status (Demo)</span></th>
          </tr></thead>
          <tbody>
            <tr><td><b>Supply Reconciliation</b></td><td><span class="ru">Расхождение между on-chain totalSupply(), burn-адресами и агрегаторами</span><span class="en">Divergence between on-chain totalSupply(), burn addresses and aggregators</span></td><td><span class="badge wait">REVIEW</span></td></tr>
            <tr><td><b>Treasury Monitoring</b></td><td><span class="ru">Изменение остатков на адресах казны, Timelock и мультисигах</span><span class="en">Balance changes across treasury, Timelock and multisig safes</span></td><td><span class="badge wait">REVIEW</span></td></tr>
            <tr><td><b>Buyback &amp; Accrual Activity</b></td><td><span class="ru">Проверка регулярности выкупа и фактического поступления держателям</span><span class="en">Buyback execution cadence and actual holder distribution verification</span></td><td><span class="badge wait">REVIEW</span></td></tr>
            <tr><td><b>Data Integrity Gate</b></td><td><span class="ru">SHA-256 контрольные суммы сырых снимков и прохождение unit-тестов</span><span class="en">SHA-256 checksums on raw snapshots and automated unit-test suite</span></td><td><span class="badge live">PASS</span></td></tr>
          </tbody>
        </table>
      </div>
      <p class="tiny dim" style="margin:12px 0 0"><span class="ru">Демонстрационный формат с условными показателями. В реальном отчёте каждая аномалия сопровождается первоисточником (блок/RPC/URL), датой, методологией, оценкой достоверности и объяснением инвестиционной значимости.</span><span class="en">Illustrative demo format. In production reports, every flag includes primary provenance (block/RPC/URL), timestamp, methodology, confidence tier and investment impact.</span></p>
    </div>
  </section>

  <section style="margin-bottom:44px;border-top:1px solid var(--line);padding-top:20px">
    <div class="kicker"><span class="ru">Связаться для пилота</span><span class="en">Discuss a pilot</span></div>
    <p class="small muted"><span class="ru">Email: <a href="mailto:rebeeva979@gmail.com">rebeeva979@gmail.com</a> · Telegram: <a href="https://t.me/marina_rebeeva">@marina_rebeeva</a> · Примеры реальных работ: <a href="ethfi.html">ETHFI</a>, <a href="uni.html">UNI</a>, <a href="sky.html">SKY</a>, <a href="lyft.html">LYFT</a>, <a href="dex-landscape.html">12-DEX Landscape</a>.</span><span class="en">Email: <a href="mailto:rebeeva979@gmail.com">rebeeva979@gmail.com</a> · Telegram: <a href="https://t.me/marina_rebeeva">@marina_rebeeva</a> · Live proof of work: <a href="ethfi.html">ETHFI</a>, <a href="uni.html">UNI</a>, <a href="sky.html">SKY</a>, <a href="lyft.html">LYFT</a>, <a href="dex-landscape.html">12-DEX Landscape</a>.</span></p>
  </section>

</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Независимое исследование, не инвестиционная рекомендация.</span><span class="en">© 2026 Marina Rebeeva. Independent research, not investment advice.</span></p>
    <div class="links"><a href="index.html">Home</a><a href="method.html">Method</a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
    out = DOCS / "services.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
