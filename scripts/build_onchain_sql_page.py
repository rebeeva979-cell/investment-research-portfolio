#!/usr/bin/env python3
"""Build bilingual docs/onchain-sql.html and copy verified V2 SQL files into docs/sql/."""
import csv
import shutil
from pathlib import Path

REPO = Path("/home/nikolay/Documents/codex/00-UPRAVLENIE/PUBLIC_EXPORT_2026-11-30")
DOCS = REPO / "docs"
SQL_DIR = DOCS / "sql"
SQL_DIR.mkdir(parents=True, exist_ok=True)

ETHFI_CSV = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/04_ETHFI/ethfi_buyback_safe_daily_sql_2026-12-14.csv")
ETHFI_SQL = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/06_PORTFOLIO_CAREER/grants/DUNE_SQL_02_ETHFI_COW_BUYBACKS_V2_VERIFIED.sql")
UNI_SQL = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/06_PORTFOLIO_CAREER/grants/DUNE_SQL_01_UNI_BURN_VS_TIMELOCK_V2_VERIFIED.sql")
ETHFI_PY = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/04_ETHFI/verify_ethfi_buybacks_rpc.py")
USDC_PY = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/04_ETHFI/verify_ethfi_usdc_funding_rpc.py")
UNI_PY = Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/06_PORTFOLIO_CAREER/grants/verify_uni_burns_rpc.py")

# Copy SQL & sanitized Python verifiers (replace local absolute path with Path('.'))
shutil.copyfile(ETHFI_SQL, SQL_DIR / "DUNE_SQL_02_ETHFI_COW_BUYBACKS_V2_VERIFIED.sql")
shutil.copyfile(UNI_SQL, SQL_DIR / "DUNE_SQL_01_UNI_BURN_VS_TIMELOCK_V2_VERIFIED.sql")
for src_py, dst_name in [
    (ETHFI_PY, "verify_ethfi_buybacks_rpc.py"),
    (USDC_PY, "verify_ethfi_usdc_funding_rpc.py"),
    (UNI_PY, "verify_uni_burns_rpc.py"),
]:
    txt = src_py.read_text(encoding="utf-8")
    txt = txt.replace('Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/04_ETHFI")', 'Path(".")')
    txt = txt.replace('Path("/home/nikolay/Documents/codex/01-PROEKTY/INVESTCLUB/06_PORTFOLIO_CAREER/grants")', 'Path(".")')
    (SQL_DIR / dst_name).write_text(txt, encoding="utf-8")

# Build ETHFI inline SVG from verified daily CSV
rows = []
with open(ETHFI_CSV, encoding="utf-8") as f:
    for r in csv.DictReader(f):
        rows.append({
            "day": r["day"],
            "bought": float(r["ethfi_bought_cow"] or 0),
            "ops": float(r["ethfi_to_ops_eoa"] or 0),
            "lz": float(r["ethfi_to_layerzero"] or 0),
            "sethfi": float(r["ethfi_to_sethfi"] or 0),
            "burn": float(r["ethfi_burned"] or 0),
        })
rows.sort(key=lambda x: x["day"])

cum_b, cum_o = [], []
cb = co = 0.0
for r in rows:
    cb += r["bought"]
    co += r["ops"] + r["lz"] + r["sethfi"] + r["burn"]
    cum_b.append(cb)
    cum_o.append(co)

W, H = 960, 320
pl, pr, pt, pb = 68, 24, 24, 40
cw, ch = W - pl - pr, H - pt - pb
n = len(rows)
max_daily = max(r["bought"] for r in rows) or 1.0
max_cum = max(max(cum_b), max(cum_o)) or 1.0
bar_w = max(2.0, (cw / max(1, n)) - 1.5)

bars_svg, pts_b, pts_o = [], [], []
for i, r in enumerate(rows):
    x = pl + (i / max(1, n - 1)) * cw if n > 1 else pl
    bh = (r["bought"] / max_daily) * (ch * 0.42)
    by = pt + ch - bh
    bars_svg.append(f'<rect x="{x - bar_w/2:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" fill="#38bdf8" opacity="0.38"><title>{r["day"]}: {r["bought"]:,.0f} ETHFI bought</title></rect>')
    pts_b.append(f'{x:.1f},{pt + ch - (cum_b[i] / max_cum) * ch:.1f}')
    pts_o.append(f'{x:.1f},{pt + ch - (cum_o[i] / max_cum) * ch:.1f}')

grid_svg = []
for k in range(5):
    val = max_cum * k / 4
    y = pt + ch - (ch * k / 4)
    grid_svg.append(f'<line x1="{pl}" y1="{y:.1f}" x2="{W-pr}" y2="{y:.1f}" stroke="rgba(148,163,184,0.18)" stroke-width="1"/>')
    grid_svg.append(f'<text x="{pl-10}" y="{y+4:.1f}" text-anchor="end" fill="#94a3b8" font-size="11">{val/1e6:.1f}M</text>')

xlabels_svg = []
for idx in sorted(set([0, n//5, 2*n//5, 3*n//5, 4*n//5, n-1])):
    x = pl + (idx / max(1, n - 1)) * cw
    xlabels_svg.append(f'<text x="{x:.1f}" y="{H-12}" text-anchor="middle" fill="#94a3b8" font-size="11">{rows[idx]["day"]}</text>')

dests = [
    ("Ops EOA (0x9eac...843f)", 3400289.35, "#f59e0b", "76.3%"),
    ("LayerZero Bridge (LZMultiCall -> Optimism)", 994449.81, "#a78bfa", "22.3%"),
    ("Remaining in Buyback Safe (live RPC)", 59205.25, "#38bdf8", "1.3%"),
    ("sETHFI Staking Contract (0x86b5...0161)", 0.0, "#10b981", "0.0%"),
    ("Burn Address (0xdead / 0x0)", 0.0, "#ef4444", "0.0%"),
]
max_d = max(d[1] for d in dests)
dest_svg = []
for i, (label, val, color, pct) in enumerate(dests):
    y = 18 + i * 42
    bw = (val / max_d) * 460 if val > 0 else 4
    dest_svg.append(f'<text x="8" y="{y+15}" fill="#e2e8f0" font-size="12.5">{label}</text>')
    dest_svg.append(f'<rect x="330" y="{y}" width="{bw:.1f}" height="20" rx="4" fill="{color}" opacity="0.88"/>')
    dest_svg.append(f'<text x="{338 + bw:.1f}" y="{y+15}" fill="#cbd5e1" font-size="12">{val:,.0f} ETHFI ({pct})</text>')

txs = [
    ("1", "2026-12-14 05:03:23", "26626300", "8,418.36", "0x7438e751be359e7be7f162f2d6807fe9db91088f2b0fe001cbb8514fd99fbc06"),
    ("2", "2026-12-14 02:38:47", "26625578", "8,374.32", "0x9c1ec86428e76dc53a79614506963bf7329535d756005fedc346b4ed548133b3"),
    ("3", "2026-12-14 00:14:47", "26624860", "8,545.28", "0x7baf3f2ff25d6ebfe4e3f48d042bfbafeae6a667582d7557233a886d3ec602ca"),
    ("4", "2026-12-13 21:50:47", "26624140", "8,454.12", "0x50a1a3794b36fb7895eed933bc2ffbfbec5b405254baee1c9fbb00c9ddec0a65"),
    ("5", "2026-12-13 19:26:47", "26623424", "8,518.10", "0x91ad429c167605a1f18de2fb9838f33a695b9b79cd55d92ffd29d7c3a6d614e1"),
    ("6", "2026-12-13 17:02:47", "26622704", "8,552.81", "0xeff50719b595103e932865338bef91ce4d711940bfdb15c1b6df13752176f68a"),
    ("7", "2026-12-13 12:50:35", "26621449", "8,342.25", "0x2fdb2d8e27143e209a416647fc1f6f8ccadc229c013cd04ffe8ce3a024a0b81f"),
    ("8", "2026-12-13 10:26:47", "26620731", "8,258.70", "0x515aba4f75e392ccfcc6fd2199890c4353841027e3fd51b4d566e5e64231a473"),
    ("9", "2026-12-13 08:02:35", "26620010", "8,127.92", "0x666963bfd3d38b00cdcbb3dc3ef2f7f0a8d832d5cceb859a71cf3af0a21f3b12"),
    ("10", "2026-12-13 06:13:35", "26619465", "8,082.97", "0x33727d29244bfd32994681d6cb2c67c44400cd9cad95988490fbbd7182eb7e3c"),
]
tx_rows = "\n".join(
    f'<tr><td>{i}</td><td class="mono">{ts}</td><td class="mono">{blk}</td><td class="num">{amt}</td>'
    f'<td class="mono"><a href="https://etherscan.io/tx/{h}" target="_blank" rel="noopener">{h[:12]}…{h[-8:]}</a></td></tr>'
    for i, ts, blk, amt, h in txs
)

html = f"""<!doctype html>
<html lang="ru" data-lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>On-Chain SQL &amp; RPC Verification (ETHFI &amp; UNI) — Marina Rebeeva</title>
<meta name="description" content="Direct Ethereum RPC + SQLite verification of ETHFI Buyback Safe flows (824 CoW trades, 0.000000 diff) and UNI Supply/Burn/Bridge checkpoint, with reproducible DuneSQL V2 queries.">
<link rel="stylesheet" href="assets/style.css">
<style>
  .sql-kpis {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(200px,1fr)); gap:14px; margin:20px 0 28px; }}
  .sql-kpi {{ background:rgba(15,23,42,.65); border:1px solid rgba(148,163,184,.18); border-radius:12px; padding:16px; }}
  .sql-kpi .lbl {{ font-size:11px; text-transform:uppercase; letter-spacing:.06em; color:#94a3b8; }}
  .sql-kpi .val {{ font-size:22px; font-weight:700; margin-top:6px; color:#f8fafc; }}
  .sql-kpi .sub {{ font-size:12px; color:#94a3b8; margin-top:4px; }}
  .chart-box {{ background:rgba(15,23,42,.65); border:1px solid rgba(148,163,184,.18); border-radius:14px; padding:20px; margin:18px 0 24px; }}
  .chart-box h3 {{ margin:0 0 10px; font-size:16px; }}
  .legend {{ display:flex; flex-wrap:wrap; gap:16px; font-size:12px; color:#cbd5e1; margin-bottom:10px; }}
  .dot-sq {{ display:inline-block; width:10px; height:10px; border-radius:2px; margin-right:6px; }}
  .tbl-wrap {{ overflow-x:auto; margin:16px 0 24px; }}
  table.data {{ width:100%; border-collapse:collapse; font-size:13px; }}
  table.data th, table.data td {{ padding:10px 12px; border-bottom:1px solid rgba(148,163,184,.15); text-align:left; }}
  table.data th {{ color:#94a3b8; font-weight:600; font-size:11.5px; text-transform:uppercase; }}
  table.data td.num {{ text-align:right; font-variant-numeric:tabular-nums; }}
  .note-box {{ background:rgba(56,189,248,.08); border:1px solid rgba(56,189,248,.28); border-radius:12px; padding:14px 18px; font-size:13.5px; margin:18px 0; }}
  .sql-links {{ display:flex; flex-wrap:wrap; gap:12px; margin:18px 0 26px; }}
  code {{ word-break:break-all; }}
</style>
</head>
<body>
<nav class="nav">
  <div class="wrap">
    <a class="brand" href="index.html">
      <span class="monogram">MR</span>
      <span>Marina Rebeeva<small>investment &amp; digital assets research</small></span>
    </a>
    <div class="navlinks">
      <a href="index.html#work"><span class="ru">Кейсы</span><span class="en">Work</span></a>
      <a href="screen.html"><span class="ru">Скрининг</span><span class="en">Screen</span></a>
      <a href="onchain-sql.html" aria-current="page"><span class="ru">SQL / RPC</span><span class="en">SQL / RPC</span></a>
      <a href="ai-evaluation.html"><span class="ru">AI-бенчмарк</span><span class="en">AI Eval</span></a>
      <a href="services.html"><span class="ru">Услуги</span><span class="en">Services</span></a>
      <a href="method.html"><span class="ru">Методика</span><span class="en">Method</span></a>
      <a class="keep" href="cv.html">CV</a>
      <div class="lang" role="group" aria-label="Language">
        <button type="button" data-setlang="ru" aria-pressed="true">RU</button>
        <button type="button" data-setlang="en" aria-pressed="false">EN</button>
      </div>
    </div>
  </div>
</nav>

<main class="section">
  <div class="wrap">
    <div class="eyebrow">ON-CHAIN SQL &amp; RPC VERIFICATION · AS OF 2026-12-14</div>
    <h1 class="ru">Прямая on-chain проверка: ETHFI Buyback Safe и UNI Supply/Burn</h1>
    <h1 class="en">Direct On-Chain Verification: ETHFI Buyback Safe &amp; UNI Supply/Burn</h1>
    <p class="lede ru">Воспроизводимая проверка логов Ethereum (Blockscout v2 + JSON-RPC <code>eth_call</code> + локальный SQLite) с нулевым расхождением баланса. Готовые запросы DuneSQL V2 приложены для команд с Dune Pro.</p>
    <p class="lede en">Reproducible Ethereum log verification (Blockscout v2 + JSON-RPC <code>eth_call</code> + local SQLite) with zero balance discrepancy. Ready-to-run DuneSQL V2 equivalents are attached for Dune Pro workspaces.</p>

    <div class="note-box">
      <span class="ru"><strong>Прозрачность исполнения:</strong> проверено напрямую через Ethereum RPC + SQLite (без платных терминалов и без зависимости от Dune Pro); оба исправленных запроса <strong>DuneSQL V2</strong> (с защитой от розничных CoW-свопов, контролем <code>NULL</code>-цен и реестром L1-мостов) доступны ниже.</span>
      <span class="en"><strong>Execution Transparency:</strong> Verified directly via Ethereum RPC + local SQLite (no paid SaaS dependencies); both audited <strong>DuneSQL V2</strong> queries (anchoring Buyback Safe, preserving <code>NULL</code> prices, and separating L1 bridge escrows) are downloadable below.</span>
    </div>

    <div class="sql-links">
      <a class="btn primary" href="sql/DUNE_SQL_02_ETHFI_COW_BUYBACKS_V2_VERIFIED.sql" target="_blank">SQL V2: ETHFI Buyback Safe (.sql)</a>
      <a class="btn" href="sql/DUNE_SQL_01_UNI_BURN_VS_TIMELOCK_V2_VERIFIED.sql" target="_blank">SQL V2: UNI Burn vs Timelock (.sql)</a>
      <a class="btn" href="sql/verify_ethfi_buybacks_rpc.py" target="_blank">Python RPC: ETHFI Leg (.py)</a>
      <a class="btn" href="sql/verify_ethfi_usdc_funding_rpc.py" target="_blank">Python RPC: USDC Funding Leg (.py)</a>
      <a class="btn" href="sql/verify_uni_burns_rpc.py" target="_blank">Python Archive RPC: UNI Burns (.py)</a>
    </div>

    <h2>1. ether.fi (ETHFI) Buyback Safe — Block #26626766 (2026-09-08 → 2026-12-14)</h2>
    <p class="dim">Safe: <code>0x43f4ca92f7f378bcdcf1508b866b5b6c47d6408c</code> · Token: <code>0xFe0c30065B384F05761f15d0CC899D4F9F9Cc0eB</code></p>

    <div class="sql-kpis">
      <div class="sql-kpi"><div class="lbl">Exact On-Chain CoW Spend</div><div class="val" style="color:#38bdf8">$2.44M USDC</div><div class="sub">4.28M ETHFI · VWAP $0.5697 (0% NULL)</div></div>
      <div class="sql-kpi"><div class="lbl">USDC Funded → Non-CoW Out</div><div class="val" style="color:#a78bfa">$3.42M → $950k</div><div class="sub">98.2% from Funding Safe · 27.8% non-CoW</div></div>
      <div class="sql-kpi"><div class="lbl">Sent to sETHFI / Burn</div><div class="val" style="color:#ef4444">0 ETHFI</div><div class="sub">3.40M Ops EOA · 0.99M LayerZero</div></div>
      <div class="sql-kpi"><div class="lbl">Dual RPC Diff (ETHFI &amp; USDC)</div><div class="val" style="color:#10b981">0.000000</div><div class="sub">ETHFI 59,205.25 · USDC $28,045.30</div></div>
    </div>

    <div class="chart-box">
      <h3><span class="ru">Панель A — Накопленные выкупы CoW против выходов на Ops EOA + LayerZero (ETHFI)</span><span class="en">Panel A — Cumulative CoW Buybacks vs Outflows to Ops EOA + LayerZero (ETHFI)</span></h3>
      <div class="legend">
        <span><i class="dot-sq" style="background:#38bdf8"></i>Cumulative CoW Buybacks (4.28M)</span>
        <span><i class="dot-sq" style="background:#f59e0b"></i>Cumulative Outflows: Ops EOA + LayerZero (4.39M)</span>
        <span><i class="dot-sq" style="background:#38bdf8;opacity:.45"></i>Daily CoW Buybacks (bars)</span>
      </div>
      <svg viewBox="0 0 {W} {H}" width="100%" height="auto">
        {''.join(grid_svg)}
        {''.join(bars_svg)}
        <polyline fill="none" stroke="#38bdf8" stroke-width="2.5" points="{' '.join(pts_b)}"/>
        <polyline fill="none" stroke="#f59e0b" stroke-width="2.2" stroke-dasharray="6,3" points="{' '.join(pts_o)}"/>
        {''.join(xlabels_svg)}
      </svg>
    </div>

    <div class="chart-box">
      <h3><span class="ru">Панель B — Куда реально ушли все 4.45M ETHFI, прошедшие через Buyback Safe</span><span class="en">Panel B — Destination Breakdown of All 4.45M ETHFI Touching Buyback Safe</span></h3>
      <svg viewBox="0 0 960 230" width="100%" height="auto">
        {''.join(dest_svg)}
      </svg>
    </div>

    <h3><span class="ru">1B. Источники финансирования байбеков — полная сверка USDC (блок #26628137, Diff = $0.000000)</span><span class="en">1B. Buyback Funding Source — Full USDC Leg Reconciliation (Block #26628137, Diff = $0.000000)</span></h3>
    <div class="tbl-wrap">
      <table class="data">
        <thead><tr><th>USDC Flow Class</th><th>Counterparty</th><th style="text-align:right">Events</th><th style="text-align:right">Total USDC</th><th>Analytical Meaning</th></tr></thead>
        <tbody>
          <tr><td><strong>Inflow: Funding Safe</strong></td><td class="mono">0xf40b…7021</td><td class="num">16</td><td class="num"><strong>$3,355,229.08</strong></td><td>98.24% of all USDC funding (Sep 9 – Dec 7)</td></tr>
          <tr><td>Inflow: Other / Ops EOA</td><td class="mono">0x01e4…d601 + 0x9eac…843f</td><td class="num">18</td><td class="num">$60,100.01</td><td>Supplemental transfers</td></tr>
          <tr><td><strong>Outflow: CoW Settlement</strong></td><td class="mono">0x9008…ab41</td><td class="num">826</td><td class="num"><strong>$2,437,083.79</strong></td><td>Exact 100% on-chain buyback spend (VWAP $0.5697/ETHFI)</td></tr>
          <tr><td><strong>Outflow: Non-CoW Address</strong></td><td class="mono">0xa7b1…be29</td><td class="num">17</td><td class="num"><strong>$950,200.00</strong></td><td>27.8% of funded USDC did NOT buy ETHFI via CoW</td></tr>
          <tr><td><strong>Remaining USDC (Live RPC)</strong></td><td class="mono">0x43f4…408c</td><td class="num">—</td><td class="num"><strong>$28,045.30</strong></td><td>Logs net == Live RPC <code>balanceOf</code> (Diff = <code>$0.000000</code>)</td></tr>
        </tbody>
      </table>
    </div>

    <h3><span class="ru">Выборка 10 последних транзакций выкупа (ручная сверка на Etherscan)</span><span class="en">Sample of 10 Latest CoW Buyback Transactions (Manual Etherscan Audit)</span></h3>
    <div class="tbl-wrap">
      <table class="data">
        <thead><tr><th>#</th><th>UTC Time</th><th>Block</th><th style="text-align:right">ETHFI Bought</th><th>Etherscan Tx Hash</th></tr></thead>
        <tbody>{tx_rows}</tbody>
      </table>
    </div>

    <h2 style="margin-top:42px">2. Uniswap (UNI) Supply, Archive RPC Burn Pace &amp; L1 Bridge Escrow — Block #26628166</h2>
    <p class="dim">Token: <code>0x1f9840a85d5aF5bf1D1762F925BDADdC4201F984</code> · Direct Ethereum Archive RPC <code>eth_call</code> + <code>eth_getLogs</code> (2026-12-14)</p>
    <div class="note-box">
      <span class="ru"><strong>Primary RPC vs Aggregator Catch:</strong> агрегатор DefiLlama показывал 7д burn UNI всего <code>$1.04M</code> (−36% к 30д), но прямой архивный RPC по <code>0xdead</code> доказал <strong>ускорение сжигания в декабре</strong>: <code>452,000 UNI</code> за 7д (<code>~$1.81M</code>, недоучёт агрегатора −42%!) и <code>1,036,000 UNI</code> за 14д декабря (<code>74k UNI/день</code> против <code>39k/день</code> в окт–ноя), при этом батчи по <code>2,000 UNI</code> идут напрямую с мостов <strong>Base</strong> и <strong>Arbitrum</strong>. За последние 60д из Timelock вышло <code>0 UNI</code> (за 90д: <code>−5.0M UNI</code> в сен–окт).</span>
      <span class="en"><strong>Primary RPC vs Aggregator Catch:</strong> DefiLlama reported UNI 7d holder revenue at <code>$1.04M</code> (−36% vs 30d), but direct Archive RPC on <code>0xdead</code> proves <strong>December burn acceleration</strong>: <code>452,000 UNI</code> in 7d (<code>~$1.81M</code> — 42% aggregator undercount!) and <code>1,036,000 UNI</code> in Dec 1–14 (<code>74k UNI/day</code> vs <code>39k/day</code> in Oct–Nov), with <code>2,000 UNI</code> batches arriving directly via <strong>Base</strong> and <strong>Arbitrum</strong> L1 bridges. Timelock outflow was <code>0 UNI</code> over the last 60d (<code>−5.0M UNI</code> over 90d).</span>
    </div>
    <div class="tbl-wrap">
      <table class="data">
        <thead><tr><th>Window</th><th>Period (Archive Blocks)</th><th style="text-align:right">Exact Burned UNI</th><th style="text-align:right">Daily Avg (UNI/d)</th><th style="text-align:right">Annualized (UNI/yr)</th></tr></thead>
        <tbody>
          <tr><td><strong>Last 7d</strong></td><td class="mono">2026-12-07 → 2026-12-14</td><td class="num"><strong>452,000</strong></td><td class="num">64,571</td><td class="num">23.57M</td></tr>
          <tr><td><strong>Last 14d (Dec 1–14)</strong></td><td class="mono">2026-11-30 → 2026-12-14</td><td class="num"><strong>1,036,000</strong></td><td class="num"><strong>74,000</strong></td><td class="num"><strong>27.01M</strong></td></tr>
          <tr><td><strong>Last 30d</strong></td><td class="mono">2026-11-14 → 2026-12-14</td><td class="num"><strong>1,732,000</strong></td><td class="num">57,733</td><td class="num">21.07M</td></tr>
          <tr><td>Prior 30d (30–60d)</td><td class="mono">2026-10-15 → 2026-11-14</td><td class="num">1,174,000</td><td class="num">39,133</td><td class="num">14.28M</td></tr>
          <tr><td>60–90d ago</td><td class="mono">2026-09-15 → 2026-10-15</td><td class="num">1,568,000</td><td class="num">52,267</td><td class="num">19.08M</td></tr>
          <tr><td><strong>Total 90d</strong></td><td class="mono">2026-09-15 → 2026-12-14</td><td class="num"><strong>4,474,000</strong></td><td class="num">49,711</td><td class="num">18.14M</td></tr>
        </tbody>
      </table>
    </div>
    <div class="tbl-wrap">
      <table class="data">
        <thead><tr><th>Supply Category (Block #26628166)</th><th>Ethereum L1 Address</th><th style="text-align:right">Balance (UNI)</th><th style="text-align:right">% of Total</th><th>Classification Rule</th></tr></thead>
        <tbody>
          <tr><td><strong>Canonical <code>totalSupply</code></strong></td><td class="mono">0x1f98…f984</td><td class="num"><strong>1,000,000,000.00</strong></td><td class="num">100.00%</td><td>ERC-20 denominator (unchanged by <code>0xdead</code>)</td></tr>
          <tr><td><strong>Effective Burn (<code>0xdead</code>)</strong></td><td class="mono">0x0000…dEaD</td><td class="num"><strong>115,827,581.21</strong></td><td class="num"><strong>11.58%</strong></td><td>Irreversibly removed from circulation</td></tr>
          <tr><td><strong>Governance Timelock (DAO)</strong></td><td class="mono">0x1a9C…35BC</td><td class="num"><strong>262,247,996.31</strong></td><td class="num"><strong>26.22%</strong></td><td>DAO treasury (0 UNI out in 60d; −5.0M in 90d)</td></tr>
          <tr><td><strong>Non-Burned Outside Timelock</strong></td><td class="mono">Total − 0xdead − Timelock</td><td class="num"><strong>621,924,422.48</strong></td><td class="num"><strong>62.19%</strong></td><td>Market + L1 bridge escrows + contracts</td></tr>
          <tr><td>↳ 4 Major L1 Bridge Escrows (Arb, Base, Polygon, OP)</td><td class="mono">4 verified gateways</td><td class="num">1,837,343.25</td><td class="num">0.18%</td><td>Do NOT double-count L1 escrow + L2 wrapped</td></tr>
        </tbody>
      </table>
    </div>
    <h3><span class="ru">Примеры свежих транзакций сжигания UNI → 0xdead (14.12.2026, Etherscan)</span><span class="en">Sample of Latest UNI → 0xdead Burn Transactions (2026-12-14, Etherscan)</span></h3>
    <div class="tbl-wrap">
      <table class="data">
        <thead><tr><th>UTC Time</th><th>Block</th><th style="text-align:right">Burned UNI</th><th>Burn Source (`from`)</th><th>Etherscan Tx</th></tr></thead>
        <tbody>
          <tr><td class="mono">2026-12-14 08:06:11</td><td class="mono">26627210</td><td class="num"><strong>2,000.00</strong></td><td class="mono">Base L1 Bridge (0x3154…2c35)</td><td class="mono"><a href="https://etherscan.io/tx/0x68e3c1466beb8a439dc3a7c92161bdc62e2987d3f06f81f4ab98aa84e452cfe3" target="_blank" rel="noopener">0x68e3c146…52cfe3</a></td></tr>
          <tr><td class="mono">2026-12-14 08:05:59</td><td class="mono">26627209</td><td class="num"><strong>2,000.00</strong></td><td class="mono">Base L1 Bridge (0x3154…2c35)</td><td class="mono"><a href="https://etherscan.io/tx/0x3e871ac015fae292bfb4b1fe7f233682855bb159dca0b54265ef6f8aaeebd3c1" target="_blank" rel="noopener">0x3e871ac0…ebd3c1</a></td></tr>
          <tr><td class="mono">2026-12-14 08:04:35</td><td class="mono">26627202</td><td class="num"><strong>2,000.00</strong></td><td class="mono">Arbitrum L1 Gateway (0xa3a7…0eec)</td><td class="mono"><a href="https://etherscan.io/tx/0x8604c8d23e0e5029c0086f91877949382a24dcdd782e5eceed1ef49a4035dad4" target="_blank" rel="noopener">0x8604c8d2…35dad4</a></td></tr>
          <tr><td class="mono">2026-12-14 08:03:59</td><td class="mono">26627199</td><td class="num"><strong>2,000.00</strong></td><td class="mono">L1 Collector (0x8500…6da0)</td><td class="mono"><a href="https://etherscan.io/tx/0x22ea69e7c40571ab8e10cc26cde58e6484c284049eda0e5413ce1ca5ec08aaf9" target="_blank" rel="noopener">0x22ea69e7…08aaf9</a></td></tr>
        </tbody>
      </table>
    </div>
  </div>
</main>

<footer class="footer">
  <div class="wrap">
    <p class="tiny dim">© 2026 Marina Rebeeva · Independent Research, not investment advice · Direct Ethereum RPC + Local SQLite Verification.</p>
  </div>
</footer>
<script src="assets/app.js"></script>
</body>
</html>
"""
(DOCS / "onchain-sql.html").write_text(html, encoding="utf-8")
print("Built docs/onchain-sql.html and copied 2 V2 SQL files.")
