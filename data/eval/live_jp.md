# Live A-candidates JP

- market: jp, live lists from 2026-10-15 to 2026-12-18
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 1762

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 1553 | -0.4% | -0.3% | 44% | -4.3% | 3.7% |
| 10d | 1353 | -0.4% | -0.4% | 45% | -6.3% | 6.0% |
| 20d | 953 | 0.2% | 0.3% | 53% | -8.2% | 9.2% |
| 40d | 161 | -0.9% | 0.0% | 50% | -14.9% | 10.5% |

First within 60 sessions: -8% stop 361, +16% 68, neither 1333. Median MFE 3.0%, median MAE -3.8%, MAE p10 -10.7%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 1762 | 37% | 3.2% | -3.7% | -1.14% | 0.51 | 6.0/7.0 | 65% |
| close stop | 1762 | 38% | 3.3% | -3.7% | -1.08% | 0.54 | 6.0/7.0 | 64% |

Add-on: intraday: added in 9%, add lot mean -1.37% of the initial position; close: added in 9%, add lot mean -1.24% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 1762 | 37% | -1.14% | 0.2% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 169 | 38% | -0.45% | None |
| unknown | 1593 | 37% | -1.21% | 0.2% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1677 | 36% | -1.20% | 0.2% |
| >=5 | 85 | 51% | 0.12% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 491 | 39% | -1.02% | 0.9% |
| 80-89 | 506 | 38% | -1.09% | 0.3% |
| 90-99 | 148 | 45% | -1.27% | -1.3% |
| <70 | 616 | 32% | -1.24% | 0.0% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 41 | 44% | -1.40% | 1.0% |
| -2..0% | 687 | 39% | -0.98% | 0.3% |
| 0..+2% | 984 | 34% | -1.27% | 0.1% |
| +2..+4% | 44 | 52% | -0.56% | 2.2% |
| >=+4% | 6 (small) | 50% | -0.23% | 0.8% |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 169 | 38% | -0.45% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 521 | 40% | -0.97% | -1.21% | +0.24% | 23% |
| flags:macd_divergence | 446 | 37% | -1.02% | -1.18% | +0.16% | 26% |
| flags:macd_fading | 345 | 42% | -1.01% | -1.17% | +0.15% | 18% |
| flags:above_upper_band | 262 | 39% | -1.05% | -1.15% | +0.10% | 25% |
| plus:tight_base | 177 | 33% | -0.72% | -1.18% | +0.46% | 12% |
| flags:heavy_selling_day | 56 | 52% | -0.13% | -1.17% | +1.04% | 25% |
| flags:distribution | 49 | 24% | -1.40% | -1.13% | -0.27% | 4% |
| flags:macd_dead_cross | 44 | 30% | -1.27% | -1.13% | -0.13% | 16% |
| flags:volume_spike_5x | 11 (small) | 55% | -2.23% | -1.13% | -1.10% | 45% |
| flags:wide_stop | 3 (small) | 33% | 4.79% | -1.15% | +5.94% | 0% |


# Live A, first appearance only (not on A in the previous 4 lists)


Signals: 405

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 355 | -0.2% | -0.1% | 48% | -4.2% | 4.4% |
| 10d | 330 | -0.3% | -0.5% | 45% | -7.0% | 6.8% |
| 20d | 245 | 0.4% | 0.2% | 52% | -8.9% | 10.0% |
| 40d | 63 | -0.3% | 0.1% | 52% | -14.8% | 10.4% |

First within 60 sessions: -8% stop 111, +16% 23, neither 271. Median MFE 3.7%, median MAE -4.6%, MAE p10 -12.8%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 405 | 39% | 3.9% | -4.3% | -1.11% | 0.58 | 7.0/8.0 | 63% |
| close stop | 405 | 40% | 4.0% | -4.4% | -1.05% | 0.60 | 7.0/8.0 | 64% |

Add-on: intraday: added in 11%, add lot mean -0.70% of the initial position; close: added in 11%, add lot mean -0.42% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 405 | 39% | -1.11% | 0.4% |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 42 | 31% | -0.58% | None |
| unknown | 363 | 40% | -1.17% | 0.4% |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 397 | 39% | -1.14% | 0.4% |
| >=5 | 8 (small) | 38% | 0.27% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 97 | 41% | -0.81% | 2.4% |
| 80-89 | 105 | 39% | -1.43% | -0.3% |
| 90-99 | 55 | 36% | -2.07% | -3.3% |
| <70 | 147 | 37% | -0.73% | 0.2% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <=-2% | 22 | 55% | -0.52% | 0.8% |
| -2..0% | 154 | 40% | -0.80% | 0.6% |
| 0..+2% | 215 | 37% | -1.33% | 0.2% |
| +2..+4% | 13 (small) | 38% | -1.52% | -0.5% |
| >=+4% | 1 (small) | 0% | -8.00% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 42 | 31% | -0.58% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 117 | 33% | -1.90% | -0.79% | -1.12% | 33% |
| flags:macd_divergence | 101 | 41% | -0.79% | -1.21% | +0.42% | 34% |
| flags:above_upper_band | 97 | 38% | -1.31% | -1.05% | -0.26% | 34% |
| flags:macd_fading | 50 | 36% | -1.53% | -1.05% | -0.48% | 28% |
| plus:tight_base | 49 | 31% | -0.64% | -1.17% | +0.53% | 16% |
| flags:heavy_selling_day | 15 (small) | 53% | 1.97% | -1.23% | +3.19% | 13% |
| flags:distribution | 11 (small) | 18% | -1.71% | -1.09% | -0.62% | 9% |
| flags:volume_spike_5x | 5 (small) | 60% | -0.94% | -1.11% | +0.17% | 40% |
| flags:macd_dead_cross | 4 (small) | 75% | 3.87% | -1.16% | +5.03% | 0% |
| flags:wide_stop | 2 (small) | 50% | 7.28% | -1.15% | +8.44% | 0% |


# Live picks (the up to 3 names the daily report shows), every day


Signals: 9

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|

First within 60 sessions: -8% stop 0, +16% 0, neither 9. Median MFE 0.6%, median MAE -1.3%, MAE p10 -2.5%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 9 | 44% | 0.6% | -1.0% | -0.33% | 0.43 | None/None | 48% |
| close stop | 9 | 44% | 0.6% | -1.0% | -0.33% | 0.43 | None/None | 48% |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 9 (small) | 44% | -0.33% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 9 (small) | 44% | -0.33% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 3 (small) | 0% | -1.37% | None |
| >=5 | 6 (small) | 67% | 0.20% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 9 (small) | 44% | -0.33% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| -2..0% | 4 (small) | 100% | 0.56% | None |
| 0..+2% | 5 (small) | 0% | -1.03% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 9 (small) | 44% | -0.33% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:tight_base | 6 (small) | 50% | -0.56% | 0.15% | -0.71% | 0% |
| flags:macd_divergence | 3 (small) | 67% | -0.52% | -0.23% | -0.29% | 0% |
| plus:accumulation | 3 (small) | 33% | -0.47% | -0.26% | -0.21% | 0% |
| flags:above_upper_band | 1 (small) | 0% | -0.92% | -0.25% | -0.67% | 0% |
| flags:macd_dead_cross | 1 (small) | 100% | 0.46% | -0.42% | +0.88% | 0% |
| flags:macd_fading | 1 (small) | 100% | 0.45% | -0.42% | +0.87% | 0% |


# Live picks, first appearance only


Signals: 2

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|

First within 60 sessions: -8% stop 0, +16% 0, neither 2. Median MFE 0.2%, median MAE -1.5%, MAE p10 -1.9%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 2 | 0% | - | -0.6% | -0.61% | 0.00 | None/None | - |
| close stop | 2 | 0% | - | -0.6% | -0.61% | 0.00 | None/None | - |

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 2 (small) | 0% | -0.61% | None |

## by_regime

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| mixed | 2 (small) | 0% | -0.61% | None |

## by_distribution_days

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <5 | 1 (small) | 0% | -0.92% | None |
| >=5 | 1 (small) | 0% | -0.30% | None |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 2 (small) | 0% | -0.61% | None |

## by_stock_gap_at_entry

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 0..+2% | 2 (small) | 0% | -0.61% | None |

## by_breadth50

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| <45% | 2 (small) | 0% | -0.61% | None |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| flags:above_upper_band | 1 (small) | 0% | -0.92% | -0.30% | -0.62% | 0% |
| plus:accumulation | 1 (small) | 0% | -0.92% | -0.30% | -0.62% | 0% |
| plus:tight_base | 1 (small) | 0% | -0.92% | -0.30% | -0.62% | 0% |

## B-candidates (no trigger yet)

n=1713, 20d mean 0.0141, rules expectancy -0.003
