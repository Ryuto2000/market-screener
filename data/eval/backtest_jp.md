# Backtest JP: signals that pass the current rules (screener/rules.py)

- market: jp, signals from 2022-11-21 to 2026-12-24, entry at the next open after the signal day
- rules not modelled: market cap, fundamentals, earnings dates, theme/crypto exclusions
- survivorship bias: today's listings only, so results lean optimistic
- 'intraday' = resting stop order; 'close' = stop checked on the close, sold at the next open (odd lots)
- earnings: sold at the close before estimated results (volume spike in the reporting season) unless the stop is at entry +1% or higher

Signals: 2602

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2598 | 0.0% | -0.2% | 47% | -5.4% | 5.5% |
| 10d | 2591 | 0.3% | 0.1% | 50% | -7.1% | 7.8% |
| 20d | 2579 | 1.2% | 0.6% | 53% | -9.1% | 11.9% |
| 40d | 2518 | 2.8% | 2.1% | 58% | -11.8% | 18.0% |
| 60d | 2488 | 4.2% | 3.0% | 58% | -14.9% | 23.8% |

First within 60 sessions: -8% stop 1195, +16% 728, neither 679. Median MFE 11.6%, median MAE -7.6%, MAE p10 -21.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2602 | 43% | 15.4% | -6.1% | 3.07% | 1.87 | 40.0/16.0 | 69% |
| close stop | 2602 | 44% | 17.7% | -7.0% | 3.76% | 1.95 | 46.0/21.0 | 70% |

Add-on: intraday: added in 39%, add lot mean 1.57% of the initial position; close: added in 40%, add lot mean 2.02% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 44 | 25% | -3.05% | -2.9% |
| 2023 | 740 | 44% | 3.11% | 1.1% |
| 2024 | 579 | 36% | -0.04% | 1.1% |
| 2025 | 711 | 53% | 8.63% | 1.9% |
| 2026 | 528 | 36% | -0.56% | 0.6% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 35 | 43% | 3.52% | 0.1% |
| mixed | 516 | 41% | 1.97% | 1.9% |
| uptrend | 2051 | 43% | 3.34% | 1.0% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1045 | 42% | 2.32% | 1.3% |
| >=5 | 1557 | 43% | 3.57% | 1.1% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 740 | 44% | 3.48% | 1.3% |
| 80-89 | 689 | 43% | 3.52% | 1.6% |
| 90-99 | 149 | 39% | 2.15% | 0.1% |
| <70 | 1024 | 42% | 2.60% | 0.9% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 71 | 41% | 3.00% | 0.9% |
| -2..-1% | 127 | 39% | 2.42% | 0.1% |
| -1..+1% | 2178 | 43% | 3.01% | 1.1% |
| +1..+2% | 204 | 45% | 4.43% | 2.5% |
| >=+2% | 21 | 52% | 0.76% | -2.1% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 92 | 38% | 0.52% | 1.3% |
| -2..0% | 965 | 44% | 3.88% | 1.8% |
| 0..+2% | 1413 | 42% | 2.67% | 0.8% |
| +2..+4% | 96 | 42% | 3.40% | 0.4% |
| >=+4% | 36 | 44% | 2.67% | 1.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 288 | 47% | 4.22% | 2.2% |
| 45-60% | 721 | 39% | 2.84% | 1.2% |
| 60-75% | 1095 | 42% | 1.99% | 0.7% |
| >=75% | 498 | 48% | 5.12% | 1.6% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1955 | 43% | 3.47% | 1.87% | +1.59% | 45% |
| flags:macd_divergence | 1270 | 43% | 3.81% | 2.37% | +1.44% | 45% |
| plus:accumulation | 1251 | 44% | 3.20% | 2.95% | +0.26% | 46% |
| plus:power_gap | 450 | 41% | 3.06% | 3.07% | -0.01% | 47% |
| plus:tight_base | 247 | 42% | 3.07% | 3.07% | -0.00% | 44% |
| flags:heavy_selling_day | 120 | 43% | 2.25% | 3.11% | -0.86% | 39% |
| flags:volume_spike_5x | 90 | 43% | 4.57% | 3.02% | +1.55% | 48% |
| flags:macd_fading | 26 | 23% | -1.24% | 3.11% | -4.35% | 65% |
| flags:distribution | 14 (small) | 43% | 2.82% | 3.07% | -0.25% | 43% |


## Entry types (signals passing the market rules)

| entry | n | win (stop/close) | expectancy stop | expectancy close | 20d mean | close-stop expectancy by year: 2022 / 2023 / 2024 / 2025 / 2026 |
|---|---|---|---|---|---|---|
| (a) breakout with volume, next open | 2602 | 43% / 44% | 3.07% | 3.76% | 1.2% | -3.2% / 3.8% / -0.7% / 10.6% / 0.0% |
| (b) within 3% of the 3-month high, next open | 8663 | 44% / 45% | 3.27% | 3.96% | 1.3% | -0.1% / 4.0% / -1.4% / 11.6% / -0.2% |
| (b) same, buy-stop above the high within 5 sessions | 4981 | 42% / 44% | 3.12% | 3.84% | 1.2% | -3.5% / 2.9% / -1.3% / 12.4% / -0.1% |
| (c) pullback re-entry, next open | 4484 | 47% / 47% | 3.57% | 4.30% | 1.8% | -0.1% / 3.8% / -2.0% / 11.8% / 0.4% |


# Backtest JP: all breakout signals (before the market rules)


Signals: 4394

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 4386 | -0.1% | -0.3% | 46% | -7.3% | 6.9% |
| 10d | 4377 | 0.3% | -0.2% | 49% | -9.4% | 9.5% |
| 20d | 4359 | 0.8% | 0.1% | 50% | -13.7% | 14.2% |
| 40d | 4287 | 2.3% | 1.1% | 53% | -17.0% | 21.4% |
| 60d | 4234 | 3.8% | 1.7% | 54% | -20.6% | 29.1% |

First within 60 sessions: -8% stop 2327, +16% 1253, neither 814. Median MFE 13.0%, median MAE -9.6%, MAE p10 -28.8%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4394 | 39% | 15.5% | -6.5% | 2.10% | 1.53 | 32.0/11.0 | 72% |
| close stop | 4394 | 40% | 18.9% | -7.6% | 2.95% | 1.64 | 37.0/14.0 | 72% |

Add-on: intraday: added in 37%, add lot mean 1.21% of the initial position; close: added in 40%, add lot mean 1.74% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2022 | 81 | 20% | -3.79% | -3.5% |
| 2023 | 1137 | 40% | 2.24% | 0.4% |
| 2024 | 933 | 33% | -0.63% | 0.2% |
| 2025 | 1122 | 49% | 7.54% | 2.2% |
| 2026 | 1121 | 34% | -0.80% | 0.4% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| downtrend | 57 | 44% | 3.26% | 2.6% |
| mixed | 835 | 39% | 1.30% | 0.9% |
| uptrend | 3502 | 39% | 2.27% | 0.7% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1730 | 39% | 1.86% | 0.9% |
| >=5 | 2664 | 39% | 2.25% | 0.7% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 910 | 43% | 3.15% | 1.3% |
| 80-89 | 1128 | 41% | 2.78% | 1.6% |
| 90-99 | 1221 | 33% | 0.45% | -0.4% |
| <70 | 1135 | 41% | 2.35% | 0.7% |

## by_benchmark_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 109 | 37% | 2.38% | -0.2% |
| -2..-1% | 227 | 36% | 1.11% | -0.8% |
| -1..+1% | 3673 | 39% | 2.02% | 0.7% |
| +1..+2% | 333 | 43% | 3.70% | 2.1% |
| >=+2% | 49 | 49% | 1.52% | 2.5% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 247 | 38% | 0.84% | -0.7% |
| -2..0% | 1528 | 40% | 2.84% | 1.7% |
| 0..+2% | 2242 | 39% | 1.99% | 0.7% |
| +2..+4% | 237 | 33% | 0.89% | -1.0% |
| >=+4% | 140 | 31% | 0.08% | -2.7% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 464 | 43% | 2.98% | 2.6% |
| 45-60% | 1258 | 35% | 1.04% | -0.1% |
| 60-75% | 1754 | 40% | 2.18% | 0.8% |
| >=75% | 918 | 41% | 2.95% | 0.9% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3250 | 40% | 2.31% | 1.51% | +0.79% | 52% |
| plus:accumulation | 2502 | 39% | 2.24% | 1.91% | +0.33% | 54% |
| flags:macd_divergence | 1837 | 39% | 2.75% | 1.63% | +1.13% | 52% |
| flags:overheat | 1582 | 34% | 0.45% | 3.03% | -2.58% | 64% |
| plus:power_gap | 1173 | 36% | 1.61% | 2.28% | -0.67% | 58% |
| flags:deep_base | 868 | 29% | -0.17% | 2.66% | -2.83% | 70% |
| flags:stop_inside_noise | 851 | 28% | -0.29% | 2.67% | -2.96% | 70% |
| plus:tight_base | 260 | 42% | 2.83% | 2.05% | +0.78% | 44% |
| flags:volume_spike_5x | 259 | 35% | 0.80% | 2.18% | -1.38% | 59% |
| flags:heavy_selling_day | 191 | 39% | 1.50% | 2.13% | -0.63% | 50% |
| flags:macd_fading | 74 | 35% | 3.17% | 2.08% | +1.09% | 58% |
| flags:distribution | 17 (small) | 41% | 1.44% | 2.10% | -0.66% | 53% |
