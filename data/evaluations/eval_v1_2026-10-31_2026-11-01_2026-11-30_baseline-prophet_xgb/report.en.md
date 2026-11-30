# Forecast evaluation report: 2026-11-01 – 2026-11-30

Run id: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-11-01–2026-11-30 (30 days), training ends 2026-10-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 248.2 visitors, the main reference climatology_dow 301.9. No difference was detected: -53.7 visitors per day (95 % interval -141.0…+23.4). This sample (21 days) would only have resolved a difference of 66.6 visitors, i.e. 22.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,512, actual 14,172, difference -18.8 %, 80 % interval 8,550–14,030. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 247.1 visitors, the main reference climatology_dow 301.9. No difference was detected: -54.7 visitors per day (95 % interval -124.8…+14.2). This sample (21 days) would only have resolved a difference of 58.1 visitors, i.e. 19.3 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,312, actual 14,172, difference -20.2 %, 80 % interval 7,400–12,879. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 84.8 visitors, the main reference climatology_dow 78.2. The model loses to the reference statistically: a difference of +6.6 visitors per day (95 % interval +2.4…+12.2). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 12.7 visitors, i.e. 16.2 % of the reference's MAE. The total for the period: forecast 4,217, actual 5,925, difference -28.8 %, 80 % interval 3,610–5,128. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 96.3 visitors, the main reference climatology_dow 78.2. The model loses to the reference statistically: a difference of +18.1 visitors per day (95 % interval +1.0…+44.3). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 22.4 visitors, i.e. 28.6 % of the reference's MAE. The total for the period: forecast 3,355, actual 5,925, difference -43.4 %, 80 % interval 3,153–5,782. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-10-31**
- Test period: **2026-11-01 – 2026-11-30** (30 days, horizons 1–30)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 304 | 21 | 12 | 172.73 |
| 2 (Kaupungintalo) | 2026-01-01 | 301 | 13 | 12 | 87.82 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 11,512 | 14,172 | -2,660 | -18.8 % | 8,550 – 14,030 | no | 5,821 – 16,614 |
| climatology_dow | 9,285 | 14,172 | -4,887 | -34.5 % | 7,569 – 11,150 | no | 5,373 – 13,772 |
| moving_average_28d | 8,157 | 14,172 | -6,015 | -42.4 % | 6,253 – 9,828 | no | 4,260 – 12,937 |
| prophet_xgb | 11,312 | 14,172 | -2,860 | -20.2 % | 7,400 – 12,879 | no | 5,195 – 15,037 |
| seasonal_naive | 7,791 | 14,172 | -6,381 | -45.0 % | 6,285 – 11,024 | no | 3,582 – 14,341 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** prophet_xgb (median relative error 0.73). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 248.2 | 357.6 | 1.437 | -126.7 | 52.7 | 124.1 | 86.1 | 0.62 | 40.8 | 21 |
| baseline | 1-7 | 161.3 | 214.9 | 0.934 | +161.3 | 80.2 | 80.6 | 34.7 | 0.50 | 86.3 | 2 |
| baseline | 8-14 | 583.4 | 735.7 | 3.378 | -506.3 | 83.3 | 291.7 | 331.5 | 0.33 | 52.4 | 3 |
| baseline | 15-30 | 196.2 | 246.0 | 1.136 | -91.5 | 43.5 | 98.1 | 46.5 | 0.69 | 32.9 | 16 |
| climatology_dow | all | 301.9 | 432.8 | 1.748 | -232.7 | 54.5 | 150.9 | 139.5 | 0.43 | 50.1 | 21 |
| climatology_dow | 1-7 | 201.1 | 253.2 | 1.164 | +201.1 | 94.7 | 100.5 | 43.1 | 0.50 | 92.8 | 2 |
| climatology_dow | 8-14 | 681.4 | 875.5 | 3.945 | -681.4 | 89.5 | 340.7 | 418.1 | 0.33 | 65.2 | 3 |
| climatology_dow | 15-30 | 243.3 | 306.9 | 1.409 | -202.8 | 42.9 | 121.7 | 99.3 | 0.44 | 42.0 | 16 |
| moving_average_28d | all | 351.9 | 501.8 | 2.037 | -286.4 | 56.2 | 176.0 | 171.1 | 0.38 | 59.0 | 21 |
| moving_average_28d | 1-7 | 231.9 | 263.7 | 1.343 | +231.9 | 85.1 | 116.0 | 46.2 | 0.50 | 101.1 | 2 |
| moving_average_28d | 8-14 | 811.9 | 1,021.5 | 4.701 | -811.9 | 100.5 | 406.0 | 533.7 | 0.33 | 86.2 | 3 |
| moving_average_28d | 15-30 | 280.7 | 355.1 | 1.625 | -252.7 | 44.3 | 140.3 | 118.7 | 0.38 | 48.7 | 16 |
| prophet_xgb | all | 247.1 | 368.7 | 1.431 | -136.2 | 52.1 | 123.6 | 103.8 | 0.52 | 40.8 | 21 |
| prophet_xgb | 1-7 | 162.6 | 198.0 | 0.941 | +113.0 | 68.7 | 81.3 | 28.3 | 0.50 | 91.3 | 2 |
| prophet_xgb | 8-14 | 603.5 | 789.9 | 3.494 | -564.7 | 88.8 | 301.7 | 372.2 | 0.33 | 53.7 | 3 |
| prophet_xgb | 15-30 | 190.9 | 237.7 | 1.105 | -87.0 | 43.1 | 95.4 | 62.8 | 0.56 | 32.1 | 16 |
| seasonal_naive | all | 359.5 | 506.6 | 2.081 | -303.9 | 54.6 | 179.7 | 158.3 | 0.52 | 63.9 | 21 |
| seasonal_naive | 1-7 | 195.5 | 196.0 | 1.132 | +195.5 | 42.0 | 97.8 | 47.3 | 0.50 | 101.5 | 2 |
| seasonal_naive | 8-14 | 799.3 | 1,029.7 | 4.628 | -799.3 | 101.8 | 399.7 | 555.7 | 0.33 | 84.2 | 3 |
| seasonal_naive | 15-30 | 297.5 | 365.1 | 1.722 | -273.4 | 47.3 | 148.8 | 97.6 | 0.56 | 55.3 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 301.9). The references' MAE: seasonal_naive 359.5, moving_average_28d 351.9, climatology_dow 301.9.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -53.7 | -141.0 … +23.4 | no detectable difference from the reference | 0.178 | -0.144 … 0.338 | 66.6 | 22.1 % | -1.04 | 0.328 | 0.733 |
| prophet_xgb | -54.7 | -124.8 … +14.2 | no detectable difference from the reference | 0.181 | -0.086 … 0.302 | 58.1 | 19.3 % | -1.28 | 0.264 | 0.733 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.62 (13/21) | 0.38 … 0.82 | calibrated | -126.7 | -344.6 … +40.3 | -18.8 % | no systematic bias |
| prophet_xgb | 0.52 (11/21) | 0.30 … 0.74 | too narrow | -136.2 | -372.3 … +48.7 | -20.2 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 243.9 | 248.2 | 254.7 | +10.7 | 4.2 % |
| prophet_xgb | 257.9 | 247.1 | 253.1 | -4.8 | -1.9 % |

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
| 2026-11-14 | Saturday | 2,027 | 839 | -1,188 | weekend |
| 2026-11-15 | Sunday | 994 | 425 | -569 | weekend |
| 2026-11-13 | Friday | 1,040 | 593 | -447 | heavy rain 10.9 mm |
| 2026-11-24 | Tuesday | 195 | 605 | +410 | the model got climatology weather (horizon 24 days) |
| 2026-11-21 | Saturday | 1,170 | 762 | -408 | the model got climatology weather (horizon 21 days); weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | Saturday | 2,027 | 743 | -1,284 | weekend |
| 2026-11-15 | Sunday | 994 | 462 | -532 | weekend |
| 2026-11-13 | Friday | 1,040 | 572 | -468 | heavy rain 10.9 mm |
| 2026-11-21 | Saturday | 1,170 | 779 | -391 | the model got climatology weather (horizon 21 days); weekend |
| 2026-11-24 | Tuesday | 195 | 572 | +377 | the model got climatology weather (horizon 24 days) |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,217 | 5,925 | -1,708 | -28.8 % | 3,610 – 5,128 | no | 2,098 – 7,315 |
| climatology_dow | 4,708 | 5,925 | -1,217 | -20.5 % | 3,878 – 4,942 | no | 2,332 – 7,157 |
| moving_average_28d | 3,495 | 5,925 | -2,430 | -41.0 % | 2,789 – 3,665 | no | 402 – 5,629 |
| prophet_xgb | 3,355 | 5,925 | -2,570 | -43.4 % | 3,153 – 5,782 | no | 1,770 – 7,792 |
| seasonal_naive | 2,471 | 5,925 | -3,454 | -58.3 % | 2,180 – 4,134 | no | 1,185 – 4,698 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 84.8 | 138.4 | 0.966 | -56.9 | 13.2 | 42.4 | 33.8 | 0.70 | 44.2 | 30 |
| baseline | 1-7 | 85.7 | 118.4 | 0.976 | -58.4 | 12.5 | 42.8 | 33.4 | 0.71 | 46.2 | 7 |
| baseline | 8-14 | 70.3 | 86.5 | 0.801 | -19.8 | 9.7 | 35.2 | 13.5 | 0.71 | 48.5 | 7 |
| baseline | 15-30 | 90.8 | 162.9 | 1.034 | -72.6 | 15.0 | 45.4 | 42.9 | 0.69 | 41.4 | 16 |
| climatology_dow | all | 78.2 | 127.4 | 0.891 | -40.6 | 12.1 | 39.1 | 30.1 | 0.73 | 40.8 | 30 |
| climatology_dow | 1-7 | 78.4 | 96.5 | 0.893 | -23.9 | 10.6 | 39.2 | 19.5 | 0.57 | 45.6 | 7 |
| climatology_dow | 8-14 | 62.7 | 80.1 | 0.714 | -7.3 | 8.9 | 31.4 | 15.1 | 0.86 | 41.8 | 7 |
| climatology_dow | 15-30 | 84.9 | 153.5 | 0.967 | -62.4 | 14.2 | 42.4 | 41.2 | 0.75 | 38.3 | 16 |
| moving_average_28d | all | 118.9 | 169.6 | 1.354 | -81.0 | 18.7 | 59.5 | 60.2 | 0.47 | 70.4 | 30 |
| moving_average_28d | 1-7 | 104.6 | 137.0 | 1.191 | -69.6 | 17.5 | 52.3 | 45.5 | 0.57 | 61.5 | 7 |
| moving_average_28d | 8-14 | 95.8 | 122.0 | 1.091 | -53.1 | 15.9 | 47.9 | 38.9 | 0.43 | 67.5 | 7 |
| moving_average_28d | 15-30 | 135.2 | 198.0 | 1.540 | -98.2 | 20.5 | 67.6 | 75.9 | 0.44 | 75.6 | 16 |
| prophet_xgb | all | 96.3 | 151.8 | 1.097 | -85.7 | 14.0 | 48.2 | 27.8 | 0.67 | 66.7 | 30 |
| prophet_xgb | 1-7 | 74.3 | 110.3 | 0.846 | -56.9 | 13.3 | 37.2 | 28.8 | 0.57 | 59.9 | 7 |
| prophet_xgb | 8-14 | 67.2 | 94.4 | 0.765 | -38.9 | 10.9 | 33.6 | 18.1 | 0.57 | 44.8 | 7 |
| prophet_xgb | 15-30 | 118.7 | 184.4 | 1.352 | -118.7 | 15.6 | 59.4 | 31.6 | 0.75 | 79.2 | 16 |
| seasonal_naive | all | 120.4 | 191.7 | 1.371 | -115.1 | 15.8 | 60.2 | 77.2 | 0.53 | 71.1 | 30 |
| seasonal_naive | 1-7 | 112.7 | 165.4 | 1.283 | -101.9 | 14.0 | 56.4 | 74.2 | 0.43 | 73.3 | 7 |
| seasonal_naive | 8-14 | 90.4 | 144.2 | 1.030 | -85.3 | 12.8 | 45.2 | 54.7 | 0.71 | 57.1 | 7 |
| seasonal_naive | 15-30 | 136.9 | 218.8 | 1.559 | -134.0 | 17.9 | 68.4 | 88.4 | 0.50 | 76.2 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 78.2). The references' MAE: seasonal_naive 120.4, moving_average_28d 118.9, climatology_dow 78.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +6.6 | +2.4 … +12.2 | worse than the reference | -0.085 | -0.166 … -0.031 | 12.7 | 16.2 % | 1.81 | 0.049 | 0.196 |
| prophet_xgb | +18.1 | +1.0 … +44.3 | worse than the reference | -0.232 | -0.504 … -0.013 | 22.4 | 28.6 % | 1.40 | 0.244 | 0.733 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.70 (21/30) | 0.51 … 0.85 | calibrated | -56.9 | -109.1 … -24.2 | -28.8 % | systematically underestimates |
| prophet_xgb | 0.67 (20/30) | 0.47 … 0.83 | calibrated | -85.7 | -148.5 … -44.0 | -43.4 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 83.9 | 84.8 | 83.2 | -0.6 | -0.7 % |
| prophet_xgb | 94.9 | 96.3 | 103.6 | +8.7 | 8.4 % |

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
| 2026-11-19 | Thursday | 713 | 174 | -539 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 173 | -244 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-04 | Wednesday | 363 | 133 | -230 | no identified cause, possibly an event the model does not know about |
| 2026-11-24 | Tuesday | 384 | 194 | -190 | the model got climatology weather (horizon 24 days) |
| 2026-11-03 | Tuesday | 344 | 161 | -183 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | Thursday | 713 | 151 | -562 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 115 | -302 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-24 | Tuesday | 384 | 141 | -243 | the model got climatology weather (horizon 24 days) |
| 2026-11-04 | Wednesday | 363 | 147 | -216 | no identified cause, possibly an event the model does not know about |
| 2026-11-03 | Tuesday | 344 | 161 | -183 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## 8. Limitations

- **Sample size.** One window is 30 days from one origin. They are not 30 independent observations: they all share the same training set and the same month of weather.
- **A single window's verdict is descriptive, not probative.** The actual evidence comes from pooling several windows (`--sweep monthly` or `--sweep rolling`).
- **"No detectable difference" does not mean equivalence.** Read the MDE in section 5 before drawing a conclusion from it.
- **sMAPE does not ground the verdict**, because zero days break it.
- **There is about eight months of data from a single year.** Year-to-year seasonality cannot be learned, so a comparison against another year is impossible.
- **Ticket data is not used as a feature**, because it does not exist for the future.
- **Venue 1: the training window opens with 21 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
- **Venue 1: 9 days are missing from the test period**, with no observation for them.
- **Venue 2: the training window opens with 7 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
