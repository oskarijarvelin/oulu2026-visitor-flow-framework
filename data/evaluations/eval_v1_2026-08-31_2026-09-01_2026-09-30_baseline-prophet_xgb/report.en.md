# Forecast evaluation report: 2026-09-01 – 2026-09-30

Run id: `eval_v1_2026-08-31_2026-09-01_2026-09-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-09-01–2026-09-30 (30 days), training ends 2026-08-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 170.4 visitors, the main reference climatology_dow 185.3. No difference was detected: -14.9 visitors per day (95 % interval -61.8…+36.3). This sample (30 days) would only have resolved a difference of 51.2 visitors, i.e. 27.6 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 10,572, actual 14,437, difference -26.8 %, 80 % interval 9,884–15,088. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 166.7 visitors, the main reference climatology_dow 185.3. No difference was detected: -18.6 visitors per day (95 % interval -45.1…+6.5). This sample (30 days) would only have resolved a difference of 33.5 visitors, i.e. 18.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 12,225, actual 14,437, difference -15.3 %, 80 % interval 11,365–40,543. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 62.1 visitors, the main reference climatology_dow 63.9. No difference was detected: -1.8 visitors per day (95 % interval -6.0…+3.9). This sample (30 days) would only have resolved a difference of 14.2 visitors, i.e. 22.2 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,345, actual 4,894, difference -11.2 %, 80 % interval 4,345–17,058. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 71.9 visitors, the main reference climatology_dow 63.9. No difference was detected: +8.0 visitors per day (95 % interval -6.7…+27.1). This sample (30 days) would only have resolved a difference of 23.5 visitors, i.e. 36.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 3,966, actual 4,894, difference -18.9 %, 80 % interval 3,966–12,326. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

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
| 2 (Kaupungintalo) | 2026-01-01 | 243 | 13 | 12 | 95.66 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 10,572 | 14,437 | -3,865 | -26.8 % | 9,884 – 15,088 | yes | 6,020 – 20,050 |
| climatology_dow | 13,589 | 14,437 | -848 | -5.9 % | 13,143 – 16,964 | yes | 8,916 – 23,816 |
| moving_average_28d | 13,146 | 14,437 | -1,291 | -8.9 % | 11,729 – 16,008 | yes | 7,400 – 21,938 |
| prophet_xgb | 12,225 | 14,437 | -2,212 | -15.3 % | 11,365 – 40,543 | yes | 6,319 – 29,490 |
| seasonal_naive | 10,640 | 14,437 | -3,797 | -26.3 % | 10,219 – 14,454 | yes | 5,571 – 20,624 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 170.4 | 272.3 | 1.013 | -128.8 | 28.1 | 85.2 | 53.2 | 0.87 | 33.3 | 30 |
| baseline | 1-7 | 45.0 | 60.3 | 0.268 | +37.4 | 10.8 | 22.5 | 22.1 | 1.00 | 15.8 | 7 |
| baseline | 8-14 | 118.9 | 177.1 | 0.707 | -98.8 | 19.9 | 59.4 | 39.1 | 0.86 | 28.5 | 7 |
| baseline | 15-30 | 247.8 | 351.7 | 1.473 | -214.7 | 39.2 | 123.9 | 73.0 | 0.81 | 43.1 | 16 |
| climatology_dow | all | 185.3 | 260.2 | 1.101 | -28.3 | 29.1 | 92.6 | 61.9 | 0.63 | 36.5 | 30 |
| climatology_dow | 1-7 | 136.4 | 149.3 | 0.811 | +136.4 | 13.8 | 68.2 | 43.8 | 0.57 | 36.7 | 7 |
| climatology_dow | 8-14 | 161.6 | 180.7 | 0.961 | +42.4 | 28.9 | 80.8 | 37.5 | 0.57 | 36.3 | 7 |
| climatology_dow | 15-30 | 217.0 | 320.8 | 1.290 | -131.2 | 35.9 | 108.5 | 80.5 | 0.69 | 36.5 | 16 |
| moving_average_28d | all | 189.0 | 259.5 | 1.124 | -43.0 | 28.3 | 94.5 | 59.8 | 0.73 | 38.3 | 30 |
| moving_average_28d | 1-7 | 120.6 | 144.8 | 0.717 | +120.6 | 19.5 | 60.3 | 35.6 | 0.71 | 34.7 | 7 |
| moving_average_28d | 8-14 | 137.1 | 150.8 | 0.815 | +26.6 | 15.7 | 68.5 | 31.4 | 0.86 | 32.8 | 7 |
| moving_average_28d | 15-30 | 241.6 | 327.4 | 1.436 | -145.1 | 37.6 | 120.8 | 82.8 | 0.69 | 42.4 | 16 |
| prophet_xgb | all | 166.7 | 258.7 | 0.991 | -73.7 | 27.4 | 83.3 | 55.1 | 0.87 | 32.5 | 30 |
| prophet_xgb | 1-7 | 79.3 | 94.0 | 0.472 | +79.3 | 9.6 | 39.7 | 63.4 | 1.00 | 23.0 | 7 |
| prophet_xgb | 8-14 | 131.8 | 163.7 | 0.783 | -40.1 | 20.6 | 65.9 | 35.5 | 0.86 | 31.6 | 7 |
| prophet_xgb | 15-30 | 220.2 | 331.5 | 1.309 | -155.4 | 38.2 | 110.1 | 60.0 | 0.81 | 37.1 | 16 |
| seasonal_naive | all | 192.1 | 290.9 | 1.142 | -126.6 | 30.8 | 96.0 | 72.1 | 0.80 | 38.9 | 30 |
| seasonal_naive | 1-7 | 62.3 | 76.6 | 0.370 | +34.9 | 12.4 | 31.1 | 35.5 | 1.00 | 20.9 | 7 |
| seasonal_naive | 8-14 | 110.3 | 162.5 | 0.656 | -59.1 | 22.8 | 55.1 | 27.5 | 1.00 | 24.6 | 7 |
| seasonal_naive | 15-30 | 284.7 | 380.2 | 1.692 | -226.7 | 42.5 | 142.3 | 107.5 | 0.62 | 52.9 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 185.3). The references' MAE: seasonal_naive 192.1, moving_average_28d 189.0, climatology_dow 185.3.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -14.9 | -61.8 … +36.3 | no detectable difference from the reference | 0.080 | -0.169 … 0.360 | 51.2 | 27.6 % | -0.49 | 0.632 | 1.000 |
| prophet_xgb | -18.6 | -45.1 … +6.5 | no detectable difference from the reference | 0.100 | -0.031 … 0.252 | 33.5 | 18.1 % | -1.15 | 0.287 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.87 (26/30) | 0.69 … 0.96 | calibrated | -128.8 | -283.3 … -48.7 | -26.8 % | systematically underestimates |
| prophet_xgb | 0.87 (26/30) | 0.69 … 0.96 | calibrated | -73.7 | -234.9 … +5.5 | -15.3 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 181.5 | 170.4 | 172.1 | -9.4 | -5.5 % |
| prophet_xgb | 183.5 | 166.7 | 182.1 | -1.3 | -0.7 % |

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
| 2026-09-17 | Thursday | 1,226 | 382 | -844 | the model got climatology weather (horizon 17 days) |
| 2026-09-23 | Wednesday | 996 | 359 | -637 | the model got climatology weather (horizon 23 days) |
| 2026-09-22 | Tuesday | 1,012 | 388 | -624 | the model got climatology weather (horizon 22 days) |
| 2026-09-18 | Friday | 845 | 409 | -436 | the model got climatology weather (horizon 18 days) |
| 2026-09-10 | Thursday | 658 | 273 | -385 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-17 | Thursday | 1,226 | 445 | -781 | the model got climatology weather (horizon 17 days) |
| 2026-09-23 | Wednesday | 996 | 367 | -629 | the model got climatology weather (horizon 23 days) |
| 2026-09-22 | Tuesday | 1,012 | 411 | -601 | the model got climatology weather (horizon 22 days) |
| 2026-09-18 | Friday | 845 | 439 | -406 | the model got climatology weather (horizon 18 days) |
| 2026-09-10 | Thursday | 658 | 321 | -337 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,345 | 4,894 | -549 | -11.2 % | 4,345 – 17,058 | yes | 1,820 – 9,782 |
| climatology_dow | 5,057 | 4,894 | +163 | +3.3 % | 4,476 – 5,711 | yes | 2,261 – 8,039 |
| moving_average_28d | 4,798 | 4,894 | -96 | -2.0 % | 4,144 – 5,780 | yes | 464 – 9,008 |
| prophet_xgb | 3,966 | 4,894 | -928 | -18.9 % | 3,966 – 12,326 | yes | 1,744 – 10,100 |
| seasonal_naive | 4,448 | 4,894 | -446 | -9.1 % | 4,164 – 26,352 | yes | 1,982 – 8,406 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 62.1 | 85.9 | 0.650 | -18.3 | 12.2 | 31.1 | 16.7 | 0.93 | 39.6 | 30 |
| baseline | 1-7 | 69.4 | 99.9 | 0.726 | -37.9 | 12.1 | 34.7 | 15.7 | 0.86 | 33.1 | 7 |
| baseline | 8-14 | 49.8 | 79.7 | 0.521 | -22.4 | 10.8 | 24.9 | 18.7 | 1.00 | 30.2 | 7 |
| baseline | 15-30 | 64.4 | 81.8 | 0.673 | -7.9 | 12.9 | 32.2 | 16.3 | 0.94 | 46.6 | 16 |
| climatology_dow | all | 63.9 | 86.0 | 0.668 | +5.4 | 11.7 | 32.0 | 16.7 | 0.83 | 44.0 | 30 |
| climatology_dow | 1-7 | 77.5 | 102.7 | 0.810 | -18.0 | 10.9 | 38.7 | 24.9 | 0.86 | 42.0 | 7 |
| climatology_dow | 8-14 | 46.6 | 73.0 | 0.488 | -13.4 | 10.1 | 23.3 | 17.3 | 0.86 | 31.6 | 7 |
| climatology_dow | 15-30 | 65.6 | 83.3 | 0.685 | +23.9 | 12.7 | 32.8 | 12.8 | 0.81 | 50.2 | 16 |
| moving_average_28d | all | 78.7 | 102.1 | 0.822 | -3.2 | 15.4 | 39.3 | 20.3 | 0.80 | 56.5 | 30 |
| moving_average_28d | 1-7 | 98.8 | 125.7 | 1.033 | -23.8 | 17.0 | 49.4 | 29.3 | 0.71 | 60.7 | 7 |
| moving_average_28d | 8-14 | 75.5 | 101.7 | 0.789 | -19.2 | 17.1 | 37.7 | 21.2 | 0.71 | 50.9 | 7 |
| moving_average_28d | 15-30 | 71.2 | 90.0 | 0.745 | +12.8 | 13.9 | 35.6 | 15.9 | 0.88 | 57.2 | 16 |
| prophet_xgb | all | 71.9 | 94.6 | 0.751 | -30.9 | 12.7 | 35.9 | 21.9 | 0.77 | 71.0 | 30 |
| prophet_xgb | 1-7 | 68.3 | 99.1 | 0.714 | -11.5 | 11.8 | 34.2 | 22.9 | 0.71 | 58.8 | 7 |
| prophet_xgb | 8-14 | 51.8 | 77.5 | 0.541 | -16.7 | 10.9 | 25.9 | 22.6 | 0.86 | 53.2 | 7 |
| prophet_xgb | 15-30 | 82.2 | 99.3 | 0.859 | -45.6 | 13.9 | 41.1 | 21.2 | 0.75 | 84.1 | 16 |
| seasonal_naive | all | 76.1 | 102.7 | 0.796 | -14.9 | 14.0 | 38.1 | 34.9 | 0.70 | 57.8 | 30 |
| seasonal_naive | 1-7 | 95.4 | 126.7 | 0.998 | -33.1 | 12.3 | 47.7 | 48.3 | 0.71 | 61.4 | 7 |
| seasonal_naive | 8-14 | 48.3 | 65.9 | 0.505 | -28.6 | 10.9 | 24.1 | 27.6 | 0.86 | 39.6 | 7 |
| seasonal_naive | 15-30 | 79.9 | 104.2 | 0.835 | -0.9 | 16.1 | 39.9 | 32.2 | 0.62 | 64.2 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 63.9). The references' MAE: seasonal_naive 76.1, moving_average_28d 78.7, climatology_dow 63.9.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -1.8 | -6.0 … +3.9 | no detectable difference from the reference | 0.028 | -0.067 … 0.091 | 14.2 | 22.2 % | -0.55 | 0.396 | 1.000 |
| prophet_xgb | +8.0 | -6.7 … +27.1 | no detectable difference from the reference | -0.124 | -0.511 … 0.093 | 23.5 | 36.8 % | 0.76 | 0.452 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.93 (28/30) | 0.78 … 0.99 | calibrated | -18.3 | -42.3 … +10.4 | -11.2 % | no systematic bias |
| prophet_xgb | 0.77 (23/30) | 0.58 … 0.90 | calibrated | -30.9 | -67.6 … +0.5 | -18.9 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 64.9 | 62.1 | 61.6 | -3.3 | -5.4 % |
| prophet_xgb | 69.8 | 71.9 | 72.5 | +2.7 | 3.7 % |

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
| 2026-09-05 | Saturday | 421 | 185 | -236 | weekend |
| 2026-09-10 | Thursday | 363 | 166 | -197 | no identified cause, possibly an event the model does not know about |
| 2026-09-15 | Tuesday | 15 | 187 | +172 | no identified cause, possibly an event the model does not know about |
| 2026-09-24 | Thursday | 292 | 159 | -133 | the model got climatology weather (horizon 24 days) |
| 2026-09-19 | Saturday | 301 | 175 | -126 | heavy rain 9.3 mm; the model got climatology weather (horizon 19 days); weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-09-05 | Saturday | 421 | 194 | -227 | weekend |
| 2026-09-24 | Thursday | 292 | 109 | -183 | the model got climatology weather (horizon 24 days) |
| 2026-09-10 | Thursday | 363 | 184 | -179 | no identified cause, possibly an event the model does not know about |
| 2026-09-19 | Saturday | 301 | 134 | -167 | heavy rain 9.3 mm; the model got climatology weather (horizon 19 days); weekend |
| 2026-09-15 | Tuesday | 15 | 166 | +151 | no identified cause, possibly an event the model does not know about |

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
