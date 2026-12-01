# Forecast evaluation report: 2026-07-01 – 2026-07-31

Run id: `eval_v1_2026-06-30_2026-07-01_2026-07-31_baseline-prophet_xgb`

## 1. Verdict

Window 2026-07-01–2026-07-31 (31 days), training ends 2026-06-30, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 169.7 visitors, the main reference climatology_dow 156.2. No difference was detected: +13.4 visitors per day (95 % interval -23.7…+62.2). This sample (31 days) would only have resolved a difference of 44.6 visitors, i.e. 28.6 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 12,124, actual 16,994, difference -28.7 %, 80 % interval 9,861–13,606. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 161.8 visitors, the main reference climatology_dow 156.2. No difference was detected: +5.6 visitors per day (95 % interval -11.9…+29.6). This sample (31 days) would only have resolved a difference of 23.6 visitors, i.e. 15.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 13,075, actual 16,994, difference -23.1 %, 80 % interval 9,163–28,942. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 132.3 visitors, the main reference climatology_dow 56.8. The model loses to the reference statistically: a difference of +75.6 visitors per day (95 % interval +54.7…+95.9). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 26.3 visitors, i.e. 46.3 % of the reference's MAE. The total for the period: forecast 2,421, actual 6,276, difference -61.4 %, 80 % interval 2,315–3,630. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 86.6 visitors, the main reference climatology_dow 56.8. The model loses to the reference statistically: a difference of +29.9 visitors per day (95 % interval +14.1…+49.7). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 19.2 visitors, i.e. 33.9 % of the reference's MAE. The total for the period: forecast 3,804, actual 6,276, difference -39.4 %, 80 % interval 3,443–8,929. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-06-30**
- Test period: **2026-07-01 – 2026-07-31** (31 days, horizons 1–31)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 181 | 21 | 12 | 170.78 |
| 2 (Kaupungintalo) | 2026-01-01 | 179 | 13 | 12 | 107.29 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 12,124 | 16,994 | -4,870 | -28.7 % | 9,861 – 13,606 | no | 6,492 – 18,854 |
| climatology_dow | 13,653 | 16,994 | -3,341 | -19.7 % | 12,632 – 16,257 | no | 8,698 – 23,914 |
| moving_average_28d | 12,174 | 16,994 | -4,820 | -28.4 % | 9,329 – 12,220 | no | 6,036 – 17,391 |
| prophet_xgb | 13,075 | 16,994 | -3,919 | -23.1 % | 9,163 – 28,942 | yes | 5,391 – 29,617 |
| seasonal_naive | 11,228 | 16,994 | -5,766 | -33.9 % | 9,806 – 14,102 | no | 5,617 – 20,263 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 169.7 | 209.7 | 0.993 | -157.1 | 33.9 | 84.8 | 40.2 | 0.61 | 34.3 | 31 |
| baseline | 1-7 | 108.3 | 164.5 | 0.634 | -102.1 | 28.2 | 54.1 | 28.1 | 0.86 | 20.6 | 7 |
| baseline | 8-14 | 153.0 | 169.0 | 0.896 | -129.1 | 28.9 | 76.5 | 29.7 | 0.57 | 33.8 | 7 |
| baseline | 15-30 | 201.8 | 239.3 | 1.182 | -191.3 | 38.3 | 100.9 | 49.5 | 0.53 | 40.3 | 17 |
| climatology_dow | all | 156.2 | 194.9 | 0.915 | -107.8 | 27.7 | 78.1 | 37.5 | 0.84 | 30.4 | 31 |
| climatology_dow | 1-7 | 167.5 | 225.4 | 0.981 | -58.8 | 25.1 | 83.7 | 50.1 | 0.71 | 31.5 | 7 |
| climatology_dow | 8-14 | 162.1 | 175.4 | 0.949 | -62.5 | 21.8 | 81.0 | 32.8 | 1.00 | 33.5 | 7 |
| climatology_dow | 15-30 | 149.2 | 188.9 | 0.874 | -146.6 | 31.2 | 74.6 | 34.2 | 0.82 | 28.8 | 17 |
| moving_average_28d | all | 164.7 | 209.2 | 0.964 | -155.5 | 35.3 | 82.3 | 57.8 | 0.55 | 31.9 | 31 |
| moving_average_28d | 1-7 | 137.6 | 200.5 | 0.805 | -106.9 | 28.7 | 68.8 | 56.9 | 0.71 | 26.6 | 7 |
| moving_average_28d | 8-14 | 120.7 | 148.6 | 0.707 | -110.6 | 29.8 | 60.3 | 16.9 | 0.71 | 25.1 | 7 |
| moving_average_28d | 15-30 | 194.0 | 232.8 | 1.136 | -194.0 | 40.3 | 97.0 | 75.0 | 0.41 | 37.0 | 17 |
| prophet_xgb | all | 161.8 | 201.0 | 0.948 | -126.4 | 37.4 | 80.9 | 46.5 | 0.87 | 33.2 | 31 |
| prophet_xgb | 1-7 | 150.2 | 195.8 | 0.879 | -84.7 | 30.2 | 75.1 | 53.3 | 1.00 | 29.4 | 7 |
| prophet_xgb | 8-14 | 170.8 | 183.8 | 1.000 | -104.9 | 32.3 | 85.4 | 34.3 | 0.57 | 38.0 | 7 |
| prophet_xgb | 15-30 | 163.0 | 209.7 | 0.954 | -152.4 | 42.5 | 81.5 | 48.7 | 0.94 | 32.7 | 17 |
| seasonal_naive | all | 188.8 | 227.4 | 1.105 | -186.0 | 36.7 | 94.4 | 29.7 | 0.77 | 38.5 | 31 |
| seasonal_naive | 1-7 | 145.9 | 214.3 | 0.854 | -137.9 | 31.0 | 72.9 | 31.9 | 0.71 | 28.9 | 7 |
| seasonal_naive | 8-14 | 145.9 | 171.2 | 0.854 | -141.6 | 33.0 | 72.9 | 16.0 | 1.00 | 32.1 | 7 |
| seasonal_naive | 15-30 | 224.1 | 251.6 | 1.312 | -224.1 | 40.6 | 112.1 | 34.5 | 0.71 | 45.0 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 156.2). The references' MAE: seasonal_naive 188.8, moving_average_28d 164.7, climatology_dow 156.2.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +13.4 | -23.7 … +62.2 | no detectable difference from the reference | -0.086 | -0.406 … 0.129 | 44.6 | 28.6 % | 0.52 | 0.632 | 1.000 |
| prophet_xgb | +5.6 | -11.9 … +29.6 | no detectable difference from the reference | -0.036 | -0.193 … 0.065 | 23.6 | 15.1 % | 0.46 | 0.651 | 1.000 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.61 (19/31) | 0.42 … 0.78 | too narrow | -157.1 | -216.0 … -137.6 | -28.7 % | systematically underestimates |
| prophet_xgb | 0.87 (27/31) | 0.70 … 0.96 | calibrated | -126.4 | -178.5 … -108.5 | -23.1 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 159.0 | 169.7 | 179.8 | +20.9 | 11.6 % |
| prophet_xgb | 151.4 | 161.8 | 167.3 | +16.0 | 9.5 % |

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
| 2026-07-27 | Monday | 804 | 343 | -461 | the model got climatology weather (horizon 27 days) |
| 2026-07-15 | Wednesday | 703 | 317 | -386 | no identified cause, possibly an event the model does not know about |
| 2026-07-18 | Saturday | 826 | 464 | -362 | the model got climatology weather (horizon 18 days); weekend |
| 2026-07-25 | Saturday | 788 | 440 | -348 | heavy rain 12.6 mm; the model got climatology weather (horizon 25 days); weekend |
| 2026-07-06 | Monday | 755 | 413 | -342 | heavy rain 5.8 mm |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-07-27 | Monday | 804 | 322 | -482 | the model got climatology weather (horizon 27 days) |
| 2026-07-15 | Wednesday | 703 | 296 | -407 | no identified cause, possibly an event the model does not know about |
| 2026-07-06 | Monday | 755 | 388 | -367 | heavy rain 5.8 mm |
| 2026-07-20 | Monday | 610 | 286 | -324 | the model got climatology weather (horizon 20 days) |
| 2026-07-13 | Monday | 573 | 287 | -286 | no identified cause, possibly an event the model does not know about |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 2,421 | 6,276 | -3,855 | -61.4 % | 2,315 – 3,630 | no | 996 – 5,546 |
| climatology_dow | 4,921 | 6,276 | -1,355 | -21.6 % | 4,110 – 5,682 | no | 2,113 – 8,214 |
| moving_average_28d | 4,341 | 6,276 | -1,935 | -30.8 % | 3,296 – 4,877 | no | 611 – 7,732 |
| prophet_xgb | 3,804 | 6,276 | -2,472 | -39.4 % | 3,443 – 8,929 | yes | 1,267 – 10,114 |
| seasonal_naive | 4,548 | 6,276 | -1,728 | -27.5 % | 4,145 – 12,086 | yes | 1,578 – 10,847 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 132.3 | 154.9 | 1.233 | -128.5 | 18.0 | 66.2 | 44.0 | 0.37 | 87.9 | 30 |
| baseline | 1-7 | 70.3 | 90.7 | 0.655 | -60.9 | 13.9 | 35.1 | 14.6 | 0.57 | 63.2 | 7 |
| baseline | 8-14 | 111.9 | 130.6 | 1.043 | -109.5 | 16.2 | 56.0 | 49.0 | 0.43 | 77.0 | 7 |
| baseline | 15-30 | 168.4 | 184.1 | 1.570 | -166.4 | 20.6 | 84.2 | 54.8 | 0.25 | 103.4 | 16 |
| climatology_dow | all | 56.8 | 72.4 | 0.529 | -45.2 | 14.2 | 28.4 | 8.9 | 0.83 | 36.5 | 30 |
| climatology_dow | 1-7 | 37.9 | 50.4 | 0.354 | -2.5 | 10.2 | 19.0 | 11.2 | 0.86 | 39.4 | 7 |
| climatology_dow | 8-14 | 42.1 | 57.6 | 0.392 | -34.8 | 12.4 | 21.0 | 8.0 | 0.86 | 29.8 | 7 |
| climatology_dow | 15-30 | 71.4 | 85.2 | 0.666 | -68.3 | 16.7 | 35.7 | 8.3 | 0.81 | 38.2 | 16 |
| moving_average_28d | all | 100.9 | 115.6 | 0.941 | -64.5 | 20.3 | 50.5 | 22.5 | 0.50 | 63.3 | 30 |
| moving_average_28d | 1-7 | 62.8 | 90.8 | 0.586 | -20.1 | 17.1 | 31.4 | 17.7 | 0.71 | 48.6 | 7 |
| moving_average_28d | 8-14 | 90.6 | 101.6 | 0.845 | -52.4 | 19.2 | 45.3 | 14.0 | 0.71 | 61.0 | 7 |
| moving_average_28d | 15-30 | 122.1 | 130.1 | 1.138 | -89.2 | 22.2 | 61.0 | 28.4 | 0.31 | 70.8 | 16 |
| prophet_xgb | all | 86.6 | 106.8 | 0.808 | -82.4 | 16.7 | 43.3 | 27.3 | 0.77 | 61.4 | 30 |
| prophet_xgb | 1-7 | 57.9 | 74.2 | 0.539 | -41.6 | 12.9 | 28.9 | 16.2 | 0.71 | 66.1 | 7 |
| prophet_xgb | 8-14 | 94.9 | 119.5 | 0.884 | -94.9 | 15.9 | 47.4 | 43.5 | 0.43 | 84.8 | 7 |
| prophet_xgb | 15-30 | 95.6 | 112.9 | 0.891 | -94.8 | 18.7 | 47.8 | 25.0 | 0.94 | 49.1 | 16 |
| seasonal_naive | all | 68.9 | 89.5 | 0.642 | -57.6 | 15.8 | 34.4 | 17.1 | 0.93 | 40.4 | 30 |
| seasonal_naive | 1-7 | 55.4 | 78.2 | 0.517 | -14.0 | 12.0 | 27.7 | 26.8 | 0.86 | 47.3 | 7 |
| seasonal_naive | 8-14 | 49.7 | 63.0 | 0.463 | -46.3 | 14.1 | 24.9 | 14.0 | 1.00 | 31.1 | 7 |
| seasonal_naive | 15-30 | 83.1 | 102.9 | 0.775 | -81.6 | 18.2 | 41.6 | 14.2 | 0.94 | 41.5 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 56.8). The references' MAE: seasonal_naive 68.9, moving_average_28d 100.9, climatology_dow 56.8.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +75.6 | +54.7 … +95.9 | worse than the reference | -1.331 | -1.532 … -1.004 | 26.3 | 46.3 % | 5.44 | 0.000 | 0.002 |
| prophet_xgb | +29.9 | +14.1 … +49.7 | worse than the reference | -0.526 | -0.933 … -0.197 | 19.2 | 33.9 % | 2.88 | 0.056 | 0.168 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.37 (11/30) | 0.20 … 0.56 | too narrow | -128.5 | -166.7 … -98.7 | -61.4 % | systematically underestimates |
| prophet_xgb | 0.77 (23/30) | 0.58 … 0.90 | calibrated | -82.4 | -109.1 … -71.3 | -39.4 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 131.4 | 132.3 | 128.5 | -2.9 | -2.2 % |
| prophet_xgb | 87.1 | 86.6 | 76.9 | -10.2 | -13.3 % |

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
| 2026-07-28 | Tuesday | 387 | 81 | -306 | heavy rain 13.9 mm; the model got climatology weather (horizon 28 days) |
| 2026-07-15 | Wednesday | 309 | 73 | -236 | no identified cause, possibly an event the model does not know about |
| 2026-07-22 | Wednesday | 304 | 84 | -220 | the model got climatology weather (horizon 22 days) |
| 2026-07-17 | Friday | 281 | 68 | -213 | the model got climatology weather (horizon 17 days) |
| 2026-07-21 | Tuesday | 291 | 81 | -210 | the model got climatology weather (horizon 21 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-07-15 | Wednesday | 309 | 80 | -229 | no identified cause, possibly an event the model does not know about |
| 2026-07-08 | Wednesday | 315 | 92 | -223 | no identified cause, possibly an event the model does not know about |
| 2026-07-28 | Tuesday | 387 | 208 | -179 | heavy rain 13.9 mm; the model got climatology weather (horizon 28 days) |
| 2026-07-12 | Sunday | 203 | 38 | -165 | weekend |
| 2026-07-19 | Sunday | 231 | 83 | -148 | the model got climatology weather (horizon 19 days); weekend |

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
- **Venue 2: 1 days are missing from the test period**, with no observation for them.
