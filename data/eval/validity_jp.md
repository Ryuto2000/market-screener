# Selection check JP (2022-11-14 to 2026-12-17)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 0.99 | 3.41 | 1.89 | 2.34 | 3.43 | 43.2 | 74.7 |
| T: + trend template and RS > benchmark | 16143 | -0.46 | 2.91 | 1.34 | 1.74 | 3.01 | 37.3 | 77.9 |
| TF: + market filters, no trigger | 12744 | 0.6 | 4.13 | 2.1 | 2.87 | 4.37 | 40.5 | 76.4 |
| A: screener A (trigger + rules) | 15734 | 1.44 | 4.81 | 3.3 | 4.0 | 5.98 | 45.0 | 71.7 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | -0.35 (1018) | 3.09 (6503) | -1.27 (6857) | 7.67 (7315) | 0.38 (8307) |
| T | -3.16 (511) | 2.46 (3888) | -2.57 (3488) | 8.39 (3994) | -1.05 (4262) |
| TF | -1.94 (404) | 3.54 (3236) | -2.37 (2864) | 10.19 (3286) | -0.24 (2954) |
| A | -0.2 (440) | 3.93 (4359) | -1.45 (3453) | 11.49 (4475) | -0.18 (3007) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 1.27 | 24/50 | 0.32 | 1.43 | -0.46 | 3.65 | -0.39 | 1.39 |
| T | 1.59 | 37/50 | 2.95 | 1.69 | 0.7 | 2.59 | 0.8 | 1.49 |
| TF | 0.58 | 32/50 | 1.76 | 0.68 | 0.55 | 0.87 | -0.13 | 0.35 |

## A by trigger

| trigger | n | r60 | close | noearn |
|---|---|---|---|---|
| a_breakout | 2602 | 4.38 | 3.73 | 5.42 |
| b_near_high | 8644 | 4.88 | 3.94 | 5.95 |
| c_pullback | 4488 | 4.95 | 4.25 | 6.36 |

Benchmark (1306.T) by calendar year: 2021 2.7%, 2022 -7.0%, 2023 26.9%, 2024 17.4%, 2025 23.8%, 2026 10.8%; mean 60-session return from a random day 5.49%.
