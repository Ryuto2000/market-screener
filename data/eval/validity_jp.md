# Selection check JP (2022-11-21 to 2026-12-24)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 0.96 | 3.7 | 2.04 | 2.55 | 3.61 | 43.6 | 74.7 |
| T: + trend template and RS > benchmark | 16167 | -0.42 | 2.88 | 1.34 | 1.79 | 3.01 | 37.9 | 77.4 |
| TF: + market filters, no trigger | 12750 | 0.62 | 4.19 | 2.31 | 3.02 | 4.58 | 40.9 | 75.6 |
| A: screener A (trigger + rules) | 15749 | 1.42 | 4.77 | 3.32 | 4.03 | 6.02 | 45.4 | 71.5 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | -0.98 (905) | 3.3 (6528) | -1.06 (6826) | 7.93 (7253) | 0.64 (8488) |
| T | -2.63 (478) | 2.19 (3847) | -2.46 (3459) | 8.34 (4038) | -0.79 (4345) |
| TF | -1.43 (369) | 3.53 (3226) | -2.04 (2873) | 10.31 (3246) | 0.02 (3036) |
| A | -0.46 (404) | 3.93 (4357) | -1.44 (3448) | 11.51 (4471) | 0.01 (3069) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 1.21 | 24/50 | 0.94 | 1.18 | -0.69 | 3.88 | -0.47 | 1.07 |
| T | 1.62 | 38/50 | 2.18 | 1.98 | 0.56 | 2.7 | 0.66 | 1.5 |
| TF | 0.39 | 28/50 | 1.33 | 0.68 | 0.11 | 0.68 | -0.27 | 0.21 |

## A by trigger

| trigger | n | r60 | close | noearn |
|---|---|---|---|---|
| a_breakout | 2602 | 4.25 | 3.76 | 5.47 |
| b_near_high | 8663 | 4.83 | 3.96 | 5.97 |
| c_pullback | 4484 | 4.96 | 4.3 | 6.43 |

Benchmark (1306.T) by calendar year: 2021 0.8%, 2022 -7.0%, 2023 26.9%, 2024 17.4%, 2025 23.8%, 2026 12.7%; mean 60-session return from a random day 5.48%.
