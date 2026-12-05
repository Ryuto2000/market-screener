# Backtest JP: signals that pass the current rules (screener/rules.py)

- market: jp, signals from 2022-10-28 to 2026-12-02, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 2614

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2610 | 0.0% | -0.2% | 47% | -5.3% | 5.5% |
| 10d | 2603 | 0.3% | 0.1% | 51% | -7.1% | 7.8% |
| 20d | 2578 | 1.2% | 0.6% | 53% | -9.2% | 11.9% |
| 40d | 2523 | 2.7% | 2.0% | 57% | -11.8% | 17.8% |
| 60d | 2496 | 4.3% | 2.9% | 58% | -14.5% | 23.6% |

First within 60 sessions: -8% stop 1212, +16% 728, neither 674. Median MFE 11.5%, median MAE -7.7%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2614 | 43% | 15.4% | -6.2% | 3.08% | 1.87 | 40.0/16.0 | 69% |
| close stop | 2614 | 44% | 17.6% | -7.0% | 3.77% | 1.96 | 46.0/21.0 | 70% |

Add-on: intraday: added in 39%, add lot mean 1.60% of the initial position; close: added in 40%, add lot mean 2.05% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 74 | 27% | -2.77% | -1.9% |
| 2023 | 740 | 44% | 3.11% | 1.1% |
| 2024 | 580 | 36% | -0.04% | 1.1% |
| 2025 | 711 | 53% | 8.64% | 1.9% |
| 2026 | 509 | 38% | -0.31% | 0.6% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 40 | 38% | 2.32% | 0.3% |
| mixed | 532 | 42% | 2.07% | 1.8% |
| uptrend | 2042 | 43% | 3.36% | 1.0% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1058 | 42% | 2.26% | 1.2% |
| >=5 | 1556 | 43% | 3.64% | 1.1% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 740 | 45% | 3.53% | 1.3% |
| 80-89 | 696 | 43% | 3.48% | 1.6% |
| 90-99 | 152 | 39% | 2.15% | 0.1% |
| <70 | 1026 | 42% | 2.63% | 0.9% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 69 | 43% | 3.36% | 0.9% |
| -2..-1% | 123 | 38% | 2.48% | 0.1% |
| -1..+1% | 2193 | 43% | 3.02% | 1.1% |
| +1..+2% | 205 | 44% | 4.38% | 2.5% |
| >=+2% | 24 | 46% | -0.44% | -2.7% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 93 | 38% | 0.44% | 1.1% |
| -2..0% | 970 | 44% | 3.86% | 1.8% |
| 0..+2% | 1421 | 42% | 2.71% | 0.8% |
| +2..+4% | 96 | 42% | 3.30% | 0.6% |
| >=+4% | 34 | 47% | 3.02% | 1.6% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 280 | 49% | 4.66% | 2.4% |
| 45-60% | 741 | 39% | 2.70% | 1.2% |
| 60-75% | 1097 | 42% | 1.99% | 0.7% |
| >=75% | 496 | 48% | 5.17% | 1.6% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1969 | 44% | 3.45% | 1.96% | +1.49% | 46% |
| flags:macd_divergence | 1280 | 43% | 3.79% | 2.40% | +1.40% | 46% |
| plus:accumulation | 1253 | 44% | 3.20% | 2.97% | +0.23% | 46% |
| plus:power_gap | 461 | 41% | 2.83% | 3.14% | -0.30% | 48% |
| plus:tight_base | 246 | 42% | 3.06% | 3.08% | -0.02% | 45% |
| flags:heavy_selling_day | 122 | 43% | 2.03% | 3.13% | -1.10% | 39% |
| flags:volume_spike_5x | 94 | 44% | 4.25% | 3.04% | +1.22% | 48% |
| flags:macd_fading | 27 | 26% | -1.18% | 3.13% | -4.30% | 67% |
| flags:distribution | 14 (small) | 50% | 3.28% | 3.08% | +0.20% | 36% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2022 / 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 2614 | 43% / 44% | 3.08% | 3.77% | 1.2% | -3.0% / 3.8% / -0.7% / 10.6% / 0.4% |
| (b) within 3% of the 3-month high, next open | 8652 | 44% / 45% | 3.30% | 4.01% | 1.3% | -0.4% / 4.0% / -1.4% / 11.6% / 0.1% |
| (b) same, buy-stop above the high within 5 sessions | 4975 | 43% / 44% | 3.16% | 3.89% | 1.2% | -2.9% / 2.9% / -1.3% / 12.3% / 0.2% |
| (c) pullback re-entry, next open | 4501 | 47% / 47% | 3.56% | 4.29% | 1.8% | -0.9% / 3.8% / -2.0% / 11.7% / 0.7% |


# Backtest JP: all breakout signals (before the market rules)


Signals: 4409

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 4404 | -0.1% | -0.3% | 46% | -7.3% | 6.9% |
| 10d | 4396 | 0.3% | -0.1% | 49% | -9.4% | 9.5% |
| 20d | 4366 | 0.8% | 0.1% | 50% | -13.6% | 14.2% |
| 40d | 4284 | 2.2% | 0.9% | 53% | -16.8% | 21.3% |
| 60d | 4230 | 3.8% | 1.7% | 54% | -20.1% | 28.9% |

First within 60 sessions: -8% stop 2347, +16% 1254, neither 808. Median MFE 13.0%, median MAE -9.7%, MAE p10 -28.7%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4409 | 39% | 15.5% | -6.5% | 2.10% | 1.53 | 32.0/11.0 | 72% |
| close stop | 4409 | 40% | 18.8% | -7.7% | 2.92% | 1.63 | 37.0/14.0 | 72% |

Add-on: intraday: added in 37%, add lot mean 1.22% of the initial position; close: added in 40%, add lot mean 1.75% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 125 | 25% | -3.09% | -1.6% |
| 2023 | 1137 | 40% | 2.24% | 0.4% |
| 2024 | 934 | 33% | -0.63% | 0.2% |
| 2025 | 1122 | 49% | 7.54% | 2.2% |
| 2026 | 1091 | 34% | -0.73% | 0.4% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 62 | 40% | 2.51% | 2.6% |
| mixed | 858 | 40% | 1.33% | 1.0% |
| uptrend | 3489 | 39% | 2.28% | 0.7% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1758 | 39% | 1.79% | 0.9% |
| >=5 | 2651 | 40% | 2.30% | 0.7% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 911 | 43% | 3.17% | 1.3% |
| 80-89 | 1136 | 40% | 2.75% | 1.6% |
| 90-99 | 1225 | 33% | 0.42% | -0.4% |
| <70 | 1137 | 42% | 2.39% | 0.7% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 107 | 38% | 2.59% | -0.2% |
| -2..-1% | 223 | 35% | 1.12% | -0.8% |
| -1..+1% | 3692 | 39% | 2.02% | 0.8% |
| +1..+2% | 333 | 43% | 3.61% | 2.1% |
| >=+2% | 53 | 47% | 0.96% | 2.1% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 250 | 38% | 0.79% | -0.5% |
| -2..0% | 1535 | 40% | 2.81% | 1.7% |
| 0..+2% | 2251 | 40% | 2.00% | 0.7% |
| +2..+4% | 235 | 34% | 0.92% | -1.0% |
| >=+4% | 138 | 31% | 0.13% | -2.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 450 | 44% | 3.21% | 2.8% |
| 45-60% | 1284 | 35% | 0.99% | -0.0% |
| 60-75% | 1759 | 40% | 2.16% | 0.8% |
| >=75% | 916 | 41% | 2.98% | 0.9% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3271 | 40% | 2.27% | 1.61% | +0.65% | 52% |
| plus:accumulation | 2509 | 39% | 2.21% | 1.95% | +0.27% | 54% |
| flags:macd_divergence | 1848 | 39% | 2.74% | 1.63% | +1.10% | 52% |
| flags:overheat | 1587 | 34% | 0.42% | 3.04% | -2.62% | 64% |
| plus:power_gap | 1184 | 36% | 1.49% | 2.32% | -0.82% | 59% |
| flags:deep_base | 867 | 29% | -0.21% | 2.66% | -2.87% | 70% |
| flags:stop_inside_noise | 851 | 28% | -0.34% | 2.68% | -3.02% | 71% |
| flags:volume_spike_5x | 265 | 35% | 0.69% | 2.19% | -1.49% | 59% |
| plus:tight_base | 259 | 42% | 2.82% | 2.05% | +0.77% | 44% |
| flags:heavy_selling_day | 194 | 38% | 1.35% | 2.13% | -0.79% | 49% |
| flags:macd_fading | 76 | 38% | 3.24% | 2.08% | +1.17% | 57% |
| flags:distribution | 16 (small) | 50% | 2.43% | 2.10% | +0.34% | 44% |
