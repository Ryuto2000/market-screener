# Live A-candidates JP

- market: jp, live lists from 2026-10-15 to 2026-12-30
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 2405

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2040 | -0.1% | 0.0% | 49% | -3.9% | 3.6% |
| 10d | 1722 | -0.2% | -0.2% | 47% | -5.8% | 5.7% |
| 20d | 1273 | 0.2% | 0.2% | 51% | -7.6% | 8.2% |
| 40d | 473 | 0.2% | 0.5% | 53% | -12.1% | 11.7% |

First within 60 sessions: -8% stop 387, +16% 81, neither 1937. Median MFE 3.4%, median MAE -2.9%, MAE p10 -10.0%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2405 | 58% | 3.7% | -3.8% | 0.56% | 1.36 | 6.0/8.0 | 49% |
| close stop | 2405 | 59% | 3.9% | -3.8% | 0.74% | 1.48 | 6.0/8.0 | 49% |

Add-on: intraday: added in 9%, add lot mean -0.60% of the initial position; close: added in 10%, add lot mean -0.20% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 2405 | 58% | 0.56% | 0.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 351 | 81% | 2.23% | None |
| unknown | 1593 | 49% | 0.10% | 0.2% |
| uptrend | 461 | 73% | 0.89% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 2042 | 54% | 0.28% | 0.2% |
| >=5 | 363 | 81% | 2.13% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 695 | 64% | 0.97% | 0.7% |
| 80-89 | 730 | 61% | 0.54% | 0.3% |
| 90-99 | 219 | 57% | 0.61% | -0.7% |
| <70 | 760 | 50% | 0.19% | -0.1% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 50 | 42% | -0.59% | 0.9% |
| -2..0% | 834 | 57% | 0.61% | 0.2% |
| 0..+2% | 1467 | 59% | 0.54% | -0.0% |
| +2..+4% | 47 | 60% | 1.06% | 1.8% |
| >=+4% | 7 (small) | 71% | 3.60% | 0.8% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 219 | 79% | 2.44% | None |
| 45-60% | 413 | 76% | 1.29% | None |
| 60-75% | 180 | 73% | 0.67% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 713 | 54% | 0.19% | 0.72% | -0.53% | 19% |
| flags:macd_divergence | 597 | 57% | 0.55% | 0.56% | -0.01% | 21% |
| flags:macd_fading | 415 | 61% | 0.74% | 0.52% | +0.22% | 17% |
| plus:tight_base | 385 | 62% | 0.64% | 0.55% | +0.09% | 7% |
| flags:above_upper_band | 352 | 53% | 0.33% | 0.60% | -0.27% | 20% |
| flags:distribution | 60 | 55% | 0.23% | 0.57% | -0.34% | 3% |
| flags:heavy_selling_day | 58 | 55% | 1.01% | 0.55% | +0.46% | 24% |
| flags:macd_dead_cross | 51 | 55% | 0.44% | 0.56% | -0.12% | 18% |
| flags:volume_spike_5x | 12 (small) | 50% | -1.56% | 0.57% | -2.14% | 42% |
| flags:wide_stop | 5 (small) | 60% | 0.88% | 0.56% | +0.32% | 20% |


# Live A, first appearance only (not on A in the previous 4 lists)


Signals: 478

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 451 | -0.1% | 0.0% | 50% | -4.0% | 4.2% |
| 10d | 399 | -0.2% | -0.3% | 47% | -6.7% | 6.7% |
| 20d | 320 | 0.2% | 0.0% | 50% | -8.6% | 8.9% |
| 40d | 134 | 1.2% | 0.8% | 55% | -11.6% | 15.8% |

First within 60 sessions: -8% stop 115, +16% 28, neither 335. Median MFE 4.2%, median MAE -3.9%, MAE p10 -11.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 478 | 54% | 4.6% | -4.4% | 0.43% | 1.21 | 7.0/8.0 | 50% |
| close stop | 478 | 55% | 4.8% | -4.5% | 0.60% | 1.30 | 7.0/9.0 | 51% |

Add-on: intraday: added in 12%, add lot mean -0.03% of the initial position; close: added in 12%, add lot mean 0.39% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 478 | 54% | 0.43% | 0.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 61 | 74% | 2.43% | None |
| unknown | 363 | 47% | 0.01% | 0.2% |
| uptrend | 54 | 76% | 1.00% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 424 | 51% | 0.23% | 0.2% |
| >=5 | 54 | 74% | 2.04% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 121 | 58% | 0.66% | 1.8% |
| 80-89 | 124 | 56% | 0.32% | -0.7% |
| 90-99 | 64 | 50% | -0.08% | -1.7% |
| <70 | 168 | 50% | 0.56% | 0.3% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 24 | 46% | -0.20% | 0.7% |
| -2..0% | 169 | 56% | 0.80% | 0.2% |
| 0..+2% | 271 | 54% | 0.27% | 0.2% |
| +2..+4% | 13 (small) | 38% | 0.87% | -0.9% |
| >=+4% | 1 (small) | 0% | -8.00% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 46 | 70% | 2.55% | None |
| 45-60% | 56 | 77% | 1.34% | None |
| 60-75% | 13 (small) | 85% | 0.80% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 134 | 43% | -1.07% | 1.02% | -2.09% | 31% |
| flags:above_upper_band | 112 | 48% | -0.19% | 0.62% | -0.81% | 29% |
| flags:macd_divergence | 107 | 49% | 0.27% | 0.48% | -0.21% | 32% |
| plus:tight_base | 77 | 58% | 0.96% | 0.33% | +0.62% | 12% |
| flags:macd_fading | 51 | 59% | 0.63% | 0.41% | +0.22% | 29% |
| flags:heavy_selling_day | 15 (small) | 47% | 3.88% | 0.32% | +3.56% | 13% |
| flags:distribution | 12 (small) | 67% | 0.51% | 0.43% | +0.08% | 8% |
| flags:volume_spike_5x | 5 (small) | 60% | -0.29% | 0.44% | -0.73% | 40% |
| flags:macd_dead_cross | 4 (small) | 75% | 5.14% | 0.39% | +4.75% | 0% |
| flags:wide_stop | 3 (small) | 67% | 4.11% | 0.41% | +3.70% | 0% |


# Live picks (the up to 3 names the daily report shows), every day


Signals: 33

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 21 | 0.4% | 0.3% | 62% | -1.6% | 2.3% |
| 10d | 6 | 1.1% | 1.4% | 67% | -2.7% | 4.5% |

First within 60 sessions: -8% stop 0, +16% 0, neither 33. Median MFE 2.5%, median MAE -1.4%, MAE p10 -3.6%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 33 | 76% | 2.4% | -2.0% | 1.34% | 3.76 | None/None | 23% |
| close stop | 33 | 76% | 2.4% | -2.0% | 1.34% | 3.76 | None/None | 23% |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 33 | 76% | 1.34% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 18 (small) | 72% | 1.57% | None |
| uptrend | 15 (small) | 80% | 1.06% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 15 (small) | 73% | 0.75% | None |
| >=5 | 18 (small) | 78% | 1.83% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 33 | 76% | 1.34% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..0% | 12 (small) | 92% | 1.78% | None |
| 0..+2% | 21 | 67% | 1.09% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 12 (small) | 83% | 1.97% | None |
| 45-60% | 15 (small) | 67% | 0.86% | None |
| 60-75% | 6 (small) | 83% | 1.27% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:tight_base | 15 (small) | 80% | 1.70% | 1.03% | +0.67% | 0% |
| plus:accumulation | 10 (small) | 80% | 1.44% | 1.29% | +0.15% | 0% |
| flags:above_upper_band | 7 (small) | 57% | 0.72% | 1.50% | -0.79% | 0% |
| flags:macd_divergence | 6 (small) | 67% | 0.16% | 1.60% | -1.44% | 0% |
| flags:macd_fading | 3 (small) | 67% | 1.01% | 1.37% | -0.36% | 0% |
| flags:macd_dead_cross | 2 (small) | 50% | 1.36% | 1.34% | +0.02% | 0% |


# Live picks, first appearance only


Signals: 6

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 3 | 1.4% | 1.7% | 100% | 0.6% | 2.1% |
| 10d | 1 | 4.2% | 4.2% | 100% | 4.2% | 4.2% |

First within 60 sessions: -8% stop 0, +16% 0, neither 6. Median MFE 2.4%, median MAE -1.5%, MAE p10 -2.3%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 6 | 67% | 3.5% | -1.1% | 1.96% | 6.21 | None/None | 35% |
| close stop | 6 | 67% | 3.5% | -1.1% | 1.96% | 6.21 | None/None | 35% |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 6 (small) | 67% | 1.96% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 3 (small) | 100% | 3.69% | None |
| uptrend | 3 (small) | 33% | 0.23% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 4 (small) | 50% | 1.30% | None |
| >=5 | 2 (small) | 100% | 3.28% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 6 (small) | 67% | 1.96% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 0..+2% | 6 (small) | 67% | 1.96% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 2 (small) | 100% | 3.09% | None |
| 45-60% | 2 (small) | 50% | 2.02% | None |
| 60-75% | 2 (small) | 50% | 0.78% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 3 (small) | 33% | 0.75% | 3.17% | -2.42% | 0% |
| plus:accumulation | 2 (small) | 100% | 3.74% | 1.08% | +2.66% | 0% |
| plus:tight_base | 2 (small) | 100% | 4.70% | 0.59% | +4.11% | 0% |

## B-candidates (no trigger yet)

n=2033, 20d mean 0.0127, rules expectancy 0.0169
