# Live A-candidates JP

- market: jp, live lists from 2026-10-15 to 2026-12-04
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 1302

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 1142 | -0.4% | -0.3% | 44% | -4.6% | 4.2% |
| 10d | 942 | -0.4% | -0.6% | 45% | -6.8% | 6.9% |
| 20d | 544 | -0.5% | -0.8% | 46% | -10.3% | 10.6% |

First within 60 sessions: -8% stop 268, +16% 53, neither 981. Median MFE 3.5%, median MAE -3.9%, MAE p10 -10.7%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 1302 | 54% | 4.5% | -3.8% | 0.65% | 1.38 | 5.0/6.0 | 51% |
| close stop | 1302 | 55% | 4.5% | -3.8% | 0.78% | 1.46 | 5.0/6.0 | 50% |

Add-on: intraday: added in 9%, add lot mean 0.44% of the initial position; close: added in 9%, add lot mean 0.58% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 1302 | 54% | 0.65% | -0.5% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 342 | 59% | 1.20% | 1.1% |
| 80-89 | 348 | 59% | 0.96% | -2.1% |
| 90-99 | 102 | 63% | 0.83% | -6.2% |
| <70 | 509 | 44% | 0.04% | -0.2% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 366 | 55% | 0.88% | 0.57% | +0.31% | 26% |
| flags:macd_divergence | 359 | 53% | 0.52% | 0.71% | -0.19% | 26% |
| flags:macd_fading | 266 | 57% | 0.98% | 0.57% | +0.40% | 15% |
| flags:above_upper_band | 218 | 53% | 0.80% | 0.63% | +0.18% | 24% |
| plus:tight_base | 90 | 41% | 0.47% | 0.67% | -0.20% | 17% |
| flags:heavy_selling_day | 50 | 60% | 1.56% | 0.62% | +0.94% | 22% |
| flags:distribution | 43 | 56% | 1.04% | 0.64% | +0.40% | 2% |
| flags:macd_dead_cross | 24 | 54% | 0.17% | 0.66% | -0.50% | 25% |
| flags:volume_spike_5x | 11 (small) | 45% | -1.87% | 0.68% | -2.54% | 45% |
| flags:wide_stop | 1 (small) | 0% | -1.18% | 0.66% | -1.84% | 0% |

## B-candidates (no trigger yet)

n=1310, 20d mean 0.0206, rules expectancy 0.0117
