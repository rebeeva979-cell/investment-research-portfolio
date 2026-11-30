#!/usr/bin/env python3
"""Build docs/assets/dex_landscape_take_rate.svg and docs/dex-landscape.html
for Venture & Sector Research #01: DEX Investment Landscape.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
ASSETS = DOCS / "assets"


def build_svg() -> None:
    # Panel 1: Annualized Revenue vs Holder Revenue ($M)
    # Panel 2: Gross vs Protocol vs Holder Take Rate (bps)
    # Using verified 30.11.2026 snapshot from 12_DEX_LANDSCAPE/DEX_LANDSCAPE_DATA_2026-11-30.csv
    rev_items = [
        ("HYPE", 875.2, 875.2, "#6ee7c8", "70.1× FDV"),
        ("AERO*", 127.0, 125.6, "#f59e0b", "veAERO only"),
        ("UNI", 120.4, 120.4, "#6ee7c8", "34× (43× 30d)"),
        ("JUP", 90.8, 32.8, "#60a5fa", "50.1× FDV"),
        ("RAY", 47.1, 29.6, "#60a5fa", "24.4× FDV"),
        ("COW", 17.2, 0.0, "#f87171", "$0 to holders"),
    ]
    bps_items = [
        ("RAY", 23.70, 3.80, 2.36),
        ("JUP*", 19.74, 5.98, 3.67),
        ("UNI", 9.40, 1.15, 1.15),
        ("COW", 6.45, 3.59, 0.00),
        ("HYPE", 5.09, 3.88, 3.88),
        ("AERO", 3.84, 3.16, 3.09),
    ]

    lines = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 390" width="880" height="390" role="img" aria-label="DEX Investment Landscape: Revenue vs Holder Capture and Take Rates">',
        "<style>"
        "text{font-family:Inter,ui-sans-serif,system-ui,Arial,sans-serif}"
        ".bg{fill:#0c131d}.card{fill:#111b29;stroke:#243449;stroke-width:1}"
        ".t{fill:#eaf1fb;font-size:13.5px;font-weight:700}"
        ".s{fill:#9fb0c6;font-size:10.5px}"
        ".lbl{fill:#dbe6f5;font-size:11px;font-weight:600}"
        ".val{fill:#9fb0c6;font-size:10px}"
        "</style>",
        '<rect class="bg" width="880" height="390" rx="10"/>',
        '<rect class="card" x="14" y="14" width="418" height="362" rx="8"/>',
        '<rect class="card" x="448" y="14" width="418" height="362" rx="8"/>',
        # Left panel titles
        '<text x="30" y="38" class="t">1. Annualized Revenue vs. Holder Capture ($M)</text>',
        '<text x="30" y="55" class="s">90d run-rate · HYPE is 7× larger than UNI; COW pays $0 to holders</text>',
        # Right panel titles
        '<text x="464" y="38" class="t">2. Take Rate Structure: Gross vs. Net vs. Holder (bps)</text>',
        '<text x="464" y="55" class="s">1 bps = 0.01% of volume · AMMs pay LPs (~88% on UNI); CLOB keeps 76%</text>',
    ]

    # Left panel bars (log-like visual scale capped nicely: HYPE gets full 240px, others scaled linearly with break or sqrt)
    # Better: linear scale up to 900M with clear labels, or sqrt scale clearly noted -> use sqrt scale for readability with note
    import math
    max_val = 900.0
    bar_x = 92
    max_w = 245.0
    for i, (tk, rev, hrev, col, note) in enumerate(rev_items):
        y = 84 + i * 44
        w_rev = (math.sqrt(rev) / math.sqrt(max_val)) * max_w
        w_hrev = (math.sqrt(hrev) / math.sqrt(max_val)) * max_w if hrev > 0 else 2.0
        lines.append(f'<text x="30" y="{y+14}" class="lbl">{tk}</text>')
        lines.append(f'<rect x="{bar_x}" y="{y}" width="{w_rev:.1f}" height="11" rx="3" fill="#2c445e"/>')
        lines.append(f'<rect x="{bar_x}" y="{y+13}" width="{w_hrev:.1f}" height="11" rx="3" fill="{col}"/>')
        lines.append(f'<text x="{bar_x + max(w_rev, w_hrev) + 6:.1f}" y="{y+10}" class="val">${rev:.1f}M rev</text>')
        lines.append(f'<text x="{bar_x + max(w_rev, w_hrev) + 6:.1f}" y="{y+22}" class="val" fill="{col}">${hrev:.1f}M · {note}</text>')

    # Left legend
    lines.append('<rect x="30" y="352" width="10" height="8" rx="2" fill="#2c445e"/><text x="45" y="360" class="s">Protocol revenue</text>')
    lines.append('<rect x="145" y="352" width="10" height="8" rx="2" fill="#6ee7c8"/><text x="160" y="360" class="s">Holder capture (sqrt scale)</text>')
    lines.append('<text x="305" y="360" class="s">*AERO: 4y veAERO</text>')

    # Right panel bars (linear scale up to 25 bps)
    rx = 516
    rmax_w = 250.0
    for i, (tk, gross, net, hold) in enumerate(bps_items):
        y = 84 + i * 44
        wg = (gross / 25.0) * rmax_w
        wn = (net / 25.0) * rmax_w
        wh = (hold / 25.0) * rmax_w if hold > 0 else 2.0
        lines.append(f'<text x="464" y="{y+15}" class="lbl">{tk}</text>')
        lines.append(f'<rect x="{rx}" y="{y}" width="{wg:.1f}" height="8" rx="2" fill="#33506b"/>')
        lines.append(f'<rect x="{rx}" y="{y+10}" width="{wn:.1f}" height="8" rx="2" fill="#60a5fa"/>')
        lines.append(f'<rect x="{rx}" y="{y+20}" width="{wh:.1f}" height="8" rx="2" fill="{"#6ee7c8" if hold > 0 else "#f87171"}"/>')
        lines.append(f'<text x="{rx + wg + 6:.1f}" y="{y+12}" class="val">{gross:.1f} / {net:.1f} / {hold:.1f} bps</text>')

    # Right legend
    lines.append('<rect x="464" y="352" width="10" height="8" rx="2" fill="#33506b"/><text x="479" y="360" class="s">Gross fees</text>')
    lines.append('<rect x="548" y="352" width="10" height="8" rx="2" fill="#60a5fa"/><text x="563" y="360" class="s">Protocol</text>')
    lines.append('<rect x="622" y="352" width="10" height="8" rx="2" fill="#6ee7c8"/><text x="637" y="360" class="s">Holder</text>')
    lines.append('<text x="692" y="360" class="s">*JUP spot-only denom.</text>')
    lines.append("</svg>")

    out = ASSETS / "dex_landscape_take_rate.svg"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {out}")


def build_html() -> None:
    html = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DEX Investment Landscape — Venture &amp; Sector Research #01 | Marina Rebeeva</title>
<meta name="description" content="Venture &amp; Sector Research #01: DEX Investment Landscape comparing Uniswap, Hyperliquid, Jupiter, Aerodrome, Raydium and CoW Protocol across 10 metrics, 5 hypotheses and 2030-2033 scenarios.">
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
    <p class="tiny dim" style="margin:0 0 18px"><a href="index.html#work">← <span class="ru">Портфолио</span><span class="en">Portfolio</span></a> &nbsp;/&nbsp; Venture &amp; Sector Research #01</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">SECTOR RESEARCH</span>
      <span class="badge live">12 DEXs · 10 METRICS · DEX/CEX 14.12%</span>
      <span class="mono dim">as of 30.11.2026</span>
      <span class="mono dim">10 min read</span>
    </div>
    <h1 class="ru">DEX Investment Landscape: где оседает стоимость торговой инфраструктуры</h1>
    <h1 class="en">DEX Investment Landscape: Where Trading Infrastructure Value Accrues</h1>
    <p class="dek ru">Сравнение 12 DEX-протоколов — Uniswap, Hyperliquid, Jupiter, Aerodrome, Raydium, CoW Protocol, PancakeSwap, Curve, Orca, Meteora, GMX и dYdX — по 10 метрикам, 5 проверяемым гипотезам и DEX/CEX Ratio (14.12%). <a href="dex-cex-memo.html"><b>Открыть IC Memo: DEX vs CEX →</b></a></p>
    <p class="dek en">A 10-metric, hypothesis-driven comparison of 12 DEX protocols — Uniswap, Hyperliquid, Jupiter, Aerodrome, Raydium, CoW Protocol, PancakeSwap, Curve, Orca, Meteora, GMX and dYdX — plus Spot DEX/CEX Ratio (14.12%). <a href="dex-cex-memo.html"><b>Read IC Memo: DEX vs CEX →</b></a></p>
    <div class="kpi">
      <div><b>14.12%</b><span class="ru">Spot DEX / (DEX+CEX) · $8.03B/д vs $48.85B</span><span class="en">Spot DEX / (DEX+CEX) · $8.03B/d vs $48.85B</span></div>
      <div><b>$875M/yr</b><span class="ru">поток держателям HYPE (69.9× FDV)</span><span class="en">HYPE holder flow (69.9× FDV)</span></div>
      <div><b>12.5× / 2.9×</b><span class="ru">FDV/HRev у CAKE (F/M 1.04) и GMX (1.00)</span><span class="en">FDV/HRev on CAKE (F/M 1.04) &amp; GMX (1.00)</span></div>
      <div><b>12 DEXs</b><span class="ru">50.8% Spot TAM без двойного счёта</span><span class="en">50.8% Spot TAM, zero double-counting</span></div>
    </div>
  </div>
</header>

<main class="wrap" style="padding-top:34px;max-width:1060px">

  <section style="margin-bottom:34px">
    <div class="callout">
      <p class="ru" style="margin:0"><b>Executive Summary для управляющего фондом.</b> Рост объёмов DEX больше не гарантирует доходность инвестору в токен. На горизонте 3–7 лет максимальную экономическую стоимость создают вертикально интегрированный CLOB (<b>Hyperliquid</b>: ~$185B/мес perp run-rate, $875M/год в Assistance Fund) и мультичейн-стандарт AMM (<b>Uniswap</b>: 22.95% спот-рынка, подтверждённый burn 4.81M UNI за 90д). Но <b>HYPE</b> стоит 70.1× FDV при F/M 4.00, <b>COW</b> растёт +57% MoM при 5.5× FDV/Rev, но платит держателю $0, а <b>AERO</b> (96× оборот TVL) размывает спот-инвестора в пользу 4-летних veAERO. Сегодня по соотношению захвата стоимости, размытия и цены проходит <b>UNI</b> (staged); <b>HYPE</b>, <b>COW</b> и <b>RAY</b> — в приоритетном watchlist с чёткими триггерами входа.</p>
      <p class="en" style="margin:0"><b>Executive Summary for Fund Managers.</b> DEX volume growth no longer translates automatically into token-holder returns. Over a 3–7 year horizon, durable value creation concentrates in vertically integrated CLOB infrastructure (<b>Hyperliquid</b>: ~$185B/mo perp run-rate, $875M/yr to Assistance Fund) and multi-chain AMM liquidity standards (<b>Uniswap</b>: 22.95% spot share, RPC-verified 4.81M UNI burned in 90d). Yet <b>HYPE</b> trades at 70.1× FDV (F/M 4.00), <b>COW</b> grows +57% MoM at 5.5× FDV/Rev but distributes $0 to holders, and <b>AERO</b> (96× TVL turnover) dilutes spot holders in favour of 4-year veAERO lockers. Today only <b>UNI</b> clears the value-capture and dilution bar (staged); <b>HYPE</b>, <b>COW</b> and <b>RAY</b> sit at the top of the actionable watchlist.</p>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">1. Проверка пяти исследовательских гипотез</h2>
    <h2 class="en">1. Testing Five Research Hypotheses</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>ID</th>
          <th><span class="ru">Гипотеза</span><span class="en">Hypothesis</span></th>
          <th><span class="ru">Вердикт</span><span class="en">Verdict</span></th>
          <th><span class="ru">Что показывают данные (30.11.2026)</span><span class="en">Evidence as of 30 Nov 2026</span></th>
        </tr></thead>
        <tbody>
          <tr>
            <td class="mono">H1</td>
            <td><span class="ru">DEX постепенно отбирают долю у CEX</span><span class="en">DEXs steadily take share from CEXs</span></td>
            <td><span class="badge wait">PARTIAL</span></td>
            <td><span class="ru">Spot DEX = $3.21T/год, Hyperliquid OI $6.28B (235 рынков), но в медвежьем ноябре спот-объёмы UNI/JUP/RAY упали на 12–19% MoM. Нужен многолетний ряд DEX/CEX ratio (CEX spot/perp API).</span><span class="en">Spot DEXs reached $3.21T/yr and Hyperliquid OI hit $6.28B (235 markets), yet UNI/JUP/RAY spot volumes fell 12–19% MoM in November. Full verdict requires a multi-year DEX/CEX ratio series.</span></td>
          </tr>
          <tr>
            <td class="mono">H2</td>
            <td><span class="ru">UX перестаёт быть главным преимуществом CEX</span><span class="en">UX is no longer a decisive CEX moat</span></td>
            <td><span class="badge live">CONFIRMED</span></td>
            <td><span class="ru">Hyperliquid (CLOB L1, $6.17B/24ч), Jupiter (Solana routing) и CoW Protocol (MEV-защищённые интенты, +57.2% MoM) закрыли разрыв по исполнению для крипто-нативных трейдеров.</span><span class="en">Hyperliquid (CLOB L1, $6.17B/24h), Jupiter (Solana routing) and CoW Protocol (MEV-shielded intents, +57.2% MoM) have largely closed the execution gap for crypto-native traders.</span></td>
          </tr>
          <tr>
            <td class="mono">H3</td>
            <td><span class="ru">CEX сохранят преимущество в регуляторике и фиате</span><span class="en">CEXs retain fiat, regulatory &amp; custody moats</span></td>
            <td><span class="badge live">CONFIRMED</span></td>
            <td><span class="ru">Ни один из 6 DEX не имеет прямых банковских фиат-шлюзов и квалифицированного институционального кастоди. Институциональный вход в рынок остаётся через CEX/ETF.</span><span class="en">None of the six DEXs provides direct bank fiat rails or qualified institutional custody; regulated onboarding remains anchored in CEXs and ETFs.</span></td>
          </tr>
          <tr>
            <td class="mono">H4</td>
            <td><span class="ru">Ценность забирают LP, агрегаторы и инфраструктура, а не сама биржа</span><span class="en">Value accrues to LPs, routers &amp; rails rather than exchanges</span></td>
            <td><span class="badge live">CONFIRMED IN AMM</span></td>
            <td><span class="ru">В AMM Uniswap ~88% комиссий уходит LP (9.40 bps gross → 1.15 bps протоколу). Напротив, вертикально интегрированный CLOB Hyperliquid оставляет протоколу 76% (5.09 → 3.88 bps).</span><span class="en">In Uniswap AMMs, ~88% of fees go to LPs (9.40 bps gross → 1.15 bps protocol). Vertically integrated Hyperliquid CLOB reverses this, retaining 76% (5.09 → 3.88 bps).</span></td>
          </tr>
          <tr>
            <td class="mono">H5</td>
            <td><span class="ru">Рост протокола не равен росту цены токена</span><span class="en">Protocol growth does not guarantee token appreciation</span></td>
            <td><span class="badge live">STRONGLY CONFIRMED</span></td>
            <td><span class="ru">COW вырос на +57.2% MoM, но цена токена −51.3% г/г ($0 держателю). AERO вырос на +51.8% MoM (оборот 96× TVL), но спот-цена −44.9% г/г из-за F/M 8.92×.</span><span class="en">COW grew +57.2% MoM while its token fell −51.3% YoY ($0 to holders). AERO grew +51.8% MoM (96× TVL turnover) while spot price dropped −44.9% YoY under 8.92× F/M dilution.</span></td>
          </tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">2. Сравнительная матрица 12 DEX по 10 метрикам</h2>
    <h2 class="en">2. Twelve-DEX Comparative Matrix (10 Metrics)</h2>
    <div class="chart" style="margin:18px 0"><img src="assets/dex_landscape_take_rate.svg" alt="DEX Investment Landscape: Annualized Revenue vs Holder Capture and Take Rate Structure" loading="lazy"></div>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Protocol</th>
          <th class="num-r">Vol 30d (MoM)</th>
          <th class="num-r">Share 30d</th>
          <th class="num-r">Rev Ann.</th>
          <th class="num-r">Holder Ann.</th>
          <th class="num-r">Take (G/N/H bps)</th>
          <th class="num-r">F/M</th>
          <th class="num-r">FDV / HRev</th>
          <th><span class="ru">Статус</span><span class="en">Stance</span></th>
        </tr></thead>
        <tbody>
          <tr>
            <td><a href="uni.html"><b>UNI</b></a><br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$55.28B<br><span class="tiny dim">−15.0%</span></td>
            <td class="num-r">22.95%<br><span class="tiny dim">Spot DEX</span></td>
            <td class="num-r">$120.4M</td>
            <td class="num-r">$120.4M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">9.4 / 1.2 / 1.2</td>
            <td class="num-r">1.46×</td>
            <td class="num-r">34.0×<br><span class="tiny dim">43× (30d)</span></td>
            <td><span class="badge live">ADD · STAGED</span></td>
          </tr>
          <tr>
            <td><b>HYPE</b><br><span class="tiny dim">Perp CLOB L1</span></td>
            <td class="num-r">~$190.1B*<br><span class="tiny dim">OI $6.28B</span></td>
            <td class="num-r">Perp L1 #1<br><span class="tiny dim">235 mkts</span></td>
            <td class="num-r">$875.2M</td>
            <td class="num-r">$875.2M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">5.1 / 3.9 / 3.9</td>
            <td class="num-r">4.00×</td>
            <td class="num-r">70.1×</td>
            <td><span class="badge wait">WAIT (FDV)</span></td>
          </tr>
          <tr>
            <td><b>RAY</b><br><span class="tiny dim">Solana AMM</span></td>
            <td class="num-r">$4.47B<br><span class="tiny dim">−12.2%</span></td>
            <td class="num-r">1.85%<br><span class="tiny dim">Spot DEX</span></td>
            <td class="num-r">$47.1M</td>
            <td class="num-r">$29.6M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">23.7 / 3.8 / 2.4</td>
            <td class="num-r">2.06×</td>
            <td class="num-r">24.4×</td>
            <td><span class="badge wait">DEEP DIVE</span></td>
          </tr>
          <tr>
            <td><b>JUP</b><br><span class="tiny dim">Solana Agg+Perp</span></td>
            <td class="num-r">$11.05B*<br><span class="tiny dim">−18.8%</span></td>
            <td class="num-r">4.59%<br><span class="tiny dim">Spot DEX</span></td>
            <td class="num-r">$90.8M</td>
            <td class="num-r">$32.8M<br><span class="tiny dim">88/90d</span></td>
            <td class="num-r">19.7 / 6.0 / 3.7*</td>
            <td class="num-r">2.07×</td>
            <td class="num-r">50.1×</td>
            <td><span class="badge wait">WAIT</span></td>
          </tr>
          <tr>
            <td><b>COW</b><br><span class="tiny dim">Intents / MEV</span></td>
            <td class="num-r">$4.90B<br><span class="tiny dim">+57.2%</span></td>
            <td class="num-r">2.04%<br><span class="tiny dim">Spot DEX</span></td>
            <td class="num-r">$17.2M</td>
            <td class="num-r">$0.0M<br><span class="tiny dim">0/90d</span></td>
            <td class="num-r">6.5 / 3.6 / 0.0</td>
            <td class="num-r">1.74×</td>
            <td class="num-r">∞<br><span class="tiny dim">5.5× Rev</span></td>
            <td><span class="badge wait">WAIT (SWITCH)</span></td>
          </tr>
          <tr>
            <td><b>AERO</b><br><span class="tiny dim">Base ve(3,3)</span></td>
            <td class="num-r">$26.27B<br><span class="tiny dim">+51.8%</span></td>
            <td class="num-r">10.91%<br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$127.0M</td>
            <td class="num-r">$125.6M*<br><span class="tiny dim">veAERO only</span></td>
            <td class="num-r">3.8 / 3.2 / 3.1*</td>
            <td class="num-r">8.92×</td>
            <td class="num-r">6.0×*</td>
            <td><span class="badge def">AVOID (SPOT)</span></td>
          </tr>
          <tr>
            <td><b>CAKE</b><br><span class="tiny dim">Multi-chain AMM</span></td>
            <td class="num-r">$23.36B<br><span class="tiny dim">BNB + Multi</span></td>
            <td class="num-r">9.70%<br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$60.4M</td>
            <td class="num-r">$40.1M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">7.1 / 2.2 / 1.5</td>
            <td class="num-r">1.04×</td>
            <td class="num-r">12.5×</td>
            <td><span class="badge wait">DEEP DIVE</span></td>
          </tr>
          <tr>
            <td><b>ORCA</b><br><span class="tiny dim">Solana CLMM</span></td>
            <td class="num-r">$6.08B<br><span class="tiny dim">Solana</span></td>
            <td class="num-r">2.52%<br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$11.8M</td>
            <td class="num-r">$3.6M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">12.6 / 1.6 / 0.5</td>
            <td class="num-r">1.23×</td>
            <td class="num-r">25.5×</td>
            <td><span class="badge wait">WATCH</span></td>
          </tr>
          <tr>
            <td><b>MET</b><br><span class="tiny dim">Solana DLMM</span></td>
            <td class="num-r">$4.13B<br><span class="tiny dim">Solana</span></td>
            <td class="num-r">1.71%<br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$50.9M</td>
            <td class="num-r">$6.8M<br><span class="tiny dim">81/90d</span></td>
            <td class="num-r">31.4 / 10.2 / 1.4</td>
            <td class="num-r">1.75×</td>
            <td class="num-r">23.8×</td>
            <td><span class="badge wait">WATCH</span></td>
          </tr>
          <tr>
            <td><b>CRV</b><br><span class="tiny dim">Stableswap AMM</span></td>
            <td class="num-r">$3.64B<br><span class="tiny dim">ETH + L2s</span></td>
            <td class="num-r">1.51%<br><span class="tiny dim">Spot AMM</span></td>
            <td class="num-r">$18.4M</td>
            <td class="num-r">$17.8M*<br><span class="tiny dim">veCRV</span></td>
            <td class="num-r">4.1 / 4.2 / 4.0*</td>
            <td class="num-r">1.53×</td>
            <td class="num-r">23.2×</td>
            <td><span class="badge wait">WAIT</span></td>
          </tr>
          <tr>
            <td><b>GMX</b><br><span class="tiny dim">Perp Pool DEX</span></td>
            <td class="num-r">API 402<br><span class="tiny dim">Perp DEX</span></td>
            <td class="num-r">—<br><span class="tiny dim">Arbitrum</span></td>
            <td class="num-r">$37.4M</td>
            <td class="num-r">$31.8M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">—</td>
            <td class="num-r">1.00×</td>
            <td class="num-r">2.9×</td>
            <td><span class="badge wait">DEEP DIVE</span></td>
          </tr>
          <tr>
            <td><b>DYDX</b><br><span class="tiny dim">Perp Orderbook L1</span></td>
            <td class="num-r">API 402<br><span class="tiny dim">Perp DEX</span></td>
            <td class="num-r">—<br><span class="tiny dim">Cosmos L1</span></td>
            <td class="num-r">$2.9M</td>
            <td class="num-r">$2.9M<br><span class="tiny dim">90/90d</span></td>
            <td class="num-r">—</td>
            <td class="num-r">1.13×</td>
            <td class="num-r">23.2×</td>
            <td><span class="badge def">AVOID</span></td>
          </tr>
        </tbody>
      </table>
    </div>
    <p class="tiny dim" style="margin-top:10px"><span class="ru">*Примечание по данным: DefiLlama <code>/overview/derivatives</code> возвращает HTTP 402 (Pro-only); perp-объём Hyperliquid ($6.17B/24ч → ~$185.1B/30д) и OI ($6.28B) взяты напрямую с официального API <code>api.hyperliquid.xyz/info</code>. У Jupiter знаменатель — только спот-агрегатор (реальный blended take rate ниже). Когортный retention кошельков (D30/D90) требует кастомного Dune SQL и не оценивается «на глаз».</span><span class="en">*Data notes: DefiLlama <code>/overview/derivatives</code> returns HTTP 402 (Pro-only); Hyperliquid perp volume ($6.17B/24h → ~$185.1B/30d) and OI ($6.28B) come directly from the official <code>api.hyperliquid.xyz/info</code> endpoint. Jupiter's denominator is spot-aggregator only (true blended take rate is lower). Wallet-level D30/D90 cohort retention requires custom Dune SQL and is not fabricated.</span></p>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">3. Три сценария развития рынка до 2030–2033 годов</h2>
    <h2 class="en">3. Three Market Scenarios (2030–2033)</h2>
    <div class="grid-3">
      <article class="card">
        <div class="num">SCENARIO A · BASE</div>
        <p class="q ru">Двухполярный рынок (CEX = фиат, DEX = исполнение)</p>
        <p class="q en">Bifurcated market (CEX = fiat, DEX = execution)</p>
        <p class="ru">DEX доходят до 30–40% спот- и perp-объёмов. Выигрывают вертикальные CLOB (HYPE), мультичейн-ликвидность (UNI) и MEV-интенты (COW). Комиссии в споте сжимаются, ценность концентрируется у лидеров с чистой токеномикой.</p>
        <p class="en">DEXs reach 30–40% of spot and perp volume. Vertical CLOBs (HYPE), multi-chain liquidity (UNI) and MEV intents (COW) capture the surplus as plain AMM fees compress.</p>
      </article>
      <article class="card">
        <div class="num">SCENARIO B · BULL DEX</div>
        <p class="q ru">Интенты и L1-CLOB вытесняют офшорные CEX</p>
        <p class="q en">Intents and L1 CLOBs displace offshore CEXs</p>
        <p class="ru">Стейблкоины и кошельки с абстракцией комиссий переводят основной оборот деривативов ончейн. Hyperliquid и Jupiter/Uniswap становятся глобальными расчётными центрами с мультимиллиардной выручкой.</p>
        <p class="en">Stablecoin rails and gas-abstracted wallets move core derivatives turnover on-chain. Hyperliquid, Uniswap and Solana routers scale into multi-billion-dollar clearing venues.</p>
      </article>
      <article class="card">
        <div class="num">SCENARIO C · BEAR / CEX HYBRID</div>
        <p class="q ru">Регуляторное давление и коммодитизация комиссий</p>
        <p class="q en">Regulatory friction and fee commoditization</p>
        <p class="ru">KYC-фронтенды и регуляция деривативов возвращают поток на лицензированные CEX. В DEX разгорается ценовая война, net take rate падает ниже 1 bps, а токены с высоким FDV/разлоками теряют 60–80%.</p>
        <p class="en">KYC front-end rules push derivatives back to regulated CEXs. On-chain fee wars drive net take rates below 1 bps, punishing high-FDV / unlock-heavy tokens.</p>
      </article>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">4. Инвестиционный скоринг (веса 15 / 15 / 20 / 20 / 15 / 5 / 10%)</h2>
    <h2 class="en">4. Weighted Investment Scoring (15 / 15 / 20 / 20 / 15 / 5 / 10%)</h2>
    <p class="small muted"><span class="ru">Шкала 1–10 по каждому критерию. Критические риски (невозможность выхода, незакрытые вопросы по данным, сломанный value capture для спота) выносятся отдельно как <b>Risk Gate</b> и не компенсируются высоким баллом. Агрегаторы (JUP, COW) и underlying AMM (UNI, RAY, AERO) никогда не суммируются в один объём во избежание двойного счёта; спот не смешивается с перпами.</span><span class="en">1–10 score per criterion. Critical blockers (exit illiquidity, data integrity gaps, broken spot value capture) act as a separate <b>Risk Gate</b> and cannot be offset by a high weighted score. Aggregator volumes (JUP, COW) are never summed with underlying AMMs (UNI, RAY, AERO) to avoid double-counting; spot and perpetuals are tracked separately.</span></p>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Protocol</th>
          <th class="num-r">Growth<br>(15%)</th>
          <th class="num-r">Rev Qual.<br>(15%)</th>
          <th class="num-r">Accrual<br>(20%)</th>
          <th class="num-r">Valuation<br>(20%)</th>
          <th class="num-r">Moat<br>(15%)</th>
          <th class="num-r">Tokenom.<br>(5%)</th>
          <th class="num-r">Liq/Risk<br>(10%)</th>
          <th class="num-r"><b>Weighted</b></th>
          <th>Risk Gate / Counter-argument</th>
        </tr></thead>
        <tbody>
          <tr><td><a href="uni.html"><b>UNI</b></a></td><td class="num-r">6.0</td><td class="num-r">8.0</td><td class="num-r">8.0</td><td class="num-r">7.0</td><td class="num-r">9.0</td><td class="num-r">8.5</td><td class="num-r">8.5</td><td class="num-r"><b>7.73</b></td><td><span class="ru">PASS · против: burn окт–ноя упал вдвое; 262M UNI в Timelock</span><span class="en">PASS · bear case: Oct–Nov burn halved; 262M UNI Timelock</span></td></tr>
          <tr><td><b>HYPE</b></td><td class="num-r">9.5</td><td class="num-r">9.5</td><td class="num-r">9.0</td><td class="num-r">3.5</td><td class="num-r">9.0</td><td class="num-r">4.5</td><td class="num-r">7.0</td><td class="num-r"><b>7.63</b></td><td><span class="ru">VALUATION GATE · против: 70.1× FDV, F/M 4.00, анлоки команды</span><span class="en">VALUATION GATE · bear case: 70.1× FDV, 4.00× F/M, team unlocks</span></td></tr>
          <tr><td><b>RAY</b></td><td class="num-r">6.0</td><td class="num-r">6.5</td><td class="num-r">7.5</td><td class="num-r">8.0</td><td class="num-r">6.5</td><td class="num-r">6.0</td><td class="num-r">6.0</td><td class="num-r"><b>6.85</b></td><td><span class="ru">AUDIT NEEDED · против: цикличность мемкойнов Solana, F/M 2.06</span><span class="en">AUDIT NEEDED · bear case: Solana memecoin cyclicality, 2.06× F/M</span></td></tr>
          <tr><td><b>JUP</b></td><td class="num-r">7.0</td><td class="num-r">7.5</td><td class="num-r">6.5</td><td class="num-r">5.0</td><td class="num-r">8.0</td><td class="num-r">5.5</td><td class="num-r">7.0</td><td class="num-r"><b>6.65</b></td><td><span class="ru">UNLOCK GATE · против: 50.1× FDV/HRev, разлок в янв. 2027</span><span class="en">UNLOCK GATE · bear case: 50.1× FDV/HRev, Jan 2027 unlock</span></td></tr>
          <tr><td><b>COW</b></td><td class="num-r">9.0</td><td class="num-r">8.0</td><td class="num-r">1.5</td><td class="num-r">8.5</td><td class="num-r">8.0</td><td class="num-r">7.0</td><td class="num-r">6.5</td><td class="num-r"><b>6.75</b></td><td><span class="ru">ACCRUAL GATE · против: $0 держателю токена до fee switch</span><span class="en">ACCRUAL GATE · bear case: $0 to token holders until fee switch</span></td></tr>
          <tr><td><b>AERO</b></td><td class="num-r">8.5</td><td class="num-r">7.5</td><td class="num-r">2.0</td><td class="num-r">4.0</td><td class="num-r">7.5</td><td class="num-r">1.5</td><td class="num-r">6.0</td><td class="num-r"><b>5.40</b></td><td><span class="ru">DILUTION FAIL · против: F/M 8.92×, комиссии только 4-летним veAERO</span><span class="en">DILUTION FAIL · bear case: 8.92× F/M, fees go only to 4y veAERO</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">5. Топ-5 инвестиционных кандидатов и условия входа</h2>
    <h2 class="en">5. Top-5 Investment Candidates &amp; Actionable Triggers</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>#</th>
          <th>Asset</th>
          <th><span class="ru">Инвестиционный тезис</span><span class="en">Thesis</span></th>
          <th><span class="ru">Условие входа / пересмотра</span><span class="en">Entry / Upgrade Trigger</span></th>
        </tr></thead>
        <tbody>
          <tr><td>1</td><td><a href="uni.html"><b>UNI</b></a></td><td><span class="ru">Единственный DEX в выборке, который уже прошёл фильтр: burn подтверждён RPC (4.81M UNI / 90д), F/M 1.46×.</span><span class="en">Only DEX clearing the filter today: RPC-verified burn (4.81M UNI / 90d), clean 1.46× F/M.</span></td><td><span class="ru">Поэтапный вход; отмена при burn &lt;850k UNI/мес два месяца подряд.</span><span class="en">Staged entry; invalidate if burn &lt;850k UNI/mo for 2 months.</span></td></tr>
          <tr><td>2</td><td><b>HYPE</b></td><td><span class="ru">Лучшая бизнес-модель сектора ($875M/год, 76% net retention, $6.28B OI).</span><span class="en">Best business model in crypto ($875M/yr, 76% fee retention, $6.28B OI).</span></td><td><span class="ru">Покупать только при сжатии FDV/HRev ниже 35× (&lt;$30B FDV) после прохождения пика анлоков.</span><span class="en">Upgrade from WAIT only if FDV/HRev compresses below 35× (&lt;$30B FDV) with unlock clarity.</span></td></tr>
          <tr><td>3</td><td><b>COW</b></td><td><span class="ru">Лидер по росту объёмов (+57.2% MoM), нулевой TVL, 5.5× FDV/Rev.</span><span class="en">Fastest volume growth (+57.2% MoM), zero-TVL intent model, 5.5× FDV/Rev.</span></td><td><span class="ru">Апгрейд немедленно после включения реального ончейн-распределения выручки на COW.</span><span class="en">Upgrade immediately if governance enables live on-chain fee distribution to COW.</span></td></tr>
          <tr><td>4</td><td><b>RAY</b></td><td><span class="ru">Самый дешёвый токен с живым выкупом (24.4× FDV/HRev, 90/90д, 23.7 bps gross).</span><span class="en">Cheapest live-buyback DEX (24.4× FDV/HRev, 90/90d, 23.7 bps gross).</span></td><td><span class="ru">Требует отдельного ончейн-аудита кошелька выкупа на Solana и оценки цикличности мемкойн-потока.</span><span class="en">Requires dedicated Solana buyback-wallet audit and memecoin-cycle stress test.</span></td></tr>
          <tr><td>5</td><td><b>JUP</b></td><td><span class="ru">Сильнейшая розничная воронка Solana ($90.8M/год выручки), но дорого на FDV (50.1× HRev).</span><span class="en">Dominant Solana retail funnel ($90.8M/yr revenue), but expensive on FDV (50.1× HRev).</span></td><td><span class="ru">Пересмотр после январского разлока 2027 при FDV/HRev &lt;30×.</span><span class="en">Re-evaluate after the Jan 2027 unlock if FDV/HRev &lt;30×.</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:36px">
    <h2 class="ru">6. Дорожная карта направления Venture &amp; Sector Research</h2>
    <h2 class="en">6. Venture &amp; Sector Research Roadmap</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th>#</th>
          <th><span class="ru">Тема исследования</span><span class="en">Sector Theme</span></th>
          <th><span class="ru">Ключевые компании / протоколы</span><span class="en">Core Coverage</span></th>
          <th><span class="ru">Статус</span><span class="en">Status</span></th>
        </tr></thead>
        <tbody>
          <tr><td>01</td><td><b>DEX Investment Landscape</b></td><td>Uniswap, Hyperliquid, Jupiter, Aerodrome, Raydium, CoW Protocol</td><td><span class="badge live">PUBLISHED</span></td></tr>
          <tr><td>02</td><td><a href="stablecoins.html"><b>Stablecoins &amp; Payments</b></a></td><td>Circle, Tether, Bridge, BVNK, M0 + Brazil/Pix</td><td><span class="badge live">PUBLISHED</span></td></tr>
          <tr><td>03</td><td><b>Tokenization &amp; RWA</b></td><td>Ondo, Centrifuge, Securitize, Maple</td><td><span class="badge wait">PLANNED</span></td></tr>
          <tr><td>04</td><td><b>Crypto Lending</b></td><td>Aave, Morpho, Euler, Spark</td><td><span class="badge wait">PLANNED</span></td></tr>
          <tr><td>05</td><td><b>FinTech LATAM</b></td><td>Nubank, Mercado Pago, Bitso</td><td><span class="badge wait">PLANNED</span></td></tr>
          <tr><td>06</td><td><b>Blockchain Infrastructure</b></td><td>Avail, Celestia, EigenLayer</td><td><span class="badge wait">PLANNED</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:44px;border-top:1px solid var(--line);padding-top:20px">
    <div class="kicker"><span class="ru">Воспроизводимость и источники</span><span class="en">Reproducibility &amp; sources</span></div>
    <p class="small muted"><span class="ru">Все цифры собраны скриптом <code>12_DEX_LANDSCAPE/collect_dex_landscape.py</code> из открытых API (DefiLlama, CoinGecko, официальный API Hyperliquid) и архивного Ethereum RPC (UNI). Реестр утверждений: <code>12_DEX_LANDSCAPE/DEX_CLAIMS_LEDGER.csv</code>. Не является индивидуальной инвестиционной рекомендацией.</span><span class="en">All numbers are generated via <code>12_DEX_LANDSCAPE/collect_dex_landscape.py</code> from public APIs (DefiLlama, CoinGecko, Hyperliquid official API) and Ethereum archive RPC (UNI). Claims register: <code>12_DEX_LANDSCAPE/DEX_CLAIMS_LEDGER.csv</code>. Not individual investment advice.</span></p>
  </section>

</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Независимое исследование, не инвестиционная рекомендация.</span><span class="en">© 2026 Marina Rebeeva. Independent research, not investment advice.</span></p>
    <div class="links"><a href="index.html"><span class="ru">На главную</span><span class="en">Home</span></a><a href="screen.html"><span class="ru">Скрининг</span><span class="en">Screen</span></a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
    out = DOCS / "dex-landscape.html"
    out.write_text(html, encoding="utf-8")
    print(f"wrote {out}")


if __name__ == "__main__":
    build_svg()
    build_html()
