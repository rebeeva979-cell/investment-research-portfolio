#!/usr/bin/env python3
"""Generate publication-grade dark-theme SVG charts for UNI, SKY and LYFT case pages.

Matches docs/assets/style.css palette (#0b1526, #6ee7c8 mint, #f5c56b amber, #f08a8a red).
All values come directly from verified primary snapshots (Archive RPC & SEC 10-Q).

    python3 scripts/build_case_charts.py
"""
from __future__ import annotations

from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "docs" / "assets"

SVG_HEAD = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" width="760" height="320" role="img" aria-label="{label}">
<style>
  .bg{{fill:#0b1526;stroke:#1e2f47;stroke-width:1}}
  .title{{fill:#eaf2f8;font:600 15px system-ui,-apple-system,sans-serif}}
  .sub{{fill:#8fa6bd;font:12px system-ui,-apple-system,sans-serif}}
  .lbl{{fill:#c8d8e8;font:12px ui-monospace,SFMono-Regular,monospace}}
  .val{{fill:#eaf2f8;font:600 12px ui-monospace,SFMono-Regular,monospace}}
  .grid{{stroke:#1a2940;stroke-width:1}}
  .mint{{fill:#6ee7c8}} .amber{{fill:#f5c56b}} .red{{fill:#f08a8a}} .blue{{fill:#7dd3fc}}
</style>
<rect class="bg" x="1" y="1" width="758" height="318" rx="10"/>
"""


def build_uni_svg() -> None:
    # Left: Archive RPC monthly burns (Sep 2.48M, Oct 1.16M, Nov 1.17M UNI)
    # Right: Stress scenarios Mcap / burn (Bull 20.4x, Base 43.3x, -30% 61.9x, -50% 86.6x)
    parts = [SVG_HEAD.format(label="UNI 90-day on-chain burns and volume stress scenarios")]
    parts.append('<text class="title" x="24" y="30">UNI: On-chain monthly burns (Archive RPC) &amp; volume stress multiples</text>')
    parts.append('<text class="sub" x="24" y="49">Source: Ethereum balanceOf(0xdead) deltas (31.08–30.11.2026) · Mcap $2.90B at $4.77</text>')

    # Left panel: 3 monthly bars
    parts.append('<text class="lbl" x="24" y="80">Monthly burn (M UNI)</text>')
    bars_l = [("Sep", 2.48, "mint"), ("Oct", 1.16, "blue"), ("Nov", 1.17, "blue")]
    base_y = 250
    max_h = 140
    for i, (m, v, cls) in enumerate(bars_l):
        x = 38 + i * 92
        h = v / 2.6 * max_h
        parts.append(f'<rect class="{cls}" x="{x}" y="{base_y - h:.1f}" width="54" height="{h:.1f}" rx="4"/>')
        parts.append(f'<text class="val" x="{x + 27}" y="{base_y - h - 8:.1f}" text-anchor="middle">{v:.2f}M</text>')
        parts.append(f'<text class="lbl" x="{x + 27}" y="{base_y + 18}" text-anchor="middle">{m}</text>')
    # Falsifier line at 0.85M UNI
    fy = base_y - (0.85 / 2.6 * max_h)
    parts.append(f'<line x1="24" y1="{fy:.1f}" x2="310" y2="{fy:.1f}" stroke="#f08a8a" stroke-dasharray="4 4" stroke-width="1.5"/>')
    parts.append(f'<text class="sub" x="312" y="{fy + 4:.1f}" fill="#f08a8a">0.85M</text>')

    # Divider
    parts.append('<line class="grid" x1="365" y1="68" x2="365" y2="285"/>')

    # Right panel: Horizontal bars for Mcap / burn scenarios
    parts.append('<text class="lbl" x="390" y="80">Mcap / annual burn under DEX volume stress</text>')
    scen = [
        ("Bull (Sep pace)", 20.4, "mint"),
        ("Base (Oct–Nov)", 43.3, "blue"),
        ("Stress −30% vol", 61.9, "amber"),
        ("Stress −50% vol", 86.6, "red"),
    ]
    for i, (name, xmult, cls) in enumerate(scen):
        y = 104 + i * 44
        w = xmult / 95 * 220
        parts.append(f'<text class="lbl" x="390" y="{y + 15}">{name}</text>')
        parts.append(f'<rect class="{cls}" x="515" y="{y}" width="{w:.1f}" height="22" rx="4"/>')
        parts.append(f'<text class="val" x="{515 + w + 8:.1f}" y="{y + 15}">{xmult:.1f}×</text>')
    parts.append('<text class="sub" x="24" y="300">Total 90d burn: 4,814,001 UNI (rpc.mevblocker.io) · Falsifier threshold: &lt;0.85M UNI/mo for 2 months</text>')
    parts.append("</svg>\n")
    (ASSETS / "uni_burn_scenarios.svg").write_text("".join(parts), encoding="utf-8")


def build_sky_svg() -> None:
    parts = [SVG_HEAD.format(label="SKY 90-day on-chain supply deflation and DSPauseProxy buyback accumulation")]
    parts.append('<text class="title" x="24" y="30">SKY: 90-day supply deflation &amp; DSPauseProxy buyback sink (Archive RPC)</text>')
    parts.append('<text class="sub" x="24" y="49">Source: Ethereum eth_call on 0x5607…9279 (31.08–30.11.2026) · 12.8× FDV/holdersRev, F/M 1.01</text>')

    # Left: DSPauseProxy balance across 4 dates
    parts.append('<text class="lbl" x="24" y="80">DSPauseProxy balance (M SKY)</text>')
    pts = [("31.08", 33.6, "blue"), ("01.10", 35.3, "blue"), ("31.10", 29.8, "blue"), ("30.11", 173.9, "mint")]
    base_y = 248
    max_h = 138
    for i, (dt, val, cls) in enumerate(pts):
        x = 34 + i * 78
        h = val / 185 * max_h
        parts.append(f'<rect class="{cls}" x="{x}" y="{base_y - h:.1f}" width="48" height="{h:.1f}" rx="4"/>')
        parts.append(f'<text class="val" x="{x + 24}" y="{base_y - h - 8:.1f}" text-anchor="middle">{val:.1f}M</text>')
        parts.append(f'<text class="lbl" x="{x + 24}" y="{base_y + 18}" text-anchor="middle">{dt}</text>')

    parts.append('<line class="grid" x1="365" y1="68" x2="365" y2="285"/>')

    # Right: Holder distribution stacked breakdown
    parts.append('<text class="lbl" x="390" y="80">Supply distribution (% of 23.44B SKY)</text>')
    dist = [
        ("Chief (governance)", 40.25, "mint"),
        ("LockstakeEngine*", 33.73, "blue"),
        ("MkrSky converter", 8.63, "amber"),
        ("Largest EOA", 1.62, "red"),
    ]
    for i, (name, pct, cls) in enumerate(dist):
        y = 104 + i * 44
        w = pct / 45 * 195
        parts.append(f'<text class="lbl" x="390" y="{y + 15}">{name}</text>')
        parts.append(f'<rect class="{cls}" x="530" y="{y}" width="{w:.1f}" height="22" rx="4"/>')
        parts.append(f'<text class="val" x="{530 + w + 8:.1f}" y="{y + 15}">{pct:.1f}%</text>')
    parts.append('<text class="sub" x="24" y="300">90d totalSupply delta: −18.0M SKY (deflationary) · *Watch flag: −2.35B SKY exited Lockstake in Nov</text>')
    parts.append("</svg>\n")
    (ASSETS / "sky_onchain_90d.svg").write_text("".join(parts), encoding="utf-8")


def build_lyft_svg() -> None:
    parts = [SVG_HEAD.format(label="LYFT 9M 2026 cash flow bridge from OCF to ultra-clean FCF")]
    parts.append('<text class="title" x="24" y="30">LYFT: 9M 2026 Cash Flow Bridge (SEC Form 10-Q, $M)</text>')
    parts.append('<text class="sub" x="24" y="49">OCF $986M → Reported FCF $902M (4.9× EV) → Clean $684M (6.5×) → Ultra-clean $562M (7.9×)</text>')

    items = [
        ("OCF", 986.0, "blue", "$986M"),
        ("− CapEx", -84.5, "red", "−$85M"),
        ("Rep. FCF", 901.6, "blue", "$902M"),
        ("− SBC", -217.3, "red", "−$217M"),
        ("Clean FCF", 684.3, "mint", "$684M"),
        ("− Insur.", -122.4, "amber", "−$122M"),
        ("Ultra-clean", 561.9, "mint", "$562M"),
    ]
    base_y = 250
    max_h = 155
    for i, (lbl, val, cls, txt) in enumerate(items):
        x = 30 + i * 101
        h = abs(val) / 1050 * max_h
        parts.append(f'<rect class="{cls}" x="{x}" y="{base_y - h:.1f}" width="66" height="{h:.1f}" rx="4"/>')
        parts.append(f'<text class="val" x="{x + 33}" y="{base_y - h - 8:.1f}" text-anchor="middle">{txt}</text>')
        parts.append(f'<text class="lbl" x="{x + 33}" y="{base_y + 18}" text-anchor="middle">{lbl}</text>')
    parts.append('<text class="sub" x="24" y="300">Source: Lyft Q3 2026 Form 10-Q (filed 06.11.2026) · 9M share buybacks: $450M · EV ≈ $5.89B</text>')
    parts.append("</svg>\n")
    (ASSETS / "lyft_fcf_bridge.svg").write_text("".join(parts), encoding="utf-8")


def main() -> None:
    build_uni_svg()
    build_sky_svg()
    build_lyft_svg()
    print("built uni_burn_scenarios.svg, sky_onchain_90d.svg, lyft_fcf_bridge.svg")


if __name__ == "__main__":
    main()
