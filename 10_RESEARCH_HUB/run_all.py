"""Repeatable data-collection & local HTML dashboard runner for the Research Hub.

Usage:
  python3 run_all.py --refresh    # fetch fresh snapshots from APIs/RPC/SEC and rebuild HTML
  python3 run_all.py              # rebuild HTML from the latest local snapshot directory
"""
from __future__ import annotations

import argparse
import html
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

HUB = Path(__file__).resolve().parent
ROOT = HUB.parent


def money(v):
    if v is None:
        return "—"
    v = float(v)
    if abs(v) >= 1e9:
        return f"${v/1e9:.2f}B"
    if abs(v) >= 1e6:
        return f"${v/1e6:.2f}M"
    if abs(v) >= 1e3:
        return f"${v/1e3:.1f}k"
    return f"${v:.4g}"


def run_step(cmd: list[str], cwd: Path) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, cwd=cwd, check=True)


def build_hub_html(data_dir: Path, out_html: Path) -> None:
    flows = json.loads((data_dir / "onchain_flows.json").read_text()) if (data_dir / "onchain_flows.json").exists() else {}
    eq = json.loads((data_dir / "equities.json").read_text()) if (data_dir / "equities.json").exists() else {}
    tib = json.loads((data_dir / "tibbir.json").read_text()) if (data_dir / "tibbir.json").exists() else {}

    dl_rows = ""
    for slug, info in flows.get("defillama", {}).items():
        r = info.get("dailyRevenue") or {}
        h = info.get("dailyHoldersRevenue") or {}
        dl_rows += (
            f"<tr><td><b>{html.escape(slug)}</b></td>"
            f"<td>{money(r.get('sum_30d'))}</td><td>{money(r.get('sum_90d'))}</td>"
            f"<td>{money(h.get('sum_30d'))}</td><td><b>{money(h.get('sum_90d'))}</b></td>"
            f"<td>{h.get('nonzero_days_90d', 0)}/90</td><td>{html.escape(str(h.get('last_nonzero_date') or '—'))}</td></tr>"
        )

    eq_rows = ""
    for t, a in eq.get("assets", {}).items():
        px = (a.get("price") or {}).get("last")
        rev = ((a.get("ttm") or {}).get("Revenues") or {}).get("value")
        ocf = ((a.get("ttm") or {}).get("NetCashProvidedByUsedInOperatingActivities") or {}).get("value")
        sbc = ((a.get("ttm") or {}).get("ShareBasedCompensation") or {}).get("value")
        cash = ((a.get("balance") or {}).get("CashAndCashEquivalentsAtCarryingValue") or {}).get("value")
        st = ((a.get("balance") or {}).get("ShortTermInvestments") or (a.get("balance") or {}).get("AvailableForSaleSecuritiesDebtSecuritiesCurrent") or {}).get("value")
        liab = ((a.get("balance") or {}).get("Liabilities") or {}).get("value")
        sh = (a.get("shares_outstanding") or {}).get("value")
        latest_f = (a.get("filings") or [{}])[0]
        eq_rows += (
            f"<tr><td><b>{html.escape(t)}</b></td><td>{money(px)}</td><td>{money(rev)}</td>"
            f"<td>{money(ocf)}</td><td>{money(sbc)}</td><td>{money((cash or 0) + (st or 0))}</td>"
            f"<td>{money(liab)}</td><td>{f'{sh/1e6:.1f}M' if sh else '—'}</td>"
            f"<td>{html.escape(str(latest_f.get('date','')))} {html.escape(str(latest_f.get('form','')))}</td></tr>"
        )

    uni_oc = flows.get("uni_onchain", {})
    aave_oc = flows.get("aave_onchain", {})
    tib_rpc = tib.get("base_rpc", {})
    tib_gp = tib.get("goplus_base", {})

    doc = f"""<!doctype html>
<html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Research Hub Dashboard — {html.escape(data_dir.name)}</title>
<style>
body{{font-family:system-ui,-apple-system,sans-serif;background:#0b1220;color:#e5edf7;margin:0;padding:24px;line-height:1.45}}
h1,h2{{color:#7dd3fc}} table{{border-collapse:collapse;width:100%;margin:12px 0 24px;font-size:14px}}
th,td{{border:1px solid #1e293b;padding:8px 10px;text-align:left}} th{{background:#132035}}
.card{{background:#111a2d;border:1px solid #1e293b;border-radius:8px;padding:14px 16px;margin:12px 0}}
a{{color:#6ee7c8}} code{{background:#1e293b;padding:2px 5px;border-radius:4px}}
</style></head><body>
<h1>Investment Research Hub — {html.escape(data_dir.name)}</h1>
<p>Собрано автоматически из первичных источников (Ethereum/Base RPC, SEC EDGAR) и агрегаторов (DefiLlama, CoinGecko, DexScreener, GoPlus).
Отдельные дашборды: <a href="../08_MORPHO/MORPHO_Dashboard.html">MORPHO v0</a> · <a href="../09_UNI/UNI_Dashboard.html">UNI v0</a> ·
<a href="../06_PORTFOLIO_CAREER/PROJECT_VERDICTS_2026-11-27.md">Вердикты по проектам</a>.</p>

<h2>1. Проверка денежного потока держателям (DefiLlama 30d / 90d)</h2>
<table><tr><th>Протокол</th><th>Revenue 30d</th><th>Revenue 90d</th><th>Holders 30d</th><th>Holders 90d</th><th>Дней с выплатой (90d)</th><th>Последняя дата</th></tr>
{dl_rows}</table>

<div class="card">
<b>Ончейн-проверки (Ethereum RPC + Blockscout):</b><br>
• <b>UNI:</b> на адресе <code>0xdead</code> лежит <b>{uni_oc.get('dead_balance_rpc', 0):,.0f} UNI</b> из {uni_oc.get('total_supply_rpc', 0):,.0f} (11.47% сожжено навсегда).<br>
• <b>AAVE:</b> последнее поступление AAVE в Collector — <b>{html.escape(str((aave_oc.get('collector_aave_in') or {}).get('newest') or 'нет'))}</b>; за последние 90 дней holders revenue = <b>$0</b>.<br>
• <b>TIBBIR (Base RPC + GoPlus):</b> Base totalSupply = <b>{tib_rpc.get('total_supply', 0):,.0f}</b> (миграция на Robinhood Chain), <code>owner()</code> = <code>{html.escape(str(tib_rpc.get('owner')))}</code> (не нулевой!), LP не заблокирован (<code>is_locked=0</code>), honeypot={html.escape(str(tib_gp.get('is_honeypot')))}, holders={html.escape(str(tib_gp.get('holder_count')))}.
</div>

<h2>2. Акции: ZNTL, GPRO, LYFT (SEC EDGAR TTM + баланс)</h2>
<table><tr><th>Тикер</th><th>Цена</th><th>Выручка TTM</th><th>OCF TTM</th><th>SBC TTM</th><th>Кэш + ценные бумаги</th><th>Обязательства</th><th>Акций</th><th>Последний SEC filing</th></tr>
{eq_rows}</table>

<h2>3. Сводка решений: стоит ли инвестировать (на 28.11.2026)</h2>
<table>
<tr><th>Статус</th><th>Активы</th><th>Главное основание</th><th>Отчёт / Decision Card</th></tr>
<tr><td><b>🟢 Инвестировать (частями)</b></td><td><b>UNI</b>, <b>LYFT</b>, <b>BTC/ETH</b> (core)</td><td>UNI: 114.69M сожжено, $31M/90d (23×); LYFT: 6.5–7.9× чистый FCF (10-Q), +17% GB, buyback $450M; BTC/ETH — отсутствующий core</td><td><a href="../09_UNI/UNI_DECISION_CARD_2026-11-28.md">UNI Card</a> · <a href="../05_OTHER_ASSETS/LYFT_FCF_BRIDGE_2026-11-28.md">LYFT FCF</a></td></tr>
<tr><td><b>🟡 Ждать / малой долей</b></td><td><b>AAVE</b>, <b>JUP</b>, <b>LDO</b>, <b>ETHFI</b>, <b>LINK</b></td><td>AAVE: $0 держателям 90d (выкуп стоит с 19.04); LDO: NEST ограничен порогом $40M/год; JUP: разлоки; ETHFI: $0 в sETHFI; LINK: 120×</td><td><a href="AAVE_LDO_ONCHAIN_CHECK_2026-11-28.md">AAVE/LDO</a></td></tr>
<tr><td><b>🟠 Катализатор / watchlist</b></td><td><b>LTC</b> (34% книги), <b>MORPHO</b>, <b>ZNTL</b></td><td>LTC: сокращать к халвингу 07.2027; MORPHO: Eth 1B vs Base 26M сведено, но fee switch=$0; ZNTL: бинарный биотех</td><td><a href="../01_LTC/LTC_VERIFICATION_REPORT_2026-11-28.md">LTC</a> · <a href="../08_MORPHO/MORPHO_DECISION_CARD_2026-11-28.md">MORPHO</a></td></tr>
<tr><td><b>🔴 Не инвестировать</b></td><td><b>SNX</b>, <b>GPRO</b>, <b>TIBBIR</b>, <b>ATOM</b>, <b>DOT</b>, EGLD, ZRX, COMP, AVAIL, ROSE, LRC и хвост</td><td>Нет выручки держателям или критический риск (SNX: 303× до hurdle; GPRO: нет 8-K о продлении $395M; TIBBIR: owner!=0, LP не лочен; ATOM 10% инфл.)</td><td><a href="../02_SNX/SNX_VERIFICATION_REPORT_2026-11-28.md">SNX</a> · <a href="../06_PORTFOLIO_CAREER/ATOM_DOT_DEEP_DIVE_2026-11-28.md">ATOM/DOT</a></td></tr>
</table>

<p><small>Ограничения: DefiLlama /emission (разлоки) требует Pro API (HTTP 402). Данные не являются индивидуальной инвестиционной рекомендацией.</small></p>
</body></html>"""
    out_html.write_text(doc, encoding="utf-8")
    print(f"wrote {out_html}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--refresh", action="store_true", help="Fetch fresh data before building HTML")
    ap.add_argument("--date", default=datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    args = ap.parse_args()

    data_dir = HUB / "data" / args.date
    if args.refresh:
        data_dir.mkdir(parents=True, exist_ok=True)
        run_step([sys.executable, str(HUB / "collect_onchain_flows.py"), "--out", str(data_dir / "onchain_flows.json")], HUB)
        run_step([sys.executable, str(HUB / "collect_equities.py"), "--out", str(data_dir / "equities.json")], HUB)
        run_step([sys.executable, str(HUB / "collect_tibbir.py"), "--out", str(data_dir / "tibbir.json")], HUB)
        run_step([sys.executable, str(ROOT / "08_MORPHO" / "build_dashboard.py"), "--root", str(ROOT), "--out", "/tmp/morpho_uni_dash"], ROOT)
    else:
        dirs = sorted((HUB / "data").glob("20*"))
        if dirs:
            data_dir = dirs[-1]

    build_hub_html(data_dir, HUB / "RESEARCH_HUB_Dashboard.html")


if __name__ == "__main__":
    main()
