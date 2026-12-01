# Forecast evaluation report: 2026-11-01 – 2026-11-30

Run id: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-11-01–2026-11-30 (30 days), training ends 2026-10-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 257.2 visitors, the main reference climatology_dow 301.9. No difference was detected: -44.7 visitors per day (95 % interval -122.5…+19.6). This sample (21 days) would only have resolved a difference of 57.0 visitors, i.e. 18.9 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,140, actual 14,172, difference -21.4 %, 80 % interval 8,314–13,294. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 251.3 visitors, the main reference climatology_dow 301.9. No difference was detected: -50.5 visitors per day (95 % interval -111.0…+1.3). This sample (21 days) would only have resolved a difference of 49.5 visitors, i.e. 16.4 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 10,815, actual 14,172, difference -23.7 %, 80 % interval 7,021–12,080. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 88.7 visitors, the main reference climatology_dow 78.2. The model loses to the reference statistically: a difference of +10.4 visitors per day (95 % interval +3.0…+24.6). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 16.4 visitors, i.e. 21.0 % of the reference's MAE. The total for the period: forecast 3,882, actual 5,925, difference -34.5 %, 80 % interval 3,405–4,696. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 103.5 visitors, the main reference climatology_dow 78.2. The model loses to the reference statistically: a difference of +25.3 visitors per day (95 % interval +5.0…+54.7). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 25.2 visitors, i.e. 32.2 % of the reference's MAE. The total for the period: forecast 3,077, actual 5,925, difference -48.1 %, 80 % interval 2,928–6,271. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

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
| baseline | 11,140 | 14,172 | -3,032 | -21.4 % | 8,314 – 13,294 | no | 5,716 – 15,784 |
| climatology_dow | 9,285 | 14,172 | -4,887 | -34.5 % | 7,569 – 11,150 | no | 5,373 – 13,772 |
| moving_average_28d | 8,157 | 14,172 | -6,015 | -42.4 % | 6,253 – 9,828 | no | 4,260 – 12,937 |
| prophet_xgb | 10,815 | 14,172 | -3,357 | -23.7 % | 7,021 – 12,080 | no | 4,968 – 14,368 |
| seasonal_naive | 7,791 | 14,172 | -6,381 | -45.0 % | 6,285 – 11,024 | no | 3,582 – 14,341 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** prophet_xgb (median relative error 0.72). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 257.2 | 374.3 | 1.489 | -144.4 | 52.7 | 128.6 | 95.7 | 0.57 | 42.1 | 21 |
| baseline | 1-7 | 168.3 | 214.5 | 0.975 | +168.3 | 79.6 | 84.2 | 40.7 | 0.50 | 88.8 | 2 |
| baseline | 8-14 | 610.8 | 782.3 | 3.536 | -528.8 | 85.0 | 305.4 | 333.4 | 0.33 | 55.0 | 3 |
| baseline | 15-30 | 202.0 | 251.7 | 1.169 | -111.4 | 43.3 | 101.0 | 58.0 | 0.62 | 33.8 | 16 |
| climatology_dow | all | 301.9 | 432.8 | 1.748 | -232.7 | 54.5 | 150.9 | 139.5 | 0.43 | 50.1 | 21 |
| climatology_dow | 1-7 | 201.1 | 253.2 | 1.164 | +201.1 | 94.7 | 100.5 | 43.1 | 0.50 | 92.8 | 2 |
| climatology_dow | 8-14 | 681.4 | 875.5 | 3.945 | -681.4 | 89.5 | 340.7 | 418.1 | 0.33 | 65.2 | 3 |
| climatology_dow | 15-30 | 243.3 | 306.9 | 1.409 | -202.8 | 42.9 | 121.7 | 99.3 | 0.44 | 42.0 | 16 |
| moving_average_28d | all | 351.9 | 501.8 | 2.037 | -286.4 | 56.2 | 176.0 | 171.1 | 0.38 | 59.0 | 21 |
| moving_average_28d | 1-7 | 231.9 | 263.7 | 1.343 | +231.9 | 85.1 | 116.0 | 46.2 | 0.50 | 101.1 | 2 |
| moving_average_28d | 8-14 | 811.9 | 1,021.5 | 4.701 | -811.9 | 100.5 | 406.0 | 533.7 | 0.33 | 86.2 | 3 |
| moving_average_28d | 15-30 | 280.7 | 355.1 | 1.625 | -252.7 | 44.3 | 140.3 | 118.7 | 0.38 | 48.7 | 16 |
| prophet_xgb | all | 251.3 | 371.6 | 1.455 | -159.9 | 52.7 | 125.7 | 108.7 | 0.43 | 41.9 | 21 |
| prophet_xgb | 1-7 | 149.8 | 191.1 | 0.867 | +118.7 | 67.3 | 74.9 | 31.8 | 0.50 | 87.1 | 2 |
| prophet_xgb | 8-14 | 600.3 | 792.6 | 3.475 | -569.5 | 89.9 | 300.1 | 369.4 | 0.33 | 53.0 | 3 |
| prophet_xgb | 15-30 | 198.6 | 242.6 | 1.150 | -117.9 | 43.9 | 99.3 | 69.4 | 0.44 | 34.2 | 16 |
| seasonal_naive | all | 359.5 | 506.6 | 2.081 | -303.9 | 54.6 | 179.7 | 158.3 | 0.52 | 63.9 | 21 |
| seasonal_naive | 1-7 | 195.5 | 196.0 | 1.132 | +195.5 | 42.0 | 97.8 | 47.3 | 0.50 | 101.5 | 2 |
| seasonal_naive | 8-14 | 799.3 | 1,029.7 | 4.628 | -799.3 | 101.8 | 399.7 | 555.7 | 0.33 | 84.2 | 3 |
| seasonal_naive | 15-30 | 297.5 | 365.1 | 1.722 | -273.4 | 47.3 | 148.8 | 97.6 | 0.56 | 55.3 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 301.9). The references' MAE: seasonal_naive 359.5, moving_average_28d 351.9, climatology_dow 301.9.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -44.7 | -122.5 … +19.6 | no detectable difference from the reference | 0.148 | -0.120 … 0.292 | 57.0 | 18.9 % | -1.00 | 0.358 | 0.684 |
| prophet_xgb | -50.5 | -111.0 … +1.3 | no detectable difference from the reference | 0.167 | -0.008 … 0.264 | 49.5 | 16.4 % | -1.39 | 0.261 | 0.684 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.57 (12/21) | 0.34 … 0.78 | too narrow | -144.4 | -361.0 … +14.9 | -21.4 % | no systematic bias |
| prophet_xgb | 0.43 (9/21) | 0.22 … 0.66 | too narrow | -159.9 | -379.5 … +13.2 | -23.7 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 260.1 | 257.2 | 257.6 | -2.6 | -1.0 % |
| prophet_xgb | 259.6 | 251.3 | 254.1 | -5.5 | -2.2 % |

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
| 2026-11-14 | Saturday | 2,027 | 748 | -1,279 | weekend |
| 2026-11-15 | Sunday | 994 | 446 | -548 | weekend |
| 2026-11-21 | Saturday | 1,170 | 705 | -465 | the model got climatology weather (horizon 21 days); weekend |
| 2026-11-13 | Friday | 1,040 | 609 | -431 | heavy rain 10.9 mm |
| 2026-11-24 | Tuesday | 195 | 575 | +380 | the model got climatology weather (horizon 24 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | Saturday | 2,027 | 735 | -1,292 | weekend |
| 2026-11-15 | Sunday | 994 | 454 | -540 | weekend |
| 2026-11-13 | Friday | 1,040 | 577 | -463 | heavy rain 10.9 mm |
| 2026-11-21 | Saturday | 1,170 | 770 | -400 | the model got climatology weather (horizon 21 days); weekend |
| 2026-11-24 | Tuesday | 195 | 550 | +355 | the model got climatology weather (horizon 24 days) |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 3,882 | 5,925 | -2,043 | -34.5 % | 3,405 – 4,696 | no | 2,028 – 6,964 |
| climatology_dow | 4,708 | 5,925 | -1,217 | -20.5 % | 3,878 – 4,942 | no | 2,332 – 7,157 |
| moving_average_28d | 3,495 | 5,925 | -2,430 | -41.0 % | 2,789 – 3,665 | no | 402 – 5,629 |
| prophet_xgb | 3,077 | 5,925 | -2,848 | -48.1 % | 2,928 – 6,271 | yes | 1,618 – 6,601 |
| seasonal_naive | 2,471 | 5,925 | -3,454 | -58.3 % | 2,180 – 4,134 | no | 1,185 – 4,698 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 88.7 | 146.4 | 1.009 | -68.1 | 13.3 | 44.3 | 36.3 | 0.67 | 45.5 | 30 |
| baseline | 1-7 | 80.1 | 114.5 | 0.912 | -56.8 | 12.1 | 40.0 | 29.0 | 0.71 | 43.1 | 7 |
| baseline | 8-14 | 71.1 | 91.2 | 0.810 | -28.7 | 10.2 | 35.6 | 15.2 | 0.57 | 48.0 | 7 |
| baseline | 15-30 | 100.1 | 175.5 | 1.140 | -90.3 | 15.2 | 50.0 | 48.6 | 0.69 | 45.4 | 16 |
| climatology_dow | all | 78.2 | 127.4 | 0.891 | -40.6 | 12.1 | 39.1 | 30.1 | 0.73 | 40.8 | 30 |
| climatology_dow | 1-7 | 78.4 | 96.5 | 0.893 | -23.9 | 10.6 | 39.2 | 19.5 | 0.57 | 45.6 | 7 |
| climatology_dow | 8-14 | 62.7 | 80.1 | 0.714 | -7.3 | 8.9 | 31.4 | 15.1 | 0.86 | 41.8 | 7 |
| climatology_dow | 15-30 | 84.9 | 153.5 | 0.967 | -62.4 | 14.2 | 42.4 | 41.2 | 0.75 | 38.3 | 16 |
| moving_average_28d | all | 118.9 | 169.6 | 1.354 | -81.0 | 18.7 | 59.5 | 60.2 | 0.47 | 70.4 | 30 |
| moving_average_28d | 1-7 | 104.6 | 137.0 | 1.191 | -69.6 | 17.5 | 52.3 | 45.5 | 0.57 | 61.5 | 7 |
| moving_average_28d | 8-14 | 95.8 | 122.0 | 1.091 | -53.1 | 15.9 | 47.9 | 38.9 | 0.43 | 67.5 | 7 |
| moving_average_28d | 15-30 | 135.2 | 198.0 | 1.540 | -98.2 | 20.5 | 67.6 | 75.9 | 0.44 | 75.6 | 16 |
| prophet_xgb | all | 103.5 | 159.7 | 1.178 | -94.9 | 14.4 | 51.7 | 37.8 | 0.53 | 76.6 | 30 |
| prophet_xgb | 1-7 | 76.0 | 113.7 | 0.865 | -60.7 | 13.4 | 38.0 | 33.3 | 0.57 | 60.1 | 7 |
| prophet_xgb | 8-14 | 71.2 | 104.1 | 0.811 | -49.9 | 11.4 | 35.6 | 28.0 | 0.57 | 47.4 | 7 |
| prophet_xgb | 15-30 | 129.6 | 193.4 | 1.476 | -129.6 | 16.2 | 64.8 | 44.0 | 0.50 | 96.6 | 16 |
| seasonal_naive | all | 120.4 | 191.7 | 1.371 | -115.1 | 15.8 | 60.2 | 77.2 | 0.53 | 71.1 | 30 |
| seasonal_naive | 1-7 | 112.7 | 165.4 | 1.283 | -101.9 | 14.0 | 56.4 | 74.2 | 0.43 | 73.3 | 7 |
| seasonal_naive | 8-14 | 90.4 | 144.2 | 1.030 | -85.3 | 12.8 | 45.2 | 54.7 | 0.71 | 57.1 | 7 |
| seasonal_naive | 15-30 | 136.9 | 218.8 | 1.559 | -134.0 | 17.9 | 68.4 | 88.4 | 0.50 | 76.2 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 78.2). The references' MAE: seasonal_naive 120.4, moving_average_28d 118.9, climatology_dow 78.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +10.4 | +3.0 … +24.6 | worse than the reference | -0.134 | -0.273 … -0.042 | 16.4 | 21.0 % | 1.47 | 0.184 | 0.684 |
| prophet_xgb | +25.3 | +5.0 … +54.7 | worse than the reference | -0.323 | -0.628 … -0.069 | 25.2 | 32.2 % | 1.74 | 0.171 | 0.684 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.67 (20/30) | 0.47 … 0.83 | calibrated | -68.1 | -127.0 … -33.4 | -34.5 % | systematically underestimates |
| prophet_xgb | 0.53 (16/30) | 0.34 … 0.72 | too narrow | -94.9 | -159.5 … -52.8 | -48.1 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 85.7 | 88.7 | 88.4 | +2.7 | 3.0 % |
| prophet_xgb | 101.9 | 103.5 | 110.7 | +8.8 | 8.0 % |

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
| 2026-11-19 | Thursday | 713 | 145 | -568 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 148 | -269 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-24 | Tuesday | 384 | 156 | -228 | the model got climatology weather (horizon 24 days) |
| 2026-11-04 | Wednesday | 363 | 143 | -220 | no identified cause, possibly an event the model does not know about |
| 2026-11-03 | Tuesday | 344 | 156 | -188 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | Thursday | 713 | 135 | -578 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 100 | -317 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-24 | Tuesday | 384 | 130 | -254 | the model got climatology weather (horizon 24 days) |
| 2026-11-04 | Wednesday | 363 | 142 | -221 | no identified cause, possibly an event the model does not know about |
| 2026-11-03 | Tuesday | 344 | 151 | -193 | no identified cause, possibly an event the model does not know about |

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
