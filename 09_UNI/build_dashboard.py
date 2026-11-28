"""Build compact, source-traceable local HTML dashboards for MORPHO and UNI."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path


def money(v):
    if v is None:
        return "n/a"
    v = float(v)
    if abs(v) >= 1_000_000_000:
        return f"${v/1_000_000_000:.2f}B"
    if abs(v) >= 1_000_000:
        return f"${v/1_000_000:.2f}M"
    if abs(v) >= 1_000:
        return f"${v/1_000:.1f}k"
    return f"${v:.4f}"


def pct(v):
    return "n/a" if v is None else f"{float(v):+.2f}%"


def cell(v):
    return html.escape(str(v) if v is not None else "n/a")


def render(s: dict, out: Path) -> None:
    a = s["asset"]
    m = s["metrics"]
    flags = s.get("flags", [])
    status = "WAIT — not investment-ready" if flags else "RESEARCH"
    cards = [
        ("Price", money(m.get("price_usd"))),
        ("Market cap", money(m.get("market_cap_usd"))),
        ("FDV", money(m.get("fdv_usd"))),
        ("TVL", money(m.get("tvl_usd"))),
        ("Fees 30d", money(m.get("fees_30d_usd"))),
        ("Revenue 30d", money(m.get("revenue_30d_usd"))),
        ("Top DEX liquidity", money(m.get("top_dex_liquidity_usd"))),
        ("Holders", cell(m.get("holders_count"))),
    ]
    rows = "".join(f"<tr><th>{html.escape(k)}</th><td>{html.escape(str(v))}</td></tr>" for k, v in cards)
    pairs = "".join(
        f"<tr><td>{cell(p.get('dex'))}</td><td>{cell(p.get('base_symbol'))}/{cell(p.get('quote_symbol'))}</td>"
        f"<td>{money(p.get('liquidity_usd'))}</td><td>{money(p.get('volume_24h_usd'))}</td>"
        f"<td>{cell(p.get('buys_24h'))}/{cell(p.get('sells_24h'))}</td></tr>"
        for p in s.get("pairs", [])
    ) or '<tr><td colspan="5">No matching official-contract pairs collected</td></tr>'
    holders = "".join(
        f"<tr><td><code>{cell(h.get('address'))}</code></td><td>{cell(h.get('name'))}</td>"
        f"<td>{money(h.get('value_tokens'))}</td><td>{pct(h.get('share_of_circulating_pct'))}</td>"
        f"<td>{'contract' if h.get('is_contract') else 'EOA/unknown'}</td></tr>"
        for h in s.get("top_holders", [])[:10]
    ) or '<tr><td colspan="5">Holder endpoint unavailable or not collected</td></tr>'
    flag_html = "".join(f"<span class='flag'>{html.escape(f)}</span>" for f in flags) or "<span class='ok'>No automated flags</span>"
    supply_gap = m.get("rpc_vs_aggregator_supply_gap_pct")
    risk_text = ", ".join(flags) if flags else "unverified protocol/token economics"
    decision_rows = "".join([
        "<tr><th>Status</th><td>WAIT</td><td>не публиковать buy/add до закрытия открытых claims</td></tr>",
        "<tr><th>Confidence</th><td>Low</td><td>snapshot-level evidence only</td></tr>",
        "<tr><th>Valuation range</th><td>pending</td><td>нельзя считать до reconciliation supply and value accrual</td></tr>",
        "<tr><th>Maximum position</th><td>0% until verification</td><td>не размер сделки, а контроль публикации</td></tr>",
        f"<tr><th>Main risk</th><td>{html.escape(risk_text)}</td><td>see flags above</td></tr>",
        "<tr><th>Invalidation</th><td>не закрыты supply/holders/value-accrual claims</td><td>пересмотреть после primary-source evidence</td></tr>",
        "<tr><th>Catalyst</th><td>не подтверждён</td><td>governance/tokenomics or protocol economics evidence required</td></tr>",
        "<tr><th>Next review</th><td>2026-12-03</td><td>weekly verifier cadence</td></tr>",
    ])
    source_rows = "".join(
        f"<tr><td>{html.escape(k)}</td><td><code>{html.escape(v)}</code></td><td>{'aggregator / API' if k != 'supply' else 'RPC call'}</td></tr>"
        for k, v in s.get("sources", {}).items()
    )
    html_doc = f"""<!doctype html><html lang='en'><head><meta charset='utf-8'>
<meta name='viewport' content='width=device-width,initial-scale=1'><title>{a} research dashboard</title>
<style>body{{font:15px system-ui;background:#0b1220;color:#e5eef9;max-width:1180px;margin:0 auto;padding:28px}}h1{{font-size:34px;margin:0}}h2{{margin-top:30px;border-bottom:1px solid #2a3a52;padding-bottom:8px}}.meta{{color:#9fb3ca;margin:8px 0 22px}}.status,.flag,.ok{{display:inline-block;padding:5px 9px;border-radius:999px;margin:4px 4px 4px 0;font-size:12px}}.status,.flag{{background:#5b2631;color:#ffc7cd}}.ok{{background:#174a38;color:#a9f2cf}}.grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(145px,1fr));gap:10px}}.card{{background:#132137;border:1px solid #2a3a52;border-radius:12px;padding:13px}}.label{{font-size:12px;color:#9fb3ca}}.value{{font-size:20px;font-weight:700;margin-top:5px}}table{{border-collapse:collapse;width:100%;background:#101b2d}}th,td{{border-bottom:1px solid #26364c;padding:8px;text-align:left;vertical-align:top}}th{{color:#9fb3ca;font-weight:500}}code{{overflow-wrap:anywhere;color:#b8d9ff}}.note{{background:#132137;border-left:3px solid #75a9e8;padding:12px;margin:12px 0;color:#c6d6e8}}small{{color:#9fb3ca}}a{{color:#9dc8ff}}</style></head><body>
<div class='meta'><b>{a}</b> · {cell(s.get('chain'))} · as_of {cell(s.get('as_of'))}</div><h1>Investment research dashboard</h1>
<p class='meta'>Official contract: <code>{cell(s.get('contract'))}</code> · <a href='{html.escape(s.get('explorer',''))}'>explorer</a></p>
<div><span class='status'>{status}</span>{flag_html}</div>
<div class='grid'>""" + "".join(f"<div class='card'><div class='label'>{html.escape(k)}</div><div class='value'>{html.escape(str(v))}</div></div>" for k, v in cards) + f"""</div>
<h2>Decision Card</h2><table>{decision_rows}</table>
<h2>Data quality</h2><p class='note'>Снимок собран {cell(s.get('as_of'))}. Claim-level ledger хранится рядом с dashboard; открытые claims отмечены статусом blocked или verified_with_caveat. Статус WAIT — это контроль качества, а не сигнал к продаже.</p>
<h2>Interpretation</h2><table><tr><th>Question</th><th>Current reading</th><th>Confidence</th></tr>
<tr><td>Protocol economics</td><td>Fees are reported by DefiLlama; revenue is {money(m.get('revenue_30d_usd'))} for 30d in the snapshot.</td><td>aggregator snapshot</td></tr>
<tr><td>Supply denominator</td><td>CoinGecko total {cell(m.get('total_supply'))}; RPC network scope {cell(m.get('rpc_network_supply'))}; gap {pct(supply_gap)}.</td><td>{'conflict' if supply_gap is not None and abs(float(supply_gap)) > 1 else 'reconciled'}</td></tr>
<tr><td>Token-holder value accrual</td><td>Not collected; fees must not be treated as holder cash flow.</td><td>not verified</td></tr>
<tr><td>Unlocks / governance</td><td>Not collected in v0.</td><td>not verified</td></tr>
<tr><td>Price context</td><td>24h {pct(m.get('price_change_24h_pct'))}, 7d {pct(m.get('price_change_7d_pct'))}, 30d {pct(m.get('price_change_30d_pct'))}; TVL 7d {pct(m.get('tvl_7d_change_pct'))}.</td><td>market API</td></tr></table>
<h2>DEX execution snapshot</h2><p class='note'>Liquidity is not the same as executable depth. Before any order, quote the exact size through the venue and record expected slippage and exit cost.</p>
<table><tr><th>DEX</th><th>Pair</th><th>Liquidity</th><th>24h volume</th><th>Buys/sells</th></tr>{pairs}</table>
<h2>Top holders</h2><p class='note'>Top-10 share is gross and may include contracts, treasury, bridges or protocol-owned addresses. It is not a free-float estimate.</p><table><tr><th>Address</th><th>Label</th><th>Tokens</th><th>Share</th><th>Type</th></tr>{holders}</table>
<h2>What this dashboard does not prove</h2><ul><li>Fees are not revenue, and revenue is not automatically distributed to token holders.</li><li>CoinGecko supply and a single-chain RPC supply can have different scopes.</li><li>No unlock schedule, governance, audit or LP-lock conclusion is made in v0.</li><li>Decision status is WAIT until the flagged claims are independently verified.</li></ul>
<h2>Source registry</h2><table><tr><th>Metric group</th><th>Endpoint / source</th><th>Class</th></tr>{source_rows}</table>
<p><small>Built from raw snapshots. Every value requires a claim_id, as_of, method and verifier sign-off before public publication.</small></p></body></html>"""
    out.write_text(html_doc, encoding="utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)
    folders = {"MORPHO": "08_MORPHO", "UNI": "09_UNI"}
    for name in ("MORPHO", "UNI"):
        files = sorted((args.root / folders[name]).glob(f"{name}_SNAPSHOT_*.json"))
        if not files:
            raise SystemExit(f"No snapshot for {name}")
        render(json.loads(files[-1].read_text()), args.out / f"{name}_Dashboard.html")
    print(f"built {args.out / 'MORPHO_Dashboard.html'} and {args.out / 'UNI_Dashboard.html'}")


if __name__ == "__main__":
    main()
