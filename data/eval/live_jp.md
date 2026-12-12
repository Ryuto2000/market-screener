# Live A-candidates JP

- market: jp, live lists from 2026-10-15 to 2026-12-11
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 1513

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 1353 | -0.3% | -0.2% | 46% | -4.5% | 4.0% |
| 10d | 1153 | -0.3% | -0.4% | 46% | -6.5% | 6.6% |
| 20d | 753 | 0.5% | 0.5% | 54% | -8.9% | 10.6% |

First within 60 sessions: -8% stop 308, +16% 66, neither 1139. Median MFE 3.3%, median MAE -3.7%, MAE p10 -10.6%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 1513 | 42% | 3.2% | -3.6% | -0.71% | 0.66 | 5.0/6.0 | 60% |
| close stop | 1513 | 44% | 3.2% | -3.6% | -0.66% | 0.68 | 5.0/6.0 | 59% |

Add-on: intraday: added in 11%, add lot mean -1.16% of the initial position; close: added in 11%, add lot mean -1.08% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 1513 | 42% | -0.71% | 0.5% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 70-79 | 414 | 44% | -0.32% | 1.5% |
| 80-89 | 418 | 42% | -0.89% | 0.1% |
| 90-99 | 118 | 48% | -0.90% | -1.5% |
| <70 | 562 | 40% | -0.82% | 0.3% |
| unknown | 1 (small) | 100% | 0.36% | 2.8% |

## signals (intraday-stop expectancy, with vs without)

| signal | n with | win rate with | exp. with | exp. without | diff | stop first (with) |
|---|---|---|---|---|---|---|
| plus:accumulation | 441 | 43% | -0.58% | -0.76% | +0.18% | 23% |
| flags:macd_divergence | 391 | 43% | -0.73% | -0.70% | -0.04% | 28% |
| flags:macd_fading | 304 | 47% | -0.56% | -0.74% | +0.19% | 16% |
| flags:above_upper_band | 244 | 45% | -0.45% | -0.75% | +0.30% | 23% |
| plus:tight_base | 113 | 35% | -0.29% | -0.74% | +0.45% | 17% |
| flags:heavy_selling_day | 53 | 55% | 0.31% | -0.74% | +1.05% | 23% |
| flags:distribution | 45 | 42% | -0.43% | -0.71% | +0.28% | 4% |
| flags:macd_dead_cross | 31 | 48% | -0.67% | -0.71% | +0.04% | 19% |
| flags:volume_spike_5x | 11 (small) | 45% | -2.44% | -0.69% | -1.75% | 45% |
| flags:wide_stop | 3 (small) | 33% | 2.10% | -0.71% | +2.81% | 0% |

## B-candidates (no trigger yet)

n=1513, 20d mean 0.0216, rules expectancy 0.0006
