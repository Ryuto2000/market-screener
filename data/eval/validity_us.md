# Selection check US (2022-10-28 to 2026-12-11)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 1.18 | 3.68 | 1.25 | 1.63 | 1.96 | 41.9 | 73.6 |
| T: + trend template and RS > benchmark | 13387 | -0.38 | 1.83 | -0.15 | 0.16 | 0.34 | 36.7 | 78.7 |
| TF: + market filters, no trigger | 1374 | 0.88 | 5.49 | 1.46 | 2.71 | 3.25 | 35.8 | 79.2 |
| A: screener A (trigger + rules) | 194 | 3.46 | 13.81 | 6.08 | 8.58 | 9.48 | 46.4 | 71.0 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | 0.64 (1386) | 2.74 (6989) | 2.12 (7178) | 1.97 (7273) | -0.1 (7174) |
| T | -2.44 (421) | 2.15 (2852) | 1.02 (4005) | -0.17 (2825) | -2.0 (3284) |
| TF | None (0) | 2.35 (335) | 2.84 (698) | 8.45 (168) | -2.69 (173) |
| A | None (0) | 2.9 (59) | 10.47 (126) | 41.42 (5) | -8.24 (4) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 5.96 | 7/15 | None | -2.04 | 8.89 | 40.07 | -11.09 | 10.16 |
| T | 5.62 | 7/15 | None | -4.84 | 9.54 | 41.63 | -8.57 | 9.96 |
| TF | 4.68 | 8/15 | None | -4.26 | 7.93 | 34.73 | -3.62 | 7.58 |

Benchmark (SPY) by calendar year: 2021 0.9%, 2022 -19.9%, 2023 24.8%, 2024 24.0%, 2025 16.6%, 2026 2.1%; mean 60-session return from a random day 2.75%.
