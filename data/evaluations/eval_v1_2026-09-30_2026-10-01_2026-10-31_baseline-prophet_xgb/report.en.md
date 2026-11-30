# Forecast evaluation report: 2026-10-01 – 2026-10-31

Run id: `eval_v1_2026-09-30_2026-10-01_2026-10-31_baseline-prophet_xgb`

## 1. Verdict

Window 2026-10-01–2026-10-31 (31 days), training ends 2026-09-30, training window all, weather mode operational. Venue 1 (Pekuri): the model baseline made a mean daily error of 100.9 visitors, the main reference climatology_dow 112.0. No difference was detected: -11.1 visitors per day (95 % interval -20.9…+15.5). This sample (31 days) would only have resolved a difference of 39.7 visitors, i.e. 35.4 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 12,493, actual 12,198, difference +2.4 %, 80 % interval 11,319–18,665. Venue 1 (Pekuri): the model prophet_xgb made a mean daily error of 149.7 visitors, the main reference climatology_dow 112.0. The model loses to the reference statistically: a difference of +37.7 visitors per day (95 % interval +2.9…+100.0). The simple rule climatology_dow is better than the model on this window. This sample (31 days) would only have resolved a difference of 46.9 visitors, i.e. 41.9 % of the reference's MAE. The total for the period: forecast 16,245, actual 12,198, difference +33.2 %, 80 % interval 13,196–21,232. Venue 2 (Kaupungintalo): the model baseline made a mean daily error of 49.0 visitors, the main reference climatology_dow 57.1. No difference was detected: -8.2 visitors per day (95 % interval -18.6…+6.1). This sample (31 days) would only have resolved a difference of 15.7 visitors, i.e. 27.5 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 4,446, actual 3,840, difference +15.8 %, 80 % interval 4,161–29,819. Venue 2 (Kaupungintalo): the model prophet_xgb made a mean daily error of 42.5 visitors, the main reference climatology_dow 57.1. No difference was detected: -14.6 visitors per day (95 % interval -29.4…+1.9). This sample (31 days) would only have resolved a difference of 22.9 visitors, i.e. 40.1 % of the reference's MAE; "no difference" therefore does not mean equivalence. The total for the period: forecast 3,149, actual 3,840, difference -18.0 %, 80 % interval 2,925–6,345. A single window's result is descriptive, not probative: the actual evidence comes from pooling several windows.

## 2. The window and the setup

- Origin (the last training day): **2026-09-30**
- Test period: **2026-10-01 – 2026-10-31** (31 days, horizons 1–31)
- Training window: `all`
- Models: baseline, prophet_xgb
- References: seasonal_naive, moving_average_28d, climatology_dow
- Main reference rule: `best`
- Weather modes: perfect, operational, climatology (the verdict comes from `operational`)
- Bootstrap: 10,000 resamples, block length 7 days, seed 20260101

| Venue | Training starts | Training days | Zero days | Nested origins | MASE denominator |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 273 | 21 | 12 | 178.35 |
| 2 (Kaupungintalo) | 2026-01-01 | 270 | 13 | 12 | 92.93 |

The prediction interval quantiles come from a nested backtest run entirely inside the training window: its last inner origin is the origin minus the horizon, so no inner forecast reaches into the test period.

## Venue 1 (Pekuri)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 12,493 | 12,198 | +295 | +2.4 % | 11,319 – 18,665 | yes | 6,974 – 26,171 |
| climatology_dow | 14,380 | 12,198 | +2,182 | +17.9 % | 13,568 – 18,141 | no | 8,872 – 24,859 |
| moving_average_28d | 15,304 | 12,198 | +3,106 | +25.5 % | 13,161 – 18,911 | no | 8,570 – 26,253 |
| prophet_xgb | 16,245 | 12,198 | +4,047 | +33.2 % | 13,196 – 21,232 | no | 8,245 – 28,850 |
| seasonal_naive | 13,874 | 12,198 | +1,676 | +13.7 % | 12,618 – 18,808 | no | 7,555 – 25,952 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 100.9 | 121.6 | 0.566 | +9.5 | 21.0 | 50.5 | 45.1 | 0.97 | 25.2 | 31 |
| baseline | 1-7 | 86.9 | 92.5 | 0.487 | +29.5 | 14.4 | 43.5 | 27.1 | 1.00 | 25.0 | 7 |
| baseline | 8-14 | 121.9 | 152.2 | 0.683 | +93.9 | 24.4 | 60.9 | 44.2 | 0.86 | 30.3 | 7 |
| baseline | 15-30 | 98.1 | 118.0 | 0.550 | -33.5 | 22.3 | 49.0 | 52.8 | 1.00 | 23.3 | 17 |
| climatology_dow | all | 112.0 | 132.9 | 0.628 | +70.4 | 16.5 | 56.0 | 40.8 | 0.81 | 27.9 | 31 |
| climatology_dow | 1-7 | 102.0 | 120.8 | 0.572 | +89.6 | 12.2 | 51.0 | 37.1 | 0.71 | 28.4 | 7 |
| climatology_dow | 8-14 | 131.4 | 151.0 | 0.737 | +95.2 | 18.6 | 65.7 | 39.6 | 0.86 | 32.6 | 7 |
| climatology_dow | 15-30 | 108.2 | 129.6 | 0.607 | +52.3 | 17.4 | 54.1 | 42.9 | 0.82 | 25.7 | 17 |
| moving_average_28d | all | 134.0 | 157.7 | 0.751 | +100.2 | 19.2 | 67.0 | 45.3 | 0.84 | 32.6 | 31 |
| moving_average_28d | 1-7 | 146.7 | 179.7 | 0.823 | +126.2 | 26.7 | 73.4 | 39.2 | 0.71 | 38.2 | 7 |
| moving_average_28d | 8-14 | 131.8 | 151.4 | 0.739 | +131.8 | 15.3 | 65.9 | 41.0 | 0.86 | 32.6 | 7 |
| moving_average_28d | 15-30 | 129.6 | 150.4 | 0.726 | +76.4 | 17.6 | 64.8 | 49.7 | 0.88 | 30.3 | 17 |
| prophet_xgb | all | 149.7 | 187.7 | 0.839 | +130.5 | 21.2 | 74.9 | 53.7 | 0.87 | 33.8 | 31 |
| prophet_xgb | 1-7 | 93.8 | 113.5 | 0.526 | +74.5 | 12.7 | 46.9 | 32.8 | 1.00 | 26.4 | 7 |
| prophet_xgb | 8-14 | 273.5 | 303.0 | 1.534 | +273.5 | 37.8 | 136.8 | 66.3 | 0.43 | 54.8 | 7 |
| prophet_xgb | 15-30 | 121.8 | 145.4 | 0.683 | +94.7 | 17.9 | 60.9 | 57.2 | 1.00 | 28.1 | 17 |
| seasonal_naive | all | 113.4 | 143.5 | 0.636 | +54.1 | 21.1 | 56.7 | 44.4 | 0.90 | 27.4 | 31 |
| seasonal_naive | 1-7 | 117.4 | 142.4 | 0.658 | +68.0 | 16.7 | 58.7 | 39.0 | 0.86 | 30.8 | 7 |
| seasonal_naive | 8-14 | 131.3 | 168.2 | 0.736 | +73.6 | 28.2 | 65.6 | 41.7 | 0.86 | 32.0 | 7 |
| seasonal_naive | 15-30 | 104.3 | 132.5 | 0.585 | +40.3 | 19.9 | 52.1 | 47.7 | 0.94 | 24.2 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 112.0). The references' MAE: seasonal_naive 113.4, moving_average_28d 134.0, climatology_dow 112.0.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -11.1 | -20.9 … +15.5 | no detectable difference from the reference | 0.099 | -0.157 … 0.176 | 39.7 | 35.4 % | -0.81 | 0.511 | 0.815 |
| prophet_xgb | +37.7 | +2.9 … +100.0 | worse than the reference | -0.336 | -0.923 … -0.027 | 46.9 | 41.9 % | 1.31 | 0.272 | 0.815 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.97 (30/31) | 0.83 … 1.00 | too wide | +9.5 | -44.0 … +65.5 | +2.4 % | no systematic bias |
| prophet_xgb | 0.87 (27/31) | 0.70 … 0.96 | calibrated | +130.5 | +77.0 … +207.3 | +33.2 % | systematically overestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 110.0 | 100.9 | 108.6 | -1.4 | -1.3 % |
| prophet_xgb | 151.2 | 149.7 | 156.5 | +5.3 | 3.4 % |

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
| 2026-10-09 | Friday | 232 | 546 | +314 | heavy rain 6.8 mm |
| 2026-10-17 | Saturday | 691 | 459 | -232 | the model got climatology weather (horizon 17 days); weekend |
| 2026-10-22 | Thursday | 660 | 451 | -209 | the model got climatology weather (horizon 22 days) |
| 2026-10-25 | Sunday | 464 | 295 | -169 | the model got climatology weather (horizon 25 days); weekend |
| 2026-10-23 | Friday | 509 | 350 | -159 | the model got climatology weather (horizon 23 days) |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-10-09 | Friday | 232 | 686 | +454 | heavy rain 6.8 mm |
| 2026-10-10 | Saturday | 455 | 820 | +365 | weekend |
| 2026-10-13 | Tuesday | 297 | 649 | +352 | no identified cause, possibly an event the model does not know about |
| 2026-10-14 | Wednesday | 345 | 665 | +320 | no identified cause, possibly an event the model does not know about |
| 2026-10-26 | Monday | 240 | 483 | +243 | the model got climatology weather (horizon 26 days) |

This is the most practical part of the report: it says what the model is missing. A recurring cause in the same column is a direct proposal for the next feature.

## Venue 2 (Kaupungintalo)

### 3. The total for the period

| Model | Forecast | Actual | Difference | Difference % | 80 % interval | Interval covers | Naive daily sum interval |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4,446 | 3,840 | +606 | +15.8 % | 4,161 – 29,819 | no | 2,003 – 10,196 |
| climatology_dow | 5,278 | 3,840 | +1,438 | +37.5 % | 4,740 – 5,967 | no | 2,736 – 8,566 |
| moving_average_28d | 5,023 | 3,840 | +1,183 | +30.8 % | 4,307 – 6,170 | no | 450 – 9,638 |
| prophet_xgb | 3,149 | 3,840 | -691 | -18.0 % | 2,925 – 6,345 | yes | 1,058 – 7,534 |
| seasonal_naive | 5,313 | 3,840 | +1,473 | +38.4 % | 4,913 – 7,922 | no | 2,359 – 9,498 |

The interval for the total is simulated: the daily relative errors of the backtest inside the training window are bootstrapped in blocks into whole periods, each simulated path is summed, and the interval is read from the distribution of those sums. The last column shows where summing the daily p10 and p90 values would have led; it assumes every day's error points the same way and is not an interval for the total.

### 4. Daily metrics

Weather mode `operational`. Pinball loss for the quantiles 0.1 / 0.5 / 0.9.

| Model | Horizon | MAE | RMSE | MASE | Bias | Pinball 0.1 | Pinball 0.5 | Pinball 0.9 | Coverage 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 49.0 | 60.4 | 0.527 | +19.6 | 8.0 | 24.5 | 20.5 | 0.90 | 39.0 | 31 |
| baseline | 1-7 | 54.1 | 62.4 | 0.582 | -10.3 | 11.0 | 27.1 | 28.0 | 1.00 | 36.2 | 7 |
| baseline | 8-14 | 29.9 | 36.9 | 0.322 | +29.1 | 3.3 | 14.9 | 20.8 | 0.86 | 21.3 | 7 |
| baseline | 15-30 | 54.7 | 67.0 | 0.589 | +27.9 | 8.7 | 27.4 | 17.3 | 0.88 | 47.4 | 17 |
| climatology_dow | all | 57.1 | 70.7 | 0.615 | +46.4 | 8.6 | 28.6 | 15.4 | 0.81 | 42.1 | 31 |
| climatology_dow | 1-7 | 43.2 | 48.3 | 0.465 | -4.4 | 8.1 | 21.6 | 9.9 | 0.86 | 31.2 | 7 |
| climatology_dow | 8-14 | 45.6 | 61.0 | 0.491 | +45.6 | 9.2 | 22.8 | 15.3 | 0.57 | 30.7 | 7 |
| climatology_dow | 15-30 | 67.6 | 81.4 | 0.727 | +67.6 | 8.6 | 33.8 | 17.7 | 0.88 | 51.3 | 17 |
| moving_average_28d | all | 62.5 | 75.0 | 0.673 | +38.2 | 10.9 | 31.3 | 18.7 | 1.00 | 52.0 | 31 |
| moving_average_28d | 1-7 | 75.1 | 79.9 | 0.809 | -9.4 | 15.9 | 37.6 | 12.1 | 1.00 | 50.0 | 7 |
| moving_average_28d | 8-14 | 55.7 | 68.6 | 0.600 | +40.6 | 10.3 | 27.9 | 18.2 | 1.00 | 47.5 | 7 |
| moving_average_28d | 15-30 | 60.1 | 75.4 | 0.647 | +56.7 | 9.2 | 30.1 | 21.6 | 1.00 | 54.6 | 17 |
| prophet_xgb | all | 42.5 | 49.5 | 0.457 | -22.3 | 9.1 | 21.3 | 20.1 | 0.74 | 64.7 | 31 |
| prophet_xgb | 1-7 | 54.6 | 58.7 | 0.588 | -38.2 | 13.4 | 27.3 | 17.2 | 0.86 | 56.2 | 7 |
| prophet_xgb | 8-14 | 32.7 | 37.5 | 0.352 | -16.2 | 6.1 | 16.3 | 20.7 | 0.71 | 60.1 | 7 |
| prophet_xgb | 15-30 | 41.6 | 49.8 | 0.447 | -18.2 | 8.6 | 20.8 | 21.1 | 0.71 | 70.2 | 17 |
| seasonal_naive | all | 71.0 | 89.4 | 0.764 | +47.5 | 9.2 | 35.5 | 21.8 | 0.68 | 54.6 | 31 |
| seasonal_naive | 1-7 | 78.0 | 90.2 | 0.839 | -7.1 | 11.2 | 39.0 | 28.3 | 0.71 | 61.1 | 7 |
| seasonal_naive | 8-14 | 51.7 | 72.3 | 0.556 | +42.9 | 9.0 | 25.9 | 16.6 | 0.57 | 43.4 | 7 |
| seasonal_naive | 15-30 | 76.1 | 95.3 | 0.818 | +71.9 | 8.5 | 38.0 | 21.3 | 0.71 | 56.5 | 17 |

The test period has no zero days, so sMAPE is readable in this window.

### 5. Statistical assessment

The main reference on this window: **climatology_dow** (MAE 57.1). The references' MAE: seasonal_naive 71.0, moving_average_28d 62.5, climatology_dow 57.1.

| Model | Mean difference d | 95 % interval | Verdict | Skill score | Skill 95 % interval | MDE | MDE / reference MAE | DM | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -8.2 | -18.6 … +6.1 | no detectable difference from the reference | 0.143 | -0.136 … 0.317 | 15.7 | 27.5 % | -1.05 | 0.326 | 0.815 |
| prophet_xgb | -14.6 | -29.4 … +1.9 | no detectable difference from the reference | 0.256 | -0.043 … 0.425 | 22.9 | 40.1 % | -1.41 | 0.187 | 0.748 |

`d` is the difference between the model's and the reference's absolute daily errors; negative means the model is closer. The interval comes from a moving block bootstrap (block 7 days), which is this assessment's primary method.

**The MDE, the minimum detectable effect,** says how large the difference would have had to be for this sample to detect it. When the verdict is "no detectable difference", the MDE separates two different things: the models are equally good, or the sample is too small. Over a one-month window the MDE is, with this data, on the order of 30 % of the reference's MAE, so a month can only prove large improvements.

**Diebold-Mariano is secondary.** The 30 errors from one origin are not independent observations: they share the same training set and the same state of the world, so DM's assumptions are stretched. The p-value is computed from a recentred bootstrap, not from a t-distribution. The Holm-corrected p-value was computed for a family of size 4.

### 6. Calibration and bias

| Model | Coverage 80 % | Clopper-Pearson 95 % | Calibration | Bias | Bias 95 % interval | Bias % of actual | Bias verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0.90 (28/31) | 0.74 … 0.98 | calibrated | +19.6 | -5.9 … +44.4 | +15.8 % | no systematic bias |
| prophet_xgb | 0.74 (23/31) | 0.55 … 0.88 | calibrated | -22.3 | -34.6 … -12.3 | -18.0 % | systematically underestimates |

Calibration is "calibrated" when 0.80 falls inside the Clopper-Pearson exact binomial interval. Bias is the mean signed error (forecast minus actual); if its interval does not contain zero, the model systematically over- or underestimates.

### 7. The three weather modes

| Model | perfect MAE | operational MAE | climatology MAE | Improvement from the weather (climatology − perfect) | Share of the climatology MAE |
| --- | --- | --- | --- | --- | --- |
| baseline | 48.2 | 49.0 | 51.1 | +2.9 | 5.7 % |
| prophet_xgb | 42.3 | 42.5 | 47.3 | +4.9 | 10.4 % |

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
| 2026-10-27 | Tuesday | 21 | 164 | +143 | heavy rain 5.1 mm; the model got climatology weather (horizon 27 days) |
| 2026-10-29 | Thursday | 67 | 199 | +132 | the model got climatology weather (horizon 29 days) |
| 2026-10-22 | Thursday | 109 | 220 | +111 | the model got climatology weather (horizon 22 days) |
| 2026-10-07 | Wednesday | 233 | 145 | -88 | no identified cause, possibly an event the model does not know about |
| 2026-10-03 | Saturday | 123 | 207 | +84 | weekend |

**prophet_xgb**

| Day | Weekday | Actual | Forecast | Error | Possible cause |
| --- | --- | --- | --- | --- | --- |
| 2026-10-18 | Sunday | 108 | 7 | -101 | the model got climatology weather (horizon 18 days); weekend |
| 2026-10-07 | Wednesday | 233 | 141 | -92 | no identified cause, possibly an event the model does not know about |
| 2026-10-27 | Tuesday | 21 | 99 | +78 | heavy rain 5.1 mm; the model got climatology weather (horizon 27 days) |
| 2026-10-29 | Thursday | 67 | 141 | +74 | the model got climatology weather (horizon 29 days) |
| 2026-10-25 | Sunday | 97 | 23 | -74 | the model got climatology weather (horizon 25 days); weekend |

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
