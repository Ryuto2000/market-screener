# Selection check US (2022-11-02 to 2026-12-17)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 1.21 | 3.74 | 1.37 | 1.76 | 2.11 | 43.2 | 73.0 |
| T: + trend template and RS > benchmark | 13377 | -0.45 | 1.86 | -0.04 | 0.31 | 0.4 | 36.7 | 79.0 |
| TF: + market filters, no trigger | 1375 | 0.85 | 5.59 | 1.6 | 2.76 | 3.56 | 35.8 | 79.1 |
| A: screener A (trigger + rules) | 194 | 3.46 | 13.81 | 6.08 | 8.58 | 9.48 | 46.4 | 71.0 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | 1.16 (1270) | 2.78 (6983) | 2.24 (7158) | 2.03 (7269) | 0.14 (7320) |
| T | -2.45 (401) | 2.2 (2907) | 1.1 (3954) | 0.24 (2822) | -1.89 (3293) |
| TF | None (0) | 3.5 (333) | 2.47 (701) | 8.06 (168) | -2.62 (173) |
| A | None (0) | 2.9 (59) | 10.47 (126) | 41.42 (5) | -8.24 (4) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 5.74 | 7/15 | None | -1.72 | 8.45 | 39.62 | -11.74 | 10.03 |
| T | 5.69 | 7/15 | None | -4.31 | 9.42 | 40.7 | -8.2 | 10.17 |
| TF | 4.3 | 9/15 | None | -6.46 | 8.36 | 35.02 | -3.09 | 7.85 |

Benchmark (SPY) by calendar year: 2021 4.4%, 2022 -19.9%, 2023 24.8%, 2024 24.0%, 2025 16.6%, 2026 6.5%; mean 60-session return from a random day 2.74%.
