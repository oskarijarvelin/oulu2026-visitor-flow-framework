# Ennusteen arviointiraportti, kooste: monthly 2026-04-01 – 2026-11-30

Ajon tunniste: `eval_v1_sweep_monthly_2026-04-01_2026-11-30_baseline-prophet_xgb`

## 1. Koosteverdikti

Kooste (monthly): 8 ikkunaa, 2026-04-01–2026-11-30, sään tila operational, päävertailukohta best. Venue 1 (Pekuri): malli baseline vastaan best-per-window, 8 ikkunaa (235 päivää). Malli oli parempi 4 ikkunassa ja huonompi 4 ikkunassa. Kooste ei erota malleja: keskiero +27,3 kävijää päivässä (95 % väli -15,3…+78,1), ja tämä ikkunamäärä olisi erottanut vasta 72,8 kävijän eron (46,2 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 1 (Pekuri): malli prophet_xgb vastaan best-per-window, 8 ikkunaa (235 päivää). Malli oli parempi 2 ikkunassa ja huonompi 6 ikkunassa. Kooste ei erota malleja: keskiero +60,0 kävijää päivässä (95 % väli -0,9…+130,5), ja tämä ikkunamäärä olisi erottanut vasta 101,4 kävijän eron (64,3 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 2 (Kaupungintalo): malli baseline vastaan climatology_dow, 8 ikkunaa (242 päivää). Malli oli parempi 3 ikkunassa ja huonompi 5 ikkunassa. Kooste ei erota malleja: keskiero +15,0 kävijää päivässä (95 % väli -1,2…+35,7), ja tämä ikkunamäärä olisi erottanut vasta 28,7 kävijän eron (47,7 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 2 (Kaupungintalo): malli prophet_xgb vastaan climatology_dow, 8 ikkunaa (242 päivää). Malli oli parempi 1 ikkunassa ja huonompi 7 ikkunassa. Kooste on mallia vastaan: malli häviää yksinkertaiselle vertailukohdalle, keskiero +11,5 kävijää päivässä (95 % väli +2,0…+19,9). Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa. Lisää dataa tai tapahtumakalenteri piirteenä voisi muuttaa tuloksen.

## 2. Ikkunat

| # | Testijakso | Origo | Koulutusikkuna | Ajon tunniste |
| --- | --- | --- | --- | --- |
| 1 | 2026-04-01 – 2026-04-30 | 2026-03-31 | all | `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline-prophet_xgb` |
| 2 | 2026-05-01 – 2026-05-31 | 2026-04-30 | all | `eval_v1_2026-04-30_2026-05-01_2026-05-31_baseline-prophet_xgb` |
| 3 | 2026-06-01 – 2026-06-30 | 2026-05-31 | all | `eval_v1_2026-05-31_2026-06-01_2026-06-30_baseline-prophet_xgb` |
| 4 | 2026-07-01 – 2026-07-31 | 2026-06-30 | all | `eval_v1_2026-06-30_2026-07-01_2026-07-31_baseline-prophet_xgb` |
| 5 | 2026-08-01 – 2026-08-31 | 2026-07-31 | all | `eval_v1_2026-07-31_2026-08-01_2026-08-31_baseline-prophet_xgb` |
| 6 | 2026-09-01 – 2026-09-30 | 2026-08-31 | all | `eval_v1_2026-08-31_2026-09-01_2026-09-30_baseline-prophet_xgb` |
| 7 | 2026-10-01 – 2026-10-31 | 2026-09-30 | all | `eval_v1_2026-09-30_2026-10-01_2026-10-31_baseline-prophet_xgb` |
| 8 | 2026-11-01 – 2026-11-30 | 2026-10-31 | all | `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb` |

Sään tila verdiktille: `operational`. Päävertailukohdan valinta: `best`. Monivertailuperheen koko: 32.

## Venue 1 (Pekuri)

### Koosteverdikti

| Malli | Vertailukohta | Ikkunoita | Päiviä | Keskiero d | 95 % väli | Verdikti | Puolesta | Vastaan | MDE | MDE / vertailun MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | best-per-window | 8 | 235 | +27,3 | -15,3 … +78,1 | ei havaittavaa eroa vertailukohtaan | 4 | 4 | 72,8 | 46,2 % |
| prophet_xgb | best-per-window | 8 | 235 | +60,0 | -0,9 … +130,5 | ei havaittavaa eroa vertailukohtaan | 2 | 6 | 101,4 | 64,3 % |

### Ikkunakohtaiset tulokset: baseline

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 105,1 | 96,2 | +8,9 | -0,6 … +35,5 | ei havaittavaa eroa vertailukohtaan | 31,2 | 32,4 % | 0,626 | 1,000 |
| 2026-05-01..2026-05-31 | moving_average_28d | 174,0 | 187,4 | -13,4 | -56,2 … +14,2 | ei havaittavaa eroa vertailukohtaan | 62,4 | 33,3 % | 0,550 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 300,6 | 138,9 | +161,7 | +54,9 … +261,7 | huonompi kuin vertailukohta | 103,8 | 74,7 % | 0,050 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 169,7 | 156,2 | +13,4 | -23,7 … +62,2 | ei havaittavaa eroa vertailukohtaan | 44,6 | 28,6 % | 0,632 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 249,4 | 128,0 | +121,4 | +52,9 … +172,4 | huonompi kuin vertailukohta | 62,7 | 49,0 % | 0,034 | 0,923 |
| 2026-09-01..2026-09-30 | climatology_dow | 165,3 | 185,3 | -20,0 | -50,3 … +9,0 | ei havaittavaa eroa vertailukohtaan | 38,9 | 21,0 % | 0,330 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 103,1 | 112,0 | -9,0 | -17,1 … +18,4 | ei havaittavaa eroa vertailukohtaan | 42,1 | 37,6 % | 0,728 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 257,2 | 301,9 | -44,7 | -122,5 … +19,6 | ei havaittavaa eroa vertailukohtaan | 57,0 | 18,9 % | 0,358 | 1,000 |

#### Jakson kokonaismäärät: baseline

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 13 346 | 13 189 | +1,2 % | 13 346 – 23 248 | ei |
| 2026-05-01..2026-05-31 | 12 532 | 14 521 | -13,7 % | 11 228 – 15 357 | kyllä |
| 2026-06-01..2026-06-30 | 3 107 | 11 865 | -73,8 % | 2 234 – 3 594 | ei |
| 2026-07-01..2026-07-31 | 12 124 | 16 994 | -28,7 % | 9 861 – 13 606 | ei |
| 2026-08-01..2026-08-31 | 19 715 | 13 514 | +45,9 % | 18 467 – 27 349 | ei |
| 2026-09-01..2026-09-30 | 11 885 | 14 437 | -17,7 % | 10 765 – 16 322 | kyllä |
| 2026-10-01..2026-10-31 | 12 678 | 12 198 | +3,9 % | 11 833 – 19 306 | kyllä |
| 2026-11-01..2026-11-30 | 11 140 | 14 172 | -21,4 % | 8 314 – 13 294 | ei |

### Ikkunakohtaiset tulokset: prophet_xgb

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 307,6 | 96,2 | +211,4 | +130,2 … +273,6 | huonompi kuin vertailukohta | 102,5 | 106,5 % | 0,006 | 0,189 |
| 2026-05-01..2026-05-31 | moving_average_28d | 187,9 | 187,4 | +0,4 | -41,4 … +39,0 | ei havaittavaa eroa vertailukohtaan | 70,9 | 37,9 % | 0,981 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 193,8 | 138,9 | +54,8 | +20,6 … +83,2 | huonompi kuin vertailukohta | 79,7 | 57,3 % | 0,002 | 0,050 |
| 2026-07-01..2026-07-31 | climatology_dow | 161,8 | 156,2 | +5,6 | -11,9 … +29,6 | ei havaittavaa eroa vertailukohtaan | 23,6 | 15,1 % | 0,651 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 349,0 | 128,0 | +221,0 | +101,1 … +305,4 | huonompi kuin vertailukohta | 92,3 | 72,1 % | 0,028 | 0,781 |
| 2026-09-01..2026-09-30 | climatology_dow | 168,6 | 185,3 | -16,6 | -38,5 … +2,2 | ei havaittavaa eroa vertailukohtaan | 29,3 | 15,8 % | 0,285 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 166,1 | 112,0 | +54,1 | +15,7 … +116,3 | huonompi kuin vertailukohta | 51,8 | 46,2 % | 0,126 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 251,3 | 301,9 | -50,5 | -111,0 … +1,3 | ei havaittavaa eroa vertailukohtaan | 49,5 | 16,4 % | 0,261 | 1,000 |

#### Jakson kokonaismäärät: prophet_xgb

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 22 108 | 13 189 | +67,6 % | 14 188 – 22 108 | ei |
| 2026-05-01..2026-05-31 | 11 231 | 14 521 | -22,6 % | 6 478 – 11 231 | ei |
| 2026-06-01..2026-06-30 | 6 650 | 11 865 | -44,0 % | 3 741 – 6 650 | ei |
| 2026-07-01..2026-07-31 | 13 075 | 16 994 | -23,1 % | 9 163 – 28 942 | kyllä |
| 2026-08-01..2026-08-31 | 23 429 | 13 514 | +73,4 % | 22 109 – 31 345 | ei |
| 2026-09-01..2026-09-30 | 12 631 | 14 437 | -12,5 % | 11 775 – 30 664 | kyllä |
| 2026-10-01..2026-10-31 | 17 007 | 12 198 | +39,4 % | 14 183 – 22 347 | ei |
| 2026-11-01..2026-11-30 | 10 815 | 14 172 | -23,7 % | 7 021 – 12 080 | ei |

## Venue 2 (Kaupungintalo)

### Koosteverdikti

| Malli | Vertailukohta | Ikkunoita | Päiviä | Keskiero d | 95 % väli | Verdikti | Puolesta | Vastaan | MDE | MDE / vertailun MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | climatology_dow | 8 | 242 | +15,0 | -1,2 … +35,7 | ei havaittavaa eroa vertailukohtaan | 3 | 5 | 28,7 | 47,7 % |
| prophet_xgb | climatology_dow | 8 | 242 | +11,5 | +2,0 … +19,9 | huonompi kuin vertailukohta | 1 | 7 | 13,8 | 22,8 % |

### Ikkunakohtaiset tulokset: baseline

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 80,0 | 73,7 | +6,3 | +0,7 … +14,6 | huonompi kuin vertailukohta | 16,1 | 21,8 % | 0,310 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 63,6 | 71,2 | -7,6 | -12,4 … +8,5 | ei havaittavaa eroa vertailukohtaan | 22,8 | 32,1 % | 0,492 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 86,7 | 45,4 | +41,3 | +8,1 … +71,4 | huonompi kuin vertailukohta | 45,8 | 100,9 % | 0,014 | 0,394 |
| 2026-07-01..2026-07-31 | climatology_dow | 132,3 | 56,8 | +75,6 | +54,7 … +95,9 | huonompi kuin vertailukohta | 26,3 | 46,3 % | 0,000 | 0,013 |
| 2026-08-01..2026-08-31 | climatology_dow | 41,3 | 37,4 | +3,9 | +0,6 … +9,8 | huonompi kuin vertailukohta | 8,0 | 21,5 % | 0,227 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 60,2 | 63,2 | -2,9 | -9,5 … +2,3 | ei havaittavaa eroa vertailukohtaan | 15,9 | 25,1 % | 0,280 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 50,1 | 57,1 | -7,0 | -21,5 … +7,5 | ei havaittavaa eroa vertailukohtaan | 15,4 | 26,9 % | 0,459 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 88,7 | 78,2 | +10,4 | +3,0 … +24,6 | huonompi kuin vertailukohta | 16,4 | 21,0 % | 0,184 | 1,000 |

#### Jakson kokonaismäärät: baseline

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5 558 | 3 764 | +47,7 % | 3 034 – 5 558 | kyllä |
| 2026-05-01..2026-05-31 | 4 656 | 5 149 | -9,6 % | 3 942 – 6 138 | kyllä |
| 2026-06-01..2026-06-30 | 1 825 | 4 254 | -57,1 % | 1 378 – 2 134 | ei |
| 2026-07-01..2026-07-31 | 2 421 | 6 276 | -61,4 % | 2 315 – 3 630 | ei |
| 2026-08-01..2026-08-31 | 5 092 | 4 866 | +4,6 % | 5 092 – 10 308 | ei |
| 2026-09-01..2026-09-30 | 4 310 | 4 894 | -11,9 % | 4 310 – 25 896 | kyllä |
| 2026-10-01..2026-10-31 | 4 586 | 3 840 | +19,4 % | 4 480 – 30 722 | ei |
| 2026-11-01..2026-11-30 | 3 882 | 5 925 | -34,5 % | 3 405 – 4 696 | ei |

### Ikkunakohtaiset tulokset: prophet_xgb

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 85,6 | 73,7 | +11,9 | -3,4 … +41,1 | ei havaittavaa eroa vertailukohtaan | 24,5 | 33,2 % | 0,459 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 74,2 | 71,2 | +3,0 | -9,6 … +29,9 | ei havaittavaa eroa vertailukohtaan | 30,4 | 42,8 % | 0,832 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 60,8 | 45,4 | +15,4 | -16,4 … +46,8 | ei havaittavaa eroa vertailukohtaan | 39,5 | 87,0 % | 0,524 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 86,6 | 56,8 | +29,9 | +14,1 … +49,7 | huonompi kuin vertailukohta | 19,2 | 33,9 % | 0,056 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 52,1 | 37,4 | +14,7 | +0,4 … +24,8 | huonompi kuin vertailukohta | 18,2 | 48,8 % | 0,076 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 69,9 | 63,2 | +6,8 | -4,5 … +19,5 | ei havaittavaa eroa vertailukohtaan | 23,5 | 37,2 % | 0,300 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 42,1 | 57,1 | -15,0 | -31,6 … +3,2 | ei havaittavaa eroa vertailukohtaan | 23,7 | 41,5 % | 0,228 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 103,5 | 78,2 | +25,3 | +5,0 … +54,7 | huonompi kuin vertailukohta | 25,2 | 32,2 % | 0,171 | 1,000 |

#### Jakson kokonaismäärät: prophet_xgb

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5 548 | 3 764 | +47,4 % | 2 438 – 5 548 | kyllä |
| 2026-05-01..2026-05-31 | 4 772 | 5 149 | -7,3 % | 3 347 – 9 388 | kyllä |
| 2026-06-01..2026-06-30 | 2 907 | 4 254 | -31,7 % | 2 461 – 5 684 | kyllä |
| 2026-07-01..2026-07-31 | 3 804 | 6 276 | -39,4 % | 3 443 – 8 929 | kyllä |
| 2026-08-01..2026-08-31 | 4 748 | 4 866 | -2,4 % | 4 582 – 9 852 | kyllä |
| 2026-09-01..2026-09-30 | 3 919 | 4 894 | -19,9 % | 3 919 – 8 002 | kyllä |
| 2026-10-01..2026-10-31 | 3 145 | 3 840 | -18,1 % | 3 088 – 6 750 | kyllä |
| 2026-11-01..2026-11-30 | 3 077 | 5 925 | -48,1 % | 2 928 – 6 271 | kyllä |

## Rajoitteet

- Kooste bootstrapataan **kokonaisina ikkunoina**, koska ikkuna on riippumattomuuden luonnollinen yksikkö: kaksi saman ikkunan päivää jakavat koulutusjoukon, kaksi eri ikkunaa eivät.
- Ikkunakohtainen verdikti on kuvaileva. Koosteverdikti on se, joka kantaa näyttöä.
- Raakoja p-arvoja on korjattu Holm-Bonferronilla; perheen koko on kerrottu yllä.
- Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa.
