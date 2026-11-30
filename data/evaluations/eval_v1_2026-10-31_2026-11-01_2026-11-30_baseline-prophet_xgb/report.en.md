# Forecast evaluation report: 2026-11-01 – 2026-11-30

Run id: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-11-01–2026-11-30 (30 days), training ends 2026-10-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 340.1 visitors, the main reference climatology_dow 342.2. No difference was detected: -2.1 visitors per day (95 % interval -96.5…+78.4). This sample (30 days) would only have resolved a difference of 63.7 visitors, i.e. 18.6 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 16,603, actual 14,271, difference +16.3 %, 80 % interval 12,868–19,414. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 323.2 visitors, the main reference climatology_dow 342.2. No difference was detected: -19.0 visitors per day (95 % interval -89.9…+43.4). This sample (30 days) would only have resolved a difference of 50.8 visitors, i.e. 14.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 15,916, actual 14,271, difference +11.5 %, 80 % interval 10,882–17,280. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 76.2 visitors, the main reference climatology_dow 78.0. No difference was detected: -1.9 visitors per day (95 % interval -5.5…+2.9). This sample (30 days) would only have resolved a difference of 10.0 visitors, i.e. 12.8 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,550, actual 5,925, difference -23.2 %, 80 % interval 3,958–5,647. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 91.4 visitors, the main reference climatology_dow 78.0. No difference was detected: +13.3 visitors per day (95 % interval -1.6…+36.2). This sample (30 days) would only have resolved a difference of 19.3 visitors, i.e. 24.7 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 3,526, actual 5,925, difference -40.5 %, 80 % interval 3,526–8,394. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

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
| 2 (Kaupungintalo) | 2026-01-01 | 304 | 13 | 12 | 89.66 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 16,603 | 14,271 | +2,332 | +16.3 % | 12,868 – 19,414 | yes | 8,696 – 24,274 |
| climatology_dow | 13,312 | 14,271 | -959 | -6.7 % | 11,210 – 15,457 | yes | 7,774 – 20,220 |
| moving_average_28d | 11,653 | 14,271 | -2,618 | -18.4 % | 9,295 – 13,522 | no | 6,101 – 18,634 |
| prophet_xgb | 15,916 | 14,271 | +1,645 | +11.5 % | 10,882 – 17,280 | yes | 7,593 – 22,135 |
| seasonal_naive | 11,064 | 14,271 | -3,207 | -22.5 % | 9,390 – 14,854 | yes | 5,143 – 20,252 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** prophet_xgb (median relative error 0.73). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 340.1 | 429.7 | 1.969 | +77.7 | 120.2 | 170.1 | 85.5 | 0.43 | 86.6 ⚠ | 30 |
| baseline | 1-7 | 462.5 | 512.9 | 2.678 | +462.5 | 244.4 | 231.2 | 75.9 | 0.14 | 167.0 ⚠ | 7 |
| baseline | 8-14 | 546.8 | 624.5 | 3.166 | +79.8 | 171.3 | 273.4 | 184.1 | 0.14 | 129.0 ⚠ | 7 |
| baseline | 15-30 | 196.2 | 246.0 | 1.136 | -91.5 | 43.5 | 98.1 | 46.5 | 0.69 | 32.9 | 16 |
| climatology_dow | all | 342.2 | 436.3 | 1.981 | -32.0 | 107.2 | 171.1 | 118.8 | 0.30 | 92.5 ⚠ | 30 |
| climatology_dow | 1-7 | 404.5 | 436.2 | 2.342 | +404.5 | 214.5 | 202.2 | 69.4 | 0.14 | 168.8 ⚠ | 7 |
| climatology_dow | 8-14 | 506.1 | 640.4 | 2.930 | -78.0 | 146.9 | 253.0 | 212.8 | 0.14 | 131.9 ⚠ | 7 |
| climatology_dow | 15-30 | 243.3 | 306.9 | 1.409 | -202.8 | 42.9 | 121.7 | 99.3 | 0.44 | 42.0 | 16 |
| moving_average_28d | all | 359.6 | 468.2 | 2.082 | -87.3 | 91.6 | 179.8 | 138.4 | 0.27 | 98.6 ⚠ | 30 |
| moving_average_28d | 1-7 | 343.0 | 356.5 | 1.986 | +343.0 | 160.1 | 171.5 | 57.3 | 0.14 | 171.0 ⚠ | 7 |
| moving_average_28d | 8-14 | 556.5 | 724.1 | 3.222 | -139.4 | 131.2 | 278.2 | 264.5 | 0.14 | 140.1 ⚠ | 7 |
| moving_average_28d | 15-30 | 280.7 | 355.1 | 1.625 | -252.7 | 44.3 | 140.3 | 118.7 | 0.38 | 48.7 | 16 |
| prophet_xgb | all | 323.2 | 416.3 | 1.871 | +54.8 | 105.5 | 161.6 | 96.0 | 0.37 | 86.2 ⚠ | 30 |
| prophet_xgb | 1-7 | 431.5 | 476.3 | 2.498 | +417.4 | 207.3 | 215.8 | 70.9 | 0.14 | 168.4 ⚠ | 7 |
| prophet_xgb | 8-14 | 517.2 | 621.8 | 2.994 | +16.5 | 146.1 | 258.6 | 196.7 | 0.14 | 127.8 ⚠ | 7 |
| prophet_xgb | 15-30 | 190.9 | 237.7 | 1.105 | -87.0 | 43.1 | 95.4 | 62.8 | 0.56 | 32.1 | 16 |
| seasonal_naive | all | 357.4 | 469.0 | 2.069 | -106.9 | 82.1 | 178.7 | 130.2 | 0.37 | 102.1 ⚠ | 30 |
| seasonal_naive | 1-7 | 324.6 | 345.5 | 1.879 | +324.6 | 130.9 | 162.3 | 61.7 | 0.14 | 171.0 ⚠ | 7 |
| seasonal_naive | 8-14 | 527.3 | 720.2 | 3.053 | -157.9 | 112.7 | 263.6 | 273.0 | 0.14 | 140.2 ⚠ | 7 |
| seasonal_naive | 15-30 | 297.5 | 365.1 | 1.722 | -273.4 | 47.3 | 148.8 | 97.6 | 0.56 | 55.3 | 16 |

⚠ sMAPE is flagged unreliable: the test period contains zero days (at most 6 in a bucket). On a zero day the symmetric ratio hits its ceiling regardless of how close the forecast was. sMAPE does not ground the verdict.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 342.2). The references' MAE: seasonal_naive 357.4, moving_average_28d 359.6, climatology_dow 342.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -2.1 | -96.5 … +78.4 | no detectable difference from the reference | 0.006 | -0.224 … 0.238 | 63.7 | 18.6 % | -0.04 | 0.968 | 1.000 |
| prophet_xgb | -19.0 | -89.9 … +43.4 | no detectable difference from the reference | 0.056 | -0.126 … 0.224 | 50.8 | 14.8 % | -0.50 | 0.625 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.43 (13/30) | 0.25 … 0.63 | too narrow | +77.7 | -221.8 … +375.3 | +16.3 % | no systematic bias |
| prophet_xgb | 0.37 (11/30) | 0.20 … 0.56 | too narrow | +54.8 | -243.3 … +335.7 | +11.5 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 337.2 | 340.1 | 338.5 | +1.3 | 0.4 % |
| prophet_xgb | 330.7 | 323.2 | 326.5 | -4.2 | -1.3 % |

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
| 2026-11-07 | Saturday | 0 | 746 | +746 | actual 0, the venue was probably closed; weekend |
| 2026-11-10 | Tuesday | 0 | 647 | +647 | actual 0, the venue was probably closed |
| 2026-11-05 | Thursday | 0 | 627 | +627 | actual 0, the venue was probably closed |
| 2026-11-06 | Friday | 3 | 581 | +578 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | Saturday | 2,027 | 743 | -1,284 | weekend |
| 2026-11-07 | Saturday | 0 | 723 | +723 | actual 0, the venue was probably closed; weekend |
| 2026-11-06 | Friday | 3 | 577 | +574 | no identified cause, possibly an event the model does not know about |
| 2026-11-10 | Tuesday | 0 | 540 | +540 | actual 0, the venue was probably closed |
| 2026-11-15 | Sunday | 994 | 462 | -532 | weekend |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,550 | 5,925 | -1,374 | -23.2 % | 3,958 – 5,647 | no | 2,338 – 8,098 |
| climatology_dow | 4,661 | 5,925 | -1,264 | -21.3 % | 3,891 – 4,904 | no | 2,297 – 7,213 |
| moving_average_28d | 3,495 | 5,925 | -2,430 | -41.0 % | 2,825 – 3,651 | no | 395 – 5,668 |
| prophet_xgb | 3,526 | 5,925 | -2,399 | -40.5 % | 3,526 – 8,394 | yes | 1,950 – 8,248 |
| seasonal_naive | 2,471 | 5,925 | -3,454 | -58.3 % | 2,306 – 15,150 | yes | 1,158 – 4,896 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 76.2 | 128.6 | 0.849 | -45.8 | 12.3 | 38.1 | 27.1 | 0.73 | 39.2 | 30 |
| baseline | 1-7 | 75.5 | 105.0 | 0.842 | -43.7 | 11.6 | 37.7 | 29.1 | 0.71 | 38.3 | 7 |
| baseline | 8-14 | 56.5 | 77.5 | 0.630 | -9.7 | 9.2 | 28.3 | 15.0 | 0.71 | 40.3 | 7 |
| baseline | 15-30 | 85.1 | 153.4 | 0.949 | -62.6 | 14.0 | 42.5 | 31.5 | 0.75 | 39.1 | 16 |
| climatology_dow | all | 78.0 | 127.7 | 0.870 | -42.1 | 12.2 | 39.0 | 29.6 | 0.73 | 40.7 | 30 |
| climatology_dow | 1-7 | 77.9 | 95.9 | 0.868 | -25.5 | 10.8 | 38.9 | 19.6 | 0.57 | 45.3 | 7 |
| climatology_dow | 8-14 | 61.4 | 79.3 | 0.685 | -9.0 | 9.2 | 30.7 | 14.3 | 0.86 | 41.1 | 7 |
| climatology_dow | 15-30 | 85.4 | 154.4 | 0.952 | -63.9 | 14.2 | 42.7 | 40.6 | 0.75 | 38.5 | 16 |
| moving_average_28d | all | 118.9 | 169.6 | 1.326 | -81.0 | 18.7 | 59.5 | 59.7 | 0.47 | 70.4 | 30 |
| moving_average_28d | 1-7 | 104.6 | 137.0 | 1.167 | -69.6 | 17.6 | 52.3 | 44.9 | 0.57 | 61.5 | 7 |
| moving_average_28d | 8-14 | 95.8 | 122.0 | 1.068 | -53.1 | 15.9 | 47.9 | 38.5 | 0.43 | 67.5 | 7 |
| moving_average_28d | 15-30 | 135.2 | 198.0 | 1.508 | -98.2 | 20.5 | 67.6 | 75.5 | 0.44 | 75.6 | 16 |
| prophet_xgb | all | 91.4 | 149.7 | 1.019 | -80.0 | 13.4 | 45.7 | 27.5 | 0.70 | 62.1 | 30 |
| prophet_xgb | 1-7 | 75.8 | 111.2 | 0.846 | -60.7 | 13.4 | 37.9 | 27.5 | 0.57 | 61.2 | 7 |
| prophet_xgb | 8-14 | 62.2 | 87.4 | 0.694 | -35.4 | 9.8 | 31.1 | 11.8 | 0.71 | 41.2 | 7 |
| prophet_xgb | 15-30 | 110.9 | 182.5 | 1.237 | -107.9 | 14.9 | 55.4 | 34.3 | 0.75 | 71.6 | 16 |
| seasonal_naive | all | 120.4 | 191.7 | 1.343 | -115.1 | 15.9 | 60.2 | 75.4 | 0.57 | 71.1 | 30 |
| seasonal_naive | 1-7 | 112.7 | 165.4 | 1.257 | -101.9 | 14.3 | 56.4 | 72.3 | 0.43 | 73.3 | 7 |
| seasonal_naive | 8-14 | 90.4 | 144.2 | 1.009 | -85.3 | 12.9 | 45.2 | 54.2 | 0.71 | 57.1 | 7 |
| seasonal_naive | 15-30 | 136.9 | 218.8 | 1.527 | -134.0 | 17.9 | 68.4 | 86.0 | 0.56 | 76.2 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 78.0). The references' MAE: seasonal_naive 120.4, moving_average_28d 118.9, climatology_dow 78.0.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -1.9 | -5.5 … +2.9 | no detectable difference from the reference | 0.024 | -0.041 … 0.065 | 10.0 | 12.8 % | -0.62 | 0.378 | 1.000 |
| prophet_xgb | +13.3 | -1.6 … +36.2 | no detectable difference from the reference | -0.171 | -0.399 … 0.024 | 19.3 | 24.7 % | 1.18 | 0.303 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.73 (22/30) | 0.54 … 0.88 | calibrated | -45.8 | -95.6 … -12.5 | -23.2 % | systematically underestimates |
| prophet_xgb | 0.70 (21/30) | 0.51 … 0.85 | calibrated | -80.0 | -140.9 … -40.2 | -40.5 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 76.8 | 76.2 | 79.3 | +2.5 | 3.2 % |
| prophet_xgb | 90.4 | 91.4 | 97.0 | +6.6 | 6.8 % |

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
| 2026-11-19 | Thursday | 713 | 195 | -518 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 214 | -203 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-04 | Wednesday | 363 | 161 | -202 | no identified cause, possibly an event the model does not know about |
| 2026-11-24 | Tuesday | 384 | 192 | -192 | the model got climatology weather (horizon 24 days) |
| 2026-11-10 | Tuesday | 359 | 187 | -172 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | Thursday | 713 | 132 | -581 | the model got climatology weather (horizon 19 days) |
| 2026-11-18 | Wednesday | 417 | 139 | -278 | heavy rain 7.9 mm; the model got climatology weather (horizon 18 days) |
| 2026-11-24 | Tuesday | 384 | 147 | -237 | the model got climatology weather (horizon 24 days) |
| 2026-11-04 | Wednesday | 363 | 145 | -218 | no identified cause, possibly an event the model does not know about |
| 2026-11-03 | Tuesday | 344 | 158 | -186 | no identified cause, possibly an event the model does not know about |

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
