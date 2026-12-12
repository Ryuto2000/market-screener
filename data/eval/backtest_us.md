# Backtest US: signals that pass the current rules (screener/rules.py)

- market: us, signals from 2022-10-26 to 2026-12-10, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 252

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 252 | 0.4% | 0.5% | 57% | -6.6% | 7.6% |
| 10d | 252 | 1.0% | 0.7% | 54% | -8.3% | 10.1% |
| 20d | 252 | 2.6% | 2.3% | 60% | -11.1% | 18.2% |
| 40d | 252 | 7.1% | 4.7% | 63% | -15.0% | 25.0% |
| 60d | 252 | 10.4% | 5.6% | 62% | -18.8% | 38.6% |

First within 60 sessions: -8% stop 118, +16% 95, neither 39. Median MFE 17.6%, median MAE -8.0%, MAE p10 -27.8%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 252 | 45% | 18.0% | -6.1% | 4.82% | 2.45 | 32.0/14.0 | 69% |
| close stop | 252 | 46% | 23.5% | -7.5% | 6.65% | 2.62 | 39.0/17.0 | 71% |

Add-on: intraday: added in 47%, add lot mean 1.70% of the initial position; close: added in 51%, add lot mean 2.52% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2023 | 69 | 43% | 3.56% | 0.1% |
| 2024 | 154 | 49% | 6.25% | 3.9% |
| 2025 | 10 (small) | 30% | 6.28% | -2.8% |
| 2026 | 19 (small) | 26% | -2.99% | 4.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| uptrend | 252 | 45% | 4.82% | 2.6% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 252 | 45% | 4.82% | 2.6% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 90-99 | 252 | 45% | 4.82% | 2.6% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..-1% | 7 (small) | 43% | 1.56% | 0.1% |
| -1..+1% | 239 | 45% | 4.75% | 2.5% |
| +1..+2% | 4 (small) | 75% | 17.58% | 14.6% |
| >=+2% | 2 (small) | 50% | -1.18% | -0.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 22 | 41% | -2.33% | 1.0% |
| -2..0% | 105 | 49% | 7.29% | 2.1% |
| 0..+2% | 99 | 43% | 3.18% | 2.5% |
| +2..+4% | 14 (small) | 29% | 7.98% | 3.3% |
| >=+4% | 12 (small) | 58% | 6.19% | 9.6% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 7 (small) | 57% | 12.79% | -1.2% |
| 45-60% | 51 | 35% | -1.07% | -0.2% |
| 60-75% | 127 | 44% | 5.20% | 4.2% |
| >=75% | 67 | 54% | 7.74% | 2.1% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 180 | 45% | 5.00% | 4.36% | +0.64% | 44% |
| plus:accumulation | 154 | 47% | 4.10% | 5.95% | -1.86% | 45% |
| flags:overheat | 138 | 39% | 4.33% | 5.41% | -1.08% | 51% |
| flags:macd_divergence | 104 | 55% | 7.32% | 3.06% | +4.26% | 38% |
| plus:power_gap | 81 | 40% | 0.97% | 6.64% | -5.67% | 49% |
| flags:deep_base | 72 | 49% | 6.05% | 4.32% | +1.73% | 53% |
| flags:stop_inside_noise | 53 | 40% | 3.13% | 5.27% | -2.14% | 62% |
| flags:heavy_selling_day | 13 (small) | 38% | 0.05% | 5.08% | -5.03% | 46% |
| plus:tight_base | 10 (small) | 30% | -0.72% | 5.05% | -5.77% | 60% |
| flags:volume_spike_5x | 5 (small) | 60% | 0.48% | 4.91% | -4.42% | 60% |
| flags:macd_fading | 4 (small) | 25% | -1.39% | 4.92% | -6.31% | 50% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 252 | 45% / 46% | 4.82% | 6.65% | 2.6% | 3.9% / 8.6% / 15.7% / -3.6% |
| (b) within 3% of the 3-month high, next open | 678 | 39% / 41% | 2.08% | 2.29% | 0.2% | 6.3% / 0.9% / 1.0% / 0.5% |
| (b) same, buy-stop above the high within 5 sessions | 421 | 38% / 40% | 2.23% | 2.77% | 0.6% | 5.9% / 1.3% / 5.3% / 1.5% |
| (c) pullback re-entry, next open | 293 | 45% / 45% | 3.46% | 3.49% | 1.8% | 5.8% / 2.5% / 4.9% / -6.8% |


# Backtest US: all breakout signals (before the market rules)


Signals: 2708

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2704 | 0.1% | 0.1% | 51% | -5.1% | 5.1% |
| 10d | 2695 | 0.4% | 0.2% | 52% | -6.8% | 7.7% |
| 20d | 2690 | 1.0% | 0.5% | 54% | -9.3% | 11.2% |
| 40d | 2632 | 2.1% | 1.0% | 54% | -12.8% | 16.7% |
| 60d | 2615 | 3.9% | 1.9% | 57% | -15.9% | 22.4% |

First within 60 sessions: -8% stop 1326, +16% 595, neither 787. Median MFE 9.9%, median MAE -8.2%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2708 | 40% | 12.0% | -6.1% | 1.14% | 1.31 | 37.0/17.0 | 75% |
| close stop | 2708 | 41% | 13.9% | -7.0% | 1.58% | 1.38 | 45.0/23.0 | 76% |

Add-on: intraday: added in 34%, add lot mean 0.52% of the initial position; close: added in 37%, add lot mean 0.59% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 71 | 25% | -3.76% | -0.9% |
| 2023 | 588 | 44% | 2.53% | 0.6% |
| 2024 | 911 | 45% | 2.38% | 2.0% |
| 2025 | 544 | 38% | 1.58% | 1.0% |
| 2026 | 594 | 31% | -1.95% | -0.1% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 75 | 32% | -0.41% | 1.3% |
| mixed | 614 | 36% | 0.34% | 0.3% |
| uptrend | 2019 | 41% | 1.44% | 1.2% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 925 | 41% | 1.53% | 0.9% |
| >=5 | 1783 | 39% | 0.94% | 1.0% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 504 | 42% | 0.54% | 0.3% |
| 80-89 | 802 | 38% | 0.72% | 0.6% |
| 90-99 | 981 | 41% | 2.53% | 1.9% |
| <70 | 421 | 39% | -0.60% | 0.4% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 26 | 42% | 0.21% | 3.6% |
| -2..-1% | 106 | 27% | -2.39% | -0.6% |
| -1..+1% | 2492 | 40% | 1.30% | 1.0% |
| +1..+2% | 78 | 44% | 1.44% | 1.4% |
| >=+2% | 6 (small) | 33% | -1.23% | 3.4% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 123 | 40% | 2.12% | 1.7% |
| -2..0% | 1121 | 41% | 1.48% | 0.9% |
| 0..+2% | 1328 | 40% | 0.71% | 0.7% |
| +2..+4% | 90 | 31% | 0.55% | 3.2% |
| >=+4% | 46 | 33% | 3.80% | 2.4% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 317 | 42% | 1.94% | 0.7% |
| 45-60% | 763 | 39% | 1.61% | 0.6% |
| 60-75% | 1163 | 39% | 0.45% | 1.4% |
| >=75% | 465 | 43% | 1.54% | 0.7% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1932 | 40% | 0.90% | 1.74% | -0.85% | 49% |
| plus:accumulation | 1217 | 40% | 1.34% | 0.98% | +0.36% | 48% |
| flags:macd_divergence | 1212 | 41% | 1.26% | 1.04% | +0.21% | 51% |
| flags:overheat | 563 | 38% | 1.65% | 1.00% | +0.65% | 54% |
| plus:power_gap | 513 | 38% | 2.08% | 0.92% | +1.17% | 51% |
| flags:deep_base | 299 | 41% | 3.95% | 0.79% | +3.16% | 58% |
| flags:stop_inside_noise | 244 | 34% | 1.96% | 1.06% | +0.91% | 67% |
| plus:tight_base | 210 | 40% | 0.54% | 1.19% | -0.65% | 47% |
| flags:heavy_selling_day | 122 | 40% | 0.84% | 1.15% | -0.31% | 52% |
| flags:macd_fading | 51 | 61% | 9.01% | 0.99% | +8.02% | 29% |
| flags:volume_spike_5x | 42 | 62% | 7.21% | 1.04% | +6.17% | 43% |
| flags:distribution | 22 | 32% | -2.09% | 1.17% | -3.25% | 64% |
