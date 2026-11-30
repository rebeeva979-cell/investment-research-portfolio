#!/usr/bin/env python3
"""Build DEX vs CEX Investment Memo (for Ribbit Capital / Fintech & Crypto VCs):
- 12_DEX_LANDSCAPE/DEX_VS_CEX_MEMO_EN.md
- docs/dex-cex-memo.html (bilingual RU/EN)
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DEX_DIR = ROOT / "12_DEX_LANDSCAPE"
DOCS = ROOT / "docs"


def main() -> None:
    memo_md = """# Investment Committee Memorandum — DEX vs. CEX: Where Trading Infrastructure Value Will Concentrate (2026–2033)

**Prepared for:** Venture & Liquid Token Investment Committees (e.g., Ribbit Capital, QED, Multicoin, 1kx)  
**Author:** Marina Rebeeva, Independent Investment Research & Digital Assets Analyst  
**Date:** 30 November 2026  
**Companion dataset:** [`DEX_LANDSCAPE_DATA_2026-11-30.csv`](DEX_LANDSCAPE_DATA_2026-11-30.csv) (12 protocols + CoinGecko Top-100 CEX spot volume)

---

## 1. Executive Summary (One-Page Brief)

**The question is not "will DEXs kill CEXs?" — it is where durable economic profit concentrates across the trading stack over the next 3–7 years.**

As of 30 November 2026, spot DEXs process **$240.9B / 30d** (`$3.21T / 12m`, avg `$8.03B/day`) against **$48.85B / 24h** across CoinGecko's Top-100 CEXs — placing the **Spot DEX / (DEX + CEX) ratio at 14.12%**. In perpetuals, a single vertically integrated CLOB L1 (**Hyperliquid**) already processes **~$185.1B / 30d run-rate** (`$6.17B / 24h`, `$6.28B` Open Interest across 235 markets) and generates **$875.2M/yr** in holder revenue — **300× larger** than legacy perp DEX dYdX (`$2.9M/yr`).

Yet our 12-protocol audit proves two counter-intuitive truths for equity and token allocators:
1. **Execution is commoditizing; distribution and vertical integration capture margin.** In plain AMMs like Uniswap, ~88% of gross fees (`9.40 bps`) go to LPs, leaving `1.15 bps` for the protocol. Vertically integrated Hyperliquid retains **76%** (`3.88 bps` net on `5.09 bps` gross).
2. **Protocol growth does not guarantee token value.** CoW Protocol grew volume **+57.2% MoM** (`$4.90B/30d`, `5.5× FDV/Rev`) while its token fell **−51.3% YoY** because holder revenue is `$0`. Aerodrome grew **+51.8% MoM** (`96×` monthly TVL turnover) while spot AERO fell **−44.9% YoY** under `8.92×` FDV/Mcap dilution.

**Bottom line:** The 2026–2033 end-state is **bifurcated, not winner-take-all**. Regulated CEXs (Coinbase, Binance, Kraken, Mercado Bitcoin) retain the fiat on-ramp, compliance and institutional custody moat. On-chain venues win global permissionless price discovery, long-tail listings and 24/7 perpetuals. Investors should allocate selectively to venues with **verified holder value capture + clean dilution** (`UNI` staged today; `HYPE`, `CAKE`, `COW`, `RAY` on explicit valuation/governance triggers).

---

## 2. Structural Comparison: CEX vs. DEX Across the Value Chain

| Layer | CEX Advantage | DEX Advantage | Who Captures Margin (2026–2033) |
|---|---|---|---|
| **Fiat On/Off-Ramps & Banking** | Decisive moat (licenses, ACH/SEPA/Pix, bank rails) | None natively (depends on stablecoin issuers & fintech ramps) | Regulated CEXs, fintech super-apps (Nubank, Mercado Pago), stablecoin rails |
| **Spot Execution & Long-Tail Listings** | Deep BTC/ETH/majors books, institutional prime | Permissionless listing, instant global liquidity (`$240.9B/30d`) | Multi-chain AMMs (`UNI`, `CAKE`) + MEV-protected intent routers (`COW`) |
| **Perpetual Derivatives** | Regulated futures, cross-margin institutional credit | Vertical CLOB L1 (`Hyperliquid`: `$6.28B OI`, zero-gas UX) | Hyperliquid & top offshore CEXs; legacy AMM-perp pools (`GMX`, `dYdX`) squeezed |
| **Custody & Regulatory Compliance** | Qualified custody, ETF sub-custody, legal recourse | Self-custody, programmable composability, zero counterparty lock | Hybrid: institutional ETF/CEX custody + on-chain DeFi settlement |
| **Take Rate Retention** | Keeps ~100% of trading fees (minus MM rebates) | AMM keeps ~12% (`UNI`); CLOB L1 keeps ~76% (`HYPE`) | Vertically integrated CLOBs and wallets/front-ends controlling order flow |

---

## 3. Twelve-Protocol Empirical Breakdown (No Double Counting)

*Strict accounting rule: Aggregator volumes (`JUP`, `COW`) are tracked separately from underlying AMMs (`UNI`, `AERO`, `CAKE`, `ORCA`, `RAY`, `MET`, `CRV`) to avoid double-counting. Spot volumes are never blended with perpetuals.*

- **Underlying Spot AMMs (7 protocols = 50.8% of Global Spot DEX TAM):** `UNI` (`22.95%`), `AERO` (`10.91%`), `CAKE` (`9.70%`), `ORCA` (`2.52%`), `RAY` (`1.85%`), `MET` (`1.71%`), `CRV` (`1.51%`).
- **Intent / Aggregator Layer (non-additive):** `JUP` (`$11.05B/30d`, `4.59%` of spot flow), `COW` (`$4.90B/30d`, `+57.2% MoM`).
- **Perpetual DEXs:** `HYPE` (`$875.2M/yr` HRev, `70.1× FDV`), `GMX` (`$31.8M/yr` HRev, `2.9× FDV`, `F/M 1.00`), `DYDX` (`$2.9M/yr` HRev, `23.2× FDV`).

---

## 4. Counterarguments & What Could Break This Thesis

1. **CEX Fee Compression & On-Chain Front-Ends:** Coinbase (Base) and Binance (BNB/PancakeSwap) already own the dominant L2/L1 rails where `AERO` and `CAKE` live — CEXs can internalize DEX liquidity via embedded smart wallets.
2. **Regulatory Enforcement on Front-Ends:** Strict KYC mandates on web front-ends could push volume back to regulated CEXs or fragment liquidity into unlicensed venues.
3. **Token vs. Equity Misalignment:** Even when a DEX wins volume, Labs equity holders can capture interface fees while token holders receive `$0` (historically true across `ETHFI`, `MORPHO`, `COW`).

---

## 5. Investment Positioning (Actionable Summary)

- **Core Liquid Allocation Candidate:** `UNI` (verified `4.81M` 90d burn at `0xdead`, `F/M 1.46×`, `22.95%` spot share) — staged entry with burn invalidation (`<850k UNI/mo` for 2 months).
- **Highest-Quality Watchlist (Valuation-Gated):** `HYPE` (upgrade if `FDV/HRev < 35×` post-unlock absorption).
- **Catalyst-Driven Watchlist:** `COW` (`5.5× FDV/Rev`, `+57% MoM` — upgrade immediately on live fee switch).
- **Deep-Dive Value Candidates:** `CAKE` (`12.5× FDV/HRev`, `F/M 1.04×`, `9.7%` spot share) and `RAY` (`24.4× FDV/HRev`) — require dedicated on-chain burn/buyback verification before sizing.
- **Avoid (Spot):** `AERO` (`F/M 8.92×` `ve(3,3)` dilution) and legacy perp losers (`DYDX`).

*Disclaimer: Independent research memorandum, not individual investment advice.*
"""
    (DEX_DIR / "DEX_VS_CEX_MEMO_EN.md").write_text(memo_md, encoding="utf-8")

    html = """<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>DEX vs CEX Investment Memo (2026–2033) | Marina Rebeeva</title>
<meta name="description" content="Investment Committee Memorandum comparing DEX and CEX economics across 12 protocols and Top-100 CEX spot volume: where trading infrastructure margin concentrates through 2030-2033.">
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
    <p class="tiny dim" style="margin:0 0 18px"><a href="dex-landscape.html">← <span class="ru">DEX Investment Landscape</span><span class="en">DEX Investment Landscape</span></a> &nbsp;/&nbsp; IC Memo</p>
    <div class="meta">
      <span class="ticker" style="font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--mint);border:1px solid rgba(110,231,200,.3);padding:3px 7px;border-radius:5px">IC MEMORANDUM</span>
      <span class="badge live">DEX VS CEX · 2026–2033</span>
      <span class="mono dim">30.11.2026</span>
    </div>
    <h1 class="ru">DEX против CEX: где осядет маржа торговой инфраструктуры до 2033 года</h1>
    <h1 class="en">DEX vs. CEX: Where Trading Infrastructure Value Will Concentrate (2026–2033)</h1>
    <p class="dek ru">Инвестиционный меморандум для венчурных и ликвидных фондов (формат Ribbit Capital / QED / Multicoin). Не прогноз «победы DEX», а раскладка цепочки создания стоимости на данных 12 протоколов и Top-100 CEX.</p>
    <p class="dek en">An Investment Committee memorandum for fintech and crypto funds (Ribbit Capital / QED / Multicoin format). Not a "DEX wins" narrative, but a value-chain decomposition backed by 12 protocols and Top-100 CEX spot volume.</p>
    <div class="kpi">
      <div><b>14.12%</b><span class="ru">доля Spot DEX / (DEX+CEX)</span><span class="en">Spot DEX / (DEX+CEX) share</span></div>
      <div><b>$48.85B</b><span class="ru">Top-100 CEX спот / 24ч</span><span class="en">Top-100 CEX spot / 24h</span></div>
      <div><b>76% vs 12%</b><span class="ru">удержание комиссий: CLOB vs AMM</span><span class="en">fee retention: CLOB vs AMM</span></div>
      <div><b>300×</b><span class="ru">отрыв HYPE от dYdX по выручке</span><span class="en">HYPE vs dYdX revenue gap</span></div>
    </div>
  </div>
</header>

<main class="wrap" style="padding-top:34px;max-width:980px">
  <section style="margin-bottom:32px">
    <div class="callout">
      <p class="ru" style="margin:0"><b>Главный тезис (Executive Summary).</b> Рынок торговой инфраструктуры идёт к <b>двухполярному равновесию</b>. Регулируемые CEX (Coinbase, Binance, Kraken, Mercado Bitcoin) сохраняют монополию на фиатные шлюзы, банковский комплаенс и институциональное кастоди. Ончейн-площадки забирают глобальное ценообразование, длинный хвост активов и 24/7 деривативы (Hyperliquid уже делает ~$185B/мес и $875M/год). Главная ловушка для инвестора — <b>разрыв между ростом объёма и доходностью токена</b>: AMM отдают 88% комиссий LP, а часть быстрорастущих протоколов (COW +57% MoM) платит держателю $0.</p>
      <p class="en" style="margin:0"><b>Executive Summary.</b> Trading infrastructure is converging on a <b>bifurcated equilibrium</b>. Regulated CEXs (Coinbase, Binance, Kraken, Mercado Bitcoin) retain the fiat on-ramp, compliance and institutional custody moat. On-chain venues win global price discovery, long-tail listings and 24/7 perpetuals (Hyperliquid already generates ~$185B/mo run-rate and $875M/yr). The main investor trap is the <b>gap between volume growth and token-holder return</b>: AMMs pay ~88% of fees to LPs, while fast-growing routers like COW (+57% MoM) currently route $0 to token holders.</p>
    </div>
  </section>

  <section style="margin-bottom:34px">
    <h2 class="ru">1. Кто забирает маржу на каждом слое торгового стека</h2>
    <h2 class="en">1. Margin Capture Across the Trading Stack</h2>
    <div class="table-wrap">
      <table>
        <thead><tr>
          <th><span class="ru">Слой</span><span class="en">Layer</span></th>
          <th><span class="ru">Преимущество CEX</span><span class="en">CEX Moat</span></th>
          <th><span class="ru">Преимущество DEX</span><span class="en">DEX Moat</span></th>
          <th><span class="ru">Кто забирает прибыль (2026–2033)</span><span class="en">Profit Pool (2026–2033)</span></th>
        </tr></thead>
        <tbody>
          <tr><td><b>Fiat &amp; Compliance</b></td><td><span class="ru">Лицензии, банковские рельсы (SEPA/ACH/Pix)</span><span class="en">Licenses, bank rails (SEPA/ACH/Pix)</span></td><td><span class="ru">Нет напрямую (зависит от стейблкоинов)</span><span class="en">None natively (relies on stablecoins)</span></td><td><span class="ru">CEX, финтех-супераппы (Nubank, Mercado Pago), эмитенты стейблкоинов</span><span class="en">CEXs, fintech super-apps (Nubank, Mercado Pago), stablecoin rails</span></td></tr>
          <tr><td><b>Spot Execution</b></td><td><span class="ru">Глубокие стаканы BTC/ETH, prime brokerage</span><span class="en">Deep BTC/ETH books, prime brokerage</span></td><td><span class="ru">Permissionless листинг, $240.9B/30д</span><span class="en">Permissionless listing, $240.9B/30d</span></td><td><span class="ru">Мультичейн AMM (UNI, CAKE) + MEV-интенты (COW)</span><span class="en">Multi-chain AMMs (UNI, CAKE) + MEV intents (COW)</span></td></tr>
          <tr><td><b>Perpetuals</b></td><td><span class="ru">Регулируемые фьючерсы, кросс-маржа</span><span class="en">Regulated futures, cross-margin</span></td><td><span class="ru">Вертикальный L1 CLOB (Hyperliquid OI $6.28B)</span><span class="en">Vertical L1 CLOB (Hyperliquid OI $6.28B)</span></td><td><span class="ru">Hyperliquid + топ офшорные CEX; старые perp-DEX (dYdX) вытеснены</span><span class="en">Hyperliquid + top offshore CEXs; legacy perp DEXs (dYdX) squeezed</span></td></tr>
          <tr><td><b>Take Rate Retention</b></td><td><span class="ru">~100% комиссий (за вычетом MM-рибейтов)</span><span class="en">~100% of fees (net of MM rebates)</span></td><td><span class="ru">AMM ~12% (UNI); CLOB L1 ~76% (HYPE)</span><span class="en">AMM ~12% (UNI); CLOB L1 ~76% (HYPE)</span></td><td><span class="ru">Вертикальные CLOB и кошельки/фронтенды, контролирующие order flow</span><span class="en">Vertical CLOBs and wallets/front-ends owning order flow</span></td></tr>
        </tbody>
      </table>
    </div>
  </section>

  <section style="margin-bottom:34px">
    <h2 class="ru">2. Главные контраргументы против тезиса</h2>
    <h2 class="en">2. Key Counterarguments (What Breaks the Thesis)</h2>
    <ul class="ru" style="color:var(--muted);line-height:1.65">
      <li><b>Интернализация DEX самими CEX:</b> Coinbase (Base → Aerodrome) и Binance (BNB Chain → PancakeSwap) уже контролируют сети, где живут крупнейшие спот-DEX. Встроенные смарт-кошельки позволяют CEX возвращать комиссионный поток себе.</li>
      <li><b>Регуляция фронтендов:</b> обязательный KYC на веб-интерфейсах может вернуть объёмы деривативов на лицензированные CEX или фрагментировать ликвидность.</li>
      <li><b>Конфликт equity и токена:</b> компании-разработчики (Labs) часто монетизируют интерфейс в пользу акционеров, оставляя держателям токена $0 (кейсы ETHFI, MORPHO, COW).</li>
    </ul>
    <ul class="en" style="color:var(--muted);line-height:1.65">
      <li><b>CEX internalization of DEX rails:</b> Coinbase (Base → Aerodrome) and Binance (BNB Chain → PancakeSwap) already own the underlying chains; embedded smart wallets allow CEXs to recapture order-flow fees.</li>
      <li><b>Front-end regulation:</b> mandatory KYC on web interfaces could push derivatives back to licensed CEXs or fragment on-chain liquidity.</li>
      <li><b>Equity vs. token misalignment:</b> Labs entities frequently monetize interface fees for equity holders while token holders receive $0 (documented in ETHFI, MORPHO, COW).</li>
    </ul>
  </section>

  <section style="margin-bottom:44px;border-top:1px solid var(--line);padding-top:20px">
    <div class="kicker"><span class="ru">Связанные материалы</span><span class="en">Related artifacts</span></div>
    <p class="small muted"><a href="dex-landscape.html">12-Protocol DEX Investment Landscape</a> · <a href="uni.html">UNI Archive RPC Burn Audit</a> · <a href="sky.html">SKY Holder Flow Audit</a> · <a href="lyft.html">LYFT SEC 10-Q FCF Bridge</a> · Full EN markdown: <code>12_DEX_LANDSCAPE/DEX_VS_CEX_MEMO_EN.md</code></p>
  </section>
</main>

<footer class="footer">
  <div class="wrap">
    <p><span class="ru">© 2026 Marina Rebeeva. Независимое исследование, не инвестиционная рекомендация.</span><span class="en">© 2026 Marina Rebeeva. Independent research, not investment advice.</span></p>
    <div class="links"><a href="dex-landscape.html">DEX Landscape</a><a href="screen.html">Screen</a><a href="cv.html">CV</a></div>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
    (DOCS / "dex-cex-memo.html").write_text(html, encoding="utf-8")
    print("wrote DEX_VS_CEX_MEMO_EN.md and docs/dex-cex-memo.html")


if __name__ == "__main__":
    main()
