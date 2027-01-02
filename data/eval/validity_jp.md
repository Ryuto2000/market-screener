# Selection check JP (2022-11-25 to 2026-12-29)

Returns in % of the entry, mean per trade. close = current exit rules with the stop checked on the close; noearn = the same without the earnings exit; r20/r60 = plain holding returns.

| group | n | r20 | r60 | intraday | close | noearn | win% (close) | top10% share |
|---|---|---|---|---|---|---|---|---|
| L: liquid, any day | 30000 | 1.01 | 3.54 | 2.09 | 2.64 | 3.73 | 44.3 | 74.1 |
| T: + trend template and RS > benchmark | 16187 | -0.39 | 2.78 | 1.4 | 1.82 | 3.13 | 38.3 | 77.2 |
| TF: + market filters, no trigger | 12782 | 0.64 | 4.08 | 2.32 | 2.96 | 4.53 | 41.6 | 75.4 |
| A: screener A (trigger + rules) | 15747 | 1.43 | 4.75 | 3.35 | 4.05 | 6.05 | 45.7 | 71.4 |

## close (current rules) by entry year

| group | 2022 | 2023 | 2024 | 2025 | 2026 |
|---|---|---|---|---|---|
| L | -0.35 (843) | 3.06 (6489) | -1.01 (6847) | 8.21 (7259) | 0.82 (8562) |
| T | -2.89 (455) | 2.29 (3857) | -2.46 (3477) | 8.42 (4016) | -0.75 (4382) |
| TF | -1.76 (353) | 3.51 (3231) | -1.98 (2914) | 9.9 (3251) | 0.22 (3033) |
| A | -0.8 (370) | 3.93 (4356) | -1.44 (3448) | 11.5 (4471) | 0.17 (3102) |

## A minus each group, same entry month (removes market timing)

| vs | close: all | months above | 2022 | 2023 | 2024 | 2025 | 2026 | r60: all |
|---|---|---|---|---|---|---|---|---|
| L | 1.09 | 22/50 | 0.01 | 1.52 | -0.82 | 3.37 | -0.55 | 1.18 |
| T | 1.58 | 41/50 | 2.16 | 1.83 | 0.54 | 2.67 | 0.76 | 1.52 |
| TF | 0.55 | 32/50 | 1.21 | 0.69 | 0.09 | 1.23 | -0.2 | 0.27 |

## A by trigger

| trigger | n | r60 | close | noearn |
|---|---|---|---|---|
| a_breakout | 2592 | 4.21 | 3.77 | 5.49 |
| b_near_high | 8665 | 4.81 | 3.99 | 6.0 |
| c_pullback | 4490 | 4.96 | 4.34 | 6.47 |

Benchmark (1306.T) by calendar year: 2021 0.0%, 2022 -7.0%, 2023 26.9%, 2024 17.4%, 2025 23.8%, 2026 14.9%; mean 60-session return from a random day 5.47%.
