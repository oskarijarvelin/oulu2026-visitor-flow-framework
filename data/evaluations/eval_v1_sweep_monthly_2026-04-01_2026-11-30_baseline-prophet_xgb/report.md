# Ennusteen arviointiraportti, kooste: monthly 2026-04-01 – 2026-11-30

Ajon tunniste: `eval_v1_sweep_monthly_2026-04-01_2026-11-30_baseline-prophet_xgb`

## 1. Koosteverdikti

Kooste (monthly): 8 ikkunaa, 2026-04-01–2026-11-30, sään tila operational, päävertailukohta best. Venue 1 (Pekuri): malli baseline vastaan best-per-window, 8 ikkunaa (235 päivää). Malli oli parempi 4 ikkunassa ja huonompi 4 ikkunassa. Kooste ei erota malleja: keskiero +28,9 kävijää päivässä (95 % väli -15,5…+81,2), ja tämä ikkunamäärä olisi erottanut vasta 75,7 kävijän eron (48,0 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 1 (Pekuri): malli prophet_xgb vastaan best-per-window, 8 ikkunaa (235 päivää). Malli oli parempi 2 ikkunassa ja huonompi 6 ikkunassa. Kooste ei erota malleja: keskiero +65,6 kävijää päivässä (95 % väli -1,2…+142,1), ja tämä ikkunamäärä olisi erottanut vasta 110,1 kävijän eron (69,8 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 2 (Kaupungintalo): malli baseline vastaan climatology_dow, 8 ikkunaa (242 päivää). Malli oli parempi 3 ikkunassa ja huonompi 5 ikkunassa. Kooste on mallia vastaan: malli häviää yksinkertaiselle vertailukohdalle, keskiero +10,9 kävijää päivässä (95 % väli +0,5…+23,0). Venue 2 (Kaupungintalo): malli prophet_xgb vastaan climatology_dow, 8 ikkunaa (242 päivää). Malli oli parempi 1 ikkunassa ja huonompi 7 ikkunassa. Kooste on mallia vastaan: malli häviää yksinkertaiselle vertailukohdalle, keskiero +8,4 kävijää päivässä (95 % väli +0,3…+15,1). Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa. Lisää dataa tai tapahtumakalenteri piirteenä voisi muuttaa tuloksen.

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
| baseline | best-per-window | 8 | 235 | +28,9 | -15,5 … +81,2 | ei havaittavaa eroa vertailukohtaan | 4 | 4 | 75,7 | 48,0 % |
| prophet_xgb | best-per-window | 8 | 235 | +65,6 | -1,2 … +142,1 | ei havaittavaa eroa vertailukohtaan | 2 | 6 | 110,1 | 69,8 % |

### Ikkunakohtaiset tulokset: baseline

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 102,9 | 96,2 | +6,7 | -3,2 … +30,7 | ei havaittavaa eroa vertailukohtaan | 34,5 | 35,9 % | 0,610 | 1,000 |
| 2026-05-01..2026-05-31 | moving_average_28d | 179,5 | 187,4 | -7,9 | -58,5 … +23,6 | ei havaittavaa eroa vertailukohtaan | 69,0 | 36,8 % | 0,740 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 305,0 | 138,9 | +166,1 | +62,6 … +264,5 | huonompi kuin vertailukohta | 102,0 | 73,4 % | 0,043 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 174,3 | 156,2 | +18,1 | -15,5 … +60,9 | ei havaittavaa eroa vertailukohtaan | 43,5 | 27,8 % | 0,472 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 255,8 | 128,0 | +127,8 | +44,2 … +184,1 | huonompi kuin vertailukohta | 70,8 | 55,3 % | 0,055 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 170,4 | 185,3 | -14,9 | -61,8 … +36,3 | ei havaittavaa eroa vertailukohtaan | 51,2 | 27,6 % | 0,632 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 100,9 | 112,0 | -11,1 | -20,9 … +15,5 | ei havaittavaa eroa vertailukohtaan | 39,7 | 35,4 % | 0,511 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 248,2 | 301,9 | -53,7 | -141,0 … +23,4 | ei havaittavaa eroa vertailukohtaan | 66,6 | 22,1 % | 0,328 | 1,000 |

#### Jakson kokonaismäärät: baseline

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 13 639 | 13 189 | +3,4 % | 13 639 – 20 089 | ei |
| 2026-05-01..2026-05-31 | 11 880 | 14 521 | -18,2 % | 10 683 – 13 840 | ei |
| 2026-06-01..2026-06-30 | 2 961 | 11 865 | -75,0 % | 2 166 – 3 328 | ei |
| 2026-07-01..2026-07-31 | 12 181 | 16 994 | -28,3 % | 10 022 – 14 392 | ei |
| 2026-08-01..2026-08-31 | 20 173 | 13 514 | +49,3 % | 18 620 – 27 237 | ei |
| 2026-09-01..2026-09-30 | 10 572 | 14 437 | -26,8 % | 9 884 – 15 088 | kyllä |
| 2026-10-01..2026-10-31 | 12 493 | 12 198 | +2,4 % | 11 319 – 18 665 | kyllä |
| 2026-11-01..2026-11-30 | 11 512 | 14 172 | -18,8 % | 8 550 – 14 030 | ei |

### Ikkunakohtaiset tulokset: prophet_xgb

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 343,2 | 96,2 | +247,0 | +167,1 … +311,1 | huonompi kuin vertailukohta | 103,7 | 107,8 % | 0,003 | 0,090 |
| 2026-05-01..2026-05-31 | moving_average_28d | 188,9 | 187,4 | +1,5 | -41,8 … +40,2 | ei havaittavaa eroa vertailukohtaan | 71,1 | 38,0 % | 0,947 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 228,9 | 138,9 | +90,0 | +51,4 … +120,3 | huonompi kuin vertailukohta | 85,7 | 61,7 % | 0,000 | 0,006 |
| 2026-07-01..2026-07-31 | climatology_dow | 161,1 | 156,2 | +4,9 | -14,7 … +29,2 | ei havaittavaa eroa vertailukohtaan | 26,8 | 17,2 % | 0,704 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 345,1 | 128,0 | +217,1 | +97,8 … +301,7 | huonompi kuin vertailukohta | 91,7 | 71,6 % | 0,029 | 0,841 |
| 2026-09-01..2026-09-30 | climatology_dow | 166,7 | 185,3 | -18,6 | -45,1 … +6,5 | ei havaittavaa eroa vertailukohtaan | 33,5 | 18,1 % | 0,287 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 149,7 | 112,0 | +37,7 | +2,9 … +100,0 | huonompi kuin vertailukohta | 46,9 | 41,9 % | 0,272 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 247,1 | 301,9 | -54,7 | -124,8 … +14,2 | ei havaittavaa eroa vertailukohtaan | 58,1 | 19,3 % | 0,264 | 1,000 |

#### Jakson kokonaismäärät: prophet_xgb

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 23 156 | 13 189 | +75,6 % | 14 707 – 23 156 | ei |
| 2026-05-01..2026-05-31 | 10 924 | 14 521 | -24,8 % | 6 269 – 10 924 | ei |
| 2026-06-01..2026-06-30 | 5 521 | 11 865 | -53,5 % | 3 134 – 5 521 | ei |
| 2026-07-01..2026-07-31 | 13 120 | 16 994 | -22,8 % | 9 222 – 39 328 | kyllä |
| 2026-08-01..2026-08-31 | 23 269 | 13 514 | +72,2 % | 22 204 – 32 666 | ei |
| 2026-09-01..2026-09-30 | 12 225 | 14 437 | -15,3 % | 11 365 – 40 543 | kyllä |
| 2026-10-01..2026-10-31 | 16 245 | 12 198 | +33,2 % | 13 196 – 21 232 | ei |
| 2026-11-01..2026-11-30 | 11 312 | 14 172 | -20,2 % | 7 400 – 12 879 | ei |

## Venue 2 (Kaupungintalo)

### Koosteverdikti

| Malli | Vertailukohta | Ikkunoita | Päiviä | Keskiero d | 95 % väli | Verdikti | Puolesta | Vastaan | MDE | MDE / vertailun MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | climatology_dow | 8 | 242 | +10,9 | +0,5 … +23,0 | huonompi kuin vertailukohta | 3 | 5 | 17,1 | 28,4 % |
| prophet_xgb | climatology_dow | 8 | 242 | +8,4 | +0,3 … +15,1 | huonompi kuin vertailukohta | 1 | 7 | 11,3 | 18,8 % |

### Ikkunakohtaiset tulokset: baseline

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 84,8 | 73,7 | +11,1 | +4,4 … +26,4 | huonompi kuin vertailukohta | 20,5 | 27,9 % | 0,151 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 67,5 | 71,2 | -3,7 | -7,9 … +15,8 | ei havaittavaa eroa vertailukohtaan | 25,2 | 35,4 % | 0,843 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 73,5 | 45,4 | +28,1 | -0,9 … +57,2 | ei havaittavaa eroa vertailukohtaan | 43,3 | 95,4 % | 0,074 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 99,5 | 56,8 | +42,7 | +22,2 … +61,3 | huonompi kuin vertailukohta | 19,8 | 34,8 % | 0,049 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 50,5 | 37,4 | +13,1 | +8,1 … +22,1 | huonompi kuin vertailukohta | 13,1 | 34,9 % | 0,015 | 0,459 |
| 2026-09-01..2026-09-30 | climatology_dow | 60,3 | 63,2 | -2,9 | -9,1 … +3,5 | ei havaittavaa eroa vertailukohtaan | 18,2 | 28,8 % | 0,278 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 49,0 | 57,1 | -8,2 | -18,6 … +6,1 | ei havaittavaa eroa vertailukohtaan | 15,7 | 27,5 % | 0,326 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 84,8 | 78,2 | +6,6 | +2,4 … +12,2 | huonompi kuin vertailukohta | 12,7 | 16,2 % | 0,049 | 1,000 |

#### Jakson kokonaismäärät: baseline

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5 733 | 3 764 | +52,3 % | 3 344 – 5 733 | kyllä |
| 2026-05-01..2026-05-31 | 4 560 | 5 149 | -11,4 % | 3 880 – 6 082 | kyllä |
| 2026-06-01..2026-06-30 | 2 274 | 4 254 | -46,5 % | 1 886 – 2 881 | ei |
| 2026-07-01..2026-07-31 | 3 605 | 6 276 | -42,6 % | 3 101 – 5 041 | ei |
| 2026-08-01..2026-08-31 | 5 523 | 4 866 | +13,5 % | 5 523 – 9 366 | ei |
| 2026-09-01..2026-09-30 | 4 092 | 4 894 | -16,4 % | 4 092 – 21 921 | kyllä |
| 2026-10-01..2026-10-31 | 4 446 | 3 840 | +15,8 % | 4 161 – 29 819 | ei |
| 2026-11-01..2026-11-30 | 4 217 | 5 925 | -28,8 % | 3 610 – 5 128 | ei |

### Ikkunakohtaiset tulokset: prophet_xgb

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 80,2 | 73,7 | +6,5 | -4,4 … +30,2 | ei havaittavaa eroa vertailukohtaan | 22,2 | 30,2 % | 0,610 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 72,1 | 71,2 | +0,9 | -13,0 … +30,9 | ei havaittavaa eroa vertailukohtaan | 32,0 | 45,0 % | 0,955 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 64,8 | 45,4 | +19,4 | -11,7 … +50,4 | ei havaittavaa eroa vertailukohtaan | 39,4 | 86,7 % | 0,410 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 70,7 | 56,8 | +13,9 | -4,6 … +36,3 | ei havaittavaa eroa vertailukohtaan | 18,9 | 33,3 % | 0,317 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 54,5 | 37,4 | +17,2 | +5,7 … +27,1 | huonompi kuin vertailukohta | 18,6 | 49,8 % | 0,037 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 69,3 | 63,2 | +6,2 | -4,4 … +18,5 | ei havaittavaa eroa vertailukohtaan | 22,0 | 34,8 % | 0,311 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 42,5 | 57,1 | -14,6 | -29,4 … +1,9 | ei havaittavaa eroa vertailukohtaan | 22,9 | 40,1 % | 0,187 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 96,3 | 78,2 | +18,1 | +1,0 … +44,3 | huonompi kuin vertailukohta | 22,4 | 28,6 % | 0,244 | 1,000 |

#### Jakson kokonaismäärät: prophet_xgb

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5 174 | 3 764 | +37,5 % | 2 442 – 5 174 | kyllä |
| 2026-05-01..2026-05-31 | 4 745 | 5 149 | -7,8 % | 3 352 – 20 741 | kyllä |
| 2026-06-01..2026-06-30 | 2 976 | 4 254 | -30,0 % | 2 385 – 5 691 | kyllä |
| 2026-07-01..2026-07-31 | 4 414 | 6 276 | -29,7 % | 4 010 – 10 884 | kyllä |
| 2026-08-01..2026-08-31 | 5 040 | 4 866 | +3,6 % | 4 435 – 8 286 | kyllä |
| 2026-09-01..2026-09-30 | 3 907 | 4 894 | -20,2 % | 3 757 – 8 080 | kyllä |
| 2026-10-01..2026-10-31 | 3 149 | 3 840 | -18,0 % | 2 925 – 6 345 | kyllä |
| 2026-11-01..2026-11-30 | 3 355 | 5 925 | -43,4 % | 3 153 – 5 782 | ei |

## Rajoitteet

- Kooste bootstrapataan **kokonaisina ikkunoina**, koska ikkuna on riippumattomuuden luonnollinen yksikkö: kaksi saman ikkunan päivää jakavat koulutusjoukon, kaksi eri ikkunaa eivät.
- Ikkunakohtainen verdikti on kuvaileva. Koosteverdikti on se, joka kantaa näyttöä.
- Raakoja p-arvoja on korjattu Holm-Bonferronilla; perheen koko on kerrottu yllä.
- Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa.
