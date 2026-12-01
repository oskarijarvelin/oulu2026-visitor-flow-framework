# The reliability of the quiet-day model

Run id: `quiet_v1_backtest_2026-04-01_2026-11-30_quiet_calendar`

## 1. Verdict

- Pekuri (1) / `quiet_calendar`: the chosen days were 11 % quieter than the median day (95 % interval 3 % … 20 %, 8 windows), the benefit is verified; the hit rate is 38 % where a random choice would give 21 %.
- Kaupungintalo (2) / `quiet_calendar`: the chosen days were 9 % quieter than the median day (95 % interval -4 % … 22 %, 8 windows), the benefit is not verified; the hit rate is 33 % where a random choice would give 22 %.

## 2. Method

- Windows: 8 (2026-04-01 – 2026-11-30)
- Window type: monthly
- Rules: `quiet_calendar`
- Threshold: the quietest 20 % of the candidate days
- Bootstrap resamples: 10,000, seed 20,260,101

Every window is trained up to its own origin, then names the quietest days of the period, and only then are the actual values opened. The confidence interval is drawn over whole windows rather than days: days from the same month share the origin, the training period and the weather, and are not independent observations.

## 3. Results

| Venue | Rule | Windows | Benefit | 95 % interval | Hit rate | Chance | Capture | Spearman | Verdict |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| Pekuri | `quiet_calendar` | 8 | 11 % | 3 % … 20 % | 38 % | 21 % | 28 % | 0.40 | the benefit is verified |
| Kaupungintalo | `quiet_calendar` | 8 | 9 % | -4 % … 22 % | 33 % | 22 % | 22 % | 0.20 | the benefit is not verified |

**Benefit** is 1 − (the mean of the chosen days ÷ the month's median day): how much quieter the recommendation was than an arbitrary day. **Capture** compares that against what would have been possible with hindsight. **Hit rate** is the share of the named days that genuinely belonged to the quietest, and **chance** is what a guess would give.

- Kaupungintalo / `quiet_calendar`: the minimum detectable benefit is 20 %, so 8 windows only resolve a difference larger than that. The result is "no verified benefit", not "no benefit". On the hit rate the verdict is: the hit rate beats a random choice.

## 4. Per-window results

| Venue | Rule | Period | Candidates | k | Benefit | Best possible | Hit rate | Quietest choice |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 31 | 7 | -0 % | 35 % | 43 % | 111 % |
| 1 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 21 | 5 | 28 % | 62 % | 40 % | 42 % |
| 2 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 24 | 5 | 6 % | 61 % | 20 % | 173 % |
| 2 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 26 | 6 | 17 % | 31 % | 50 % | 63 % |
| 2 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 56 % |
| 2 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 26 | 6 | -10 % | 38 % | 33 % | 134 % |
| 2 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |

## 5. Calibration of the probabilities

Every candidate day produces one pair: the probability the model gave and whether the day ended up among the quietest. In a well-calibrated model the columns are close to each other.

| Venue | Rule | Bucket | n | Predicted | Observed |
| --- | --- | --- | ---: | ---: | ---: |
| Pekuri | `quiet_calendar` | 0.00-0.10 | 50 | 3 % | 14 % |
| Pekuri | `quiet_calendar` | 0.10-0.25 | 105 | 17 % | 14 % |
| Pekuri | `quiet_calendar` | 0.25-0.50 | 72 | 38 % | 36 % |
| Pekuri | `quiet_calendar` | 0.50-0.75 | 7 | 52 % | 29 % |
| Kaupungintalo | `quiet_calendar` | 0.00-0.10 | 3 | 9 % | 33 % |
| Kaupungintalo | `quiet_calendar` | 0.10-0.25 | 160 | 19 % | 19 % |
| Kaupungintalo | `quiet_calendar` | 0.25-0.50 | 38 | 37 % | 34 % |
| Kaupungintalo | `quiet_calendar` | 0.75-0.90 | 1 | 80 % | 0 % |

## 6. What this does not prove

- **There are few windows.** The whole history is one year, and it holds a handful of monthly windows. The minimum detectable benefit is included in every verdict for precisely that reason.
- **One venue says nothing about another.** The verdict is given per venue, because the opening hours, the public holiday practice and the visitor profile differ.
- **The rule was chosen on the same data.** The default rule was chosen on the basis of these same windows, so its advantage over the other rules is an overestimate. The per-venue benefit, on the other hand, is measured outside the training period.
- **The measurement uses two pieces of hindsight.** The candidate set is the days that turned out observed, complete and above zero, and `k` is taken from the number of candidates in the actuals. Both apply equally to the rule and to a random choice, but the rule is therefore not punished for proposing a closed day.
- **The past holds no events calendar.** If activation events start being held at the venue on quiet days, they will change exactly the days the model forecasts, and the measurement has to be repeated.
