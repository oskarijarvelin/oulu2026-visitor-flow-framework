# Forecast evaluation report: 2026-08-01 – 2026-08-31

Run id: `eval_v1_2026-07-31_2026-08-01_2026-08-31_baseline-prophet_xgb`

## 1. Verdict

Window 2026-08-01–2026-08-31 (31 days), training ends 2026-07-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 249.4 visitors, the main reference climatology_dow 128.0. The model loses to the reference statistically: a difference of +121.4 visitors per day (95 % interval +52.9…+172.4). The simple rule climatology_dow is better than the model on this window. This sample (31 days) would only have resolved a difference of 62.7 visitors, i.e. 49.0 % of the reference's MAE. The total for the period: forecast 19,715, actual 13,514, difference +45.9 %, 80 % interval 18,467–27,349. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 349.0 visitors, the main reference climatology_dow 128.0. The model loses to the reference statistically: a difference of +221.0 visitors per day (95 % interval +101.1…+305.4). The simple rule climatology_dow is better than the model on this window. This sample (31 days) would only have resolved a difference of 92.3 visitors, i.e. 72.1 % of the reference's MAE. The total for the period: forecast 23,429, actual 13,514, difference +73.4 %, 80 % interval 22,109–31,345. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 41.3 visitors, the main reference climatology_dow 37.4. The model loses to the reference statistically: a difference of +3.9 visitors per day (95 % interval +0.6…+9.8). The simple rule climatology_dow is better than the model on this window. This sample (31 days) would only have resolved a difference of 8.0 visitors, i.e. 21.5 % of the reference's MAE. The total for the period: forecast 5,092, actual 4,866, difference +4.6 %, 80 % interval 5,092–10,308. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 52.1 visitors, the main reference climatology_dow 37.4. The model loses to the reference statistically: a difference of +14.7 visitors per day (95 % interval +0.4…+24.8). The simple rule climatology_dow is better than the model on this window. This sample (31 days) would only have resolved a difference of 18.2 visitors, i.e. 48.8 % of the reference's MAE. The total for the period: forecast 4,748, actual 4,866, difference -2.4 %, 80 % interval 4,582–9,852. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-07-31**
- Test period: **2026-08-01 – 2026-08-31** (31 days, horizons 1–31)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 212 | 21 | 12 | 163.08 |
| 2 (Kaupungintalo) | 2026-01-01 | 209 | 13 | 12 | 98.33 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 19,715 | 13,514 | +6,201 | +45.9 % | 18,467 – 27,349 | no | 11,677 – 37,904 |
| climatology_dow | 14,172 | 13,514 | +658 | +4.9 % | 13,066 – 16,902 | yes | 8,597 – 25,386 |
| moving_average_28d | 17,464 | 13,514 | +3,950 | +29.2 % | 15,214 – 20,615 | no | 9,748 – 28,923 |
| prophet_xgb | 23,429 | 13,514 | +9,915 | +73.4 % | 22,109 – 31,345 | no | 13,052 – 44,558 |
| seasonal_naive | 18,747 | 13,514 | +5,233 | +38.7 % | 18,747 – 26,305 | no | 9,632 – 38,311 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 249.4 | 269.4 | 1.530 | +200.0 | 38.3 | 124.7 | 78.7 | 0.55 | 48.6 | 31 |
| baseline | 1-7 | 214.8 | 234.9 | 1.317 | +214.8 | 14.0 | 107.4 | 55.0 | 0.86 | 39.7 | 7 |
| baseline | 8-14 | 200.1 | 222.7 | 1.227 | +29.5 | 27.9 | 100.0 | 46.6 | 0.86 | 34.7 | 7 |
| baseline | 15-30 | 284.0 | 298.6 | 1.742 | +264.2 | 52.7 | 142.0 | 101.6 | 0.29 | 58.0 | 17 |
| climatology_dow | all | 128.0 | 180.4 | 0.785 | +21.2 | 20.7 | 64.0 | 50.1 | 0.84 | 27.2 | 31 |
| climatology_dow | 1-7 | 82.8 | 95.4 | 0.508 | +24.4 | 15.0 | 41.4 | 40.2 | 1.00 | 17.6 | 7 |
| climatology_dow | 8-14 | 178.0 | 276.9 | 1.091 | -125.8 | 30.4 | 89.0 | 72.9 | 0.71 | 29.6 | 7 |
| climatology_dow | 15-30 | 126.0 | 155.0 | 0.773 | +80.5 | 19.1 | 63.0 | 44.7 | 0.82 | 30.1 | 17 |
| moving_average_28d | all | 200.8 | 225.6 | 1.231 | +127.4 | 23.0 | 100.4 | 55.7 | 0.74 | 41.7 | 31 |
| moving_average_28d | 1-7 | 131.1 | 145.7 | 0.804 | +131.1 | 12.6 | 65.5 | 47.0 | 1.00 | 27.3 | 7 |
| moving_average_28d | 8-14 | 219.8 | 264.4 | 1.348 | -19.1 | 34.0 | 109.9 | 58.1 | 0.71 | 38.2 | 7 |
| moving_average_28d | 15-30 | 221.7 | 235.1 | 1.360 | +186.2 | 22.7 | 110.9 | 58.3 | 0.65 | 49.0 | 17 |
| prophet_xgb | all | 349.0 | 381.3 | 2.140 | +319.8 | 60.6 | 174.5 | 100.1 | 0.42 | 60.7 | 31 |
| prophet_xgb | 1-7 | 285.1 | 306.1 | 1.748 | +285.1 | 19.8 | 142.6 | 71.8 | 0.57 | 48.7 | 7 |
| prophet_xgb | 8-14 | 260.6 | 270.7 | 1.598 | +131.3 | 24.4 | 130.3 | 71.0 | 0.86 | 43.0 | 7 |
| prophet_xgb | 15-30 | 411.8 | 443.2 | 2.525 | +411.8 | 92.3 | 205.9 | 123.8 | 0.18 | 73.0 | 17 |
| seasonal_naive | all | 218.6 | 271.8 | 1.341 | +168.8 | 29.9 | 109.3 | 80.0 | 0.77 | 42.0 | 31 |
| seasonal_naive | 1-7 | 196.4 | 227.6 | 1.205 | +163.9 | 11.7 | 98.2 | 80.2 | 1.00 | 36.4 | 7 |
| seasonal_naive | 8-14 | 170.3 | 242.1 | 1.044 | +13.7 | 30.9 | 85.1 | 67.2 | 1.00 | 28.6 | 7 |
| seasonal_naive | 15-30 | 247.6 | 298.8 | 1.519 | +234.7 | 37.0 | 123.8 | 85.2 | 0.59 | 49.9 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 128.0). The references' MAE: seasonal_naive 218.6, moving_average_28d 200.8, climatology_dow 128.0.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +121.4 | +52.9 … +172.4 | worse than the reference | -0.949 | -1.520 … -0.333 | 62.7 | 49.0 % | 3.57 | 0.034 | 0.112 |
| prophet_xgb | +221.0 | +101.1 … +305.4 | worse than the reference | -1.727 | -2.664 … -0.646 | 92.3 | 72.1 % | 3.74 | 0.028 | 0.112 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.55 (17/31) | 0.36 … 0.73 | too narrow | +200.0 | +71.9 … +294.3 | +45.9 % | systematically overestimates |
| prophet_xgb | 0.42 (13/31) | 0.25 … 0.61 | too narrow | +319.8 | +173.5 … +428.7 | +73.4 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 224.0 | 249.4 | 244.3 | +20.3 | 8.3 % |
| prophet_xgb | 318.1 | 349.0 | 340.7 | +22.7 | 6.6 % |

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
| 2026-08-22 | Saturday | 287 | 743 | +456 | the model got climatology weather (horizon 22 days); weekend |
| 2026-08-14 | Friday | 1,084 | 672 | -412 | no identified cause, possibly an event the model does not know about |
| 2026-08-04 | Tuesday | 397 | 793 | +396 | no identified cause, possibly an event the model does not know about |
| 2026-08-31 | Monday | 263 | 644 | +381 | the model got climatology weather (horizon 31 days) |
| 2026-08-21 | Friday | 268 | 641 | +373 | the model got climatology weather (horizon 21 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-08-22 | Saturday | 287 | 1,078 | +791 | the model got climatology weather (horizon 22 days); weekend |
| 2026-08-31 | Monday | 263 | 833 | +570 | the model got climatology weather (horizon 31 days) |
| 2026-08-29 | Saturday | 450 | 1,016 | +566 | the model got climatology weather (horizon 29 days); weekend |
| 2026-08-24 | Monday | 313 | 830 | +517 | the model got climatology weather (horizon 24 days) |
| 2026-08-04 | Tuesday | 397 | 863 | +466 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5,092 | 4,866 | +226 | +4.6 % | 5,092 – 10,308 | no | 2,155 – 16,879 |
| climatology_dow | 5,091 | 4,866 | +225 | +4.6 % | 4,307 – 5,684 | yes | 2,262 – 7,959 |
| moving_average_28d | 6,586 | 4,866 | +1,720 | +35.3 % | 5,946 – 8,404 | no | 896 – 12,967 |
| prophet_xgb | 4,748 | 4,866 | -118 | -2.4 % | 4,582 – 9,852 | yes | 1,872 – 11,404 |
| seasonal_naive | 6,738 | 4,866 | +1,872 | +38.5 % | 6,475 – 19,007 | no | 2,911 – 14,059 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** baseline (median relative error 1.25). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 41.3 | 60.5 | 0.420 | +7.3 | 10.9 | 20.7 | 38.9 | 0.94 | 31.5 | 31 |
| baseline | 1-7 | 23.9 | 29.6 | 0.243 | +3.6 | 9.9 | 12.0 | 20.2 | 1.00 | 19.7 | 7 |
| baseline | 8-14 | 34.2 | 41.9 | 0.348 | -3.2 | 10.5 | 17.1 | 38.4 | 0.86 | 30.7 | 7 |
| baseline | 15-30 | 51.4 | 74.7 | 0.523 | +13.1 | 11.4 | 25.7 | 46.8 | 0.94 | 36.6 | 17 |
| climatology_dow | all | 37.4 | 59.6 | 0.380 | +7.3 | 10.8 | 18.7 | 12.5 | 0.81 | 27.8 | 31 |
| climatology_dow | 1-7 | 17.5 | 20.1 | 0.178 | +4.3 | 9.7 | 8.7 | 8.9 | 1.00 | 9.9 | 7 |
| climatology_dow | 8-14 | 25.3 | 38.7 | 0.257 | -7.1 | 9.9 | 12.7 | 9.3 | 0.86 | 19.6 | 7 |
| climatology_dow | 15-30 | 50.6 | 75.5 | 0.514 | +14.4 | 11.6 | 25.3 | 15.4 | 0.71 | 38.6 | 17 |
| moving_average_28d | all | 80.2 | 101.4 | 0.815 | +55.5 | 14.7 | 40.1 | 26.1 | 0.84 | 53.3 | 31 |
| moving_average_28d | 1-7 | 58.2 | 80.7 | 0.592 | +48.0 | 14.4 | 29.1 | 23.7 | 0.86 | 39.0 | 7 |
| moving_average_28d | 8-14 | 60.6 | 79.6 | 0.616 | +36.6 | 14.7 | 30.3 | 23.6 | 1.00 | 37.4 | 7 |
| moving_average_28d | 15-30 | 97.3 | 116.0 | 0.989 | +66.3 | 14.7 | 48.6 | 28.2 | 0.76 | 65.7 | 17 |
| prophet_xgb | all | 52.1 | 73.3 | 0.530 | -3.8 | 12.1 | 26.0 | 21.1 | 0.87 | 42.2 | 31 |
| prophet_xgb | 1-7 | 34.9 | 37.9 | 0.355 | +1.2 | 11.0 | 17.4 | 12.3 | 1.00 | 29.8 | 7 |
| prophet_xgb | 8-14 | 38.0 | 54.6 | 0.387 | -7.5 | 12.0 | 19.0 | 30.7 | 0.86 | 27.9 | 7 |
| prophet_xgb | 15-30 | 65.0 | 89.3 | 0.661 | -4.3 | 12.5 | 32.5 | 20.7 | 0.82 | 53.2 | 17 |
| seasonal_naive | all | 82.7 | 101.9 | 0.841 | +60.4 | 9.6 | 41.4 | 30.3 | 0.90 | 47.1 | 31 |
| seasonal_naive | 1-7 | 59.4 | 72.9 | 0.604 | +56.9 | 9.5 | 29.7 | 32.9 | 1.00 | 32.2 | 7 |
| seasonal_naive | 8-14 | 76.9 | 93.9 | 0.782 | +45.4 | 7.3 | 38.4 | 26.4 | 0.86 | 46.3 | 7 |
| seasonal_naive | 15-30 | 94.7 | 114.6 | 0.963 | +68.0 | 10.6 | 47.4 | 30.8 | 0.88 | 53.6 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 37.4). The references' MAE: seasonal_naive 82.7, moving_average_28d 80.2, climatology_dow 37.4.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +3.9 | +0.6 … +9.8 | worse than the reference | -0.105 | -0.351 … -0.012 | 8.0 | 21.5 % | 1.28 | 0.227 | 0.227 |
| prophet_xgb | +14.7 | +0.4 … +24.8 | worse than the reference | -0.394 | -0.659 … -0.010 | 18.2 | 48.8 % | 1.96 | 0.076 | 0.153 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.94 (29/31) | 0.79 … 0.99 | calibrated | +7.3 | -10.9 … +29.8 | +4.6 % | no systematic bias |
| prophet_xgb | 0.87 (27/31) | 0.70 … 0.96 | calibrated | -3.8 | -18.0 … +20.3 | -2.4 % | no systematic bias |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 45.7 | 41.3 | 42.4 | -3.3 | -7.8 % |
| prophet_xgb | 55.9 | 52.1 | 46.2 | -9.6 | -20.8 % |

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
| 2026-08-26 | Wednesday | 21 | 194 | +173 | the model got climatology weather (horizon 26 days) |
| 2026-08-15 | Saturday | 371 | 220 | -151 | heavy rain 8.7 mm; weekend |
| 2026-08-27 | Thursday | 317 | 180 | -137 | the model got climatology weather (horizon 27 days) |
| 2026-08-19 | Wednesday | 138 | 248 | +110 | heavy rain 8.3 mm; the model got climatology weather (horizon 19 days) |
| 2026-08-13 | Thursday | 284 | 198 | -86 | no identified cause, possibly an event the model does not know about |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 | Saturday | 371 | 158 | -213 | heavy rain 8.7 mm; weekend |
| 2026-08-27 | Thursday | 317 | 144 | -173 | the model got climatology weather (horizon 27 days) |
| 2026-08-16 | Sunday | 145 | 291 | +146 | heavy rain 35.2 mm; weekend |
| 2026-08-26 | Wednesday | 21 | 160 | +139 | the model got climatology weather (horizon 26 days) |
| 2026-08-13 | Thursday | 284 | 173 | -111 | no identified cause, possibly an event the model does not know about |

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
