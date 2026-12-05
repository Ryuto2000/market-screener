# Backtest US: signals that pass the current rules (screener/rules.py)

- market: us, signals from 2022-10-19 to 2026-12-03, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 251

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 251 | 0.4% | 0.5% | 57% | -6.5% | 7.6% |
| 10d | 251 | 1.0% | 0.7% | 55% | -7.8% | 10.1% |
| 20d | 251 | 2.6% | 2.3% | 61% | -11.1% | 18.3% |
| 40d | 251 | 7.2% | 4.8% | 63% | -14.6% | 25.0% |
| 60d | 251 | 10.5% | 5.6% | 62% | -18.8% | 38.8% |

First within 60 sessions: -8% stop 117, +16% 95, neither 39. Median MFE 17.6%, median MAE -8.0%, MAE p10 -28.0%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 251 | 45% | 18.0% | -6.1% | 4.84% | 2.45 | 32.0/14.0 | 69% |
| close stop | 251 | 46% | 23.5% | -7.5% | 6.71% | 2.65 | 39.0/17.0 | 71% |

Add-on: intraday: added in 47%, add lot mean 1.72% of the initial position; close: added in 51%, add lot mean 2.58% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2023 | 69 | 43% | 3.56% | 0.1% |
| 2024 | 153 | 50% | 6.30% | 3.9% |
| 2025 | 10 (small) | 30% | 6.28% | -2.8% |
| 2026 | 19 (small) | 26% | -2.99% | 4.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| uptrend | 251 | 45% | 4.84% | 2.6% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 251 | 45% | 4.84% | 2.6% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 90-99 | 251 | 45% | 4.84% | 2.6% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..-1% | 7 (small) | 43% | 1.56% | 0.1% |
| -1..+1% | 238 | 45% | 4.77% | 2.5% |
| +1..+2% | 4 (small) | 75% | 17.58% | 14.6% |
| >=+2% | 2 (small) | 50% | -1.18% | -0.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 22 | 41% | -2.33% | 1.0% |
| -2..0% | 104 | 49% | 7.36% | 2.2% |
| 0..+2% | 99 | 43% | 3.18% | 2.5% |
| +2..+4% | 14 (small) | 29% | 7.98% | 3.3% |
| >=+4% | 12 (small) | 58% | 6.19% | 9.6% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 7 (small) | 57% | 12.79% | -1.2% |
| 45-60% | 51 | 35% | -1.07% | -0.2% |
| 60-75% | 126 | 44% | 5.25% | 4.2% |
| >=75% | 67 | 54% | 7.74% | 2.1% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 179 | 45% | 5.03% | 4.36% | +0.67% | 44% |
| plus:accumulation | 154 | 47% | 4.10% | 6.02% | -1.92% | 45% |
| flags:overheat | 138 | 39% | 4.33% | 5.46% | -1.13% | 51% |
| flags:macd_divergence | 103 | 55% | 7.39% | 3.06% | +4.33% | 37% |
| plus:power_gap | 81 | 40% | 0.97% | 6.68% | -5.71% | 49% |
| flags:deep_base | 71 | 49% | 6.14% | 4.32% | +1.82% | 52% |
| flags:stop_inside_noise | 53 | 40% | 3.13% | 5.30% | -2.17% | 62% |
| flags:heavy_selling_day | 13 (small) | 38% | 0.05% | 5.10% | -5.05% | 46% |
| plus:tight_base | 10 (small) | 30% | -0.72% | 5.07% | -5.79% | 60% |
| flags:volume_spike_5x | 5 (small) | 60% | 0.48% | 4.93% | -4.45% | 60% |
| flags:macd_fading | 4 (small) | 25% | -1.39% | 4.94% | -6.33% | 50% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 251 | 45% / 46% | 4.84% | 6.71% | 2.6% | 3.9% / 8.7% / 15.7% / -3.6% |
| (b) within 3% of the 3-month high, next open | 672 | 39% / 41% | 2.14% | 2.38% | 0.2% | 6.6% / 0.9% / 1.0% / 0.5% |
| (b) same, buy-stop above the high within 5 sessions | 417 | 38% / 40% | 2.30% | 2.88% | 0.7% | 6.3% / 1.3% / 5.5% / 1.5% |
| (c) pullback re-entry, next open | 293 | 45% / 45% | 3.46% | 3.49% | 1.8% | 5.8% / 2.5% / 4.9% / -6.8% |


# Backtest US: all breakout signals (before the market rules)


Signals: 2704

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2697 | 0.1% | 0.1% | 52% | -5.1% | 5.1% |
| 10d | 2693 | 0.4% | 0.2% | 52% | -6.8% | 7.7% |
| 20d | 2687 | 1.0% | 0.5% | 54% | -9.3% | 11.2% |
| 40d | 2626 | 2.1% | 1.0% | 54% | -12.8% | 16.7% |
| 60d | 2614 | 4.0% | 1.9% | 57% | -15.8% | 22.4% |

First within 60 sessions: -8% stop 1327, +16% 593, neither 784. Median MFE 9.9%, median MAE -8.2%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2704 | 41% | 11.9% | -6.1% | 1.20% | 1.33 | 38.0/17.0 | 75% |
| close stop | 2704 | 42% | 13.7% | -7.0% | 1.64% | 1.40 | 45.0/23.0 | 75% |

Add-on: intraday: added in 34%, add lot mean 0.54% of the initial position; close: added in 37%, add lot mean 0.60% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 78 | 27% | -3.57% | -0.6% |
| 2023 | 586 | 44% | 2.54% | 0.6% |
| 2024 | 910 | 45% | 2.37% | 2.0% |
| 2025 | 543 | 38% | 1.60% | 1.1% |
| 2026 | 587 | 35% | -1.70% | -0.1% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 82 | 33% | -0.52% | 1.3% |
| mixed | 607 | 39% | 0.52% | 0.3% |
| uptrend | 2015 | 41% | 1.47% | 1.2% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 925 | 41% | 1.53% | 0.9% |
| >=5 | 1779 | 40% | 1.03% | 1.0% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 506 | 43% | 0.75% | 0.3% |
| 80-89 | 800 | 39% | 0.74% | 0.6% |
| 90-99 | 980 | 41% | 2.58% | 1.9% |
| <70 | 418 | 39% | -0.63% | 0.3% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 26 | 46% | 0.39% | 3.6% |
| -2..-1% | 106 | 28% | -2.22% | -0.6% |
| -1..+1% | 2488 | 41% | 1.35% | 1.0% |
| +1..+2% | 78 | 45% | 1.55% | 1.4% |
| >=+2% | 6 (small) | 33% | -1.23% | 3.4% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 123 | 41% | 2.18% | 1.7% |
| -2..0% | 1119 | 42% | 1.51% | 0.9% |
| 0..+2% | 1328 | 40% | 0.78% | 0.7% |
| +2..+4% | 88 | 34% | 0.74% | 3.5% |
| >=+4% | 46 | 33% | 3.80% | 2.4% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 321 | 42% | 1.94% | 0.6% |
| 45-60% | 760 | 40% | 1.71% | 0.6% |
| 60-75% | 1164 | 40% | 0.52% | 1.4% |
| >=75% | 459 | 43% | 1.54% | 0.6% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1928 | 40% | 0.95% | 1.82% | -0.88% | 49% |
| plus:accumulation | 1212 | 40% | 1.38% | 1.05% | +0.32% | 48% |
| flags:macd_divergence | 1207 | 41% | 1.31% | 1.10% | +0.21% | 51% |
| flags:overheat | 558 | 38% | 1.69% | 1.07% | +0.62% | 54% |
| plus:power_gap | 511 | 39% | 2.14% | 0.98% | +1.17% | 51% |
| flags:deep_base | 297 | 42% | 4.04% | 0.85% | +3.19% | 57% |
| flags:stop_inside_noise | 240 | 35% | 2.08% | 1.11% | +0.97% | 67% |
| plus:tight_base | 210 | 40% | 0.62% | 1.25% | -0.62% | 47% |
| flags:heavy_selling_day | 121 | 42% | 1.03% | 1.20% | -0.17% | 52% |
| flags:macd_fading | 51 | 61% | 9.01% | 1.05% | +7.96% | 29% |
| flags:volume_spike_5x | 42 | 62% | 7.21% | 1.10% | +6.11% | 43% |
| flags:distribution | 22 | 32% | -2.11% | 1.22% | -3.34% | 64% |
