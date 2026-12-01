# Forecast evaluation report: 2026-09-01 – 2026-09-30

Run id: `eval_v1_2026-08-31_2026-09-01_2026-09-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-09-01–2026-09-30 (30 days), training ends 2026-08-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 165.3 visitors, the main reference climatology_dow 185.3. No difference was detected: -20.0 visitors per day (95 % interval -50.3…+9.0). This sample (30 days) would only have resolved a difference of 38.9 visitors, i.e. 21.0 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,885, actual 14,437, difference -17.7 %, 80 % interval 10,765–16,322. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 168.6 visitors, the main reference climatology_dow 185.3. No difference was detected: -16.6 visitors per day (95 % interval -38.5…+2.2). This sample (30 days) would only have resolved a difference of 29.3 visitors, i.e. 15.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 12,631, actual 14,437, difference -12.5 %, 80 % interval 11,775–30,664. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 60.2 visitors, the main reference climatology_dow 63.2. No difference was detected: -2.9 visitors per day (95 % interval -9.5…+2.3). This sample (30 days) would only have resolved a difference of 15.9 visitors, i.e. 25.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,310, actual 4,894, difference -11.9 %, 80 % interval 4,310–25,896. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 69.9 visitors, the main reference climatology_dow 63.2. No difference was detected: +6.8 visitors per day (95 % interval -4.5…+19.5). This sample (30 days) would only have resolved a difference of 23.5 visitors, i.e. 37.2 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 3,919, actual 4,894, difference -19.9 %, 80 % interval 3,919–8,002. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-08-31**
- Test period: **2026-09-01 – 2026-09-30** (30 days, horizons 1–30)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 243 | 21 | 12 | 168.22 |
| 2 (Kaupungintalo) | 2026-01-01 | 240 | 13 | 12 | 93.49 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 11,885 | 14,437 | -2,552 | -17.7 % | 10,765 – 16,322 | yes | 6,797 – 21,657 |
| climatology_dow | 13,589 | 14,437 | -848 | -5.9 % | 13,143 – 16,964 | yes | 8,916 – 23,816 |
| moving_average_28d | 13,146 | 14,437 | -1,291 | -8.9 % | 11,729 – 16,008 | yes | 7,400 – 21,938 |
| prophet_xgb | 12,631 | 14,437 | -1,806 | -12.5 % | 11,775 – 30,664 | yes | 6,670 – 29,876 |
| seasonal_naive | 10,640 | 14,437 | -3,797 | -26.3 % | 10,219 – 14,454 | yes | 5,571 – 20,624 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 165.3 | 253.2 | 0.983 | -85.1 | 26.1 | 82.6 | 50.4 | 0.80 | 32.4 | 30 |
| baseline | 1-7 | 80.8 | 94.2 | 0.480 | +76.0 | 9.3 | 40.4 | 27.3 | 0.86 | 25.2 | 7 |
| baseline | 8-14 | 114.8 | 160.9 | 0.683 | -61.4 | 17.9 | 57.4 | 35.6 | 0.86 | 27.0 | 7 |
| baseline | 15-30 | 224.3 | 324.0 | 1.333 | -165.9 | 37.1 | 112.2 | 67.0 | 0.75 | 37.9 | 16 |
| climatology_dow | all | 185.3 | 260.2 | 1.101 | -28.3 | 29.1 | 92.6 | 61.9 | 0.63 | 36.5 | 30 |
| climatology_dow | 1-7 | 136.4 | 149.3 | 0.811 | +136.4 | 13.8 | 68.2 | 43.8 | 0.57 | 36.7 | 7 |
| climatology_dow | 8-14 | 161.6 | 180.7 | 0.961 | +42.4 | 28.9 | 80.8 | 37.5 | 0.57 | 36.3 | 7 |
| climatology_dow | 15-30 | 217.0 | 320.8 | 1.290 | -131.2 | 35.9 | 108.5 | 80.5 | 0.69 | 36.5 | 16 |
| moving_average_28d | all | 189.0 | 259.5 | 1.124 | -43.0 | 28.3 | 94.5 | 59.8 | 0.73 | 38.3 | 30 |
| moving_average_28d | 1-7 | 120.6 | 144.8 | 0.717 | +120.6 | 19.5 | 60.3 | 35.6 | 0.71 | 34.7 | 7 |
| moving_average_28d | 8-14 | 137.1 | 150.8 | 0.815 | +26.6 | 15.7 | 68.5 | 31.4 | 0.86 | 32.8 | 7 |
| moving_average_28d | 15-30 | 241.6 | 327.4 | 1.436 | -145.1 | 37.6 | 120.8 | 82.8 | 0.69 | 42.4 | 16 |
| prophet_xgb | all | 168.6 | 254.9 | 1.002 | -60.2 | 26.9 | 84.3 | 55.6 | 0.87 | 33.1 | 30 |
| prophet_xgb | 1-7 | 90.5 | 107.0 | 0.538 | +90.5 | 9.3 | 45.3 | 70.3 | 1.00 | 26.0 | 7 |
| prophet_xgb | 8-14 | 134.3 | 160.4 | 0.798 | -26.8 | 19.6 | 67.1 | 34.3 | 0.86 | 31.9 | 7 |
| prophet_xgb | 15-30 | 217.8 | 324.9 | 1.295 | -140.8 | 37.8 | 108.9 | 58.5 | 0.81 | 36.7 | 16 |
| seasonal_naive | all | 192.1 | 290.9 | 1.142 | -126.6 | 30.8 | 96.0 | 72.1 | 0.80 | 38.9 | 30 |
| seasonal_naive | 1-7 | 62.3 | 76.6 | 0.370 | +34.9 | 12.4 | 31.1 | 35.5 | 1.00 | 20.9 | 7 |
| seasonal_naive | 8-14 | 110.3 | 162.5 | 0.656 | -59.1 | 22.8 | 55.1 | 27.5 | 1.00 | 24.6 | 7 |
| seasonal_naive | 15-30 | 284.7 | 380.2 | 1.692 | -226.7 | 42.5 | 142.3 | 107.5 | 0.62 | 52.9 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 185.3). The references' MAE: seasonal_naive 192.1, moving_average_28d 189.0, climatology_dow 185.3.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -20.0 | -50.3 … +9.0 | no detectable difference from the reference | 0.108 | -0.048 … 0.283 | 38.9 | 21.0 % | -1.03 | 0.330 | 1.000 |
| prophet_xgb | -16.6 | -38.5 … +2.2 | no detectable difference from the reference | 0.090 | -0.011 … 0.210 | 29.3 | 15.8 % | -1.21 | 0.285 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.80 (24/30) | 0.61 … 0.92 | calibrated | -85.1 | -238.6 … -6.8 | -17.7 % | systematically underestimates |
| prophet_xgb | 0.87 (26/30) | 0.69 … 0.96 | calibrated | -60.2 | -219.6 … +19.1 | -12.5 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 178.7 | 165.3 | 167.7 | -11.0 | -6.6 % |
| prophet_xgb | 182.8 | 168.6 | 179.1 | -3.7 | -2.1 % |

`perfect` is the upper bound: what the model could do if the weather were known exactly. `climatology` is the lower bound: what it can do without a weather forecast. `operational` is the most realistic estimate and assumes a good weather forecast. The improvement from the weather is the `climatology` MAE minus the `perfect` MAE: **a positive figure means that knowing the weather helps**, and it is the share of the model's accuracy that rests on knowing the weather.

⚠ **The improvement is negative**, i.e. on this window the model forecasts *better* on average weather than on the realised weather. That is not a measurement error but a result: the weather dependence the model learned does not generalise to this period, and the realised weather pushes the forecast the wrong way. The weather features fit the noise of the training period more than the visitors' real behaviour in the weather.

| Weather mode | Realised weather | Climatology |
| --- | --- | --- |
| perfect (the realised weather) | 30 | 0 |
| operational (realised days 1-16, climatology from 17) | 16 | 14 |
| climatology (climatology for the whole period) | 0 | 30 |

### 9. The worst days

**baseline**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-17 | Thursday | 1,226 | 428 | -798 | the model got climatology weather (horizon 17 days) |
| 2026-09-23 | Wednesday | 996 | 406 | -590 | the model got climatology weather (horizon 23 days) |
| 2026-09-22 | Tuesday | 1,012 | 448 | -564 | the model got climatology weather (horizon 22 days) |
| 2026-09-18 | Friday | 845 | 481 | -364 | the model got climatology weather (horizon 18 days) |
| 2026-09-21 | Monday | 745 | 397 | -348 | the model got climatology weather (horizon 21 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-17 | Thursday | 1,226 | 455 | -771 | the model got climatology weather (horizon 17 days) |
| 2026-09-23 | Wednesday | 996 | 393 | -603 | the model got climatology weather (horizon 23 days) |
| 2026-09-22 | Tuesday | 1,012 | 428 | -584 | the model got climatology weather (horizon 22 days) |
| 2026-09-18 | Friday | 845 | 446 | -399 | the model got climatology weather (horizon 18 days) |
| 2026-09-10 | Thursday | 658 | 340 | -318 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,310 | 4,894 | -584 | -11.9 % | 4,310 – 25,896 | yes | 2,083 – 11,139 |
| climatology_dow | 5,116 | 4,894 | +222 | +4.5 % | 4,501 – 5,825 | yes | 2,579 – 8,151 |
| moving_average_28d | 4,798 | 4,894 | -96 | -2.0 % | 4,118 – 5,865 | yes | 482 – 8,956 |
| prophet_xgb | 3,919 | 4,894 | -975 | -19.9 % | 3,919 – 8,002 | yes | 1,796 – 10,090 |
| seasonal_naive | 4,448 | 4,894 | -446 | -9.1 % | 3,994 – 6,304 | yes | 2,162 – 8,020 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** baseline (median relative error 1.28). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 60.2 | 87.2 | 0.644 | -19.5 | 11.8 | 30.1 | 23.1 | 0.90 | 39.5 | 30 |
| baseline | 1-7 | 76.6 | 109.7 | 0.819 | -44.4 | 11.9 | 38.3 | 20.9 | 0.86 | 36.5 | 7 |
| baseline | 8-14 | 51.3 | 87.4 | 0.549 | -29.7 | 11.2 | 25.6 | 24.4 | 1.00 | 31.7 | 7 |
| baseline | 15-30 | 57.0 | 75.2 | 0.610 | -4.1 | 12.0 | 28.5 | 23.5 | 0.88 | 44.3 | 16 |
| climatology_dow | all | 63.2 | 84.9 | 0.676 | +7.4 | 11.8 | 31.6 | 16.4 | 0.73 | 43.6 | 30 |
| climatology_dow | 1-7 | 76.6 | 100.9 | 0.820 | -15.9 | 10.4 | 38.3 | 23.9 | 0.86 | 41.6 | 7 |
| climatology_dow | 8-14 | 45.8 | 72.0 | 0.490 | -11.3 | 9.2 | 22.9 | 16.5 | 0.71 | 31.2 | 7 |
| climatology_dow | 15-30 | 64.9 | 82.5 | 0.694 | +25.8 | 13.6 | 32.4 | 13.1 | 0.69 | 49.8 | 16 |
| moving_average_28d | all | 78.7 | 102.1 | 0.841 | -3.2 | 15.4 | 39.3 | 20.0 | 0.80 | 56.5 | 30 |
| moving_average_28d | 1-7 | 98.8 | 125.7 | 1.057 | -23.8 | 17.0 | 49.4 | 29.3 | 0.71 | 60.7 | 7 |
| moving_average_28d | 8-14 | 75.5 | 101.7 | 0.807 | -19.2 | 17.1 | 37.7 | 21.2 | 0.71 | 50.9 | 7 |
| moving_average_28d | 15-30 | 71.2 | 90.0 | 0.762 | +12.8 | 13.9 | 35.6 | 15.5 | 0.88 | 57.2 | 16 |
| prophet_xgb | all | 69.9 | 94.9 | 0.748 | -32.5 | 12.4 | 35.0 | 23.0 | 0.77 | 68.6 | 30 |
| prophet_xgb | 1-7 | 71.0 | 106.2 | 0.760 | -23.9 | 11.5 | 35.5 | 27.4 | 0.71 | 59.2 | 7 |
| prophet_xgb | 8-14 | 53.5 | 84.5 | 0.572 | -33.3 | 11.3 | 26.7 | 24.2 | 0.86 | 54.8 | 7 |
| prophet_xgb | 15-30 | 76.7 | 94.0 | 0.820 | -35.9 | 13.3 | 38.3 | 20.5 | 0.75 | 78.7 | 16 |
| seasonal_naive | all | 76.1 | 102.7 | 0.814 | -14.9 | 14.1 | 38.1 | 34.6 | 0.70 | 57.8 | 30 |
| seasonal_naive | 1-7 | 95.4 | 126.7 | 1.021 | -33.1 | 10.8 | 47.7 | 50.0 | 0.71 | 61.4 | 7 |
| seasonal_naive | 8-14 | 48.3 | 65.9 | 0.516 | -28.6 | 10.7 | 24.1 | 27.2 | 0.86 | 39.6 | 7 |
| seasonal_naive | 15-30 | 79.9 | 104.2 | 0.854 | -0.9 | 16.9 | 39.9 | 31.2 | 0.62 | 64.2 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 63.2). The references' MAE: seasonal_naive 76.1, moving_average_28d 78.7, climatology_dow 63.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -2.9 | -9.5 … +2.3 | no detectable difference from the reference | 0.046 | -0.039 … 0.147 | 15.9 | 25.1 % | -0.79 | 0.280 | 1.000 |
| prophet_xgb | +6.8 | -4.5 … +19.5 | no detectable difference from the reference | -0.107 | -0.371 … 0.066 | 23.5 | 37.2 % | 0.91 | 0.300 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.90 (27/30) | 0.73 … 0.98 | calibrated | -19.5 | -42.1 … +6.4 | -11.9 % | no systematic bias |
| prophet_xgb | 0.77 (23/30) | 0.58 … 0.90 | calibrated | -32.5 | -61.2 … -3.9 | -19.9 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 60.0 | 60.2 | 62.2 | +2.2 | 3.5 % |
| prophet_xgb | 69.4 | 69.9 | 71.5 | +2.1 | 3.0 % |

`perfect` is the upper bound: what the model could do if the weather were known exactly. `climatology` is the lower bound: what it can do without a weather forecast. `operational` is the most realistic estimate and assumes a good weather forecast. The improvement from the weather is the `climatology` MAE minus the `perfect` MAE: **a positive figure means that knowing the weather helps**, and it is the share of the model's accuracy that rests on knowing the weather.

| Weather mode | Realised weather | Climatology |
| --- | --- | --- |
| perfect (the realised weather) | 30 | 0 |
| operational (realised days 1-16, climatology from 17) | 16 | 14 |
| climatology (climatology for the whole period) | 0 | 30 |

### 9. The worst days

**baseline**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-05 | Saturday | 421 | 166 | -255 | weekend |
| 2026-09-10 | Thursday | 363 | 144 | -219 | no identified cause, possibly an event the model does not know about |
| 2026-09-15 | Tuesday | 15 | 172 | +157 | no identified cause, possibly an event the model does not know about |
| 2026-09-24 | Thursday | 292 | 158 | -134 | the model got climatology weather (horizon 24 days) |
| 2026-09-19 | Saturday | 301 | 176 | -125 | heavy rain 9.3 mm; the model got climatology weather (horizon 19 days); weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-05 | Saturday | 421 | 173 | -248 | weekend |
| 2026-09-10 | Thursday | 363 | 157 | -206 | no identified cause, possibly an event the model does not know about |
| 2026-09-24 | Thursday | 292 | 124 | -168 | the model got climatology weather (horizon 24 days) |
| 2026-09-19 | Saturday | 301 | 136 | -165 | heavy rain 9.3 mm; the model got climatology weather (horizon 19 days); weekend |
| 2026-09-15 | Tuesday | 15 | 163 | +148 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## 8. Limitations

- **Sample size.** One window is 30 days from one origin. They are not 30 independent observations: they all share the same training set and the same month of weather.
- **A single window's verdict is descriptive, not probative.** The actual evidence comes from pooling several windows (`--sweep monthly` or `--sweep rolling`).
- **"No detectable difference" does not mean equivalence.** Read the MDE in section 5 before drawing a conclusion from it.
- **sMAPE does not ground the verdict**, because zero days break it.
- **There is about eight months of data from a single year.** Year-to-year seasonality cannot be learned, so a comparison against another year is impossible.
- **Ticket data is not used as a feature**, because it does not exist for the future.
- **Venue 1: the training window opens with 21 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
- **Venue 2: the training window opens with 7 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
