# Forecast evaluation report: 2026-05-01 – 2026-05-31

Run id: `eval_v1_2026-04-30_2026-05-01_2026-05-31_baseline-prophet_xgb`

## 1. Verdict

Window 2026-05-01–2026-05-31 (31 days), training ends 2026-04-30, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 174.0 visitors, the main reference moving_average_28d 187.4. No difference was detected: -13.4 visitors per day (95 % interval -56.2…+14.2). This sample (31 days) would only have resolved a difference of 62.4 visitors, i.e. 33.3 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 12,532, actual 14,521, difference -13.7 %, 80 % interval 11,228–15,357. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 187.9 visitors, the main reference moving_average_28d 187.4. No difference was detected: +0.4 visitors per day (95 % interval -41.4…+39.0). This sample (31 days) would only have resolved a difference of 70.9 visitors, i.e. 37.9 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 11,231, actual 14,521, difference -22.6 %, 80 % interval 6,478–11,231. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 63.6 visitors, the main reference climatology_dow 71.2. No difference was detected: -7.6 visitors per day (95 % interval -12.4…+8.5). This sample (31 days) would only have resolved a difference of 22.8 visitors, i.e. 32.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,656, actual 5,149, difference -9.6 %, 80 % interval 3,942–6,138. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 74.2 visitors, the main reference climatology_dow 71.2. No difference was detected: +3.0 visitors per day (95 % interval -9.6…+29.9). This sample (31 days) would only have resolved a difference of 30.4 visitors, i.e. 42.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,772, actual 5,149, difference -7.3 %, 80 % interval 3,347–9,388. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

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
| baseline | 12,532 | 14,521 | -1,989 | -13.7 % | 11,228 – 15,357 | yes | 7,824 – 20,275 |
| climatology_dow | 14,067 | 14,521 | -454 | -3.1 % | 14,067 – 25,416 | yes | 12,295 – 33,932 |
| moving_average_28d | 13,564 | 14,521 | -957 | -6.6 % | 11,162 – 14,242 | no | 7,530 – 19,096 |
| prophet_xgb | 11,231 | 14,521 | -3,290 | -22.6 % | 6,478 – 11,231 | no | 5,137 – 12,193 |
| seasonal_naive | 13,102 | 14,521 | -1,419 | -9.8 % | 11,107 – 14,783 | yes | 7,884 – 19,070 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** climatology_dow (median relative error 1.36), prophet_xgb (median relative error 0.63). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 174.0 | 246.1 | 1.205 | -64.2 | 28.9 | 87.0 | 66.1 | 0.71 | 36.1 | 31 |
| baseline | 1-7 | 156.8 | 207.4 | 1.085 | -60.7 | 28.3 | 78.4 | 46.1 | 0.71 | 30.5 | 7 |
| baseline | 8-14 | 194.3 | 247.9 | 1.345 | -155.8 | 30.3 | 97.2 | 68.9 | 0.71 | 39.8 | 7 |
| baseline | 15-30 | 172.8 | 259.8 | 1.196 | -27.9 | 28.5 | 86.4 | 73.1 | 0.71 | 36.8 | 17 |
| climatology_dow | all | 187.6 | 250.8 | 1.298 | -14.7 | 61.8 | 93.8 | 63.0 | 0.48 | 38.0 | 31 |
| climatology_dow | 1-7 | 192.3 | 241.0 | 1.331 | -26.9 | 82.3 | 96.1 | 63.3 | 0.43 | 37.2 | 7 |
| climatology_dow | 8-14 | 170.8 | 207.6 | 1.182 | -100.2 | 28.6 | 85.4 | 54.9 | 0.71 | 35.7 | 7 |
| climatology_dow | 15-30 | 192.5 | 270.2 | 1.333 | +25.6 | 67.0 | 96.3 | 66.2 | 0.41 | 39.3 | 17 |
| moving_average_28d | all | 187.4 | 236.4 | 1.297 | -30.9 | 24.8 | 93.7 | 60.6 | 0.68 | 39.7 | 31 |
| moving_average_28d | 1-7 | 152.8 | 189.4 | 1.058 | -34.8 | 22.7 | 76.4 | 44.9 | 0.71 | 32.3 | 7 |
| moving_average_28d | 8-14 | 196.2 | 227.0 | 1.358 | -108.0 | 32.5 | 98.1 | 43.0 | 0.57 | 38.7 | 7 |
| moving_average_28d | 15-30 | 198.0 | 256.7 | 1.371 | +2.5 | 22.5 | 99.0 | 74.4 | 0.71 | 43.1 | 17 |
| prophet_xgb | all | 187.9 | 271.8 | 1.300 | -106.1 | 30.5 | 93.9 | 121.6 | 0.35 | 41.9 | 31 |
| prophet_xgb | 1-7 | 169.3 | 210.5 | 1.172 | -77.2 | 22.5 | 84.7 | 83.5 | 0.29 | 35.1 | 7 |
| prophet_xgb | 8-14 | 202.9 | 265.2 | 1.405 | -166.9 | 37.1 | 101.5 | 134.9 | 0.29 | 44.9 | 7 |
| prophet_xgb | 15-30 | 189.3 | 295.8 | 1.310 | -93.0 | 31.0 | 94.6 | 131.8 | 0.41 | 43.4 | 17 |
| seasonal_naive | all | 220.9 | 286.8 | 1.529 | -45.8 | 40.6 | 110.4 | 88.5 | 0.48 | 45.5 | 31 |
| seasonal_naive | 1-7 | 268.0 | 309.9 | 1.855 | -66.3 | 53.5 | 134.0 | 105.0 | 0.14 | 56.5 | 7 |
| seasonal_naive | 8-14 | 229.6 | 282.2 | 1.589 | -139.6 | 38.5 | 114.8 | 108.5 | 0.43 | 47.5 | 7 |
| seasonal_naive | 15-30 | 197.9 | 278.7 | 1.370 | +1.3 | 36.1 | 98.9 | 73.5 | 0.65 | 40.1 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **moving_average_28d** (MAE 187.4). The references' MAE: seasonal_naive 220.9, moving_average_28d 187.4, climatology_dow 187.6.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -13.4 | -56.2 … +14.2 | no detectable difference from the reference | 0.071 | -0.079 … 0.273 | 62.4 | 33.3 % | -0.61 | 0.550 | 1.000 |
| prophet_xgb | +0.4 | -41.4 … +39.0 | no detectable difference from the reference | -0.002 | -0.215 … 0.206 | 70.9 | 37.9 % | 0.02 | 0.981 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.71 (22/31) | 0.52 … 0.86 | calibrated | -64.2 | -178.5 … -13.2 | -13.7 % | systematically underestimates |
| prophet_xgb | 0.35 (11/31) | 0.19 … 0.55 | too narrow | -106.1 | -212.9 … -57.0 | -22.6 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 171.3 | 174.0 | 181.5 | +10.2 | 5.6 % |
| prophet_xgb | 183.7 | 187.9 | 196.1 | +12.4 | 6.3 % |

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
| 2026-05-15 | Friday | 1,174 | 471 | -703 | no identified cause, possibly an event the model does not know about |
| 2026-05-26 | Tuesday | 890 | 346 | -544 | the model got climatology weather (horizon 26 days) |
| 2026-05-05 | Tuesday | 841 | 410 | -431 | heavy rain 9.6 mm |
| 2026-05-30 | Saturday | 265 | 684 | +419 | the model got climatology weather (horizon 30 days); weekend |
| 2026-05-13 | Wednesday | 731 | 312 | -419 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-15 | Friday | 1,174 | 355 | -819 | no identified cause, possibly an event the model does not know about |
| 2026-05-26 | Tuesday | 890 | 242 | -648 | the model got climatology weather (horizon 26 days) |
| 2026-05-13 | Wednesday | 731 | 258 | -473 | no identified cause, possibly an event the model does not know about |
| 2026-05-10 | Sunday | 640 | 183 | -457 | weekend |
| 2026-05-05 | Tuesday | 841 | 421 | -420 | heavy rain 9.6 mm |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,656 | 5,149 | -494 | -9.6 % | 3,942 – 6,138 | yes | 1,665 – 9,311 |
| climatology_dow | 5,233 | 5,149 | +84 | +1.6 % | 4,899 – 7,010 | yes | 2,102 – 10,949 |
| moving_average_28d | 3,909 | 5,149 | -1,240 | -24.1 % | 3,390 – 4,885 | no | 683 – 8,085 |
| prophet_xgb | 4,772 | 5,149 | -377 | -7.3 % | 3,347 – 9,388 | yes | 914 – 10,421 |
| seasonal_naive | 4,180 | 5,149 | -969 | -18.8 % | 4,002 – 6,481 | yes | 1,331 – 10,787 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 63.6 | 86.1 | 0.527 | -15.9 | 11.6 | 31.8 | 18.0 | 0.90 | 42.4 | 31 |
| baseline | 1-7 | 80.7 | 110.3 | 0.670 | -39.4 | 13.5 | 40.4 | 14.0 | 1.00 | 41.4 | 7 |
| baseline | 8-14 | 48.2 | 65.0 | 0.400 | +9.1 | 10.2 | 24.1 | 19.0 | 0.86 | 41.3 | 7 |
| baseline | 15-30 | 62.8 | 82.2 | 0.521 | -16.6 | 11.4 | 31.4 | 19.2 | 0.88 | 43.2 | 17 |
| climatology_dow | all | 71.2 | 95.3 | 0.590 | +2.7 | 9.8 | 35.6 | 23.3 | 0.97 | 42.7 | 31 |
| climatology_dow | 1-7 | 98.2 | 139.8 | 0.815 | -27.8 | 12.2 | 49.1 | 35.3 | 0.86 | 51.6 | 7 |
| climatology_dow | 8-14 | 56.1 | 64.4 | 0.465 | +15.2 | 7.4 | 28.0 | 19.2 | 1.00 | 37.3 | 7 |
| climatology_dow | 15-30 | 66.2 | 82.6 | 0.550 | +10.2 | 9.9 | 33.1 | 20.1 | 1.00 | 41.2 | 17 |
| moving_average_28d | all | 82.4 | 114.0 | 0.684 | -40.0 | 14.6 | 41.2 | 22.5 | 0.77 | 53.7 | 31 |
| moving_average_28d | 1-7 | 107.7 | 161.8 | 0.894 | -67.9 | 17.3 | 53.8 | 42.6 | 0.86 | 57.2 | 7 |
| moving_average_28d | 8-14 | 64.7 | 86.2 | 0.537 | -24.9 | 13.9 | 32.3 | 12.4 | 0.71 | 50.1 | 7 |
| moving_average_28d | 15-30 | 79.3 | 99.4 | 0.658 | -34.7 | 13.8 | 39.6 | 18.4 | 0.76 | 53.8 | 17 |
| prophet_xgb | all | 74.2 | 93.5 | 0.616 | -12.2 | 13.7 | 37.1 | 21.8 | 0.87 | 58.7 | 31 |
| prophet_xgb | 1-7 | 77.8 | 86.8 | 0.646 | -27.4 | 15.7 | 38.9 | 24.3 | 0.86 | 63.8 | 7 |
| prophet_xgb | 8-14 | 76.0 | 114.2 | 0.631 | +38.3 | 11.9 | 38.0 | 26.3 | 1.00 | 42.4 | 7 |
| prophet_xgb | 15-30 | 72.0 | 86.5 | 0.597 | -26.7 | 13.5 | 36.0 | 18.9 | 0.82 | 63.3 | 17 |
| seasonal_naive | all | 75.1 | 103.3 | 0.623 | -31.3 | 12.6 | 37.6 | 21.7 | 0.90 | 48.5 | 31 |
| seasonal_naive | 1-7 | 112.0 | 154.8 | 0.929 | -62.0 | 15.0 | 56.0 | 25.3 | 0.86 | 58.6 | 7 |
| seasonal_naive | 8-14 | 49.0 | 60.3 | 0.407 | -19.0 | 11.9 | 24.5 | 21.9 | 0.86 | 40.9 | 7 |
| seasonal_naive | 15-30 | 70.7 | 89.9 | 0.587 | -23.6 | 11.8 | 35.4 | 20.1 | 0.94 | 47.4 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 71.2). The references' MAE: seasonal_naive 75.1, moving_average_28d 82.4, climatology_dow 71.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -7.6 | -12.4 … +8.5 | no detectable difference from the reference | 0.107 | -0.136 … 0.184 | 22.8 | 32.1 % | -0.87 | 0.492 | 1.000 |
| prophet_xgb | +3.0 | -9.6 … +29.9 | no detectable difference from the reference | -0.043 | -0.577 … 0.120 | 30.4 | 42.8 % | 0.24 | 0.832 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.90 (28/31) | 0.74 … 0.98 | calibrated | -15.9 | -54.6 … +7.3 | -9.6 % | no systematic bias |
| prophet_xgb | 0.87 (27/31) | 0.70 … 0.96 | calibrated | -12.2 | -60.3 … +23.4 | -7.3 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 71.7 | 63.6 | 68.2 | -3.5 | -5.1 % |
| prophet_xgb | 82.1 | 74.2 | 72.6 | -9.5 | -13.1 % |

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
| 2026-05-05 | Tuesday | 514 | 262 | -252 | heavy rain 9.6 mm |
| 2026-05-22 | Friday | 348 | 138 | -210 | the model got climatology weather (horizon 22 days) |
| 2026-05-21 | Thursday | 309 | 139 | -170 | the model got climatology weather (horizon 21 days) |
| 2026-05-14 | Thursday | 101 | 218 | +117 | public holiday: Helatorstai; heavy rain 10.8 mm |
| 2026-05-08 | Friday | 256 | 146 | -110 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-05-14 | Thursday | 101 | 367 | +266 | public holiday: Helatorstai; heavy rain 10.8 mm |
| 2026-05-22 | Friday | 348 | 144 | -204 | the model got climatology weather (horizon 22 days) |
| 2026-05-05 | Tuesday | 514 | 352 | -162 | heavy rain 9.6 mm |
| 2026-05-21 | Thursday | 309 | 155 | -154 | the model got climatology weather (horizon 21 days) |
| 2026-05-08 | Friday | 256 | 151 | -105 | no identified cause, possibly an event the model does not know about |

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
