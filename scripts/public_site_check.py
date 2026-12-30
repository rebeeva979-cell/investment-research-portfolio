#!/usr/bin/env python3
"""
Full public-site verification gate for Investment Research Portfolio.
Checks:
1. All 16 HTML pages in docs/ + both CV PDFs + .nojekyll exist and have non-empty <title>
2. Zero broken local href/src links across all 16 HTML pages
3. FRESHNESS_REGISTER.csv schema completeness and SLA reporting
4. Zero private/sensitive leaks (06_PORTFOLIO_CAREER, IPS-KRIPTO, utm_source=chatgpt.com)
5. Runs all phase unit test suites if present
"""

import csv
import datetime as dt
import pathlib
import re
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

EXPECTED_PAGES = [
    "index.html",
    "ethfi.html",
    "hype.html",
    "uni.html",
    "sky.html",
    "lyft.html",
    "zntl.html",
    "zntl-report.html",
    "zntl-dashboard.html",
    "gpro.html",
    "ant.html",
    "aapl.html",
    "onchain-sql.html",
    "morpho.html",
    "ltc.html",
    "snx.html",
    "screen.html",
    "dex-landscape.html",
    "dex-cex-memo.html",
    "stablecoins.html",
    "vc-intelligence.html",
    "services.html",
    "method.html",
    "cv.html",
    "research.html",
    "getcourse.html",
    "zrx.html",
    "tenbagger.html",
    "tenbagger-screener.html",
    "financial-modeling.html",
    "ai-evaluation.html",
    "buybacks-top100.html",
    "avail-research.html",
    "avail-onchain.html",
    "egld-research.html",
    "egld-scenarios.html",
]

REQUIRED_ASSETS = [
    ".nojekyll",
    "assets/Marina_Rebeeva_CV.pdf",
    "assets/Marina_Rebeeva_CV_RU.pdf",
    "assets/ethfi_metrics.csv",
]

FORBIDDEN_PATTERNS = [
    "06_PORTFOLIO_CAREER",
    "IPS-KRIPTO",
    "utm_source=chatgpt.com",
    "<<<<<<<",
    ">>>>>>>",
]

FRESHNESS_COLS = [
    "claim_id",
    "case_page",
    "metric",
    "value",
    "unit",
    "source_url",
    "as_of",
    "retrieved_at",
    "method",
    "freshness_sla_days",
    "status",
]


def main() -> int:
    errors: list[str] = []
    warnings: list[str] = []

    # 1. Required pages and assets
    for p in EXPECTED_PAGES:
        fp = DOCS / p
        if not fp.exists():
            errors.append(f"Missing page: docs/{p}")
            continue
        text = fp.read_text(encoding="utf-8", errors="replace")
        if not re.search(r"<title>.+?</title>", text, re.S | re.I):
            errors.append(f"Missing <title> in docs/{p}")

        # 2. Check local links (href/src)
        for attr, target in re.findall(r'(href|src)="([^"]+)"', text):
            if target.startswith(("http://", "https://", "mailto:", "#", "javascript:", "data:")):
                continue
            clean = target.split("#", 1)[0].split("?", 1)[0]
            if not clean or "'" in clean or "${" in clean:
                continue
            resolved = (DOCS / clean).resolve()
            if not resolved.exists():
                errors.append(f"Broken local {attr} in docs/{p}: {target}")

        # 4. Forbidden private leaks
        for pat in FORBIDDEN_PATTERNS:
            if pat in text:
                errors.append(f"Forbidden pattern '{pat}' found in docs/{p}")

    for a in REQUIRED_ASSETS:
        if not (DOCS / a).exists():
            errors.append(f"Missing asset: docs/{a}")

    # Also check README.md for forbidden patterns
    readme = ROOT / "README.md"
    if readme.exists():
        rtext = readme.read_text(encoding="utf-8", errors="replace")
        for pat in FORBIDDEN_PATTERNS:
            if pat in rtext:
                errors.append(f"Forbidden pattern '{pat}' found in README.md")

    # 3. Validate FRESHNESS_REGISTER.csv
    reg_path = ROOT / "FRESHNESS_REGISTER.csv"
    if not reg_path.exists():
        errors.append("Missing FRESHNESS_REGISTER.csv")
    else:
        today = dt.date.today()
        with reg_path.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != FRESHNESS_COLS:
                errors.append(f"FRESHNESS_REGISTER.csv columns mismatch: {reader.fieldnames}")
            rows = list(reader)
            if len(rows) < 15:
                errors.append(f"FRESHNESS_REGISTER.csv has too few rows: {len(rows)}")
            stale_count = 0
            for r in rows:
                for col in FRESHNESS_COLS:
                    if not (r.get(col) or "").strip():
                        errors.append(f"Empty {col} in FRESHNESS_REGISTER.csv row {r.get('claim_id')}")
                try:
                    as_of = dt.date.fromisoformat(r["as_of"])
                    sla = int(r["freshness_sla_days"])
                    age = (today - as_of).days
                    if r.get("status") != "POINT_IN_TIME" and age > sla:
                        stale_count += 1
                        warnings.append(f"STALE ({age}d > {sla}d SLA): {r['claim_id']} ({r['case_page']})")
                except Exception as e:
                    errors.append(f"Invalid date/SLA in {r.get('claim_id')}: {e}")

    # 5. Run phase unit tests if present
    test_scripts = [
        ROOT / "12_DEX_LANDSCAPE" / "test_dex_landscape.py",
        ROOT / "04_ETHFI" / "test_ethfi_valuation.py",
        ROOT / "13_STABLECOINS_PAYMENTS" / "test_stablecoins.py",
        ROOT / "15_VC_INTELLIGENCE" / "test_vc_intelligence.py",
        ROOT / "getcourse" / "test_getcourse_dcf.py",
        ROOT / "zrx" / "test_zrx_scenarios.py",
        ROOT / "22_ZRX_RESEARCH_2026-12-25" / "tests" / "test_package.py",
    ]
    tests_run = 0
    for ts in test_scripts:
        if ts.exists():
            res = subprocess.run([sys.executable, str(ts)], capture_output=True, text=True)
            tests_run += 1
            if res.returncode != 0:
                errors.append(f"Unit test failed ({ts.name}): {res.stderr.strip() or res.stdout.strip()}")

    if warnings:
        print(f"FRESHNESS WARNINGS ({len(warnings)}):")
        for w in warnings:
            print("  -", w)

    if errors:
        print(f"FAIL ({len(errors)} errors):", file=sys.stderr)
        for e in errors:
            print("  -", e, file=sys.stderr)
        return 1

    print(
        f"OK: {len(EXPECTED_PAGES)} pages verified, zero broken links, zero private leaks, "
        f"FRESHNESS_REGISTER.csv valid ({len(rows)} claims), {tests_run} test suites passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
