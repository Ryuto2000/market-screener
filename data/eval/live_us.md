# Live A-candidates US

- market: us, live lists from 2026-10-16 to 2026-10-16
- every A and B name is followed whether or not it was bought; entry at the next open after the list date
- young signals have only a few sessions; horizons without data are left out

Signals: 40

| horizon | n | mean | median | % up | p10 | p90 |
|---|---|---|---|---|---|---|
| 5d | 40 | 2.4% | 2.4% | 82% | -0.5% | 5.5% |
| 10d | 40 | 3.6% | 3.6% | 85% | -0.6% | 7.6% |
| 20d | 40 | 1.0% | 1.0% | 57% | -9.7% | 10.8% |

First within 60 sessions: -8% stop 21, +16% 3, neither 16. Median MFE 8.5%, median MAE -10.5%, MAE p10 -25.4%.

| exit rules | n | win rate | avg win | avg loss | expectancy | profit factor | days (win/loss) | top 10% share of profit |
|---|---|---|---|---|---|---|---|---|
| intraday stop | 40 | 42% | 4.5% | -6.0% | -1.57% | 0.55 | 11.0/12.0 | 41% |
| close stop | 40 | 42% | 4.4% | -7.2% | -2.27% | 0.45 | 11.0/14.0 | 42% |

Add-on: intraday: added in 28%, add lot mean -2.77% of the initial position; close: added in 28%, add lot mean -3.08% of the initial position.

## by_year

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| 2026 | 40 | 42% | -1.57% | 1.0% |

## by_rs_rating

| group | n | win rate | expectancy | 20d mean |
|---|---|---|---|---|
| unknown | 40 | 42% | -1.57% | 1.0% |

## B-candidates (no trigger yet)

n=40, 20d mean 0.0066, rules expectancy -0.0002
