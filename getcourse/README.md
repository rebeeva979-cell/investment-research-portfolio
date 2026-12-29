# GetCourse — Investment Research (FY2025)

**Status:** completed provisional investment case; public-ready after final personal review.  
**Version:** 1.1 · **Research cut-off:** 28 December 2026  
**Currency:** RUB unless stated otherwise.

## Executive conclusion

GetCourse is a high-margin, scaled education-software platform, but the 2025 standalone accounts of ООО «Система Геткурс» are distorted by a very large line item: **RUB 4.700bn of “non-repayable contributions to the property of a subsidiary”**. Reported EBIT remained positive at RUB 2.006bn, while the company reported a RUB 2.431bn net loss. The loss therefore should not be read as an operating collapse. However, the recipient, legal form, corresponding accounting entry and cash reconciliation are not fully established from accessible public documents.

A normalized FCFF DCF produces an **enterprise-value (EV) indication** of approximately:

| Scenario | EV, RUB bn | Main assumptions |
|---|---:|---|
| Bear | 4.0 | Flat revenue, 28% EBIT margin, 24% WACC, 30% reinvestment of NOPAT |
| Base | 7.2 | 5% annual growth, 31% EBIT margin, 21% WACC, 20% reinvestment |
| Bull | 11.4 | 8% annual growth, 33% EBIT margin, 18% WACC, 15% reinvestment |

These are **scenario outputs, not a transaction price or equity value**. Net debt, debt-like liabilities, excess cash, recoverability of loans/financial investments, non-operating assets, minority interests and group perimeter are not sufficiently reconciled to calculate equity value reliably. The model is deliberately explicit about assumptions and must not be presented as a precise valuation.

## Investment view

**Business quality:** attractive operating economics on the reported standalone P&L: RUB 6.291bn revenue, RUB 2.877bn gross profit and RUB 2.006bn operating profit in 2025. Revenue fell 1.8% year over year; gross profit fell 9.6%; operating profit fell 6.1%. Gross margin was about 45.7%, EBIT margin about 31.9%.

**Financial quality:** lower than the headline operating margin suggests. Large non-operating / intra-group entries, a major increase in short-term liabilities, and incomplete cash-flow reconciliation create material uncertainty. The standalone accounts are not a substitute for consolidated group accounts.

**Preliminary stance:** *watchlist / valuation-sensitive; not a high-conviction buy conclusion*. At the base EV of RUB 7.2bn, the implied multiple of 2025 reported EBIT is about 3.6x, but this comparison is not a clean EV/EBIT multiple because the EV model uses normalized cash flow while reported EBIT and balance-sheet bridge remain standalone and incomplete. Do not compare the scenario EV to equity value without the bridge.

## Research files

- [`research_report.md`](research_report.md) — full investment case, risks, corporate structure, evidence grading and conclusion.
- [`data/financials_2025.csv`](data/financials_2025.csv) — standalone company financial data and reconciliation flags.
- [`data/ownership_map.csv`](data/ownership_map.csv) — ownership map and confidence notes.
- [`data/source_register.csv`](data/source_register.csv) — source register with URLs and reliability notes.
- [`model/dcf_scenarios.csv`](model/dcf_scenarios.csv) — annual FCFF schedule by scenario.
- [`model/dcf_model.py`](model/dcf_model.py) — reproducible DCF calculations (Python standard library only).

## Scope and limitations

This research uses publicly accessible financial-statement extracts and company/legal-entity records. The full signed explanatory notes and a consolidated group report were not available for verification in this research session. Missing source documents are recorded as limitations, not silently replaced with assumptions.

The financial year used is 2025. The current ownership information visible in company databases is time-sensitive; historic ownership changes are separately described. Legal-entity jurisdiction is not equivalent to an individual's citizenship, tax residence, or the geography of customers.

## Reproduction

Run:

```bash
python model/dcf_model.py
```

The model writes `model/dcf_scenarios.csv` relative to the repository root.

## Live portfolio page

- Bilingual summary & interactive FCFF DCF calculator: [`../docs/getcourse.html`](../docs/getcourse.html)
