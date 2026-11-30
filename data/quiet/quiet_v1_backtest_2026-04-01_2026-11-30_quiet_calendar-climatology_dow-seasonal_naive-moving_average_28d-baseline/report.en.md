# The reliability of the quiet-day model

Run id: `quiet_v1_backtest_2026-04-01_2026-11-30_quiet_calendar-climatology_dow-seasonal_naive-moving_average_28d-baseline`

## 1. Verdict

- Pekuri (1) / `baseline`: the chosen days were 14 % quieter than the median day (95 % interval 5 % … 22 %, 8 windows), the benefit is verified; the hit rate is 38 % where a random choice would give 21 %.
- Pekuri (1) / `climatology_dow`: the chosen days were 9 % quieter than the median day (95 % interval 2 % … 17 %, 8 windows), the benefit is verified; the hit rate is 36 % where a random choice would give 21 %.
- Pekuri (1) / `moving_average_28d`: the chosen days were 4 % quieter than the median day (95 % interval -15 % … 30 %, 8 windows), the benefit is not verified; the hit rate is 31 % where a random choice would give 21 %.
- Pekuri (1) / `quiet_calendar`: the chosen days were 9 % quieter than the median day (95 % interval 2 % … 17 %, 8 windows), the benefit is verified; the hit rate is 36 % where a random choice would give 21 %.
- Pekuri (1) / `seasonal_naive`: the chosen days were 8 % quieter than the median day (95 % interval 1 % … 14 %, 8 windows), the benefit is verified; the hit rate is 34 % where a random choice would give 21 %.
- Kaupungintalo (2) / `baseline`: the chosen days were 10 % quieter than the median day (95 % interval -0 % … 21 %, 8 windows), the benefit is not verified; the hit rate is 27 % where a random choice would give 22 %.
- Kaupungintalo (2) / `climatology_dow`: the chosen days were 6 % quieter than the median day (95 % interval -9 % … 20 %, 8 windows), the benefit is not verified; the hit rate is 33 % where a random choice would give 22 %.
- Kaupungintalo (2) / `moving_average_28d`: the chosen days were -22 % quieter than the median day (95 % interval -39 % … -4 %, 8 windows), the choice lands on busier days than average; the hit rate is 22 % where a random choice would give 22 %.
- Kaupungintalo (2) / `quiet_calendar`: the chosen days were 5 % quieter than the median day (95 % interval -9 % … 20 %, 8 windows), the benefit is not verified; the hit rate is 33 % where a random choice would give 22 %.
- Kaupungintalo (2) / `seasonal_naive`: the chosen days were -14 % quieter than the median day (95 % interval -28 % … -2 %, 8 windows), the choice lands on busier days than average; the hit rate is 20 % where a random choice would give 22 %.

## 2. Method

- Windows: 8 (2026-04-01 – 2026-11-30)
- Window type: monthly
- Rules: `quiet_calendar`, `climatology_dow`, `seasonal_naive`, `moving_average_28d`, `baseline`
- Threshold: the quietest 20 % of the candidate days
- Bootstrap resamples: 10,000, seed 20,260,101

Every window is trained up to its own origin, then names the quietest days of the period, and only then are the actual values opened. The confidence interval is drawn over whole windows rather than days: days from the same month share the origin, the training period and the weather, and are not independent observations.

## 3. Results

| Venue | Rule | Windows | Benefit | 95 % interval | Hit rate | Chance | Capture | Spearman | Verdict |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| Pekuri | `baseline` | 8 | 14 % | 5 % … 22 % | 38 % | 21 % | 33 % | 0.36 | the benefit is verified |
| Pekuri | `climatology_dow` | 8 | 9 % | 2 % … 17 % | 36 % | 21 % | 22 % | 0.37 | the benefit is verified |
| Pekuri | `moving_average_28d` | 8 | 4 % | -15 % … 30 % | 31 % | 21 % | 10 % | – | the benefit is not verified |
| Pekuri | `quiet_calendar` | 8 | 9 % | 2 % … 17 % | 36 % | 21 % | 21 % | 0.38 | the benefit is verified |
| Pekuri | `seasonal_naive` | 8 | 8 % | 1 % … 14 % | 34 % | 21 % | 19 % | 0.29 | the benefit is verified |
| Kaupungintalo | `baseline` | 8 | 10 % | -0 % … 21 % | 27 % | 22 % | 22 % | 0.28 | the benefit is not verified |
| Kaupungintalo | `climatology_dow` | 8 | 6 % | -9 % … 20 % | 33 % | 22 % | 13 % | 0.18 | the benefit is not verified |
| Kaupungintalo | `moving_average_28d` | 8 | -22 % | -39 % … -4 % | 22 % | 22 % | -49 % | – | the choice lands on busier days than average |
| Kaupungintalo | `quiet_calendar` | 8 | 5 % | -9 % … 20 % | 33 % | 22 % | 12 % | 0.16 | the benefit is not verified |
| Kaupungintalo | `seasonal_naive` | 8 | -14 % | -28 % … -2 % | 20 % | 22 % | -32 % | 0.01 | the choice lands on busier days than average |

**Benefit** is 1 − (the mean of the chosen days ÷ the month's median day): how much quieter the recommendation was than an arbitrary day. **Capture** compares that against what would have been possible with hindsight. **Hit rate** is the share of the named days that genuinely belonged to the quietest, and **chance** is what a guess would give.

- Pekuri / `moving_average_28d`: the minimum detectable benefit is 35 %, so 8 windows only resolve a difference larger than that. The result is "no verified benefit", not "no benefit". On the hit rate the verdict is: the hit rate does not differ from a random choice.
- Kaupungintalo / `baseline`: the minimum detectable benefit is 16 %, so 8 windows only resolve a difference larger than that. The result is "no verified benefit", not "no benefit". On the hit rate the verdict is: the hit rate does not differ from a random choice.
- Kaupungintalo / `climatology_dow`: the minimum detectable benefit is 22 %, so 8 windows only resolve a difference larger than that. The result is "no verified benefit", not "no benefit". On the hit rate the verdict is: the hit rate beats a random choice.
- Kaupungintalo / `quiet_calendar`: the minimum detectable benefit is 22 %, so 8 windows only resolve a difference larger than that. The result is "no verified benefit", not "no benefit". On the hit rate the verdict is: the hit rate beats a random choice.

## 4. Per-window results

| Venue | Rule | Period | Candidates | k | Benefit | Best possible | Hit rate | Quietest choice |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `climatology_dow` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `seasonal_naive` | 2026-04-01 – 2026-04-30 | 30 | 6 | 22 % | 38 % | 50 % | 104 % |
| 1 | `moving_average_28d` | 2026-04-01 – 2026-04-30 | 30 | 6 | -21 % | 38 % | 0 % | 114 % |
| 1 | `baseline` | 2026-04-01 – 2026-04-30 | 30 | 6 | 27 % | 38 % | 50 % | 122 % |
| 1 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 31 | 7 | -0 % | 35 % | 43 % | 111 % |
| 1 | `climatology_dow` | 2026-05-01 – 2026-05-31 | 31 | 7 | 2 % | 35 % | 43 % | 84 % |
| 1 | `seasonal_naive` | 2026-05-01 – 2026-05-31 | 31 | 7 | -14 % | 35 % | 29 % | 84 % |
| 1 | `moving_average_28d` | 2026-05-01 – 2026-05-31 | 31 | 7 | -28 % | 35 % | 14 % | 97 % |
| 1 | `baseline` | 2026-05-01 – 2026-05-31 | 31 | 7 | 1 % | 35 % | 29 % | 62 % |
| 1 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `climatology_dow` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `seasonal_naive` | 2026-06-01 – 2026-06-30 | 30 | 6 | 11 % | 39 % | 50 % | 44 % |
| 1 | `moving_average_28d` | 2026-06-01 – 2026-06-30 | 30 | 6 | -12 % | 39 % | 17 % | 79 % |
| 1 | `baseline` | 2026-06-01 – 2026-06-30 | 30 | 6 | -4 % | 39 % | 33 % | 79 % |
| 1 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `climatology_dow` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `seasonal_naive` | 2026-07-01 – 2026-07-31 | 31 | 7 | 14 % | 24 % | 43 % | 69 % |
| 1 | `moving_average_28d` | 2026-07-01 – 2026-07-31 | 31 | 7 | 1 % | 24 % | 57 % | 66 % |
| 1 | `baseline` | 2026-07-01 – 2026-07-31 | 31 | 7 | 1 % | 24 % | 43 % | 88 % |
| 1 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `climatology_dow` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `seasonal_naive` | 2026-08-01 – 2026-08-31 | 31 | 7 | 8 % | 32 % | 29 % | 131 % |
| 1 | `moving_average_28d` | 2026-08-01 – 2026-08-31 | 31 | 7 | -9 % | 32 % | 14 % | 120 % |
| 1 | `baseline` | 2026-08-01 – 2026-08-31 | 31 | 7 | 17 % | 32 % | 43 % | 109 % |
| 1 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 30 | 6 | 4 % | 42 % | 33 % | 75 % |
| 1 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 30 | 6 | 20 % | 42 % | 33 % | 101 % |
| 1 | `baseline` | 2026-09-01 – 2026-09-30 | 30 | 6 | 15 % | 42 % | 33 % | 77 % |
| 1 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 30 | 6 | 6 % | 36 % | 17 % | 57 % |
| 1 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 30 | 6 | -0 % | 36 % | 33 % | 123 % |
| 1 | `baseline` | 2026-10-01 – 2026-10-31 | 30 | 6 | 21 % | 36 % | 50 % | 57 % |
| 1 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 24 | 5 | 12 % | 88 % | 20 % | 52 % |
| 1 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 24 | 5 | 12 % | 88 % | 20 % | 52 % |
| 1 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 24 | 5 | 13 % | 88 % | 20 % | 6 % |
| 1 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 24 | 5 | 85 % | 88 % | 80 % | 52 % |
| 1 | `baseline` | 2026-11-01 – 2026-11-30 | 24 | 5 | 33 % | 88 % | 20 % | 52 % |
| 2 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 25 | 5 | 1 % | 69 % | 20 % | 182 % |
| 2 | `climatology_dow` | 2026-04-01 – 2026-04-30 | 25 | 5 | 1 % | 69 % | 20 % | 182 % |
| 2 | `seasonal_naive` | 2026-04-01 – 2026-04-30 | 25 | 5 | -9 % | 69 % | 20 % | 100 % |
| 2 | `moving_average_28d` | 2026-04-01 – 2026-04-30 | 25 | 5 | -45 % | 69 % | 0 % | 163 % |
| 2 | `baseline` | 2026-04-01 – 2026-04-30 | 25 | 5 | -7 % | 69 % | 20 % | 89 % |
| 2 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-05-01 – 2026-05-31 | 27 | 6 | -30 % | 39 % | 33 % | 151 % |
| 2 | `moving_average_28d` | 2026-05-01 – 2026-05-31 | 27 | 6 | -54 % | 39 % | 17 % | 82 % |
| 2 | `baseline` | 2026-05-01 – 2026-05-31 | 27 | 6 | 18 % | 39 % | 33 % | 98 % |
| 2 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `climatology_dow` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `seasonal_naive` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 40 % | 91 % |
| 2 | `moving_average_28d` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 20 % | 100 % |
| 2 | `baseline` | 2026-06-01 – 2026-06-30 | 22 | 5 | 7 % | 28 % | 20 % | 114 % |
| 2 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 27 | 6 | 17 % | 44 % | 50 % | 63 % |
| 2 | `climatology_dow` | 2026-07-01 – 2026-07-31 | 27 | 6 | 17 % | 44 % | 50 % | 63 % |
| 2 | `seasonal_naive` | 2026-07-01 – 2026-07-31 | 27 | 6 | -5 % | 44 % | 0 % | 89 % |
| 2 | `moving_average_28d` | 2026-07-01 – 2026-07-31 | 27 | 6 | 19 % | 44 % | 67 % | 68 % |
| 2 | `baseline` | 2026-07-01 – 2026-07-31 | 27 | 6 | 8 % | 44 % | 17 % | 86 % |
| 2 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `climatology_dow` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `seasonal_naive` | 2026-08-01 – 2026-08-31 | 26 | 6 | -19 % | 33 % | 17 % | 121 % |
| 2 | `moving_average_28d` | 2026-08-01 – 2026-08-31 | 26 | 6 | -9 % | 33 % | 0 % | 121 % |
| 2 | `baseline` | 2026-08-01 – 2026-08-31 | 26 | 6 | 13 % | 33 % | 50 % | 84 % |
| 2 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 26 | 6 | -18 % | 49 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 26 | 6 | -18 % | 49 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 26 | 6 | 11 % | 49 % | 33 % | 128 % |
| 2 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 26 | 6 | -25 % | 49 % | 17 % | 83 % |
| 2 | `baseline` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 70 % |
| 2 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 26 | 6 | -10 % | 38 % | 33 % | 134 % |
| 2 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 26 | 6 | -8 % | 38 % | 33 % | 73 % |
| 2 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 26 | 6 | -15 % | 38 % | 17 % | 200 % |
| 2 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 26 | 6 | -51 % | 38 % | 17 % | 194 % |
| 2 | `baseline` | 2026-10-01 – 2026-10-31 | 26 | 6 | -11 % | 38 % | 17 % | 84 % |
| 2 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 25 | 5 | -52 % | 51 % | 0 % | 174 % |
| 2 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 25 | 5 | -13 % | 51 % | 40 % | 44 % |
| 2 | `baseline` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |

## 5. Calibration of the probabilities

Every candidate day produces one pair: the probability the model gave and whether the day ended up among the quietest. In a well-calibrated model the columns are close to each other.

| Venue | Rule | Bucket | n | Predicted | Observed |
| --- | --- | --- | ---: | ---: | ---: |
| Pekuri | `baseline` | 0.00-0.10 | 63 | 5 % | 13 % |
| Pekuri | `baseline` | 0.10-0.25 | 92 | 16 % | 18 % |
| Pekuri | `baseline` | 0.25-0.50 | 69 | 36 % | 28 % |
| Pekuri | `baseline` | 0.50-0.75 | 13 | 54 % | 46 % |
| Pekuri | `climatology_dow` | 0.00-0.10 | 55 | 4 % | 16 % |
| Pekuri | `climatology_dow` | 0.10-0.25 | 105 | 17 % | 15 % |
| Pekuri | `climatology_dow` | 0.25-0.50 | 70 | 38 % | 31 % |
| Pekuri | `climatology_dow` | 0.50-0.75 | 7 | 51 % | 43 % |
| Pekuri | `moving_average_28d` | 0.10-0.25 | 227 | 21 % | 21 % |
| Pekuri | `moving_average_28d` | 0.25-0.50 | 10 | 26 % | 30 % |
| Pekuri | `quiet_calendar` | 0.00-0.10 | 51 | 3 % | 16 % |
| Pekuri | `quiet_calendar` | 0.10-0.25 | 107 | 17 % | 15 % |
| Pekuri | `quiet_calendar` | 0.25-0.50 | 76 | 38 % | 33 % |
| Pekuri | `quiet_calendar` | 0.50-0.75 | 3 | 52 % | 33 % |
| Pekuri | `seasonal_naive` | 0.00-0.10 | 84 | 4 % | 14 % |
| Pekuri | `seasonal_naive` | 0.10-0.25 | 69 | 19 % | 19 % |
| Pekuri | `seasonal_naive` | 0.25-0.50 | 72 | 37 % | 25 % |
| Pekuri | `seasonal_naive` | 0.50-0.75 | 12 | 58 % | 58 % |
| Kaupungintalo | `baseline` | 0.00-0.10 | 10 | 8 % | 0 % |
| Kaupungintalo | `baseline` | 0.10-0.25 | 133 | 18 % | 22 % |
| Kaupungintalo | `baseline` | 0.25-0.50 | 58 | 32 % | 24 % |
| Kaupungintalo | `baseline` | 0.50-0.75 | 2 | 55 % | 50 % |
| Kaupungintalo | `baseline` | 0.75-0.90 | 1 | 79 % | 100 % |
| Kaupungintalo | `climatology_dow` | 0.00-0.10 | 2 | 8 % | 0 % |
| Kaupungintalo | `climatology_dow` | 0.10-0.25 | 165 | 19 % | 19 % |
| Kaupungintalo | `climatology_dow` | 0.25-0.50 | 37 | 36 % | 35 % |
| Kaupungintalo | `moving_average_28d` | 0.10-0.25 | 199 | 22 % | 22 % |
| Kaupungintalo | `moving_average_28d` | 0.25-0.50 | 5 | 25 % | 20 % |
| Kaupungintalo | `quiet_calendar` | 0.00-0.10 | 3 | 9 % | 33 % |
| Kaupungintalo | `quiet_calendar` | 0.10-0.25 | 163 | 19 % | 19 % |
| Kaupungintalo | `quiet_calendar` | 0.25-0.50 | 37 | 36 % | 35 % |
| Kaupungintalo | `quiet_calendar` | 0.75-0.90 | 1 | 78 % | 0 % |
| Kaupungintalo | `seasonal_naive` | 0.00-0.10 | 76 | 7 % | 21 % |
| Kaupungintalo | `seasonal_naive` | 0.10-0.25 | 62 | 17 % | 23 % |
| Kaupungintalo | `seasonal_naive` | 0.25-0.50 | 48 | 30 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.50-0.75 | 4 | 62 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.75-0.90 | 9 | 88 % | 11 % |
| Kaupungintalo | `seasonal_naive` | 0.90-1.00 | 5 | 91 % | 20 % |

## 6. What this does not prove

- **There are few windows.** The whole history is one year, and it holds a handful of monthly windows. The minimum detectable benefit is included in every verdict for precisely that reason.
- **One venue says nothing about another.** The verdict is given per venue, because the opening hours, the public holiday practice and the visitor profile differ.
- **The rule was chosen on the same data.** The default rule was chosen on the basis of these same windows, so its advantage over the other rules is an overestimate. The per-venue benefit, on the other hand, is measured outside the training period.
- **The measurement uses two pieces of hindsight.** The candidate set is the days that turned out observed, complete and above zero, and `k` is taken from the number of candidates in the actuals. Both apply equally to the rule and to a random choice, but the rule is therefore not punished for proposing a closed day.
- **The past holds no events calendar.** If activation events start being held at the venue on quiet days, they will change exactly the days the model forecasts, and the measurement has to be repeated.
