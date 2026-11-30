#!/usr/bin/env python3
"""Build docs/assets/stablecoins_market_chains.svg and docs/stablecoins.html
for Phase 4: Stablecoins & Payments Investment Landscape (incl. Brazil/LATAM & Canton Grant track).
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"


def build_svg() -> None:
    issuers = [
        ("USDT (Tether)", 173.46, 61.65, "#6ee7c8"),
        ("USDC (Circle)", 69.05, 24.54, "#60a5fa"),
        ("DAI+USDS (Sky)", 6.81, 2.42, "#a78bfa"),
        ("USDe (Ethena)", 4.92, 1.75, "#f59e0b"),
        ("RLUSD (Ripple)", 2.81, 1.00, "#38bdf8"),
        ("Other 350+", 24.32, 8.64, "#64748b"),
    ]
    chains = [
        ("Ethereum", 126.94, 45.75, "#60a5fa"),
        ("Tron", 92.54, 33.35, "#f87171"),
        ("BSC", 12.61, 4.54, "#f59e0b"),
        ("Solana", 12.43, 4.48, "#6ee7c8"),
        ("Base", 4.75, 1.71, "#38bdf8"),
        ("Arbitrum", 3.83, 1.38, "#a78bfa"),
    ]
    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 360" width="880" height="360" role="img" aria-label="Stablecoin Supply Duopoly and Settlement Chain Concentration">',
        "<style>"
        "text{font-family:Inter,ui-sans-serif,system-ui,Arial,sans-serif}"
        ".bg{fill:#0c131d}.card{fill:#111b29;stroke:#243449;stroke-width:1}"
        ".t{fill:#eaf1fb;font-size:13.5px;font-weight:700}"
        ".s{fill:#9fb0c6;font-size:10.5px}"
        ".lbl{fill:#dbe6f5;font-size:11px;font-weight:600}"
        ".val{fill:#9fb0c6;font-size:10px}"
        "</style>",
        '<rect class="bg" width="880" height="360" rx="10"/>',
        '<rect class="card" x="14" y="14" width="418" height="332" rx="8"/>',
        '<rect class="card" x="448" y="14" width="418" height="332" rx="8"/>',
        '<text x="30" y="38" class="t">1. Stablecoin Supply ($281.4B Total, 30.11.2026)</text>',
        '<text x="30" y="55" class="s">USDT + USDC duopoly = 86.2% of all USD-pegged supply</text>',
        '<text x="464" y="38" class="t">2. Settlement Rail Concentration ($B &amp; Share)</text>',
        '<text x="464" y="55" class="s">Ethereum + Tron hold 79.1%; Solana ($12.4B) &amp; Base ($4.8B) lead new rails</text>',
    ]
    for i, (name, val, sh, col) in enumerate(issuers):
        y = 82 + i * 42
        w = max(4.0, (val / 180.0) * 195.0)
        lines.append(f'<text x="30" y="{y+14}" class="lbl">{name}</text>')
        lines.append(f'<rect x="135" y="{y+3}" width="{w:.1f}" height="14" rx="3" fill="{col}"/>')
        lines.append(f'<text x="{135+w+6:.1f}" y="{y+14}" class="val">${val:.1f}B ({sh:.1f}%)</text>')

    for i, (name, val, sh, col) in enumerate(chains):
        y = 82 + i * 42
        w = max(4.0, (val / 135.0) * 215.0)
        lines.append(f'<text x="464" y="{y+14}" class="lbl">{name}</text>')
        lines.append(f'<rect x="542" y="{y+3}" width="{w:.1f}" height="14" rx="3" fill="{col}"/>')
        lines.append(f'<text x="{542+w+6:.1f}" y="{y+14}" class="val">${val:.1f}B ({sh:.1f}%)</text>')

    lines.append("</svg>")
    out = ASSETS / "stablecoins_market_chains.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}")


def build_html() -> None:
    html = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Stablecoins &amp; Payments Investment Landscape — Venture &amp; Sector Research #02 | Marina Rebeeva</title>
<meta name="description" content="Venture &amp; Sector Research #02: Stablecoins &amp; Payments value chain ($281.4B supply), issuer economics calculator, investability map, Brazil &amp; LATAM Pix rails and Canton institutional track.">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="nav">
  <div class="wrap">
    <a class="brand" href="index.html"><span class="monogram">MR</span><span>Marina Rebeeva<small>investment &amp; digital assets research</small></span></a>
    <div class="navlinks">
      <a href="index.html#work"><span class="ru">Кейсы</span><span class="en">Work</span></a>
      <a href="screen.html"><span class="ru">Скрининг</span><span class="en">Screen</span></a>
      <a class="keep" href="dex-landscape.html"><span class="ru">Секторы</span><span class="en">Sectors</span></a>
      <a href="method.html"><span class="ru">Методика</span><span class="en">Method</span></a>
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
    <p class="tiny dim" style="margin:0 0 18px"><a href="dex-landscape.html">← <span class="ru">Секторные исследования</span><span class="en">Sector Research</span></a> &nbsp;/&nbsp; Venture &amp; Sector Research #02</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">STABLECOINS &amp; PAYMENTS</span>
      <span class="badge live">$281.4B SUPPLY · 5 LAYERS</span>
      <span class="mono dim">as of 30.11.2026</span>
    </div>
    <h1 class="ru">Stablecoins &amp; Payments: кто забирает прибыль на рельсах цифрового доллара</h1>
    <h1 class="en">Stablecoins &amp; Payments: Who Captures Margin on Digital Dollar Rails</h1>
    <p class="dek ru">Разбор 5 слоёв индустрии стейблкоинов ($281.4B в обращении), карта доступности для инвестирования (публичные акции vs токены vs частные компании), интерактивная модель экономики эмитента и фокус-кейс по Бразилии и LATAM (Pix, Nubank, Mercado Pago, Bitso).</p>
    <p class="dek en">A five-layer value-chain breakdown of the $281.4B stablecoin market, investability map (public equities vs. tokens vs. private firms), interactive issuer-economics model, and a dedicated Brazil &amp; LATAM section (Pix, Nubank, Mercado Pago, Bitso).</p>
    <div class="kpi">
      <div><b>$281.4B</b><span class="ru">общий supply стейблкоинов</span><span class="en">total USD stablecoin supply</span></div>
      <div><b>86.2%</b><span class="ru">дуополия USDT + USDC</span><span class="en">USDT + USDC duopoly</span></div>
      <div><b>79.1%</b><span class="ru">доля Ethereum + Tron</span><span class="en">Ethereum + Tron share</span></div>
      <div><b>$6.81B</b><span class="ru">Sky (DAI+USDS) · лидер DeFi</span><span class="en">Sky (DAI+USDS) · DeFi leader</span></div>
    </div>
  </div>
</header>

<main class="wrap" style="padding-top:34px;max-width:1040px">

  <section style="margin-bottom:34px">
    <div class="callout">
      <p class="ru" style="margin:0"><b>Главный вывод.</b> Рост капитализации стейблкоинов ($281.4B) не означает автоматического роста прибыли эмитентов: при снижении ставки ФРС на 150–200 б.п. маржа чистых фиат-эмитентов с долей партнёрам 40–50% сжимается быстрее роста объёмов. Устойчивую экономическую ренту забирают <b>владельцы дистрибуции</b> (Coinbase, Nubank, Mercado Pago) и <b>децентрализованные балансы с прямым cash flow держателям</b> (<a href="sky.html">SKY</a>, 12.7× FDV).</p>
      <p class="en" style="margin:0"><b>Core Finding.</b> Expanding stablecoin supply ($281.4B) does not guarantee proportional issuer profit growth: a 150–200 bps Fed rate cut compresses net margins at fiat issuers sharing 40–50% of yield with distributors. Durable economic rent concentrates in <b>distribution owners</b> (Coinbase, Nubank, Mercado Pago) and <b>low-overhead decentralized balance sheets</b> (<a href="sky.html">SKY</a>, 12.7× FDV).</p>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">1. Рынок и расчётные сети (срез 30.11.2026)</h2>
    <h2 class="en">1. Market Size &amp; Settlement Rails (30 Nov 2026)</h2>
    <div class="chart" style="margin:18px 0"><img src="assets/stablecoins_market_chains.svg" alt="Stablecoin Supply Duopoly and Settlement Rail Concentration" loading="lazy"></div>
    <p class="tiny dim"><span class="ru">Источник: DefiLlama Stablecoins API (357 активов). Примечание по методике: сырой on-chain transfer volume намеренно не выдаётся за «объём платежей», так как включает биржевые переводы, арбитраж и мосты; для платёжного объёма требуется entity-labelled фильтрация.</span><span class="en">Source: DefiLlama Stablecoins API (357 assets). Methodology note: raw on-chain transfer volume is intentionally excluded as a proxy for "payment volume" because it mixes exchange internal transfers, arbitrage and bridges.</span></p>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">2. Пять слоёв бизнес-моделей и карта инвестируемости</h2>
    <h2 class="en">2. Five-Layer Value Chain &amp; Investability Map</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th><span class="ru">Слой</span><span class="en">Layer</span></th>
          <th><span class="ru">Компании и протоколы</span><span class="en">Entities</span></th>
          <th><span class="ru">Источник прибыли</span><span class="en">Profit Driver</span></th>
          <th><span class="ru">Доступность для инвестиций</span><span class="en">Investability</span></th>
        </tr></thead>
        <tbody>
          <tr><td><b>1. Issuers (Fiat &amp; DeFi)</b></td><td>Circle, Tether, <a href="sky.html">Sky</a>, Ethena, Liquity, M0, Paxos</td><td><span class="ru">Спред T-bills / RWA минус выплаты дистрибьюторам</span><span class="en">T-bill / RWA yield spread net of distribution share</span></td><td><span class="ru">Circle (акция CRCL); Sky/Ethena/Liquity (токены); Tether/Paxos/M0 (частные)</span><span class="en">Circle (CRCL equity); Sky/Ethena/Liquity (tokens); Tether/Paxos/M0 (private)</span></td></tr>
          <tr><td><b>2. Settlement Rails</b></td><td>Ethereum, Tron, Solana, Base, Stellar</td><td><span class="ru">Комиссии базового слоя, MEV, сетевой эффект ликвидности</span><span class="en">Base-layer gas fees, MEV, liquidity moat</span></td><td><span class="ru">ETH, TRX, SOL, XLM (токены); Base (дочерний бизнес COIN)</span><span class="en">ETH, TRX, SOL, XLM (tokens); Base (Coinbase subsidiary)</span></td></tr>
          <tr><td><b>3. Payment Processors</b></td><td>Bridge (Stripe), BVNK, Stripe</td><td><span class="ru">B2B FX-спред, оркестрация платежей, комплаенс</span><span class="en">B2B FX spreads, orchestration APIs, compliance</span></td><td><span class="ru">Частные компании (косвенно через публичные финтехи)</span><span class="en">Private companies (indirect via public fintechs)</span></td></tr>
          <tr><td><b>4. DeFi &amp; Lending</b></td><td>Aave, <a href="morpho.html">Morpho</a>, Curve</td><td><span class="ru">Процентный спред, комиссии свопов, кураторство хранилищ</span><span class="en">Borrow/lend spreads, swap fees, vault curation</span></td><td><span class="ru">AAVE, MORPHO, CRV (токены; проверить статус fee switch)</span><span class="en">AAVE, MORPHO, CRV (tokens; verify live fee switch)</span></td></tr>
          <tr><td><b>5. Distribution</b></td><td>Coinbase, Bitso, Nubank, Mercado Pago</td><td><span class="ru">Доля дохода от эмитента (USDC rev-share), FX, кредит</span><span class="en">Issuer rev-share (e.g., USDC), FX spreads, retail credit</span></td><td><span class="ru">COIN, NU, MELI (публичные акции); Bitso (частная)</span><span class="en">COIN, NU, MELI (public equities); Bitso (private)</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">3. Интерактивная модель экономики эмитента стейблкоина</h2>
    <h2 class="en">3. Interactive Stablecoin Issuer Economics Model</h2>
    <div class="panel" id="stb-calc">
      <div class="panel-head">
        <span class="mono">Hypothetical Fiat-Backed Issuer · Rate Sensitivity</span>
        <button type="button" id="stb-reset" class="btn" style="padding:4px 10px;font-size:12px"><span class="ru">Сбросить</span><span class="en">Reset</span></button>
      </div>
      <div class="grid-2" style="gap:14px;margin-top:12px">
        <label class="small muted"><span class="ru">Доходные резервы ($B):</span><span class="en">Yielding reserves ($B):</span> <b id="sv-res">$50B</b><br><input id="si-res" type="range" min="5" max="200" step="5" value="50" style="width:100%"></label>
        <label class="small muted"><span class="ru">Доходность резервов (T-bills %):</span><span class="en">Reserve yield (T-bills %):</span> <b id="sv-yld">4.0%</b><br><input id="si-yld" type="range" min="0.5" max="6.5" step="0.25" value="4.0" style="width:100%"></label>
        <label class="small muted"><span class="ru">Доля дохода партнёрам (%):</span><span class="en">Distribution rev-share (%):</span> <b id="sv-shr">40%</b><br><input id="si-shr" type="range" min="0" max="70" step="5" value="40" style="width:100%"></label>
        <label class="small muted"><span class="ru">Операционные расходы ($M/год):</span><span class="en">Annual OpEx ($M/yr):</span> <b id="sv-opx">$200M</b><br><input id="si-opx" type="range" min="20" max="800" step="20" value="200" style="width:100%"></label>
      </div>
      <div class="mini-result" style="margin-top:16px">
        <div><b id="so-gross">$2.00B</b><span class="ru">Доход от резервов</span><span class="en">Gross Reserve Income</span></div>
        <div><b id="so-part">$0.80B</b><span class="ru">Выплата партнёрам</span><span class="en">Partner Rev-Share</span></div>
        <div><b id="so-ebit">$1,000M</b><span class="ru">Условная операц. прибыль</span><span class="en">Implied Operating Profit</span></div>
        <div><b id="so-stress">$550M (−45%)</b><span class="ru">Прибыль при −150 б.п. ФРС</span><span class="en">Profit if Fed −150 bps</span></div>
      </div>
      <p class="tiny dim" style="margin:12px 0 0"><span class="ru">Демонстрационная модель без учёта переоценки активов и прочих доходов/расходов. Показывает, почему падение ставки ФРС на 150 б.п. режет операционную прибыль эмитента почти вдвое при фиксированном OpEx и rev-share.</span><span class="en">Illustrative unit-economics model excluding mark-to-market and non-operating items. Demonstrates why a 150 bps rate cut nearly halves operating profit under fixed OpEx and partner revenue sharing.</span></p>
    </div>
    <script>
    (function(){
      const def = {res:50, yld:4.0, shr:40, opx:200};
      const el = k => document.getElementById('si-' + k);
      function calc(){
        const res = parseFloat(el('res').value);
        const yld = parseFloat(el('yld').value) / 100;
        const shr = parseFloat(el('shr').value) / 100;
        const opx = parseFloat(el('opx').value);
        document.getElementById('sv-res').textContent = '$' + res.toFixed(0) + 'B';
        document.getElementById('sv-yld').textContent = (yld*100).toFixed(2) + '%';
        document.getElementById('sv-shr').textContent = (shr*100).toFixed(0) + '%';
        document.getElementById('sv-opx').textContent = '$' + opx.toFixed(0) + 'M';
        const grossM = res * 1000 * yld;
        const partM = grossM * shr;
        const ebitM = grossM - partM - opx;
        const yldStress = Math.max(0.0025, yld - 0.015);
        const ebitStress = res * 1000 * yldStress * (1 - shr) - opx;
        const pct = ebitM > 0 ? ((ebitStress / ebitM) - 1) * 100 : 0;
        document.getElementById('so-gross').textContent = '$' + (grossM/1000).toFixed(2) + 'B';
        document.getElementById('so-part').textContent = '$' + (partM/1000).toFixed(2) + 'B';
        document.getElementById('so-ebit').textContent = '$' + ebitM.toFixed(0) + 'M';
        document.getElementById('so-stress').textContent = '$' + ebitStress.toFixed(0) + 'M (' + (pct>=0?'+':'') + pct.toFixed(0) + '%)';
      }
      ['res','yld','shr','opx'].forEach(k => el(k).addEventListener('input', calc));
      document.getElementById('stb-reset').addEventListener('click', function(){
        ['res','yld','shr','opx'].forEach(k => { el(k).value = def[k]; });
        calc();
      });
      calc();
    })();
    </script>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">4. Фокус-регион: Stablecoins &amp; Payments в Бразилии и LATAM</h2>
    <h2 class="en">4. Regional Deep Dive: Stablecoins &amp; Payments in Brazil &amp; LATAM</h2>
    <div class="grid-2">
      <div class="card">
        <div class="num">PIX VS. USD STABLECOINS</div>
        <p class="ru">Бразильская система <b>Pix</b> (Banco Central do Brasil) уже решила задачу мгновенных и бесплатных внутренних расчётов в BRL. Поэтому стейблкоины (USDT/USDC) в Бразилии конкурируют не с Pix, а с <b>дорогими международными SWIFT/FX-переводами, B2B-импортом и долларовыми сбережениями</b>.</p>
        <p class="en">Brazil’s <b>Pix</b> (Banco Central do Brasil) already solved instant, near-zero-cost domestic BRL payments. Stablecoins (USDT/USDC) therefore do not compete with Pix locally — they replace <b>high-fee cross-border FX/SWIFT corridors, B2B import settlement and retail USD savings</b>.</p>
      </div>
      <div class="card">
        <div class="num">DISTRIBUTION &amp; REGULATION</div>
        <p class="ru"><b>Nubank (NU)</b> и <b>Mercado Pago (MELI)</b> контролируют массовую дистрибуцию, а <b>Bitso</b> и <b>Mercado Bitcoin</b> связывают ликвидность BRL со стейблкоинами. Развитие регулирования BCB (Закон 14.478/2022 и консультации по VASP/FX) усиливает конкурентный ров лицензированных игроков.</p>
        <p class="en"><b>Nubank (NU)</b> and <b>Mercado Pago (MELI)</b> own consumer distribution while <b>Bitso</b> and <b>Mercado Bitcoin</b> bridge BRL liquidity into USD stablecoins. Banco Central do Brasil’s evolving VASP/FX rules (Law 14.478/2022) raise compliance moats for licensed incumbents.</p>
      </div>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">5. Институциональное расширение (декабрьский цикл Canton Research Grants)</h2>
    <h2 class="en">5. Institutional Extension (December Canton Research Grants Track)</h2>
    <div class="callout amber">
      <p class="ru" style="margin:0"><b>Следующий шаг в декабре:</b> сравнение публичных стейблкоин-рельсов (Ethereum / Tron / Solana) с приватной институциональной расчётной инфраструктурой (<b>Canton Network</b> — токеномика burn-and-mint Canton Coin, институциональные RWA и расчёты банков) как отдельная публикация для портфолио и декабрьского грантового раунда Canton Foundation.</p>
      <p class="en" style="margin:0"><b>Next December module:</b> comparing public stablecoin rails (Ethereum / Tron / Solana) against privacy-preserving institutional settlement (<b>Canton Network</b> — Canton Coin burn-and-mint tokenomics, institutional RWA and bank settlement) for both the portfolio and the December Canton Foundation grant cycle.</p>
    </div>
  </section>

  <section style="margin-bottom:44px;border-top:1px solid var(--line);padding-top:20px">
    <div class="kicker"><span class="ru">Воспроизводимость</span><span class="en">Reproducibility</span></div>
    <p class="small muted"><span class="ru">Скрипт сбора: <code>13_STABLECOINS_PAYMENTS/collect_stablecoins_landscape.py</code> · Данные: <code>STABLECOINS_SUPPLY_2026-11-30.csv</code>, <code>STABLECOIN_CHAINS_2026-11-30.csv</code> · Тесты: <code>test_stablecoins.py</code>.</span><span class="en">Collector: <code>13_STABLECOINS_PAYMENTS/collect_stablecoins_landscape.py</code> · Datasets: <code>STABLECOINS_SUPPLY_2026-11-30.csv</code>, <code>STABLECOIN_CHAINS_2026-11-30.csv</code> · Tests: <code>test_stablecoins.py</code>.</span></p>
  </section>
</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Независимое исследование, не инвестиционная рекомендация.</span><span class="en">© 2026 Marina Rebeeva. Independent research, not investment advice.</span></p>
    <div class="links"><a href="dex-landscape.html">DEX Landscape</a><a href="dex-cex-memo.html">DEX vs CEX Memo</a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
    out = DOCS / "stablecoins.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    build_svg()
    build_html()
