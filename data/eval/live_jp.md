# Live A-candidates JP

- market: jp, live lists from 2026-10-15 to 2026-12-25
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 2132

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 1812 | -0.2% | -0.1% | 46% | -4.1% | 3.7% |
| 10d | 1553 | -0.4% | -0.4% | 46% | -6.0% | 5.8% |
| 20d | 1153 | 0.1% | 0.1% | 51% | -7.9% | 8.3% |
| 40d | 353 | -0.7% | -0.1% | 49% | -12.7% | 10.4% |

First within 60 sessions: -8% stop 368, +16% 74, neither 1690. Median MFE 2.9%, median MAE -3.2%, MAE p10 -10.3%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2132 | 49% | 3.4% | -3.5% | -0.12% | 0.93 | 6.0/8.0 | 56% |
| close stop | 2132 | 50% | 3.5% | -3.6% | 0.01% | 1.00 | 6.0/8.0 | 56% |

Add-on: intraday: added in 10%, add lot mean -1.00% of the initial position; close: added in 10%, add lot mean -0.66% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 2132 | 49% | -0.12% | 0.1% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 351 | 70% | 1.11% | None |
| unknown | 1593 | 46% | -0.40% | 0.1% |
| uptrend | 188 | 40% | -0.13% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1769 | 45% | -0.35% | 0.1% |
| >=5 | 363 | 69% | 0.99% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 600 | 53% | 0.04% | 0.5% |
| 80-89 | 641 | 50% | -0.06% | 0.3% |
| 90-99 | 193 | 50% | -0.27% | -0.7% |
| <70 | 697 | 45% | -0.28% | -0.2% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 41 | 49% | -0.76% | 1.0% |
| -2..0% | 755 | 52% | 0.02% | 0.1% |
| 0..+2% | 1283 | 47% | -0.21% | -0.1% |
| +2..+4% | 46 | 52% | 0.10% | 1.8% |
| >=+4% | 7 (small) | 71% | 2.46% | 0.8% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 219 | 69% | 1.37% | None |
| 45-60% | 320 | 53% | 0.20% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 636 | 49% | -0.13% | -0.12% | -0.01% | 20% |
| flags:macd_divergence | 531 | 46% | -0.17% | -0.11% | -0.05% | 23% |
| flags:macd_fading | 371 | 52% | -0.04% | -0.14% | +0.11% | 18% |
| flags:above_upper_band | 317 | 47% | -0.28% | -0.10% | -0.18% | 21% |
| plus:tight_base | 271 | 50% | 0.04% | -0.15% | +0.19% | 9% |
| flags:heavy_selling_day | 57 | 54% | 0.36% | -0.14% | +0.50% | 25% |
| flags:distribution | 56 | 46% | -0.18% | -0.12% | -0.05% | 4% |
| flags:macd_dead_cross | 49 | 49% | -0.19% | -0.12% | -0.07% | 16% |
| flags:volume_spike_5x | 11 (small) | 55% | -1.78% | -0.12% | -1.66% | 45% |
| flags:wide_stop | 5 (small) | 20% | -0.90% | -0.12% | -0.77% | 20% |


# Live A, first appearance only (not on A in the previous 4 lists)


Signals: 460

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 409 | -0.1% | 0.0% | 49% | -4.1% | 4.3% |
| 10d | 355 | -0.3% | -0.5% | 45% | -7.0% | 6.8% |
| 20d | 285 | 0.2% | 0.0% | 50% | -8.4% | 9.1% |
| 40d | 102 | -0.1% | 0.0% | 50% | -11.8% | 11.0% |

First within 60 sessions: -8% stop 112, +16% 26, neither 322. Median MFE 3.7%, median MAE -4.0%, MAE p10 -11.8%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 460 | 48% | 4.0% | -4.2% | -0.27% | 0.88 | 7.0/8.0 | 55% |
| close stop | 460 | 49% | 4.2% | -4.3% | -0.15% | 0.93 | 7.0/8.5 | 57% |

Add-on: intraday: added in 11%, add lot mean -0.55% of the initial position; close: added in 11%, add lot mean -0.14% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 460 | 48% | -0.27% | 0.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 61 | 67% | 1.14% | None |
| unknown | 363 | 45% | -0.51% | 0.2% |
| uptrend | 36 | 44% | -0.17% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 406 | 45% | -0.43% | 0.2% |
| >=5 | 54 | 69% | 0.91% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 116 | 51% | -0.07% | 1.7% |
| 80-89 | 120 | 48% | -0.61% | -0.6% |
| 90-99 | 64 | 44% | -0.90% | -1.9% |
| <70 | 159 | 47% | 0.09% | 0.2% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 22 | 50% | -0.27% | 0.8% |
| -2..0% | 164 | 53% | 0.17% | 0.2% |
| 0..+2% | 260 | 45% | -0.50% | 0.2% |
| +2..+4% | 13 (small) | 38% | -0.52% | -0.9% |
| >=+4% | 1 (small) | 0% | -8.00% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 46 | 63% | 1.26% | None |
| 45-60% | 51 | 55% | 0.10% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 131 | 39% | -1.52% | 0.23% | -1.76% | 31% |
| flags:above_upper_band | 108 | 44% | -0.83% | -0.10% | -0.74% | 31% |
| flags:macd_divergence | 107 | 49% | -0.26% | -0.27% | +0.01% | 32% |
| plus:tight_base | 68 | 47% | 0.05% | -0.32% | +0.37% | 13% |
| flags:macd_fading | 51 | 43% | -0.30% | -0.26% | -0.04% | 27% |
| flags:heavy_selling_day | 15 (small) | 47% | 2.50% | -0.36% | +2.86% | 13% |
| flags:distribution | 12 (small) | 67% | -0.17% | -0.27% | +0.10% | 8% |
| flags:volume_spike_5x | 5 (small) | 60% | -0.29% | -0.27% | -0.02% | 40% |
| flags:macd_dead_cross | 4 (small) | 75% | 3.84% | -0.30% | +4.15% | 0% |
| flags:wide_stop | 3 (small) | 33% | 1.21% | -0.28% | +1.48% | 0% |


# Live picks (the up to 3 names the daily report shows), every day


Signals: 24

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 12 | 0.4% | 0.2% | 67% | -1.4% | 2.3% |

First within 60 sessions: -8% stop 0, +16% 0, neither 24. Median MFE 1.8%, median MAE -1.4%, MAE p10 -3.1%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 24 | 62% | 1.7% | -1.6% | 0.46% | 1.76 | None/None | 28% |
| close stop | 24 | 62% | 1.7% | -1.6% | 0.46% | 1.76 | None/None | 28% |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 24 | 62% | 0.46% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 18 (small) | 67% | 0.59% | None |
| uptrend | 6 (small) | 50% | 0.06% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 6 (small) | 33% | -0.53% | None |
| >=5 | 18 (small) | 72% | 0.79% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 24 | 62% | 0.46% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..0% | 8 (small) | 62% | 0.76% | None |
| 0..+2% | 16 (small) | 62% | 0.31% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 12 (small) | 67% | 0.76% | None |
| 45-60% | 12 (small) | 58% | 0.16% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:tight_base | 12 (small) | 58% | 0.55% | 0.37% | +0.18% | 0% |
| plus:accumulation | 7 (small) | 43% | 0.35% | 0.50% | -0.16% | 0% |
| flags:above_upper_band | 5 (small) | 60% | 0.94% | 0.33% | +0.62% | 0% |
| flags:macd_divergence | 5 (small) | 20% | -1.45% | 0.96% | -2.41% | 0% |
| flags:macd_fading | 3 (small) | 33% | -0.62% | 0.61% | -1.23% | 0% |
| flags:macd_dead_cross | 2 (small) | 50% | 0.69% | 0.44% | +0.25% | 0% |


# Live picks, first appearance only


Signals: 4

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 2 | 1.2% | 1.2% | 100% | 0.5% | 2.0% |

First within 60 sessions: -8% stop 0, +16% 0, neither 4. Median MFE 2.7%, median MAE -1.5%, MAE p10 -2.4%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 4 | 75% | 2.4% | -0.6% | 1.67% | 12.74 | None/None | 48% |
| close stop | 4 | 75% | 2.4% | -0.6% | 1.67% | 12.74 | None/None | 48% |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 4 (small) | 75% | 1.67% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 3 (small) | 100% | 2.42% | None |
| uptrend | 1 (small) | 0% | -0.57% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 2 (small) | 50% | 1.44% | None |
| >=5 | 2 (small) | 100% | 1.90% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 4 (small) | 75% | 1.67% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 0..+2% | 4 (small) | 75% | 1.67% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 2 (small) | 100% | 2.11% | None |
| 45-60% | 2 (small) | 50% | 1.23% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 2 (small) | 50% | 1.44% | 1.90% | -0.46% | 0% |
| plus:tight_base | 2 (small) | 100% | 3.25% | 0.09% | +3.16% | 0% |
| plus:accumulation | 1 (small) | 100% | 3.46% | 1.08% | +2.38% | 0% |

## B-candidates (no trigger yet)

n=1913, 20d mean 0.0113, rules expectancy 0.0088
