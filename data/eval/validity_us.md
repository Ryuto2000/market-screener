# Selection check US (2022-11-15 to 2026-12-30)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 1.15 | 3.69 | 1.24 | 1.65 | 2.1 | 42.7 | 72.8 |
| T: + trend template and RS > benchmark | 13426 | -0.44 | 1.91 | -0.05 | 0.2 | 0.29 | 36.2 | 79.2 |
| TF: + market filters, no trigger | 1369 | 0.98 | 5.89 | 1.77 | 2.88 | 3.59 | 37.5 | 78.1 |
| A: screener A (trigger + rules) | 194 | 3.46 | 13.81 | 6.08 | 8.58 | 9.48 | 46.4 | 71.0 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | 0.62 (1013) | 2.7 (6842) | 2.18 (7277) | 1.91 (7290) | 0.09 (7578) |
| T | -1.94 (345) | 2.1 (2890) | 1.13 (3984) | -0.06 (2809) | -2.05 (3398) |
| TF | None (0) | 2.89 (326) | 3.02 (702) | 8.41 (168) | -3.08 (173) |
| A | None (0) | 2.9 (59) | 10.47 (126) | 41.42 (5) | -8.24 (4) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 6.14 | 8/15 | None | -1.04 | 8.67 | 40.82 | -10.82 | 10.02 |
| T | 6.15 | 8/15 | None | -3.57 | 9.81 | 39.79 | -7.73 | 10.08 |
| TF | 4.06 | 8/15 | None | -5.66 | 7.63 | 34.74 | -3.39 | 6.79 |

Benchmark (SPY) by calendar year: 2022 -19.9%, 2023 24.8%, 2024 24.0%, 2025 16.6%, 2026 5.9%; mean 60-session return from a random day 2.75%.
