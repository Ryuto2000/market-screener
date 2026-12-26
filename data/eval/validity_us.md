# Selection check US (2022-11-08 to 2026-12-23)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 1.19 | 3.66 | 1.36 | 1.77 | 2.12 | 43.6 | 72.7 |
| T: + trend template and RS > benchmark | 13427 | -0.43 | 1.98 | -0.13 | 0.11 | 0.39 | 36.6 | 78.3 |
| TF: + market filters, no trigger | 1371 | 0.93 | 5.85 | 1.57 | 2.57 | 3.51 | 36.5 | 79.8 |
| A: screener A (trigger + rules) | 194 | 3.46 | 13.81 | 6.08 | 8.58 | 9.48 | 46.4 | 71.0 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | 0.47 (1166) | 2.75 (6925) | 2.26 (7231) | 1.95 (7300) | 0.38 (7378) |
| T | -2.43 (381) | 1.71 (2892) | 0.81 (3979) | 0.21 (2845) | -1.92 (3330) |
| TF | None (0) | 2.58 (328) | 2.56 (702) | 8.51 (168) | -3.16 (173) |
| A | None (0) | 2.9 (59) | 10.47 (126) | 41.42 (5) | -8.24 (4) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 5.89 | 8/15 | None | -1.61 | 8.63 | 39.64 | -12.28 | 9.89 |
| T | 6.21 | 7/15 | None | -3.18 | 9.69 | 39.93 | -7.15 | 10.14 |
| TF | 4.82 | 7/15 | None | -5.16 | 8.59 | 34.01 | -3.1 | 7.36 |

Benchmark (SPY) by calendar year: 2021 -0.5%, 2022 -19.9%, 2023 24.8%, 2024 24.0%, 2025 16.6%, 2026 8.4%; mean 60-session return from a random day 2.75%.
