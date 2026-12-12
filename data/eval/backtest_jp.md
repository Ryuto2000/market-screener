# Backtest JP: signals that pass the current rules (screener/rules.py)

- market: jp, signals from 2022-11-07 to 2026-12-10, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 2611

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2606 | -0.0% | -0.2% | 47% | -5.4% | 5.5% |
| 10d | 2599 | 0.3% | 0.1% | 51% | -7.1% | 7.8% |
| 20d | 2577 | 1.2% | 0.6% | 53% | -9.2% | 11.9% |
| 40d | 2524 | 2.7% | 2.0% | 57% | -11.9% | 17.9% |
| 60d | 2488 | 4.3% | 3.0% | 58% | -14.5% | 23.6% |

First within 60 sessions: -8% stop 1209, +16% 728, neither 674. Median MFE 11.5%, median MAE -7.7%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2611 | 43% | 15.4% | -6.2% | 3.04% | 1.86 | 40.0/16.0 | 69% |
| close stop | 2611 | 44% | 17.6% | -7.0% | 3.72% | 1.94 | 46.0/21.0 | 70% |

Add-on: intraday: added in 39%, add lot mean 1.58% of the initial position; close: added in 40%, add lot mean 2.02% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 63 | 24% | -3.04% | -2.6% |
| 2023 | 740 | 44% | 3.11% | 1.1% |
| 2024 | 580 | 36% | -0.04% | 1.1% |
| 2025 | 711 | 53% | 8.64% | 1.9% |
| 2026 | 517 | 37% | -0.56% | 0.7% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 36 | 42% | 3.33% | 0.2% |
| mixed | 532 | 41% | 1.81% | 1.9% |
| uptrend | 2043 | 43% | 3.36% | 1.0% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1055 | 42% | 2.26% | 1.2% |
| >=5 | 1556 | 43% | 3.57% | 1.2% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 738 | 44% | 3.46% | 1.3% |
| 80-89 | 697 | 43% | 3.41% | 1.6% |
| 90-99 | 150 | 39% | 2.17% | 0.2% |
| <70 | 1026 | 42% | 2.61% | 0.9% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 71 | 45% | 2.90% | 0.9% |
| -2..-1% | 124 | 40% | 2.47% | 0.1% |
| -1..+1% | 2190 | 43% | 2.98% | 1.2% |
| +1..+2% | 202 | 44% | 4.45% | 2.6% |
| >=+2% | 24 | 46% | -0.47% | -2.3% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 94 | 37% | 0.28% | 1.1% |
| -2..0% | 970 | 45% | 3.84% | 1.8% |
| 0..+2% | 1417 | 42% | 2.66% | 0.8% |
| +2..+4% | 96 | 42% | 3.31% | 0.6% |
| >=+4% | 34 | 44% | 2.89% | 1.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 282 | 49% | 4.33% | 2.6% |
| 45-60% | 735 | 39% | 2.69% | 1.2% |
| 60-75% | 1097 | 42% | 1.99% | 0.7% |
| >=75% | 497 | 48% | 5.15% | 1.6% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1965 | 43% | 3.44% | 1.83% | +1.61% | 45% |
| flags:macd_divergence | 1276 | 43% | 3.78% | 2.33% | +1.46% | 45% |
| plus:accumulation | 1255 | 44% | 3.16% | 2.93% | +0.23% | 46% |
| plus:power_gap | 462 | 41% | 2.81% | 3.09% | -0.28% | 48% |
| plus:tight_base | 247 | 43% | 3.07% | 3.04% | +0.03% | 45% |
| flags:heavy_selling_day | 122 | 43% | 2.08% | 3.09% | -1.00% | 39% |
| flags:volume_spike_5x | 93 | 43% | 4.34% | 2.99% | +1.34% | 47% |
| flags:macd_fading | 26 | 23% | -1.30% | 3.08% | -4.39% | 65% |
| flags:distribution | 14 (small) | 50% | 2.97% | 3.04% | -0.07% | 43% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2022 / 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 2611 | 43% / 44% | 3.04% | 3.72% | 1.2% | -3.2% / 3.8% / -0.7% / 10.6% / 0.1% |
| (b) within 3% of the 3-month high, next open | 8643 | 44% / 45% | 3.27% | 3.96% | 1.3% | -0.0% / 4.0% / -1.4% / 11.6% / -0.2% |
| (b) same, buy-stop above the high within 5 sessions | 4968 | 42% / 43% | 3.11% | 3.83% | 1.2% | -3.0% / 2.9% / -1.3% / 12.3% / -0.1% |
| (c) pullback re-entry, next open | 4484 | 46% / 47% | 3.54% | 4.26% | 1.8% | -1.0% / 3.8% / -2.0% / 11.7% / 0.4% |


# Backtest JP: all breakout signals (before the market rules)


Signals: 4409

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 4403 | -0.1% | -0.3% | 46% | -7.3% | 6.9% |
| 10d | 4391 | 0.3% | -0.1% | 49% | -9.4% | 9.5% |
| 20d | 4364 | 0.8% | 0.1% | 50% | -13.6% | 14.2% |
| 40d | 4292 | 2.2% | 1.0% | 53% | -16.9% | 21.3% |
| 60d | 4229 | 3.8% | 1.7% | 54% | -20.1% | 29.1% |

First within 60 sessions: -8% stop 2344, +16% 1253, neither 812. Median MFE 13.0%, median MAE -9.6%, MAE p10 -28.7%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4409 | 39% | 15.5% | -6.5% | 2.07% | 1.52 | 32.0/11.0 | 72% |
| close stop | 4409 | 40% | 18.8% | -7.7% | 2.89% | 1.63 | 37.0/14.0 | 73% |

Add-on: intraday: added in 37%, add lot mean 1.21% of the initial position; close: added in 40%, add lot mean 1.73% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 112 | 22% | -3.33% | -2.0% |
| 2023 | 1137 | 40% | 2.24% | 0.4% |
| 2024 | 934 | 33% | -0.63% | 0.2% |
| 2025 | 1122 | 49% | 7.54% | 2.2% |
| 2026 | 1104 | 34% | -0.85% | 0.5% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 58 | 43% | 3.15% | 2.6% |
| mixed | 861 | 39% | 1.14% | 1.0% |
| uptrend | 3490 | 39% | 2.28% | 0.7% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1753 | 39% | 1.79% | 0.9% |
| >=5 | 2656 | 39% | 2.25% | 0.7% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 909 | 43% | 3.12% | 1.3% |
| 80-89 | 1136 | 41% | 2.73% | 1.6% |
| 90-99 | 1227 | 32% | 0.39% | -0.3% |
| <70 | 1137 | 42% | 2.38% | 0.7% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 109 | 39% | 2.31% | -0.2% |
| -2..-1% | 224 | 36% | 1.12% | -0.8% |
| -1..+1% | 3691 | 39% | 2.00% | 0.8% |
| +1..+2% | 331 | 43% | 3.62% | 2.1% |
| >=+2% | 53 | 47% | 0.94% | 2.2% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 251 | 38% | 0.73% | -0.5% |
| -2..0% | 1535 | 40% | 2.79% | 1.7% |
| 0..+2% | 2249 | 39% | 1.97% | 0.7% |
| +2..+4% | 236 | 33% | 0.84% | -1.0% |
| >=+4% | 138 | 30% | 0.10% | -2.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 456 | 44% | 2.97% | 3.0% |
| 45-60% | 1277 | 35% | 0.97% | -0.1% |
| 60-75% | 1759 | 40% | 2.16% | 0.8% |
| >=75% | 917 | 41% | 2.96% | 0.9% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3268 | 39% | 2.26% | 1.52% | +0.73% | 52% |
| plus:accumulation | 2513 | 39% | 2.19% | 1.90% | +0.28% | 54% |
| flags:macd_divergence | 1845 | 39% | 2.73% | 1.59% | +1.14% | 52% |
| flags:overheat | 1590 | 34% | 0.41% | 3.00% | -2.60% | 63% |
| plus:power_gap | 1186 | 36% | 1.49% | 2.28% | -0.78% | 59% |
| flags:deep_base | 871 | 29% | -0.25% | 2.64% | -2.89% | 70% |
| flags:stop_inside_noise | 853 | 28% | -0.36% | 2.65% | -3.01% | 70% |
| flags:volume_spike_5x | 263 | 35% | 0.77% | 2.15% | -1.38% | 59% |
| plus:tight_base | 260 | 42% | 2.83% | 2.02% | +0.81% | 44% |
| flags:heavy_selling_day | 193 | 39% | 1.39% | 2.10% | -0.71% | 50% |
| flags:macd_fading | 75 | 36% | 3.15% | 2.05% | +1.10% | 57% |
| flags:distribution | 17 (small) | 47% | 1.63% | 2.07% | -0.44% | 47% |
