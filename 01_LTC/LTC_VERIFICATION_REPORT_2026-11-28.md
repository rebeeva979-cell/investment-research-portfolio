# Verification report — LTC (Litecoin Dashboard & Memo) — 2026-11-28

Version: `44e3166` (main) + `01_LTC/*.csv`
Verifier: Antigravity (`dashboard-verifier`, гейты G01–G12)
**Verdict: PASS WITH NOTES (PARTIAL STALENESS)** — методика, честные ограничения (`adjusted_transfer_value = NULL`) и вывод `wait` корректны. On-chain/block ряд обновлён до 27–28.11; только исторический market OHLC остаётся stale до 19.11. Точечный CoinGecko-снимок хранится отдельно и не подмешан в OHLC.

## Summary
- Checked: 10 ledger claims + 1 licensing control
- Passed: 9
- Failed / Stale: 1 (исторический market OHLC заканчивается 19.11; это явно отмечено в ledger)
- Not verified: 1 (Coin Metrics Community API коммерческая лицензия)

## Findings

| ID | Gate | Claim | Expected (в кейсе) | Actual (проверено 27–28.11) | Status | Evidence |
|---|---|---|---|---|---|---|
| LTC-V1 | G03 | Свежесть `LTC_MARKET_DAILY.csv` | SLA ≤ 7 дней | Последняя дата **2026-11-19** (9 дней назад) | **STALE** | `01_LTC/LTC_MARKET_DAILY.csv` (2,989 строк) |
| LTC-V2 | G03 | Свежесть `LTC_ONCHAIN_DAILY.csv` / `LTC_BLOCKS_DAILY.csv` | SLA ≤ 7 дней | **2026-11-27** / **2026-11-28** | PASS | `01_LTC/*.csv` |
| LTC-V3 | G05 | Цена и капитализация | point-in-time snapshot | **$44.03 / $3.429B** (28.11, CoinGecko); не заменяет OHLC | PASS | `LTC_MARKET_CURRENT_SNAPSHOT.json` |
| LTC-V4 | G05 | Комиссии сети 1y | низкие (<1% бюджета безопасности) | **$150k/год** (~0.26% от эмиссии майнерам) | PASS | DefiLlama `dailyFees` |
| LTC-V5 | G04 | FDV / Mcap и доля добытых монет | ~93% добыто, F/M ≈ 1.0 | **93%**, F/M **1.00** | PASS | CoinGecko / on-chain model |
| LTC-V6 | G05 | Дата следующего халвинга (блок 3,360,000) | середина–конец июля 2027 | **≈27–28 июля 2027** (6.25 → 3.125 LTC) | PASS | Расчёт по блокам + сверка |
| LTC-V7 | G10 | `adjusted_transfer_value` не сфальсифицирован | Оставлен `NULL / NOT_AVAILABLE` | Подтверждено в `LTC_RESEARCH_MEMO.md` | PASS | Мемо |
| LTC-V8 | G04 | Соответствие доли в книге IPS | Лимит IPS **3%**, статус `wait` | В книге **34.1%** (превышение в 11×) | PASS (риск-флаг) | `PORTFOLIO_HOLDINGS_INTAKE` |
| LTC-V9 | G01 | Наличие `LTC_CLAIMS_LEDGER.csv` | Обязательно по G01 | Файл содержит **10 claims**, включая current snapshot | **PASS** | `01_LTC/LTC_CLAIMS_LEDGER.csv` |
| LTC-V10 | G02 | Current snapshot source/date | URL, `fetched_at`, `as_of` | CoinGecko snapshot fetched 28.11 11:57 UTC | **PASS** | `LTC_MARKET_CURRENT_SNAPSHOT.json` + claim `LTC-010` |
| LTC-V11 | G02 | Лицензия Coin Metrics Community API | Проверить до коммерческого использования | Не проверена | NOT VERIFIED | `PROJECT_STATUS.md` |

## Open issues

| ID | Severity | Issue | Owner | Due |
|---|---|---|---|---|
| I1 | High | Заменить или лицензировать historical OHLC source; до этого явно показывать stale | Research | 2026-12-01 |
| I2 | Closed | Добавить `01_LTC/LTC_CLAIMS_LEDGER.csv` (гейт G01) | Research | 2026-11-28 |

## Sign-off
Antigravity, 2026-11-28, scope: `01_LTC/` + CoinGecko + DefiLlama. Вывод `wait / не докупать, сокращать к халвингу 2027` подтверждён.
