# Forecast evaluation report: 2026-05-01 – 2026-05-31

Run id: `eval_v1_2026-04-30_2026-05-01_2026-05-31_baseline-prophet_xgb`

## 1. Verdict

Window 2026-05-01–2026-05-31 (31 days), training ends 2026-04-30, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 179.5 visitors, the main reference moving_average_28d 187.4. No difference was detected: -7.9 visitors per day (95 % interval -58.5…+23.6). This sample (31 days) would only have resolved a difference of 69.0 visitors, i.e. 36.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,880, actual 14,521, difference -18.2 %, 80 % interval 10,683–13,840. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 188.9 visitors, the main reference moving_average_28d 187.4. No difference was detected: +1.5 visitors per day (95 % interval -41.8…+40.2). This sample (31 days) would only have resolved a difference of 71.1 visitors, i.e. 38.0 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 10,924, actual 14,521, difference -24.8 %, 80 % interval 6,269–10,924. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 67.5 visitors, the main reference climatology_dow 71.2. No difference was detected: -3.7 visitors per day (95 % interval -7.9…+15.8). This sample (31 days) would only have resolved a difference of 25.2 visitors, i.e. 35.4 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,560, actual 5,149, difference -11.4 %, 80 % interval 3,880–6,082. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 72.1 visitors, the main reference climatology_dow 71.2. No difference was detected: +0.9 visitors per day (95 % interval -13.0…+30.9). This sample (31 days) would only have resolved a difference of 32.0 visitors, i.e. 45.0 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,745, actual 5,149, difference -7.8 %, 80 % interval 3,352–20,741. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-04-30**
- Test period: **2026-05-01 – 2026-05-31** (31 days, horizons 1–31)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 120 | 21 | 7 | 144.46 |
| 2 (Kaupungintalo) | 2026-01-01 | 118 | 10 | 7 | 120.51 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 11,880 | 14,521 | -2,641 | -18.2 % | 10,683 – 13,840 | no | 7,585 – 17,753 |
| climatology_dow | 14,067 | 14,521 | -454 | -3.1 % | 14,067 – 25,416 | yes | 12,295 – 33,932 |
| moving_average_28d | 13,564 | 14,521 | -957 | -6.6 % | 11,162 – 14,242 | no | 7,530 – 19,096 |
| prophet_xgb | 10,924 | 14,521 | -3,597 | -24.8 % | 6,269 – 10,924 | no | 4,946 – 11,929 |
| seasonal_naive | 13,102 | 14,521 | -1,419 | -9.8 % | 11,107 – 14,783 | yes | 7,884 – 19,070 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** climatology_dow (median relative error 1.36), prophet_xgb (median relative error 0.63). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 179.5 | 260.2 | 1.242 | -85.2 | 30.9 | 89.7 | 79.0 | 0.65 | 37.4 | 31 |
| baseline | 1-7 | 180.2 | 232.7 | 1.247 | -82.0 | 32.8 | 90.1 | 56.3 | 0.57 | 36.6 | 7 |
| baseline | 8-14 | 207.2 | 267.5 | 1.434 | -185.5 | 32.8 | 103.6 | 94.6 | 0.57 | 43.2 | 7 |
| baseline | 15-30 | 167.8 | 267.8 | 1.162 | -45.2 | 29.3 | 83.9 | 81.9 | 0.71 | 35.4 | 17 |
| climatology_dow | all | 187.6 | 250.8 | 1.298 | -14.7 | 61.8 | 93.8 | 63.0 | 0.48 | 38.0 | 31 |
| climatology_dow | 1-7 | 192.3 | 241.0 | 1.331 | -26.9 | 82.3 | 96.1 | 63.3 | 0.43 | 37.2 | 7 |
| climatology_dow | 8-14 | 170.8 | 207.6 | 1.182 | -100.2 | 28.6 | 85.4 | 54.9 | 0.71 | 35.7 | 7 |
| climatology_dow | 15-30 | 192.5 | 270.2 | 1.333 | +25.6 | 67.0 | 96.3 | 66.2 | 0.41 | 39.3 | 17 |
| moving_average_28d | all | 187.4 | 236.4 | 1.297 | -30.9 | 24.8 | 93.7 | 60.6 | 0.68 | 39.7 | 31 |
| moving_average_28d | 1-7 | 152.8 | 189.4 | 1.058 | -34.8 | 22.7 | 76.4 | 44.9 | 0.71 | 32.3 | 7 |
| moving_average_28d | 8-14 | 196.2 | 227.0 | 1.358 | -108.0 | 32.5 | 98.1 | 43.0 | 0.57 | 38.7 | 7 |
| moving_average_28d | 15-30 | 198.0 | 256.7 | 1.371 | +2.5 | 22.5 | 99.0 | 74.4 | 0.71 | 43.1 | 17 |
| prophet_xgb | all | 188.9 | 274.2 | 1.308 | -116.0 | 30.9 | 94.5 | 125.2 | 0.32 | 42.5 | 31 |
| prophet_xgb | 1-7 | 171.1 | 209.4 | 1.184 | -82.5 | 22.6 | 85.5 | 88.0 | 0.43 | 36.2 | 7 |
| prophet_xgb | 8-14 | 210.2 | 273.8 | 1.455 | -175.6 | 37.7 | 105.1 | 136.3 | 0.29 | 46.8 | 7 |
| prophet_xgb | 15-30 | 187.5 | 296.9 | 1.298 | -105.3 | 31.5 | 93.7 | 135.9 | 0.29 | 43.4 | 17 |
| seasonal_naive | all | 220.9 | 286.8 | 1.529 | -45.8 | 40.6 | 110.4 | 88.5 | 0.48 | 45.5 | 31 |
| seasonal_naive | 1-7 | 268.0 | 309.9 | 1.855 | -66.3 | 53.5 | 134.0 | 105.0 | 0.14 | 56.5 | 7 |
| seasonal_naive | 8-14 | 229.6 | 282.2 | 1.589 | -139.6 | 38.5 | 114.8 | 108.5 | 0.43 | 47.5 | 7 |
| seasonal_naive | 15-30 | 197.9 | 278.7 | 1.370 | +1.3 | 36.1 | 98.9 | 73.5 | 0.65 | 40.1 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **moving_average_28d** (MAE 187.4). The references' MAE: seasonal_naive 220.9, moving_average_28d 187.4, climatology_dow 187.6.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -7.9 | -58.5 … +23.6 | no detectable difference from the reference | 0.042 | -0.131 … 0.293 | 69.0 | 36.8 % | -0.32 | 0.740 | 1.000 |
| prophet_xgb | +1.5 | -41.8 … +40.2 | no detectable difference from the reference | -0.008 | -0.222 … 0.213 | 71.1 | 38.0 % | 0.06 | 0.947 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.65 (20/31) | 0.45 … 0.81 | calibrated | -85.2 | -206.8 … -35.9 | -18.2 % | systematically underestimates |
| prophet_xgb | 0.32 (10/31) | 0.17 … 0.51 | too narrow | -116.0 | -223.5 … -68.3 | -24.8 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 177.4 | 179.5 | 183.9 | +6.5 | 3.5 % |
| prophet_xgb | 187.4 | 188.9 | 196.1 | +8.7 | 4.4 % |

`perfect` is the upper bound: what the model could do if the weather were known exactly. `climatology` is the lower bound: what it can do without a weather forecast. `operational` is the most realistic estimate and assumes a good weather forecast. The improvement from the weather is the `climatology` MAE minus the `perfect` MAE: **a positive figure means that knowing the weather helps**, and it is the share of the model's accuracy that rests on knowing the weather.

| Weather mode | Realised weather | Climatology |
| --- | --- | --- |
| perfect (the realised weather) | 31 | 0 |
| operational (realised days 1-16, climatology from 17) | 16 | 15 |
| climatology (climatology for the whole period) | 0 | 31 |

### 9. The worst days

**baseline**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-15 | Friday | 1,174 | 441 | -733 | no identified cause, possibly an event the model does not know about |
| 2026-05-26 | Tuesday | 890 | 319 | -571 | the model got climatology weather (horizon 26 days) |
| 2026-05-05 | Tuesday | 841 | 364 | -477 | heavy rain 9.6 mm |
| 2026-05-13 | Wednesday | 731 | 269 | -462 | no identified cause, possibly an event the model does not know about |
| 2026-05-30 | Saturday | 265 | 700 | +435 | the model got climatology weather (horizon 30 days); weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-15 | Friday | 1,174 | 338 | -836 | no identified cause, possibly an event the model does not know about |
| 2026-05-26 | Tuesday | 890 | 243 | -647 | the model got climatology weather (horizon 26 days) |
| 2026-05-13 | Wednesday | 731 | 249 | -482 | no identified cause, possibly an event the model does not know about |
| 2026-05-10 | Sunday | 640 | 174 | -466 | weekend |
| 2026-05-05 | Tuesday | 841 | 428 | -413 | heavy rain 9.6 mm |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,560 | 5,149 | -589 | -11.4 % | 3,880 – 6,082 | yes | 1,663 – 9,538 |
| climatology_dow | 5,233 | 5,149 | +84 | +1.6 % | 4,899 – 7,010 | yes | 2,102 – 10,949 |
| moving_average_28d | 3,909 | 5,149 | -1,240 | -24.1 % | 3,390 – 4,885 | no | 683 – 8,085 |
| prophet_xgb | 4,745 | 5,149 | -404 | -7.8 % | 3,352 – 20,741 | yes | 911 – 10,743 |
| seasonal_naive | 4,180 | 5,149 | -969 | -18.8 % | 4,002 – 6,481 | yes | 1,331 – 10,787 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 67.5 | 89.7 | 0.560 | -19.0 | 11.7 | 33.7 | 18.6 | 0.87 | 44.9 | 31 |
| baseline | 1-7 | 74.1 | 105.6 | 0.615 | -41.4 | 13.3 | 37.0 | 14.3 | 1.00 | 37.4 | 7 |
| baseline | 8-14 | 56.5 | 77.0 | 0.469 | -9.2 | 11.2 | 28.3 | 18.9 | 0.86 | 45.9 | 7 |
| baseline | 15-30 | 69.3 | 87.3 | 0.575 | -13.8 | 11.2 | 34.6 | 20.2 | 0.82 | 47.6 | 17 |
| climatology_dow | all | 71.2 | 95.3 | 0.590 | +2.7 | 9.8 | 35.6 | 23.3 | 0.97 | 42.7 | 31 |
| climatology_dow | 1-7 | 98.2 | 139.8 | 0.815 | -27.8 | 12.2 | 49.1 | 35.3 | 0.86 | 51.6 | 7 |
| climatology_dow | 8-14 | 56.1 | 64.4 | 0.465 | +15.2 | 7.4 | 28.0 | 19.2 | 1.00 | 37.3 | 7 |
| climatology_dow | 15-30 | 66.2 | 82.6 | 0.550 | +10.2 | 9.9 | 33.1 | 20.1 | 1.00 | 41.2 | 17 |
| moving_average_28d | all | 82.4 | 114.0 | 0.684 | -40.0 | 14.6 | 41.2 | 22.5 | 0.77 | 53.7 | 31 |
| moving_average_28d | 1-7 | 107.7 | 161.8 | 0.894 | -67.9 | 17.3 | 53.8 | 42.6 | 0.86 | 57.2 | 7 |
| moving_average_28d | 8-14 | 64.7 | 86.2 | 0.537 | -24.9 | 13.9 | 32.3 | 12.4 | 0.71 | 50.1 | 7 |
| moving_average_28d | 15-30 | 79.3 | 99.4 | 0.658 | -34.7 | 13.8 | 39.6 | 18.4 | 0.76 | 53.8 | 17 |
| prophet_xgb | all | 72.1 | 92.0 | 0.598 | -13.0 | 13.7 | 36.1 | 22.0 | 0.87 | 57.3 | 31 |
| prophet_xgb | 1-7 | 68.1 | 77.2 | 0.565 | -26.8 | 15.7 | 34.1 | 27.0 | 0.86 | 58.2 | 7 |
| prophet_xgb | 8-14 | 77.5 | 115.3 | 0.643 | +30.8 | 11.8 | 38.8 | 25.5 | 1.00 | 44.4 | 7 |
| prophet_xgb | 15-30 | 71.5 | 86.7 | 0.593 | -25.4 | 13.6 | 35.8 | 18.4 | 0.82 | 62.3 | 17 |
| seasonal_naive | all | 75.1 | 103.3 | 0.623 | -31.3 | 12.6 | 37.6 | 21.7 | 0.90 | 48.5 | 31 |
| seasonal_naive | 1-7 | 112.0 | 154.8 | 0.929 | -62.0 | 15.0 | 56.0 | 25.3 | 0.86 | 58.6 | 7 |
| seasonal_naive | 8-14 | 49.0 | 60.3 | 0.407 | -19.0 | 11.9 | 24.5 | 21.9 | 0.86 | 40.9 | 7 |
| seasonal_naive | 15-30 | 70.7 | 89.9 | 0.587 | -23.6 | 11.8 | 35.4 | 20.1 | 0.94 | 47.4 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 71.2). The references' MAE: seasonal_naive 75.1, moving_average_28d 82.4, climatology_dow 71.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -3.7 | -7.9 … +15.8 | no detectable difference from the reference | 0.052 | -0.285 … 0.104 | 25.2 | 35.4 % | -0.34 | 0.843 | 1.000 |
| prophet_xgb | +0.9 | -13.0 … +30.9 | no detectable difference from the reference | -0.013 | -0.594 … 0.161 | 32.0 | 45.0 % | 0.07 | 0.955 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.87 (27/31) | 0.70 … 0.96 | calibrated | -19.0 | -58.2 … +2.9 | -11.4 % | no systematic bias |
| prophet_xgb | 0.87 (27/31) | 0.70 … 0.96 | calibrated | -13.0 | -60.9 … +20.4 | -7.8 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 73.7 | 67.5 | 72.5 | -1.2 | -1.6 % |
| prophet_xgb | 80.8 | 72.1 | 72.4 | -8.3 | -11.5 % |

`perfect` is the upper bound: what the model could do if the weather were known exactly. `climatology` is the lower bound: what it can do without a weather forecast. `operational` is the most realistic estimate and assumes a good weather forecast. The improvement from the weather is the `climatology` MAE minus the `perfect` MAE: **a positive figure means that knowing the weather helps**, and it is the share of the model's accuracy that rests on knowing the weather.

⚠ **The improvement is negative**, i.e. on this window the model forecasts *better* on average weather than on the realised weather. That is not a measurement error but a result: the weather dependence the model learned does not generalise to this period, and the realised weather pushes the forecast the wrong way. The weather features fit the noise of the training period more than the visitors' real behaviour in the weather.

| Weather mode | Realised weather | Climatology |
| --- | --- | --- |
| perfect (the realised weather) | 31 | 0 |
| operational (realised days 1-16, climatology from 17) | 16 | 15 |
| climatology (climatology for the whole period) | 0 | 31 |

### 9. The worst days

**baseline**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-05 | Tuesday | 514 | 271 | -243 | heavy rain 9.6 mm |
| 2026-05-22 | Friday | 348 | 117 | -231 | the model got climatology weather (horizon 22 days) |
| 2026-05-21 | Thursday | 309 | 153 | -156 | the model got climatology weather (horizon 21 days) |
| 2026-05-08 | Friday | 256 | 107 | -149 | no identified cause, possibly an event the model does not know about |
| 2026-05-15 | Friday | 213 | 111 | -102 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-14 | Thursday | 101 | 365 | +264 | public holiday: Helatorstai; heavy rain 10.8 mm |
| 2026-05-22 | Friday | 348 | 152 | -196 | the model got climatology weather (horizon 22 days) |
| 2026-05-21 | Thursday | 309 | 152 | -157 | the model got climatology weather (horizon 21 days) |
| 2026-05-05 | Tuesday | 514 | 370 | -144 | heavy rain 9.6 mm |
| 2026-05-08 | Friday | 256 | 133 | -123 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## 8. Limitations

- **Sample size.** One window is 31 days from one origin. They are not 31 independent observations: they all share the same training set and the same month of weather.
- **A single window's verdict is descriptive, not probative.** The actual evidence comes from pooling several windows (`--sweep monthly` or `--sweep rolling`).
- **"No detectable difference" does not mean equivalence.** Read the MDE in section 5 before drawing a conclusion from it.
- **sMAPE does not ground the verdict**, because zero days break it.
- **There is about eight months of data from a single year.** Year-to-year seasonality cannot be learned, so a comparison against another year is impossible.
- **Ticket data is not used as a feature**, because it does not exist for the future.
- **Venue 1: the training window opens with 21 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
- **Venue 2: the training window opens with 7 zero days** from before the sensor was installed. The evaluation does not remove them, because the training window is the one the user named; `--train-window` cuts them out. The zeros do not stay at the start: the seasonal feature `year_sin` is symmetric about midsummer, so January's zero days get the same value as the June days that mirror them and the model can read summer as January. If a forecast collapses towards zero in the middle of summer, this is the first place to look.
