# Selection check JP (2022-11-09 to 2026-12-14)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 0.87 | 3.54 | 1.96 | 2.51 | 3.59 | 43.4 | 74.5 |
| T: + trend template and RS > benchmark | 16140 | -0.39 | 2.87 | 1.55 | 1.91 | 3.16 | 37.9 | 77.3 |
| TF: + market filters, no trigger | 12770 | 0.59 | 4.14 | 2.32 | 2.97 | 4.59 | 41.2 | 75.8 |
| A: screener A (trigger + rules) | 15744 | 1.43 | 4.83 | 3.35 | 4.06 | 6.07 | 45.5 | 71.4 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | 0.31 (1113) | 3.09 (6600) | -1.13 (6897) | 7.93 (7254) | 0.59 (8136) |
| T | -2.44 (550) | 2.52 (3810) | -2.5 (3507) | 8.65 (4038) | -0.87 (4235) |
| TF | -1.94 (434) | 3.64 (3222) | -2.01 (2893) | 10.07 (3274) | -0.03 (2947) |
| A | -0.25 (480) | 3.93 (4359) | -1.45 (3453) | 11.5 (4475) | 0.15 (2977) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 1.28 | 26/50 | -0.41 | 1.35 | -0.56 | 3.86 | -0.31 | 1.3 |
| T | 1.51 | 39/50 | 2.16 | 1.69 | 0.58 | 2.44 | 0.83 | 1.53 |
| TF | 0.48 | 32/50 | 1.85 | 0.59 | 0.12 | 0.88 | -0.1 | 0.35 |

## A by trigger

| trigger | n | r60 | close | noearn |
|---|---|---|---|---|
| a_breakout | 2609 | 4.32 | 3.78 | 5.47 |
| b_near_high | 8646 | 4.93 | 4.01 | 6.05 |
| c_pullback | 4489 | 4.93 | 4.31 | 6.44 |

Benchmark (1306.T) by calendar year: 2021 0.6%, 2022 -7.0%, 2023 26.9%, 2024 17.4%, 2025 23.8%, 2026 9.0%; mean 60-session return from a random day 5.49%.
