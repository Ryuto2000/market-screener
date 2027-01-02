# Backtest JP: signals that pass the current rules (screener/rules.py)

- market: jp, signals from 2022-11-25 to 2026-12-25, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 2592

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2589 | 0.0% | -0.2% | 47% | -5.4% | 5.4% |
| 10d | 2587 | 0.3% | 0.1% | 51% | -7.1% | 7.8% |
| 20d | 2573 | 1.2% | 0.6% | 53% | -9.1% | 11.9% |
| 40d | 2515 | 2.9% | 2.1% | 58% | -11.9% | 17.9% |
| 60d | 2482 | 4.2% | 3.0% | 58% | -15.0% | 23.6% |

First within 60 sessions: -8% stop 1191, +16% 724, neither 677. Median MFE 11.7%, median MAE -7.6%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2592 | 43% | 15.5% | -6.1% | 3.09% | 1.88 | 40.0/16.0 | 69% |
| close stop | 2592 | 44% | 17.7% | -7.0% | 3.77% | 1.96 | 46.0/21.0 | 70% |

Add-on: intraday: added in 39%, add lot mean 1.58% of the initial position; close: added in 40%, add lot mean 2.02% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 35 | 20% | -4.31% | -2.8% |
| 2023 | 739 | 44% | 3.11% | 1.1% |
| 2024 | 579 | 36% | -0.04% | 1.1% |
| 2025 | 711 | 53% | 8.62% | 1.9% |
| 2026 | 528 | 36% | -0.48% | 0.6% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 35 | 43% | 3.52% | 0.1% |
| mixed | 518 | 41% | 2.06% | 1.8% |
| uptrend | 2039 | 43% | 3.34% | 1.0% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1033 | 42% | 2.32% | 1.3% |
| >=5 | 1559 | 43% | 3.59% | 1.1% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 738 | 44% | 3.51% | 1.3% |
| 80-89 | 686 | 43% | 3.54% | 1.6% |
| 90-99 | 149 | 38% | 2.14% | 0.1% |
| <70 | 1019 | 42% | 2.62% | 0.9% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 71 | 42% | 3.11% | 0.9% |
| -2..-1% | 127 | 39% | 2.52% | 0.1% |
| -1..+1% | 2172 | 43% | 3.02% | 1.2% |
| +1..+2% | 201 | 44% | 4.40% | 2.5% |
| >=+2% | 21 | 52% | 0.74% | -2.1% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 92 | 38% | 0.52% | 1.2% |
| -2..0% | 959 | 44% | 3.91% | 1.8% |
| 0..+2% | 1407 | 42% | 2.68% | 0.8% |
| +2..+4% | 98 | 42% | 3.42% | 0.5% |
| >=+4% | 36 | 44% | 2.74% | 1.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 290 | 47% | 4.32% | 2.1% |
| 45-60% | 721 | 39% | 2.84% | 1.2% |
| 60-75% | 1084 | 41% | 1.97% | 0.6% |
| >=75% | 497 | 48% | 5.17% | 1.8% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1948 | 43% | 3.47% | 1.92% | +1.55% | 45% |
| flags:macd_divergence | 1268 | 43% | 3.82% | 2.38% | +1.44% | 45% |
| plus:accumulation | 1249 | 44% | 3.19% | 2.99% | +0.20% | 46% |
| plus:power_gap | 450 | 41% | 3.09% | 3.09% | +0.01% | 47% |
| plus:tight_base | 246 | 42% | 3.12% | 3.08% | +0.03% | 44% |
| flags:heavy_selling_day | 121 | 44% | 2.35% | 3.12% | -0.78% | 39% |
| flags:volume_spike_5x | 90 | 43% | 4.56% | 3.03% | +1.53% | 48% |
| flags:macd_fading | 27 | 22% | -1.39% | 3.13% | -4.52% | 67% |
| flags:distribution | 14 (small) | 43% | 2.62% | 3.09% | -0.47% | 43% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2022 / 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 2592 | 43% / 44% | 3.09% | 3.77% | 1.2% | -5.4% / 3.8% / -0.7% / 10.6% / 0.1% |
| (b) within 3% of the 3-month high, next open | 8665 | 44% / 45% | 3.29% | 3.99% | 1.3% | -0.5% / 4.0% / -1.4% / 11.6% / -0.0% |
| (b) same, buy-stop above the high within 5 sessions | 4945 | 43% / 44% | 3.20% | 3.92% | 1.2% | -4.2% / 2.9% / -1.3% / 12.4% / 0.1% |
| (c) pullback re-entry, next open | 4490 | 47% / 48% | 3.61% | 4.34% | 1.8% | -0.0% / 3.8% / -2.0% / 11.8% / 0.6% |


# Backtest JP: all breakout signals (before the market rules)


Signals: 4377

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 4372 | -0.1% | -0.3% | 46% | -7.3% | 6.9% |
| 10d | 4366 | 0.3% | -0.1% | 49% | -9.4% | 9.6% |
| 20d | 4346 | 0.8% | 0.1% | 50% | -13.6% | 14.2% |
| 40d | 4278 | 2.3% | 1.1% | 54% | -17.0% | 21.4% |
| 60d | 4221 | 3.7% | 1.7% | 54% | -20.6% | 29.1% |

First within 60 sessions: -8% stop 2318, +16% 1249, neither 810. Median MFE 13.1%, median MAE -9.6%, MAE p10 -28.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4377 | 39% | 15.6% | -6.5% | 2.12% | 1.53 | 32.0/11.0 | 72% |
| close stop | 4377 | 40% | 18.9% | -7.7% | 2.99% | 1.65 | 37.0/14.0 | 72% |

Add-on: intraday: added in 37%, add lot mean 1.22% of the initial position; close: added in 40%, add lot mean 1.76% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 65 | 15% | -4.80% | -4.0% |
| 2023 | 1136 | 40% | 2.24% | 0.4% |
| 2024 | 933 | 33% | -0.63% | 0.2% |
| 2025 | 1122 | 49% | 7.53% | 2.2% |
| 2026 | 1121 | 34% | -0.72% | 0.4% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 57 | 44% | 3.26% | 2.6% |
| mixed | 837 | 39% | 1.38% | 0.9% |
| uptrend | 3483 | 39% | 2.28% | 0.7% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1713 | 39% | 1.90% | 0.9% |
| >=5 | 2664 | 39% | 2.27% | 0.7% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 908 | 43% | 3.17% | 1.3% |
| 80-89 | 1124 | 41% | 2.79% | 1.6% |
| 90-99 | 1215 | 33% | 0.50% | -0.4% |
| <70 | 1130 | 41% | 2.37% | 0.7% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 109 | 38% | 2.45% | -0.2% |
| -2..-1% | 227 | 36% | 1.16% | -0.8% |
| -1..+1% | 3661 | 39% | 2.04% | 0.7% |
| +1..+2% | 330 | 43% | 3.77% | 2.1% |
| >=+2% | 49 | 49% | 1.51% | 2.5% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 247 | 38% | 0.84% | -0.7% |
| -2..0% | 1520 | 40% | 2.87% | 1.7% |
| 0..+2% | 2232 | 39% | 2.01% | 0.7% |
| +2..+4% | 238 | 34% | 0.93% | -1.0% |
| >=+4% | 140 | 31% | 0.10% | -2.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 466 | 43% | 3.09% | 2.6% |
| 45-60% | 1260 | 35% | 1.05% | -0.1% |
| 60-75% | 1733 | 40% | 2.19% | 0.8% |
| >=75% | 918 | 41% | 2.98% | 1.1% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3239 | 40% | 2.32% | 1.58% | +0.74% | 52% |
| plus:accumulation | 2494 | 39% | 2.26% | 1.95% | +0.31% | 54% |
| flags:macd_divergence | 1835 | 39% | 2.77% | 1.66% | +1.11% | 52% |
| flags:overheat | 1575 | 34% | 0.48% | 3.04% | -2.56% | 63% |
| plus:power_gap | 1170 | 36% | 1.66% | 2.29% | -0.63% | 58% |
| flags:deep_base | 865 | 29% | -0.15% | 2.68% | -2.83% | 70% |
| flags:stop_inside_noise | 848 | 28% | -0.26% | 2.70% | -2.96% | 70% |
| plus:tight_base | 259 | 42% | 2.88% | 2.08% | +0.80% | 44% |
| flags:volume_spike_5x | 257 | 35% | 0.86% | 2.20% | -1.34% | 60% |
| flags:heavy_selling_day | 192 | 39% | 1.59% | 2.15% | -0.56% | 49% |
| flags:macd_fading | 74 | 35% | 3.21% | 2.10% | +1.10% | 58% |
| flags:distribution | 18 (small) | 44% | 2.41% | 2.12% | +0.28% | 50% |
