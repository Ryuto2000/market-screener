# Backtest US: signals that pass the current rules (screener/rules.py)

- market: us, signals from 2022-11-15 to 2026-12-18, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 194

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 194 | 0.8% | 0.5% | 57% | -6.2% | 7.7% |
| 10d | 194 | 1.5% | 0.9% | 56% | -7.8% | 10.7% |
| 20d | 194 | 3.5% | 2.7% | 62% | -9.6% | 21.5% |
| 40d | 194 | 9.8% | 6.5% | 68% | -10.6% | 30.2% |
| 60d | 194 | 13.8% | 8.1% | 66% | -16.6% | 43.8% |

First within 60 sessions: -8% stop 83, +16% 78, neither 33. Median MFE 18.3%, median MAE -6.9%, MAE p10 -23.4%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 194 | 47% | 19.4% | -5.9% | 6.08% | 2.96 | 32.0/14.0 | 70% |
| close stop | 194 | 46% | 26.8% | -7.1% | 8.58% | 3.24 | 40.0/17.5 | 71% |

Add-on: intraday: added in 47%, add lot mean 2.24% of the initial position; close: added in 52%, add lot mean 3.35% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2023 | 59 | 41% | 2.82% | 0.4% |
| 2024 | 126 | 51% | 7.36% | 4.5% |
| 2025 | 5 (small) | 60% | 20.56% | 8.4% |
| 2026 | 4 (small) | 25% | -4.43% | 9.3% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| uptrend | 194 | 47% | 6.08% | 3.5% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 194 | 47% | 6.08% | 3.5% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 90-99 | 194 | 47% | 6.08% | 3.5% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..-1% | 6 (small) | 33% | -2.64% | 0.1% |
| -1..+1% | 184 | 47% | 6.11% | 3.3% |
| +1..+2% | 4 (small) | 75% | 17.58% | 14.6% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 20 | 45% | -1.77% | 2.9% |
| -2..0% | 77 | 51% | 9.66% | 3.0% |
| 0..+2% | 79 | 46% | 3.54% | 3.5% |
| +2..+4% | 10 (small) | 30% | 11.55% | 1.2% |
| >=+4% | 8 (small) | 62% | 9.45% | 11.9% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 60-75% | 127 | 44% | 5.20% | 4.2% |
| >=75% | 67 | 54% | 7.74% | 2.1% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 136 | 48% | 6.58% | 4.90% | +1.68% | 40% |
| plus:accumulation | 130 | 48% | 4.68% | 8.91% | -4.23% | 44% |
| flags:overheat | 110 | 44% | 6.34% | 5.74% | +0.60% | 48% |
| flags:macd_divergence | 74 | 58% | 9.06% | 4.24% | +4.83% | 31% |
| flags:deep_base | 61 | 48% | 6.82% | 5.74% | +1.08% | 57% |
| plus:power_gap | 61 | 41% | 0.95% | 8.43% | -7.48% | 48% |
| flags:stop_inside_noise | 43 | 42% | 4.43% | 6.55% | -2.12% | 63% |
| flags:heavy_selling_day | 9 (small) | 44% | -0.24% | 6.39% | -6.62% | 33% |
| plus:tight_base | 5 (small) | 20% | -1.28% | 6.27% | -7.55% | 40% |
| flags:macd_fading | 4 (small) | 25% | -1.39% | 6.24% | -7.63% | 50% |
| flags:volume_spike_5x | 2 (small) | 50% | 0.13% | 6.14% | -6.01% | 50% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 194 | 47% / 46% | 6.08% | 8.58% | 3.5% | 2.9% / 10.5% / 41.4% / -8.2% |
| (b) within 3% of the 3-month high, next open | 465 | 41% / 43% | 3.30% | 3.47% | 0.9% | 7.3% / 1.6% / 7.3% / 0.7% |
| (b) same, buy-stop above the high within 5 sessions | 299 | 39% / 40% | 3.40% | 4.13% | 1.4% | 6.5% / 2.5% / 9.6% / 3.2% |
| (c) pullback re-entry, next open | 218 | 49% / 49% | 4.03% | 4.10% | 2.0% | 7.4% / 2.1% / 7.7% / - |


# Backtest US: all breakout signals (before the market rules)


Signals: 2694

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2694 | 0.1% | 0.1% | 51% | -5.1% | 5.2% |
| 10d | 2690 | 0.4% | 0.2% | 52% | -6.8% | 7.7% |
| 20d | 2682 | 1.0% | 0.5% | 54% | -9.3% | 11.3% |
| 40d | 2643 | 2.1% | 1.1% | 54% | -12.8% | 16.7% |
| 60d | 2604 | 3.9% | 2.0% | 57% | -16.1% | 22.5% |

First within 60 sessions: -8% stop 1330, +16% 594, neither 770. Median MFE 10.0%, median MAE -8.2%, MAE p10 -22.1%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2694 | 40% | 12.1% | -6.1% | 1.16% | 1.32 | 37.0/17.0 | 75% |
| close stop | 2694 | 41% | 13.9% | -7.0% | 1.61% | 1.39 | 45.0/23.0 | 76% |

Add-on: intraday: added in 35%, add lot mean 0.51% of the initial position; close: added in 37%, add lot mean 0.59% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 38 | 16% | -5.63% | -2.9% |
| 2023 | 589 | 44% | 2.51% | 0.5% |
| 2024 | 917 | 45% | 2.41% | 2.1% |
| 2025 | 547 | 38% | 1.57% | 1.0% |
| 2026 | 603 | 32% | -1.99% | -0.0% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 40 | 30% | 0.95% | 1.4% |
| mixed | 625 | 36% | 0.22% | 0.3% |
| uptrend | 2029 | 41% | 1.46% | 1.2% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 931 | 41% | 1.49% | 0.9% |
| >=5 | 1763 | 39% | 0.99% | 1.0% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 521 | 41% | 0.62% | 0.2% |
| 80-89 | 783 | 38% | 0.62% | 0.6% |
| 90-99 | 962 | 41% | 2.70% | 1.9% |
| <70 | 428 | 39% | -0.62% | 0.4% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 26 | 46% | 0.34% | 3.5% |
| -2..-1% | 108 | 27% | -2.41% | -0.5% |
| -1..+1% | 2487 | 40% | 1.31% | 1.0% |
| +1..+2% | 68 | 46% | 2.16% | 1.8% |
| >=+2% | 5 (small) | 20% | -1.99% | 1.3% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 126 | 40% | 2.35% | 2.0% |
| -2..0% | 1113 | 41% | 1.48% | 0.9% |
| 0..+2% | 1321 | 40% | 0.72% | 0.8% |
| +2..+4% | 88 | 34% | 0.70% | 3.2% |
| >=+4% | 46 | 33% | 3.80% | 2.4% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 321 | 42% | 1.99% | 0.7% |
| 45-60% | 745 | 39% | 1.72% | 0.6% |
| 60-75% | 1155 | 39% | 0.44% | 1.5% |
| >=75% | 473 | 43% | 1.50% | 0.7% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1920 | 40% | 0.95% | 1.69% | -0.74% | 50% |
| plus:accumulation | 1222 | 40% | 1.33% | 1.03% | +0.30% | 49% |
| flags:macd_divergence | 1209 | 41% | 1.33% | 1.03% | +0.29% | 51% |
| flags:overheat | 569 | 39% | 1.75% | 1.01% | +0.75% | 54% |
| plus:power_gap | 513 | 39% | 2.04% | 0.96% | +1.09% | 51% |
| flags:deep_base | 304 | 41% | 4.03% | 0.80% | +3.23% | 57% |
| flags:stop_inside_noise | 250 | 34% | 2.11% | 1.07% | +1.05% | 67% |
| plus:tight_base | 210 | 40% | 0.52% | 1.22% | -0.70% | 48% |
| flags:heavy_selling_day | 121 | 40% | 0.89% | 1.18% | -0.28% | 52% |
| flags:macd_fading | 50 | 58% | 8.80% | 1.02% | +7.78% | 32% |
| flags:volume_spike_5x | 42 | 60% | 6.83% | 1.07% | +5.76% | 43% |
| flags:distribution | 21 | 29% | -2.65% | 1.19% | -3.84% | 62% |
