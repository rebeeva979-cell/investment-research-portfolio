# Verification report — SNX (Synthetix SIP-423) — 2026-11-28

Version: `44e3166` (main) + `02_SNX/SNX_SAFE_VERIFICATION_2026-11-23.json`
Verifier: Antigravity (`dashboard-verifier`, гейты G01–G12)
**Verdict: PASS WITH NOTES** (инвестиционный вывод `defensive / avoid` полностью подтверждён первичными данными; есть 2 открытых замечания по полноте).

## Summary
- Checked: 10 claims
- Passed: 8
- Failed: 0
- Not verified / Open: 2 (receipt-contract deployment, историческая серия выручки)

## Findings

| ID | Gate | Claim | Expected (в отчёте) | Actual (проверено 27–28.11) | Status | Evidence |
|---|---|---|---|---|---|---|
| SNX-V1 | G05 | SNX `totalSupply()` (Eth RPC) | ~581.4M SNX | **581,404,223.56 SNX** | PASS | Ethereum RPC `0x18160ddd` |
| SNX-V2 | G05/G08 | Баланс SIP-423 Safe `0x3265…cf6d` | 236,464,356 SNX | **236,464,356.00 SNX** (40.67% supply) | PASS | Ethereum RPC `balanceOf` 28.11 |
| SNX-V3 | G08 | Исходящие переводы SNX из Safe | 0 (нет оттоков) | 0 (баланс ровно 236,464,356.00) | PASS | Ethereum RPC + Safe JSON |
| SNX-V4 | G07 | Конфигурация Safe | 3-of-5, modules=[], guard=0x0 | 3-of-5, modules=[], guard=0x0 | PASS | `SNX_SAFE_VERIFICATION_2026-11-23.json` |
| SNX-V5 | G05 | Протокольная выручка 1y | ~$32–33k | **$33k** (30d аннуал. $43k) | PASS | DefiLlama `FUNDAMENTALS_SNAPSHOT_2026-11-27.json` |
| SNX-V6 | G05 | TVL протокола | ~$0.86M | **$858k** | PASS | DefiLlama `/tvl/synthetix` |
| SNX-V7 | G04 | Разрыв к hurdle SIP-423 ($10M) | ~300× | $10M / $33k = **303×** | PASS | Пересчёт |
| SNX-V8 | G05 | Цена и капитализация | $0.145 / $84.6M (20.11) | **$0.1441 / $83.7M** (27.11) | PASS | CoinGecko |
| SNX-V9 | G10 | Публичная карточка `docs/index.html` | Исправлена опечатка `обещание custody` | Исправлено в `44e3166` | PASS | git log |
| SNX-V10 | G07 | Наличие trustless receipt-contract | Не найден | **NOT VERIFIED** (не найден) | OPEN | Safe не является trustless vesting |

## Open issues

| ID | Severity | Issue | Owner | Due |
|---|---|---|---|---|
| I1 | Medium | Отсутствует единый `SNX_CLAIMS_LEDGER.csv` в папке `02_SNX` (гейт G01) | Research | 2026-12-05 |
| I2 | Low | Цена в PDF/HTML отчёте зафиксирована на 19.11.2026 (допустимо, т.к. помечена датой среза) | Research | при следующем обновлении |

## Sign-off
Antigravity, 2026-11-28, scope: `02_SNX/` + Ethereum RPC + DefiLlama + CoinGecko. Инвестиционный статус `defensive / 0% новых покупок` подтверждён.
