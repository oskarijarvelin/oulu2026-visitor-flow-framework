# Forecast evaluation report: 2026-06-01 – 2026-06-30

Run id: `eval_v1_2026-05-31_2026-06-01_2026-06-30_baseline-prophet_xgb`

## 1. Verdict

Window 2026-06-01–2026-06-30 (30 days), training ends 2026-05-31, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 300.6 visitors, the main reference climatology_dow 138.9. The model loses to the reference statistically: a difference of +161.7 visitors per day (95 % interval +54.9…+261.7). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 103.8 visitors, i.e. 74.7 % of the reference's MAE. The total for the period: forecast 3,107, actual 11,865, difference -73.8 %, 80 % interval 2,234–3,594. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 193.8 visitors, the main reference climatology_dow 138.9. The model loses to the reference statistically: a difference of +54.8 visitors per day (95 % interval +20.6…+83.2). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 79.7 visitors, i.e. 57.3 % of the reference's MAE. The total for the period: forecast 6,650, actual 11,865, difference -44.0 %, 80 % interval 3,741–6,650. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 86.7 visitors, the main reference climatology_dow 45.4. The model loses to the reference statistically: a difference of +41.3 visitors per day (95 % interval +8.1…+71.4). The simple rule climatology_dow is better than the model on this window. This sample (30 days) would only have resolved a difference of 45.8 visitors, i.e. 100.9 % of the reference's MAE. The total for the period: forecast 1,825, actual 4,254, difference -57.1 %, 80 % interval 1,378–2,134. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 60.8 visitors, the main reference climatology_dow 45.4. No difference was detected: +15.4 visitors per day (95 % interval -16.4…+46.8). This sample (30 days) would only have resolved a difference of 39.5 visitors, i.e. 87.0 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 2,907, actual 4,254, difference -31.7 %, 80 % interval 2,461–5,684. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-05-31**
- Test period: **2026-06-01 – 2026-06-30** (30 days, horizons 1–30)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 151 | 21 | 11 | 170.43 |
| 2 (Kaupungintalo) | 2026-01-01 | 149 | 10 | 11 | 114.39 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 3,107 | 11,865 | -8,758 | -73.8 % | 2,234 – 3,594 | no | 1,788 – 4,400 |
| climatology_dow | 13,327 | 11,865 | +1,462 | +12.3 % | 13,327 – 19,805 | no | 9,493 – 26,445 |
| moving_average_28d | 14,457 | 11,865 | +2,592 | +21.8 % | 11,717 – 15,181 | yes | 7,548 – 21,891 |
| prophet_xgb | 6,650 | 11,865 | -5,216 | -44.0 % | 3,741 – 6,650 | no | 2,697 – 7,109 |
| seasonal_naive | 13,351 | 11,865 | +1,486 | +12.5 % | 11,444 – 15,998 | yes | 7,750 – 20,133 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

⚠ **The interval for these models is not calibrated:** prophet_xgb (median relative error 0.63). The models of the nested backtest are trained on shorter and poorer data than the outer model, so their errors carry a level shift rather than mere spread. The interval inherits it. Read the difference in the total and the bias separately, not the interval.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 300.6 | 374.3 | 1.764 | -291.9 | 33.6 | 150.3 | 253.0 | 0.30 | 140.9 | 30 |
| baseline | 1-7 | 94.3 | 116.7 | 0.553 | -57.0 | 19.1 | 47.1 | 22.1 | 0.86 | 26.1 | 7 |
| baseline | 8-14 | 342.7 | 492.7 | 2.011 | -342.7 | 39.7 | 171.3 | 295.7 | 0.43 | 120.6 | 7 |
| baseline | 15-30 | 372.5 | 388.0 | 2.186 | -372.5 | 37.3 | 186.3 | 335.2 | 0.00 | 199.9 | 16 |
| climatology_dow | all | 138.9 | 201.7 | 0.815 | +48.7 | 32.7 | 69.5 | 53.2 | 0.73 | 31.0 | 30 |
| climatology_dow | 1-7 | 110.7 | 124.9 | 0.649 | +71.1 | 21.2 | 55.3 | 54.7 | 0.71 | 28.7 | 7 |
| climatology_dow | 8-14 | 160.2 | 259.1 | 0.940 | -16.9 | 25.0 | 80.1 | 61.8 | 0.71 | 26.6 | 7 |
| climatology_dow | 15-30 | 142.0 | 200.3 | 0.833 | +67.6 | 41.2 | 71.0 | 48.8 | 0.75 | 33.9 | 16 |
| moving_average_28d | all | 150.4 | 191.0 | 0.883 | +86.4 | 21.6 | 75.2 | 46.0 | 0.83 | 35.5 | 30 |
| moving_average_28d | 1-7 | 150.0 | 171.8 | 0.880 | +104.2 | 26.3 | 75.0 | 34.0 | 0.86 | 38.9 | 7 |
| moving_average_28d | 8-14 | 196.5 | 269.4 | 1.153 | +16.2 | 20.6 | 98.2 | 80.9 | 0.86 | 37.4 | 7 |
| moving_average_28d | 15-30 | 130.5 | 153.9 | 0.766 | +109.3 | 20.0 | 65.2 | 36.0 | 0.81 | 33.2 | 16 |
| prophet_xgb | all | 193.8 | 252.1 | 1.137 | -173.9 | 30.6 | 96.9 | 153.5 | 0.10 | 63.2 | 30 |
| prophet_xgb | 1-7 | 147.8 | 169.1 | 0.867 | -147.8 | 26.2 | 73.9 | 104.9 | 0.00 | 49.9 | 7 |
| prophet_xgb | 8-14 | 241.8 | 356.4 | 1.419 | -241.8 | 37.2 | 120.9 | 199.8 | 0.00 | 66.5 | 7 |
| prophet_xgb | 15-30 | 192.8 | 226.0 | 1.132 | -155.5 | 29.5 | 96.4 | 154.5 | 0.19 | 67.6 | 16 |
| seasonal_naive | all | 186.1 | 263.4 | 1.092 | +49.5 | 32.4 | 93.1 | 53.7 | 0.60 | 39.2 | 30 |
| seasonal_naive | 1-7 | 171.7 | 197.3 | 1.008 | +48.0 | 15.8 | 85.9 | 47.8 | 0.71 | 41.7 | 7 |
| seasonal_naive | 8-14 | 267.7 | 374.6 | 1.571 | -40.0 | 56.9 | 133.9 | 107.2 | 0.43 | 49.7 | 7 |
| seasonal_naive | 15-30 | 156.8 | 227.4 | 0.920 | +89.4 | 29.1 | 78.4 | 32.9 | 0.62 | 33.4 | 16 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 138.9). The references' MAE: seasonal_naive 186.1, moving_average_28d 150.4, climatology_dow 138.9.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +161.7 | +54.9 … +261.7 | worse than the reference | -1.164 | -1.814 … -0.412 | 103.8 | 74.7 % | 2.51 | 0.050 | 0.099 |
| prophet_xgb | +54.8 | +20.6 … +83.2 | worse than the reference | -0.395 | -0.564 … -0.127 | 79.7 | 57.3 % | 2.73 | 0.002 | 0.006 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.30 (9/30) | 0.15 … 0.49 | too narrow | -291.9 | -421.3 … -158.4 | -73.8 % | systematically underestimates |
| prophet_xgb | 0.10 (3/30) | 0.02 … 0.27 | too narrow | -173.9 | -236.9 … -126.7 | -44.0 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 300.6 | 300.6 | 299.0 | -1.7 | -0.6 % |
| prophet_xgb | 190.9 | 193.8 | 177.6 | -13.3 | -7.5 % |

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
| 2026-06-12 | Friday | 1,113 | 0 | -1,113 | no identified cause, possibly an event the model does not know about |
| 2026-06-22 | Monday | 620 | 0 | -620 | the model got climatology weather (horizon 22 days) |
| 2026-06-15 | Monday | 513 | 0 | -513 | no identified cause, possibly an event the model does not know about |
| 2026-06-23 | Tuesday | 457 | 0 | -457 | the model got climatology weather (horizon 23 days) |
| 2026-06-13 | Saturday | 449 | 0 | -449 | weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-06-12 | Friday | 1,113 | 249 | -864 | no identified cause, possibly an event the model does not know about |
| 2026-06-22 | Monday | 620 | 152 | -468 | the model got climatology weather (horizon 22 days) |
| 2026-06-15 | Monday | 513 | 91 | -422 | no identified cause, possibly an event the model does not know about |
| 2026-06-02 | Tuesday | 578 | 276 | -302 | no identified cause, possibly an event the model does not know about |
| 2026-06-17 | Wednesday | 436 | 161 | -275 | heavy rain 7.7 mm; the model got climatology weather (horizon 17 days) |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 1,825 | 4,254 | -2,429 | -57.1 % | 1,378 – 2,134 | no | 700 – 3,086 |
| climatology_dow | 4,874 | 4,254 | +620 | +14.6 % | 4,145 – 5,920 | yes | 2,112 – 8,810 |
| moving_average_28d | 5,159 | 4,254 | +905 | +21.3 % | 4,058 – 6,046 | yes | 901 – 9,592 |
| prophet_xgb | 2,907 | 4,254 | -1,347 | -31.7 % | 2,461 – 5,684 | yes | 834 – 6,534 |
| seasonal_naive | 3,401 | 4,254 | -853 | -20.1 % | 3,200 – 10,124 | yes | 1,164 – 9,882 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 86.7 | 108.6 | 0.758 | -81.0 | 13.0 | 43.3 | 46.5 | 0.27 | 91.5 ⚠ | 30 |
| baseline | 1-7 | 63.8 | 73.6 | 0.558 | -63.8 | 11.1 | 31.9 | 18.9 | 0.43 | 53.5 | 7 |
| baseline | 8-14 | 72.9 | 92.8 | 0.637 | -72.9 | 13.6 | 36.4 | 29.5 | 0.43 | 56.7 | 7 |
| baseline | 15-30 | 102.7 | 126.4 | 0.898 | -92.0 | 13.5 | 51.4 | 65.9 | 0.12 | 123.4 ⚠ | 16 |
| climatology_dow | all | 45.4 | 71.2 | 0.397 | +20.7 | 14.9 | 22.7 | 15.3 | 0.87 | 38.5 ⚠ | 30 |
| climatology_dow | 1-7 | 25.8 | 33.0 | 0.225 | +25.8 | 6.8 | 12.9 | 17.8 | 1.00 | 18.3 | 7 |
| climatology_dow | 8-14 | 41.9 | 52.2 | 0.366 | -7.6 | 9.8 | 20.9 | 12.3 | 0.86 | 28.3 | 7 |
| climatology_dow | 15-30 | 55.5 | 88.5 | 0.485 | +30.8 | 20.7 | 27.7 | 15.5 | 0.81 | 51.8 ⚠ | 16 |
| moving_average_28d | all | 71.4 | 93.3 | 0.624 | +30.2 | 15.7 | 35.7 | 17.9 | 0.73 | 60.6 ⚠ | 30 |
| moving_average_28d | 1-7 | 42.6 | 65.0 | 0.372 | +32.0 | 12.2 | 21.3 | 18.7 | 0.86 | 36.1 | 7 |
| moving_average_28d | 8-14 | 63.7 | 77.0 | 0.557 | -1.5 | 14.5 | 31.9 | 13.7 | 0.86 | 39.6 | 7 |
| moving_average_28d | 15-30 | 87.4 | 109.0 | 0.764 | +43.2 | 17.7 | 43.7 | 19.4 | 0.62 | 80.5 ⚠ | 16 |
| prophet_xgb | all | 60.8 | 77.1 | 0.531 | -44.9 | 12.8 | 30.4 | 24.8 | 0.60 | 88.9 ⚠ | 30 |
| prophet_xgb | 1-7 | 36.4 | 39.3 | 0.318 | -25.3 | 10.5 | 18.2 | 11.1 | 0.86 | 53.3 | 7 |
| prophet_xgb | 8-14 | 37.1 | 45.5 | 0.324 | -18.0 | 13.5 | 18.5 | 18.3 | 0.86 | 43.7 | 7 |
| prophet_xgb | 15-30 | 81.8 | 97.8 | 0.715 | -65.2 | 13.5 | 40.9 | 33.6 | 0.38 | 126.7 ⚠ | 16 |
| seasonal_naive | all | 62.4 | 76.0 | 0.546 | -28.4 | 14.0 | 31.2 | 19.9 | 0.83 | 57.9 ⚠ | 30 |
| seasonal_naive | 1-7 | 53.1 | 62.3 | 0.465 | -27.7 | 10.3 | 26.6 | 20.7 | 1.00 | 39.7 | 7 |
| seasonal_naive | 8-14 | 61.1 | 72.8 | 0.535 | -61.1 | 13.9 | 30.6 | 14.6 | 0.86 | 48.2 | 7 |
| seasonal_naive | 15-30 | 67.1 | 82.5 | 0.586 | -14.4 | 15.7 | 33.5 | 21.9 | 0.75 | 70.2 ⚠ | 16 |

⚠ sMAPE is flagged unreliable: the test period contains zero days (at most 3 in a bucket). On a zero day the symmetric ratio hits its ceiling regardless of how close the forecast was. sMAPE does not ground the verdict.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 45.4). The references' MAE: seasonal_naive 62.4, moving_average_28d 71.4, climatology_dow 45.4.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +41.3 | +8.1 … +71.4 | worse than the reference | -0.910 | -2.335 … -0.109 | 45.8 | 100.9 % | 2.06 | 0.014 | 0.041 |
| prophet_xgb | +15.4 | -16.4 … +46.8 | no detectable difference from the reference | -0.339 | -1.515 … 0.228 | 39.5 | 87.0 % | 0.74 | 0.524 | 0.524 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.27 (8/30) | 0.12 … 0.46 | too narrow | -81.0 | -101.9 … -64.9 | -57.1 % | systematically underestimates |
| prophet_xgb | 0.60 (18/30) | 0.41 … 0.77 | too narrow | -44.9 | -72.2 … -20.9 | -31.7 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 85.1 | 86.7 | 90.0 | +4.9 | 5.4 % |
| prophet_xgb | 68.6 | 60.8 | 84.2 | +15.6 | 18.6 % |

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
| 2026-06-16 | Tuesday | 316 | 81 | -235 | heavy rain 9.5 mm |
| 2026-06-09 | Tuesday | 309 | 106 | -203 | no identified cause, possibly an event the model does not know about |
| 2026-06-18 | Thursday | 239 | 37 | -202 | the model got climatology weather (horizon 18 days) |
| 2026-06-27 | Saturday | 207 | 37 | -170 | the model got climatology weather (horizon 27 days); weekend |
| 2026-06-23 | Tuesday | 219 | 51 | -168 | the model got climatology weather (horizon 23 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-06-27 | Saturday | 207 | 40 | -167 | the model got climatology weather (horizon 27 days); weekend |
| 2026-06-24 | Wednesday | 204 | 42 | -162 | the model got climatology weather (horizon 24 days) |
| 2026-06-28 | Sunday | 151 | 0 | -151 | the model got climatology weather (horizon 28 days); weekend |
| 2026-06-17 | Wednesday | 189 | 55 | -134 | heavy rain 7.7 mm; the model got climatology weather (horizon 17 days) |
| 2026-06-25 | Thursday | 183 | 50 | -133 | the model got climatology weather (horizon 25 days) |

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
