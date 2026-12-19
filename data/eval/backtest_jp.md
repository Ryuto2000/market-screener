# Backtest JP: signals that pass the current rules (screener/rules.py)

- market: jp, signals from 2022-11-14 to 2026-12-15, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 2602

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2596 | 0.0% | -0.2% | 47% | -5.3% | 5.5% |
| 10d | 2591 | 0.3% | 0.1% | 51% | -7.1% | 7.8% |
| 20d | 2577 | 1.2% | 0.7% | 53% | -9.1% | 11.9% |
| 40d | 2519 | 2.8% | 2.1% | 58% | -11.9% | 18.1% |
| 60d | 2480 | 4.4% | 3.1% | 58% | -14.6% | 23.8% |

First within 60 sessions: -8% stop 1199, +16% 728, neither 675. Median MFE 11.6%, median MAE -7.6%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2602 | 43% | 15.5% | -6.2% | 3.05% | 1.86 | 40.0/16.0 | 69% |
| close stop | 2602 | 43% | 17.7% | -7.0% | 3.73% | 1.94 | 46.0/21.0 | 70% |

Add-on: intraday: added in 39%, add lot mean 1.56% of the initial position; close: added in 40%, add lot mean 2.01% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 48 | 27% | -2.35% | -2.7% |
| 2023 | 740 | 44% | 3.11% | 1.1% |
| 2024 | 580 | 36% | -0.04% | 1.1% |
| 2025 | 711 | 53% | 8.63% | 1.9% |
| 2026 | 523 | 36% | -0.70% | 0.7% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 36 | 42% | 3.33% | 0.2% |
| mixed | 521 | 40% | 1.86% | 1.9% |
| uptrend | 2045 | 43% | 3.35% | 1.0% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1047 | 42% | 2.31% | 1.3% |
| >=5 | 1555 | 43% | 3.54% | 1.1% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 736 | 44% | 3.45% | 1.3% |
| 80-89 | 693 | 43% | 3.51% | 1.7% |
| 90-99 | 149 | 38% | 2.05% | 0.2% |
| <70 | 1024 | 42% | 2.60% | 0.9% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 71 | 39% | 2.82% | 0.9% |
| -2..-1% | 127 | 39% | 2.34% | 0.1% |
| -1..+1% | 2180 | 43% | 3.00% | 1.2% |
| +1..+2% | 203 | 44% | 4.36% | 2.6% |
| >=+2% | 21 | 52% | 0.68% | -2.1% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 92 | 38% | 0.47% | 1.3% |
| -2..0% | 967 | 44% | 3.81% | 1.8% |
| 0..+2% | 1411 | 42% | 2.69% | 0.8% |
| +2..+4% | 96 | 42% | 3.35% | 0.4% |
| >=+4% | 36 | 44% | 2.64% | 1.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 288 | 45% | 4.00% | 2.4% |
| 45-60% | 717 | 39% | 2.88% | 1.3% |
| 60-75% | 1099 | 42% | 1.97% | 0.7% |
| >=75% | 498 | 48% | 5.12% | 1.6% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1956 | 43% | 3.45% | 1.84% | +1.60% | 45% |
| flags:macd_divergence | 1271 | 43% | 3.78% | 2.35% | +1.44% | 45% |
| plus:accumulation | 1250 | 44% | 3.18% | 2.93% | +0.25% | 46% |
| plus:power_gap | 453 | 41% | 2.93% | 3.07% | -0.14% | 47% |
| plus:tight_base | 247 | 42% | 3.03% | 3.05% | -0.02% | 45% |
| flags:heavy_selling_day | 120 | 44% | 2.20% | 3.09% | -0.89% | 39% |
| flags:volume_spike_5x | 90 | 43% | 4.56% | 2.99% | +1.56% | 48% |
| flags:macd_fading | 26 | 23% | -1.29% | 3.09% | -4.38% | 65% |
| flags:distribution | 14 (small) | 43% | 2.83% | 3.05% | -0.22% | 43% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2022 / 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 2602 | 43% / 43% | 3.05% | 3.73% | 1.2% | -2.3% / 3.8% / -0.7% / 10.6% / -0.1% |
| (b) within 3% of the 3-month high, next open | 8644 | 44% / 45% | 3.25% | 3.94% | 1.3% | 0.3% / 4.0% / -1.4% / 11.6% / -0.4% |
| (b) same, buy-stop above the high within 5 sessions | 4974 | 42% / 43% | 3.11% | 3.83% | 1.2% | -2.3% / 2.9% / -1.3% / 12.3% / -0.2% |
| (c) pullback re-entry, next open | 4488 | 46% / 47% | 3.53% | 4.25% | 1.8% | -0.5% / 3.8% / -2.0% / 11.7% / 0.2% |


# Backtest JP: all breakout signals (before the market rules)


Signals: 4396

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 4389 | -0.1% | -0.3% | 46% | -7.3% | 6.9% |
| 10d | 4383 | 0.3% | -0.2% | 49% | -9.4% | 9.5% |
| 20d | 4363 | 0.8% | 0.1% | 50% | -13.6% | 14.2% |
| 40d | 4289 | 2.2% | 1.0% | 53% | -17.0% | 21.4% |
| 60d | 4221 | 3.9% | 1.8% | 54% | -20.1% | 29.2% |

First within 60 sessions: -8% stop 2336, +16% 1252, neither 808. Median MFE 13.0%, median MAE -9.6%, MAE p10 -28.8%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4396 | 39% | 15.6% | -6.5% | 2.07% | 1.52 | 32.0/11.0 | 72% |
| close stop | 4396 | 40% | 18.9% | -7.7% | 2.91% | 1.63 | 37.0/14.0 | 72% |

Add-on: intraday: added in 37%, add lot mean 1.20% of the initial position; close: added in 40%, add lot mean 1.74% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 92 | 21% | -3.43% | -2.6% |
| 2023 | 1137 | 40% | 2.24% | 0.4% |
| 2024 | 934 | 33% | -0.63% | 0.2% |
| 2025 | 1122 | 49% | 7.54% | 2.2% |
| 2026 | 1111 | 33% | -0.90% | 0.4% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 58 | 43% | 3.15% | 2.6% |
| mixed | 844 | 39% | 1.19% | 1.0% |
| uptrend | 3494 | 39% | 2.27% | 0.7% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1740 | 39% | 1.82% | 0.9% |
| >=5 | 2656 | 39% | 2.24% | 0.7% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 906 | 43% | 3.11% | 1.3% |
| 80-89 | 1134 | 41% | 2.76% | 1.6% |
| 90-99 | 1221 | 32% | 0.39% | -0.4% |
| <70 | 1135 | 41% | 2.36% | 0.7% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 109 | 36% | 2.26% | -0.2% |
| -2..-1% | 227 | 36% | 1.07% | -0.8% |
| -1..+1% | 3678 | 39% | 2.00% | 0.7% |
| +1..+2% | 332 | 43% | 3.61% | 2.1% |
| >=+2% | 49 | 49% | 1.49% | 2.5% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 248 | 38% | 0.79% | -0.7% |
| -2..0% | 1530 | 40% | 2.77% | 1.7% |
| 0..+2% | 2242 | 39% | 1.99% | 0.7% |
| +2..+4% | 236 | 33% | 0.84% | -1.1% |
| >=+4% | 140 | 31% | 0.07% | -2.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 463 | 42% | 2.81% | 2.8% |
| 45-60% | 1252 | 35% | 1.05% | -0.1% |
| 60-75% | 1763 | 40% | 2.14% | 0.8% |
| >=75% | 918 | 41% | 2.95% | 0.9% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3253 | 39% | 2.27% | 1.52% | +0.75% | 52% |
| plus:accumulation | 2504 | 39% | 2.21% | 1.89% | +0.31% | 54% |
| flags:macd_divergence | 1837 | 39% | 2.74% | 1.59% | +1.15% | 52% |
| flags:overheat | 1585 | 34% | 0.41% | 3.01% | -2.60% | 64% |
| plus:power_gap | 1176 | 36% | 1.54% | 2.27% | -0.72% | 58% |
| flags:deep_base | 869 | 29% | -0.23% | 2.64% | -2.87% | 70% |
| flags:stop_inside_noise | 852 | 28% | -0.36% | 2.66% | -3.02% | 71% |
| plus:tight_base | 260 | 42% | 2.79% | 2.03% | +0.77% | 44% |
| flags:volume_spike_5x | 259 | 35% | 0.82% | 2.15% | -1.33% | 59% |
| flags:heavy_selling_day | 191 | 39% | 1.49% | 2.10% | -0.60% | 50% |
| flags:macd_fading | 75 | 36% | 3.15% | 2.05% | +1.10% | 57% |
| flags:distribution | 17 (small) | 41% | 1.44% | 2.07% | -0.63% | 53% |
