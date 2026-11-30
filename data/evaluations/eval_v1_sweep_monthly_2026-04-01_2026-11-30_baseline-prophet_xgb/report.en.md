# Forecast evaluation report, pooled: monthly 2026-04-01 – 2026-11-30

Run id: `eval_v1_sweep_monthly_2026-04-01_2026-11-30_baseline-prophet_xgb`

## 1. Pooled verdict

Pooled (monthly): 8 windows, 2026-04-01–2026-11-30, weather mode operational, main reference best. Venue 1 (Pekuri): the model baseline against best-per-window, 8 windows (235 days). The model was better in 4 windows and worse in 4. The pooled result does not separate the models: a mean difference of +28.9 visitors per day (95 % interval -15.5…+81.2), and this many windows would only have resolved a difference of 75.7 visitors (48.0 % of the reference's MAE). The result therefore does not prove the models equally good. Venue 1 (Pekuri): the model prophet_xgb against best-per-window, 8 windows (235 days). The model was better in 2 windows and worse in 6. The pooled result does not separate the models: a mean difference of +65.6 visitors per day (95 % interval -1.2…+142.1), and this many windows would only have resolved a difference of 110.1 visitors (69.8 % of the reference's MAE). The result therefore does not prove the models equally good. Venue 2 (Kaupungintalo): the model baseline against climatology_dow, 8 windows (242 days). The model was better in 3 windows and worse in 5. The pooled result goes against the model: it loses to a simple reference, a mean difference of +10.9 visitors per day (95 % interval +0.5…+23.0). Venue 2 (Kaupungintalo): the model prophet_xgb against climatology_dow, 8 windows (242 days). The model was better in 1 windows and worse in 7. The pooled result goes against the model: it loses to a simple reference, a mean difference of +8.4 visitors per day (95 % interval +0.3…+15.1). There is about eight months of data from a single year, so the pooled result rests on a thin sample too. More data, or an events calendar as a feature, could change it.

## 2. The windows

| # | Test period | Origin | Training window | Run id |
| --- | --- | --- | --- | --- |
| 1 | 2026-04-01 – 2026-04-30 | 2026-03-31 | all | `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline-prophet_xgb` |
| 2 | 2026-05-01 – 2026-05-31 | 2026-04-30 | all | `eval_v1_2026-04-30_2026-05-01_2026-05-31_baseline-prophet_xgb` |
| 3 | 2026-06-01 – 2026-06-30 | 2026-05-31 | all | `eval_v1_2026-05-31_2026-06-01_2026-06-30_baseline-prophet_xgb` |
| 4 | 2026-07-01 – 2026-07-31 | 2026-06-30 | all | `eval_v1_2026-06-30_2026-07-01_2026-07-31_baseline-prophet_xgb` |
| 5 | 2026-08-01 – 2026-08-31 | 2026-07-31 | all | `eval_v1_2026-07-31_2026-08-01_2026-08-31_baseline-prophet_xgb` |
| 6 | 2026-09-01 – 2026-09-30 | 2026-08-31 | all | `eval_v1_2026-08-31_2026-09-01_2026-09-30_baseline-prophet_xgb` |
| 7 | 2026-10-01 – 2026-10-31 | 2026-09-30 | all | `eval_v1_2026-09-30_2026-10-01_2026-10-31_baseline-prophet_xgb` |
| 8 | 2026-11-01 – 2026-11-30 | 2026-10-31 | all | `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb` |

The weather mode for the verdict: `operational`. The main reference rule: `best`. The multiple comparison family size: 32.

## Venue 1 (Pekuri)

### Pooled verdict

| Model | Reference | Windows | Days | Mean difference d | 95 % interval | Verdict | In favour | Against | MDE | MDE / reference MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | best-per-window | 8 | 235 | +28.9 | -15.5 … +81.2 | no detectable difference from the reference | 4 | 4 | 75.7 | 48.0 % |
| prophet_xgb | best-per-window | 8 | 235 | +65.6 | -1.2 … +142.1 | no detectable difference from the reference | 2 | 6 | 110.1 | 69.8 % |

### Per-window results: baseline

| Test period | Reference | Model MAE | Reference MAE | Mean difference d | 95 % interval | Verdict | MDE | MDE % | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 102.9 | 96.2 | +6.7 | -3.2 … +30.7 | no detectable difference from the reference | 34.5 | 35.9 % | 0.610 | 1.000 |
| 2026-05-01..2026-05-31 | moving_average_28d | 179.5 | 187.4 | -7.9 | -58.5 … +23.6 | no detectable difference from the reference | 69.0 | 36.8 % | 0.740 | 1.000 |
| 2026-06-01..2026-06-30 | climatology_dow | 305.0 | 138.9 | +166.1 | +62.6 … +264.5 | worse than the reference | 102.0 | 73.4 % | 0.043 | 1.000 |
| 2026-07-01..2026-07-31 | climatology_dow | 174.3 | 156.2 | +18.1 | -15.5 … +60.9 | no detectable difference from the reference | 43.5 | 27.8 % | 0.472 | 1.000 |
| 2026-08-01..2026-08-31 | climatology_dow | 255.8 | 128.0 | +127.8 | +44.2 … +184.1 | worse than the reference | 70.8 | 55.3 % | 0.055 | 1.000 |
| 2026-09-01..2026-09-30 | climatology_dow | 170.4 | 185.3 | -14.9 | -61.8 … +36.3 | no detectable difference from the reference | 51.2 | 27.6 % | 0.632 | 1.000 |
| 2026-10-01..2026-10-31 | climatology_dow | 100.9 | 112.0 | -11.1 | -20.9 … +15.5 | no detectable difference from the reference | 39.7 | 35.4 % | 0.511 | 1.000 |
| 2026-11-01..2026-11-30 | climatology_dow | 248.2 | 301.9 | -53.7 | -141.0 … +23.4 | no detectable difference from the reference | 66.6 | 22.1 % | 0.328 | 1.000 |

#### Period totals: baseline

| Test period | Forecast | Actual | Difference % | 80 % interval | Interval covers |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 13,639 | 13,189 | +3.4 % | 13,639 – 20,089 | no |
| 2026-05-01..2026-05-31 | 11,880 | 14,521 | -18.2 % | 10,683 – 13,840 | no |
| 2026-06-01..2026-06-30 | 2,961 | 11,865 | -75.0 % | 2,166 – 3,328 | no |
| 2026-07-01..2026-07-31 | 12,181 | 16,994 | -28.3 % | 10,022 – 14,392 | no |
| 2026-08-01..2026-08-31 | 20,173 | 13,514 | +49.3 % | 18,620 – 27,237 | no |
| 2026-09-01..2026-09-30 | 10,572 | 14,437 | -26.8 % | 9,884 – 15,088 | yes |
| 2026-10-01..2026-10-31 | 12,493 | 12,198 | +2.4 % | 11,319 – 18,665 | yes |
| 2026-11-01..2026-11-30 | 11,512 | 14,172 | -18.8 % | 8,550 – 14,030 | no |

### Per-window results: prophet_xgb

| Test period | Reference | Model MAE | Reference MAE | Mean difference d | 95 % interval | Verdict | MDE | MDE % | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 343.2 | 96.2 | +247.0 | +167.1 … +311.1 | worse than the reference | 103.7 | 107.8 % | 0.003 | 0.090 |
| 2026-05-01..2026-05-31 | moving_average_28d | 188.9 | 187.4 | +1.5 | -41.8 … +40.2 | no detectable difference from the reference | 71.1 | 38.0 % | 0.947 | 1.000 |
| 2026-06-01..2026-06-30 | climatology_dow | 228.9 | 138.9 | +90.0 | +51.4 … +120.3 | worse than the reference | 85.7 | 61.7 % | 0.000 | 0.006 |
| 2026-07-01..2026-07-31 | climatology_dow | 161.1 | 156.2 | +4.9 | -14.7 … +29.2 | no detectable difference from the reference | 26.8 | 17.2 % | 0.704 | 1.000 |
| 2026-08-01..2026-08-31 | climatology_dow | 345.1 | 128.0 | +217.1 | +97.8 … +301.7 | worse than the reference | 91.7 | 71.6 % | 0.029 | 0.841 |
| 2026-09-01..2026-09-30 | climatology_dow | 166.7 | 185.3 | -18.6 | -45.1 … +6.5 | no detectable difference from the reference | 33.5 | 18.1 % | 0.287 | 1.000 |
| 2026-10-01..2026-10-31 | climatology_dow | 149.7 | 112.0 | +37.7 | +2.9 … +100.0 | worse than the reference | 46.9 | 41.9 % | 0.272 | 1.000 |
| 2026-11-01..2026-11-30 | climatology_dow | 247.1 | 301.9 | -54.7 | -124.8 … +14.2 | no detectable difference from the reference | 58.1 | 19.3 % | 0.264 | 1.000 |

#### Period totals: prophet_xgb

| Test period | Forecast | Actual | Difference % | 80 % interval | Interval covers |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 23,156 | 13,189 | +75.6 % | 14,707 – 23,156 | no |
| 2026-05-01..2026-05-31 | 10,924 | 14,521 | -24.8 % | 6,269 – 10,924 | no |
| 2026-06-01..2026-06-30 | 5,521 | 11,865 | -53.5 % | 3,134 – 5,521 | no |
| 2026-07-01..2026-07-31 | 13,120 | 16,994 | -22.8 % | 9,222 – 39,328 | yes |
| 2026-08-01..2026-08-31 | 23,269 | 13,514 | +72.2 % | 22,204 – 32,666 | no |
| 2026-09-01..2026-09-30 | 12,225 | 14,437 | -15.3 % | 11,365 – 40,543 | yes |
| 2026-10-01..2026-10-31 | 16,245 | 12,198 | +33.2 % | 13,196 – 21,232 | no |
| 2026-11-01..2026-11-30 | 11,312 | 14,172 | -20.2 % | 7,400 – 12,879 | no |

## Venue 2 (Kaupungintalo)

### Pooled verdict

| Model | Reference | Windows | Days | Mean difference d | 95 % interval | Verdict | In favour | Against | MDE | MDE / reference MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | climatology_dow | 8 | 242 | +10.9 | +0.5 … +23.0 | worse than the reference | 3 | 5 | 17.1 | 28.4 % |
| prophet_xgb | climatology_dow | 8 | 242 | +8.4 | +0.3 … +15.1 | worse than the reference | 1 | 7 | 11.3 | 18.8 % |

### Per-window results: baseline

| Test period | Reference | Model MAE | Reference MAE | Mean difference d | 95 % interval | Verdict | MDE | MDE % | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 84.8 | 73.7 | +11.1 | +4.4 … +26.4 | worse than the reference | 20.5 | 27.9 % | 0.151 | 1.000 |
| 2026-05-01..2026-05-31 | climatology_dow | 67.5 | 71.2 | -3.7 | -7.9 … +15.8 | no detectable difference from the reference | 25.2 | 35.4 % | 0.843 | 1.000 |
| 2026-06-01..2026-06-30 | climatology_dow | 73.5 | 45.4 | +28.1 | -0.9 … +57.2 | no detectable difference from the reference | 43.3 | 95.4 % | 0.074 | 1.000 |
| 2026-07-01..2026-07-31 | climatology_dow | 99.5 | 56.8 | +42.7 | +22.2 … +61.3 | worse than the reference | 19.8 | 34.8 % | 0.049 | 1.000 |
| 2026-08-01..2026-08-31 | climatology_dow | 50.5 | 37.4 | +13.1 | +8.1 … +22.1 | worse than the reference | 13.1 | 34.9 % | 0.015 | 0.459 |
| 2026-09-01..2026-09-30 | climatology_dow | 60.3 | 63.2 | -2.9 | -9.1 … +3.5 | no detectable difference from the reference | 18.2 | 28.8 % | 0.278 | 1.000 |
| 2026-10-01..2026-10-31 | climatology_dow | 49.0 | 57.1 | -8.2 | -18.6 … +6.1 | no detectable difference from the reference | 15.7 | 27.5 % | 0.326 | 1.000 |
| 2026-11-01..2026-11-30 | climatology_dow | 84.8 | 78.2 | +6.6 | +2.4 … +12.2 | worse than the reference | 12.7 | 16.2 % | 0.049 | 1.000 |

#### Period totals: baseline

| Test period | Forecast | Actual | Difference % | 80 % interval | Interval covers |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5,733 | 3,764 | +52.3 % | 3,344 – 5,733 | yes |
| 2026-05-01..2026-05-31 | 4,560 | 5,149 | -11.4 % | 3,880 – 6,082 | yes |
| 2026-06-01..2026-06-30 | 2,274 | 4,254 | -46.5 % | 1,886 – 2,881 | no |
| 2026-07-01..2026-07-31 | 3,605 | 6,276 | -42.6 % | 3,101 – 5,041 | no |
| 2026-08-01..2026-08-31 | 5,523 | 4,866 | +13.5 % | 5,523 – 9,366 | no |
| 2026-09-01..2026-09-30 | 4,092 | 4,894 | -16.4 % | 4,092 – 21,921 | yes |
| 2026-10-01..2026-10-31 | 4,446 | 3,840 | +15.8 % | 4,161 – 29,819 | no |
| 2026-11-01..2026-11-30 | 4,217 | 5,925 | -28.8 % | 3,610 – 5,128 | no |

### Per-window results: prophet_xgb

| Test period | Reference | Model MAE | Reference MAE | Mean difference d | 95 % interval | Verdict | MDE | MDE % | DM p (raw) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 80.2 | 73.7 | +6.5 | -4.4 … +30.2 | no detectable difference from the reference | 22.2 | 30.2 % | 0.610 | 1.000 |
| 2026-05-01..2026-05-31 | climatology_dow | 72.1 | 71.2 | +0.9 | -13.0 … +30.9 | no detectable difference from the reference | 32.0 | 45.0 % | 0.955 | 1.000 |
| 2026-06-01..2026-06-30 | climatology_dow | 64.8 | 45.4 | +19.4 | -11.7 … +50.4 | no detectable difference from the reference | 39.4 | 86.7 % | 0.410 | 1.000 |
| 2026-07-01..2026-07-31 | climatology_dow | 70.7 | 56.8 | +13.9 | -4.6 … +36.3 | no detectable difference from the reference | 18.9 | 33.3 % | 0.317 | 1.000 |
| 2026-08-01..2026-08-31 | climatology_dow | 54.5 | 37.4 | +17.2 | +5.7 … +27.1 | worse than the reference | 18.6 | 49.8 % | 0.037 | 1.000 |
| 2026-09-01..2026-09-30 | climatology_dow | 69.3 | 63.2 | +6.2 | -4.4 … +18.5 | no detectable difference from the reference | 22.0 | 34.8 % | 0.311 | 1.000 |
| 2026-10-01..2026-10-31 | climatology_dow | 42.5 | 57.1 | -14.6 | -29.4 … +1.9 | no detectable difference from the reference | 22.9 | 40.1 % | 0.187 | 1.000 |
| 2026-11-01..2026-11-30 | climatology_dow | 96.3 | 78.2 | +18.1 | +1.0 … +44.3 | worse than the reference | 22.4 | 28.6 % | 0.244 | 1.000 |

#### Period totals: prophet_xgb

| Test period | Forecast | Actual | Difference % | 80 % interval | Interval covers |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5,174 | 3,764 | +37.5 % | 2,442 – 5,174 | yes |
| 2026-05-01..2026-05-31 | 4,745 | 5,149 | -7.8 % | 3,352 – 20,741 | yes |
| 2026-06-01..2026-06-30 | 2,976 | 4,254 | -30.0 % | 2,385 – 5,691 | yes |
| 2026-07-01..2026-07-31 | 4,414 | 6,276 | -29.7 % | 4,010 – 10,884 | yes |
| 2026-08-01..2026-08-31 | 5,040 | 4,866 | +3.6 % | 4,435 – 8,286 | yes |
| 2026-09-01..2026-09-30 | 3,907 | 4,894 | -20.2 % | 3,757 – 8,080 | yes |
| 2026-10-01..2026-10-31 | 3,149 | 3,840 | -18.0 % | 2,925 – 6,345 | yes |
| 2026-11-01..2026-11-30 | 3,355 | 5,925 | -43.4 % | 3,153 – 5,782 | no |

## Limitations

- The pooled result is bootstrapped over **whole windows**, because the window is the natural unit of independence: two days from the same window share a training set, two different windows do not.
- A per-window verdict is descriptive. The pooled verdict is the one that carries evidence.
- The raw p-values are corrected with Holm-Bonferroni; the family size is stated above.
- There is about eight months of data from a single year, so the pooled result rests on a thin sample too.
