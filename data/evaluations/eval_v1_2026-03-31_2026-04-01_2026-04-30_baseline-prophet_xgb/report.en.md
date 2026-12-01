# Forecast evaluation report: 2026-04-01 – 2026-04-30

Run id: `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-04-01–2026-04-30 (30 days), training ends 2026-03-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 105.1 visitors, the main reference climatology_dow 96.2. No difference was detected: +8.9 visitors per day (95 % interval -0.6…+35.5). This sample (30 days) would only have resolved a difference of 31.2 visitors, i.e. 32.4 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 13,346, actual 13,189, difference +1.2 %, 80 % interval 13,346–23,248. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 307.6 visitors, the main reference climatology_dow 96.2. The model loses to the reference statistically: a difference of +211.4 visitors per day (95 % interval +130.2…+273.6). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 102.5 visitors, i.e. 106.5 % of the reference's MAE. The total for the period: forecast 22,108, actual 13,189, difference +67.6 %, 80 % interval 14,188–22,108. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 80.0 visitors, the main reference climatology_dow 73.7. The model loses to the reference statistically: a difference of +6.3 visitors per day (95 % interval +0.7…+14.6). The simple rule climatology_dow is better than the model on this window. This sample (29 days) would only have resolved a difference of 16.1 visitors, i.e. 21.8 % of the reference's MAE. The total for the period: forecast 5,558, actual 3,764, difference +47.7 %, 80 % interval 3,034–5,558. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 85.6 visitors, the main reference climatology_dow 73.7. No difference was detected: +11.9 visitors per day (95 % interval -3.4…+41.1). This sample (29 days) would only have resolved a difference of 24.5 visitors, i.e. 33.2 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 5,548, actual 3,764, difference +47.4 %, 80 % interval 2,438–5,548. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-03-31**
- Test period: **2026-04-01 – 2026-04-30** (30 days, horizons 1–30)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 90 | 21 | 3 | 141.18 |
| 2 (Kaupungintalo) | 2026-01-01 | 89 | 8 | 3 | 126.86 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 13,346 | 13,189 | +157 | +1.2 % | 13,346 – 23,248 | no | 8,946 – 31,552 |
| climatology_dow | 13,292 | 13,189 | +103 | +0.8 % | 13,292 – 28,944 | no | 13,292 – 37,419 |
| moving_average_28d | 17,336 | 13,189 | +4,147 | +31.4 % | 17,336 – 20,813 | no | 12,546 – 27,846 |
| prophet_xgb | 22,108 | 13,189 | +8,919 | +67.6 % | 14,188 – 22,108 | no | 11,142 – 23,986 |
| seasonal_naive | 15,172 | 13,189 | +1,983 | +15.0 % | 15,172 – 19,406 | no | 10,655 – 23,270 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** baseline (median relative error 1.33), climatology_dow (median relative error 1.86), prophet_xgb (median relative error 0.69). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 105.1 | 136.1 | 0.744 | +5.2 | 17.9 | 52.5 | 61.2 | 0.90 | 24.7 | 30 |
| baseline | 1-7 | 83.4 | 103.8 | 0.591 | -29.9 | 15.6 | 41.7 | 42.7 | 0.86 | 20.8 | 7 |
| baseline | 8-14 | 152.1 | 162.4 | 1.077 | +86.5 | 19.2 | 76.1 | 65.6 | 0.71 | 37.0 | 7 |
| baseline | 15-30 | 94.0 | 136.0 | 0.666 | -15.0 | 18.3 | 47.0 | 67.4 | 1.00 | 21.0 | 16 |
| climatology_dow | all | 96.2 | 122.7 | 0.681 | +3.4 | 49.5 | 48.1 | 80.8 | 0.33 | 22.3 | 30 |
| climatology_dow | 1-7 | 100.7 | 105.4 | 0.713 | -8.9 | 46.8 | 50.3 | 73.6 | 0.57 | 22.9 | 7 |
| climatology_dow | 8-14 | 100.5 | 124.1 | 0.712 | +58.0 | 73.5 | 50.3 | 92.9 | 0.14 | 24.3 | 7 |
| climatology_dow | 15-30 | 92.4 | 129.0 | 0.654 | -15.1 | 40.2 | 46.2 | 78.6 | 0.31 | 21.1 | 16 |
| moving_average_28d | all | 197.6 | 219.8 | 1.400 | +138.2 | 56.9 | 98.8 | 48.9 | 0.40 | 41.9 | 30 |
| moving_average_28d | 1-7 | 143.2 | 156.9 | 1.014 | +122.6 | 38.7 | 71.6 | 45.3 | 0.43 | 29.0 | 7 |
| moving_average_28d | 8-14 | 202.9 | 238.7 | 1.437 | +189.4 | 88.2 | 101.4 | 55.7 | 0.29 | 46.8 | 7 |
| moving_average_28d | 15-30 | 219.1 | 234.3 | 1.552 | +122.7 | 51.2 | 109.6 | 47.4 | 0.44 | 45.5 | 16 |
| prophet_xgb | all | 307.6 | 349.5 | 2.178 | +297.3 | 40.9 | 153.8 | 36.0 | 0.60 | 54.6 | 30 |
| prophet_xgb | 1-7 | 150.0 | 192.6 | 1.063 | +106.0 | 27.2 | 75.0 | 24.5 | 0.57 | 27.7 | 7 |
| prophet_xgb | 8-14 | 379.1 | 399.5 | 2.686 | +379.1 | 84.9 | 189.6 | 50.8 | 0.29 | 69.1 | 7 |
| prophet_xgb | 15-30 | 345.2 | 378.1 | 2.445 | +345.2 | 27.7 | 172.6 | 34.5 | 0.75 | 60.1 | 16 |
| seasonal_naive | all | 129.5 | 158.1 | 0.917 | +66.1 | 26.1 | 64.8 | 33.6 | 0.67 | 28.1 | 30 |
| seasonal_naive | 1-7 | 114.7 | 120.2 | 0.813 | +42.7 | 16.0 | 57.4 | 31.6 | 0.57 | 24.8 | 7 |
| seasonal_naive | 8-14 | 146.1 | 164.6 | 1.035 | +109.6 | 27.7 | 73.1 | 35.4 | 0.43 | 33.2 | 7 |
| seasonal_naive | 15-30 | 128.7 | 169.4 | 0.912 | +57.3 | 29.8 | 64.3 | 33.7 | 0.81 | 27.3 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 96.2). The references' MAE: seasonal_naive 129.5, moving_average_28d 197.6, climatology_dow 96.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +8.9 | -0.6 … +35.5 | no detectable difference from the reference | -0.092 | -0.370 … 0.006 | 31.2 | 32.4 % | 0.63 | 0.626 | 0.929 |
| prophet_xgb | +211.4 | +130.2 … +273.6 | worse than the reference | -2.197 | -3.152 … -1.242 | 102.5 | 106.5 % | 3.82 | 0.006 | 0.025 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.90 (27/30) | 0.73 … 0.98 | calibrated | +5.2 | -27.4 … +50.1 | +1.2 % | no systematic bias |
| prophet_xgb | 0.60 (18/30) | 0.41 … 0.77 | too narrow | +297.3 | +210.9 … +369.3 | +67.6 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 112.8 | 105.1 | 111.3 | -1.5 | -1.3 % |
| prophet_xgb | 319.5 | 307.6 | 297.4 | -22.1 | -7.4 % |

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
| 2026-04-16 | Thursday | 788 | 383 | -405 | no identified cause, possibly an event the model does not know about |
| 2026-04-24 | Friday | 683 | 428 | -255 | the model got climatology weather (horizon 24 days) |
| 2026-04-10 | Friday | 625 | 395 | -230 | no identified cause, possibly an event the model does not know about |
| 2026-04-11 | Saturday | 556 | 747 | +191 | weekend |
| 2026-04-12 | Sunday | 212 | 392 | +180 | weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-04-11 | Saturday | 556 | 1,139 | +583 | weekend |
| 2026-04-30 | Thursday | 364 | 929 | +565 | the model got climatology weather (horizon 30 days) |
| 2026-04-28 | Tuesday | 284 | 838 | +554 | the model got climatology weather (horizon 28 days) |
| 2026-04-29 | Wednesday | 254 | 794 | +540 | the model got climatology weather (horizon 29 days) |
| 2026-04-27 | Monday | 206 | 723 | +517 | the model got climatology weather (horizon 27 days) |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5,558 | 3,764 | +1,794 | +47.7 % | 3,034 – 5,558 | yes | 1,341 – 7,455 |
| climatology_dow | 5,201 | 3,764 | +1,437 | +38.2 % | 5,134 – 7,281 | no | 2,451 – 11,929 |
| moving_average_28d | 5,608 | 3,764 | +1,844 | +49.0 % | 5,218 – 7,176 | no | 1,145 – 11,796 |
| prophet_xgb | 5,548 | 3,764 | +1,784 | +47.4 % | 2,438 – 5,548 | yes | 1,095 – 7,259 |
| seasonal_naive | 7,275 | 3,764 | +3,511 | +93.3 % | 6,503 – 10,686 | no | 3,088 – 17,544 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** baseline (median relative error 0.59), prophet_xgb (median relative error 0.44). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 80.0 | 99.3 | 0.630 | +61.9 | 12.1 | 40.0 | 16.4 | 0.79 | 61.2 ⚠ | 29 |
| baseline | 1-7 | 78.3 | 95.4 | 0.617 | +28.4 | 19.9 | 39.1 | 18.9 | 0.57 | 79.8 ⚠ | 7 |
| baseline | 8-14 | 53.5 | 63.6 | 0.421 | +38.4 | 9.4 | 26.7 | 8.4 | 0.86 | 32.0 | 7 |
| baseline | 15-30 | 93.1 | 113.7 | 0.734 | +88.5 | 9.8 | 46.6 | 18.9 | 0.87 | 66.2 | 15 |
| climatology_dow | all | 73.7 | 94.1 | 0.581 | +49.6 | 15.9 | 36.8 | 28.9 | 0.72 | 58.9 ⚠ | 29 |
| climatology_dow | 1-7 | 83.5 | 107.0 | 0.658 | +31.1 | 23.0 | 41.7 | 32.4 | 0.71 | 81.5 ⚠ | 7 |
| climatology_dow | 8-14 | 54.1 | 66.2 | 0.427 | +19.9 | 7.8 | 27.1 | 24.5 | 1.00 | 33.5 | 7 |
| climatology_dow | 15-30 | 78.2 | 98.7 | 0.617 | +72.0 | 16.4 | 39.1 | 29.3 | 0.60 | 60.3 | 15 |
| moving_average_28d | all | 85.5 | 103.6 | 0.674 | +63.6 | 14.8 | 42.7 | 27.7 | 0.86 | 65.5 ⚠ | 29 |
| moving_average_28d | 1-7 | 103.9 | 119.5 | 0.819 | +46.0 | 26.0 | 52.0 | 28.7 | 0.71 | 82.1 ⚠ | 7 |
| moving_average_28d | 8-14 | 67.5 | 86.8 | 0.532 | +34.8 | 13.2 | 33.7 | 21.0 | 1.00 | 45.8 | 7 |
| moving_average_28d | 15-30 | 85.3 | 102.8 | 0.672 | +85.3 | 10.4 | 42.6 | 30.4 | 0.87 | 67.0 | 15 |
| prophet_xgb | all | 85.6 | 107.7 | 0.675 | +61.5 | 13.7 | 42.8 | 20.5 | 0.62 | 73.3 ⚠ | 29 |
| prophet_xgb | 1-7 | 98.8 | 126.9 | 0.779 | +68.7 | 23.8 | 49.4 | 31.3 | 0.71 | 81.2 ⚠ | 7 |
| prophet_xgb | 8-14 | 92.6 | 107.4 | 0.730 | +92.6 | 10.9 | 46.3 | 9.3 | 1.00 | 55.7 | 7 |
| prophet_xgb | 15-30 | 76.2 | 97.7 | 0.600 | +43.6 | 10.2 | 38.1 | 20.6 | 0.40 | 77.7 | 15 |
| seasonal_naive | all | 131.1 | 161.4 | 1.034 | +121.1 | 23.4 | 65.6 | 47.7 | 0.66 | 75.6 ⚠ | 29 |
| seasonal_naive | 1-7 | 112.1 | 140.2 | 0.884 | +98.7 | 19.9 | 56.1 | 61.0 | 0.57 | 90.2 ⚠ | 7 |
| seasonal_naive | 8-14 | 105.0 | 127.8 | 0.828 | +87.6 | 7.7 | 52.5 | 46.4 | 1.00 | 45.9 | 7 |
| seasonal_naive | 15-30 | 152.2 | 183.2 | 1.200 | +147.1 | 32.3 | 76.1 | 42.1 | 0.53 | 82.8 | 15 |

⚠ sMAPE is flagged unreliable: the test period contains zero days (at most 2 in a bucket). On a zero day the symmetric ratio hits its ceiling regardless of how close the forecast was. sMAPE does not ground the verdict.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 73.7). The references' MAE: seasonal_naive 131.1, moving_average_28d 85.5, climatology_dow 73.7.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +6.3 | +0.7 … +14.6 | worse than the reference | -0.086 | -0.240 … -0.008 | 16.1 | 21.8 % | 0.99 | 0.310 | 0.929 |
| prophet_xgb | +11.9 | -3.4 … +41.1 | no detectable difference from the reference | -0.162 | -0.666 … 0.047 | 24.5 | 33.2 % | 0.88 | 0.459 | 0.929 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.79 (23/29) | 0.60 … 0.92 | calibrated | +61.9 | +39.4 … +90.7 | +47.7 % | systematically overestimates |
| prophet_xgb | 0.62 (18/29) | 0.42 … 0.79 | too narrow | +61.5 | +18.7 … +107.5 | +47.4 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 80.3 | 80.0 | 77.3 | -3.0 | -3.9 % |
| prophet_xgb | 96.2 | 85.6 | 66.8 | -29.5 | -44.1 % |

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
| 2026-04-18 | Saturday | 5 | 241 | +236 | the model got climatology weather (horizon 18 days); weekend |
| 2026-04-21 | Tuesday | 51 | 234 | +183 | the model got climatology weather (horizon 21 days) |
| 2026-04-03 | Friday | 0 | 182 | +182 | public holiday: Pitkäperjantai; actual 0, the venue was probably closed |
| 2026-04-15 | Wednesday | 53 | 229 | +176 | no identified cause, possibly an event the model does not know about |
| 2026-04-30 | Thursday | 100 | 236 | +136 | the model got climatology weather (horizon 30 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-04-03 | Friday | 0 | 268 | +268 | public holiday: Pitkäperjantai; actual 0, the venue was probably closed |
| 2026-04-18 | Saturday | 5 | 199 | +194 | the model got climatology weather (horizon 18 days); weekend |
| 2026-04-15 | Wednesday | 53 | 242 | +189 | no identified cause, possibly an event the model does not know about |
| 2026-04-12 | Sunday | 85 | 245 | +160 | weekend |
| 2026-04-10 | Friday | 142 | 302 | +160 | no identified cause, possibly an event the model does not know about |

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
- **Venue 2: 1 days are missing from the test period**, with no observation for them.
