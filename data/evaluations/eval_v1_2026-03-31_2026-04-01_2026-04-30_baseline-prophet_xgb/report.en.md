# Forecast evaluation report: 2026-04-01 – 2026-04-30

Run id: `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-04-01–2026-04-30 (30 days), training ends 2026-03-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 102.9 visitors, the main reference climatology_dow 96.2. No difference was detected: +6.7 visitors per day (95 % interval -3.2…+30.7). This sample (30 days) would only have resolved a difference of 34.5 visitors, i.e. 35.9 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 13,639, actual 13,189, difference +3.4 %, 80 % interval 13,639–20,089. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 343.2 visitors, the main reference climatology_dow 96.2. The model loses to the reference statistically: a difference of +247.0 visitors per day (95 % interval +167.1…+311.1). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 103.7 visitors, i.e. 107.8 % of the reference's MAE. The total for the period: forecast 23,156, actual 13,189, difference +75.6 %, 80 % interval 14,707–23,156. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 84.8 visitors, the main reference climatology_dow 73.7. The model loses to the reference statistically: a difference of +11.1 visitors per day (95 % interval +4.4…+26.4). The simple rule climatology_dow is better than the model on this window. This sample (29 days) would only have resolved a difference of 20.5 visitors, i.e. 27.9 % of the reference's MAE. The total for the period: forecast 5,733, actual 3,764, difference +52.3 %, 80 % interval 3,344–5,733. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 80.2 visitors, the main reference climatology_dow 73.7. No difference was detected: +6.5 visitors per day (95 % interval -4.4…+30.2). This sample (29 days) would only have resolved a difference of 22.2 visitors, i.e. 30.2 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 5,174, actual 3,764, difference +37.5 %, 80 % interval 2,442–5,174. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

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
| baseline | 13,639 | 13,189 | +450 | +3.4 % | 13,639 – 20,089 | no | 9,021 – 28,852 |
| climatology_dow | 13,292 | 13,189 | +103 | +0.8 % | 13,292 – 28,944 | no | 13,292 – 37,419 |
| moving_average_28d | 17,336 | 13,189 | +4,147 | +31.4 % | 17,336 – 20,813 | no | 12,546 – 27,846 |
| prophet_xgb | 23,156 | 13,189 | +9,967 | +75.6 % | 14,707 – 23,156 | no | 11,544 – 25,100 |
| seasonal_naive | 15,172 | 13,189 | +1,983 | +15.0 % | 15,172 – 19,406 | no | 10,655 – 23,270 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** climatology_dow (median relative error 1.86), prophet_xgb (median relative error 0.69). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 102.9 | 134.3 | 0.729 | +15.0 | 16.0 | 51.5 | 52.2 | 0.90 | 24.5 | 30 |
| baseline | 1-7 | 83.2 | 110.9 | 0.589 | -34.5 | 15.6 | 41.6 | 35.7 | 0.86 | 21.2 | 7 |
| baseline | 8-14 | 146.1 | 154.8 | 1.035 | +88.2 | 16.3 | 73.0 | 55.8 | 0.71 | 35.6 | 7 |
| baseline | 15-30 | 92.6 | 134.1 | 0.656 | +4.6 | 16.1 | 46.3 | 57.9 | 1.00 | 21.1 | 16 |
| climatology_dow | all | 96.2 | 122.7 | 0.681 | +3.4 | 49.5 | 48.1 | 80.8 | 0.33 | 22.3 | 30 |
| climatology_dow | 1-7 | 100.7 | 105.4 | 0.713 | -8.9 | 46.8 | 50.3 | 73.6 | 0.57 | 22.9 | 7 |
| climatology_dow | 8-14 | 100.5 | 124.1 | 0.712 | +58.0 | 73.5 | 50.3 | 92.9 | 0.14 | 24.3 | 7 |
| climatology_dow | 15-30 | 92.4 | 129.0 | 0.654 | -15.1 | 40.2 | 46.2 | 78.6 | 0.31 | 21.1 | 16 |
| moving_average_28d | all | 197.6 | 219.8 | 1.400 | +138.2 | 56.9 | 98.8 | 48.9 | 0.40 | 41.9 | 30 |
| moving_average_28d | 1-7 | 143.2 | 156.9 | 1.014 | +122.6 | 38.7 | 71.6 | 45.3 | 0.43 | 29.0 | 7 |
| moving_average_28d | 8-14 | 202.9 | 238.7 | 1.437 | +189.4 | 88.2 | 101.4 | 55.7 | 0.29 | 46.8 | 7 |
| moving_average_28d | 15-30 | 219.1 | 234.3 | 1.552 | +122.7 | 51.2 | 109.6 | 47.4 | 0.44 | 45.5 | 16 |
| prophet_xgb | all | 343.2 | 382.9 | 2.431 | +332.2 | 46.7 | 171.6 | 39.7 | 0.57 | 58.8 | 30 |
| prophet_xgb | 1-7 | 165.0 | 210.5 | 1.168 | +117.9 | 35.2 | 82.5 | 26.6 | 0.57 | 30.1 | 7 |
| prophet_xgb | 8-14 | 435.4 | 455.5 | 3.084 | +435.4 | 105.0 | 217.7 | 56.5 | 0.14 | 75.1 | 7 |
| prophet_xgb | 15-30 | 380.9 | 405.8 | 2.698 | +380.9 | 26.3 | 190.4 | 38.1 | 0.75 | 64.2 | 16 |
| seasonal_naive | all | 129.5 | 158.1 | 0.917 | +66.1 | 26.1 | 64.8 | 33.6 | 0.67 | 28.1 | 30 |
| seasonal_naive | 1-7 | 114.7 | 120.2 | 0.813 | +42.7 | 16.0 | 57.4 | 31.6 | 0.57 | 24.8 | 7 |
| seasonal_naive | 8-14 | 146.1 | 164.6 | 1.035 | +109.6 | 27.7 | 73.1 | 35.4 | 0.43 | 33.2 | 7 |
| seasonal_naive | 15-30 | 128.7 | 169.4 | 0.912 | +57.3 | 29.8 | 64.3 | 33.7 | 0.81 | 27.3 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 96.2). The references' MAE: seasonal_naive 129.5, moving_average_28d 197.6, climatology_dow 96.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +6.7 | -3.2 … +30.7 | no detectable difference from the reference | -0.070 | -0.314 … 0.034 | 34.5 | 35.9 % | 0.56 | 0.610 | 1.000 |
| prophet_xgb | +247.0 | +167.1 … +311.1 | worse than the reference | -2.568 | -3.617 … -1.607 | 103.7 | 107.8 % | 4.47 | 0.003 | 0.012 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.90 (27/30) | 0.73 … 0.98 | calibrated | +15.0 | -16.7 … +56.4 | +3.4 % | no systematic bias |
| prophet_xgb | 0.57 (17/30) | 0.37 … 0.75 | too narrow | +332.2 | +245.6 … +407.7 | +75.6 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 108.1 | 102.9 | 107.9 | -0.2 | -0.2 % |
| prophet_xgb | 356.7 | 343.2 | 325.5 | -31.2 | -9.6 % |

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
| 2026-04-16 | Thursday | 788 | 386 | -402 | no identified cause, possibly an event the model does not know about |
| 2026-04-24 | Friday | 683 | 472 | -211 | the model got climatology weather (horizon 24 days) |
| 2026-04-05 | Sunday | 485 | 280 | -205 | public holiday: Toinen pääsiäispäivä; weekend |
| 2026-04-10 | Friday | 625 | 422 | -203 | no identified cause, possibly an event the model does not know about |
| 2026-04-08 | Wednesday | 360 | 543 | +183 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-04-11 | Saturday | 556 | 1,218 | +662 | weekend |
| 2026-04-30 | Thursday | 364 | 939 | +575 | the model got climatology weather (horizon 30 days) |
| 2026-04-28 | Tuesday | 284 | 848 | +564 | the model got climatology weather (horizon 28 days) |
| 2026-04-29 | Wednesday | 254 | 801 | +547 | the model got climatology weather (horizon 29 days) |
| 2026-04-12 | Sunday | 212 | 748 | +536 | weekend |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5,733 | 3,764 | +1,969 | +52.3 % | 3,344 – 5,733 | yes | 1,450 – 7,620 |
| climatology_dow | 5,201 | 3,764 | +1,437 | +38.2 % | 5,134 – 7,281 | no | 2,451 – 11,929 |
| moving_average_28d | 5,608 | 3,764 | +1,844 | +49.0 % | 5,218 – 7,176 | no | 1,145 – 11,796 |
| prophet_xgb | 5,174 | 3,764 | +1,410 | +37.5 % | 2,442 – 5,174 | yes | 1,039 – 7,468 |
| seasonal_naive | 7,275 | 3,764 | +3,511 | +93.3 % | 6,503 – 10,686 | no | 3,088 – 17,544 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** baseline (median relative error 0.66), prophet_xgb (median relative error 0.51). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 84.8 | 107.5 | 0.668 | +67.9 | 12.1 | 42.4 | 17.0 | 0.83 | 63.0 ⚠ | 29 |
| baseline | 1-7 | 82.9 | 100.5 | 0.654 | +26.9 | 20.4 | 41.5 | 19.7 | 0.57 | 81.6 ⚠ | 7 |
| baseline | 8-14 | 62.8 | 83.8 | 0.495 | +62.2 | 8.0 | 31.4 | 9.2 | 1.00 | 35.7 | 7 |
| baseline | 15-30 | 95.9 | 119.9 | 0.756 | +89.7 | 10.2 | 48.0 | 19.4 | 0.87 | 67.0 | 15 |
| climatology_dow | all | 73.7 | 94.1 | 0.581 | +49.6 | 15.9 | 36.8 | 28.9 | 0.72 | 58.9 ⚠ | 29 |
| climatology_dow | 1-7 | 83.5 | 107.0 | 0.658 | +31.1 | 23.0 | 41.7 | 32.4 | 0.71 | 81.5 ⚠ | 7 |
| climatology_dow | 8-14 | 54.1 | 66.2 | 0.427 | +19.9 | 7.8 | 27.1 | 24.5 | 1.00 | 33.5 | 7 |
| climatology_dow | 15-30 | 78.2 | 98.7 | 0.617 | +72.0 | 16.4 | 39.1 | 29.3 | 0.60 | 60.3 | 15 |
| moving_average_28d | all | 85.5 | 103.6 | 0.674 | +63.6 | 14.8 | 42.7 | 27.7 | 0.86 | 65.5 ⚠ | 29 |
| moving_average_28d | 1-7 | 103.9 | 119.5 | 0.819 | +46.0 | 26.0 | 52.0 | 28.7 | 0.71 | 82.1 ⚠ | 7 |
| moving_average_28d | 8-14 | 67.5 | 86.8 | 0.532 | +34.8 | 13.2 | 33.7 | 21.0 | 1.00 | 45.8 | 7 |
| moving_average_28d | 15-30 | 85.3 | 102.8 | 0.672 | +85.3 | 10.4 | 42.6 | 30.4 | 0.87 | 67.0 | 15 |
| prophet_xgb | all | 80.2 | 99.6 | 0.632 | +48.6 | 13.4 | 40.1 | 20.6 | 0.62 | 73.2 ⚠ | 29 |
| prophet_xgb | 1-7 | 93.1 | 121.9 | 0.734 | +59.1 | 22.3 | 46.5 | 29.3 | 0.71 | 81.5 ⚠ | 7 |
| prophet_xgb | 8-14 | 77.8 | 92.4 | 0.613 | +76.7 | 11.4 | 38.9 | 12.4 | 1.00 | 48.8 | 7 |
| prophet_xgb | 15-30 | 75.3 | 90.8 | 0.593 | +30.7 | 10.2 | 37.6 | 20.3 | 0.40 | 80.6 | 15 |
| seasonal_naive | all | 131.1 | 161.4 | 1.034 | +121.1 | 23.4 | 65.6 | 47.7 | 0.66 | 75.6 ⚠ | 29 |
| seasonal_naive | 1-7 | 112.1 | 140.2 | 0.884 | +98.7 | 19.9 | 56.1 | 61.0 | 0.57 | 90.2 ⚠ | 7 |
| seasonal_naive | 8-14 | 105.0 | 127.8 | 0.828 | +87.6 | 7.7 | 52.5 | 46.4 | 1.00 | 45.9 | 7 |
| seasonal_naive | 15-30 | 152.2 | 183.2 | 1.200 | +147.1 | 32.3 | 76.1 | 42.1 | 0.53 | 82.8 | 15 |

⚠ sMAPE is flagged unreliable: the test period contains zero days (at most 2 in a bucket). On a zero day the symmetric ratio hits its ceiling regardless of how close the forecast was. sMAPE does not ground the verdict.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 73.7). The references' MAE: seasonal_naive 131.1, moving_average_28d 85.5, climatology_dow 73.7.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +11.1 | +4.4 … +26.4 | worse than the reference | -0.151 | -0.398 … -0.061 | 20.5 | 27.9 % | 1.49 | 0.151 | 0.452 |
| prophet_xgb | +6.5 | -4.4 … +30.2 | no detectable difference from the reference | -0.088 | -0.508 … 0.055 | 22.2 | 30.2 % | 0.59 | 0.610 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.83 (24/29) | 0.64 … 0.94 | calibrated | +67.9 | +42.5 … +107.1 | +52.3 % | systematically overestimates |
| prophet_xgb | 0.62 (18/29) | 0.42 … 0.79 | too narrow | +48.6 | +6.8 … +91.3 | +37.5 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 83.6 | 84.8 | 78.7 | -4.9 | -6.2 % |
| prophet_xgb | 86.9 | 80.2 | 69.6 | -17.2 | -24.7 % |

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
| 2026-04-18 | Saturday | 5 | 270 | +265 | the model got climatology weather (horizon 18 days); weekend |
| 2026-04-03 | Friday | 0 | 195 | +195 | public holiday: Pitkäperjantai; actual 0, the venue was probably closed |
| 2026-04-21 | Tuesday | 51 | 240 | +189 | the model got climatology weather (horizon 21 days) |
| 2026-04-15 | Wednesday | 53 | 240 | +187 | no identified cause, possibly an event the model does not know about |
| 2026-04-17 | Friday | 104 | 250 | +146 | the model got climatology weather (horizon 17 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-04-03 | Friday | 0 | 258 | +258 | public holiday: Pitkäperjantai; actual 0, the venue was probably closed |
| 2026-04-18 | Saturday | 5 | 185 | +180 | the model got climatology weather (horizon 18 days); weekend |
| 2026-04-15 | Wednesday | 53 | 227 | +174 | no identified cause, possibly an event the model does not know about |
| 2026-04-10 | Friday | 142 | 289 | +147 | no identified cause, possibly an event the model does not know about |
| 2026-04-12 | Sunday | 85 | 220 | +135 | weekend |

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
