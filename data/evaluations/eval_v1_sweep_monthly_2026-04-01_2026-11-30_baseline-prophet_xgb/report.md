# Ennusteen arviointiraportti, kooste: monthly 2026-04-01 – 2026-11-30

Ajon tunniste: `eval_v1_sweep_monthly_2026-04-01_2026-11-30_baseline-prophet_xgb`

## 1. Koosteverdikti

Kooste (monthly): 8 ikkunaa, 2026-04-01–2026-11-30, sään tila operational, päävertailukohta best. Venue 1 (Pekuri): malli baseline vastaan best-per-window, 8 ikkunaa (244 päivää). Malli oli parempi 4 ikkunassa ja huonompi 4 ikkunassa. Kooste ei erota malleja: keskiero +35,3 kävijää päivässä (95 % väli -4,8…+84,1), ja tämä ikkunamäärä olisi erottanut vasta 69,7 kävijän eron (41,5 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 1 (Pekuri): malli prophet_xgb vastaan best-per-window, 8 ikkunaa (244 päivää). Malli oli parempi 2 ikkunassa ja huonompi 6 ikkunassa. Kooste on mallia vastaan: malli häviää yksinkertaiselle vertailukohdalle, keskiero +70,1 kävijää päivässä (95 % väli +6,2…+143,4). Venue 2 (Kaupungintalo): malli baseline vastaan climatology_dow, 8 ikkunaa (244 päivää). Malli oli parempi 3 ikkunassa ja huonompi 5 ikkunassa. Kooste ei erota malleja: keskiero +8,5 kävijää päivässä (95 % väli -2,3…+20,9), ja tämä ikkunamäärä olisi erottanut vasta 17,7 kävijän eron (29,0 % vertailukohdan MAE:sta). Tulos ei siis todista malleja yhtä hyviksi. Venue 2 (Kaupungintalo): malli prophet_xgb vastaan climatology_dow, 8 ikkunaa (244 päivää). Malli oli parempi 1 ikkunassa ja huonompi 7 ikkunassa. Kooste on mallia vastaan: malli häviää yksinkertaiselle vertailukohdalle, keskiero +8,4 kävijää päivässä (95 % väli +0,8…+14,4). Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa. Lisää dataa tai tapahtumakalenteri piirteenä voisi muuttaa tuloksen.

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
| baseline | best-per-window | 8 | 244 | +35,3 | -4,8 … +84,1 | ei havaittavaa eroa vertailukohtaan | 4 | 4 | 69,7 | 41,5 % |
| prophet_xgb | best-per-window | 8 | 244 | +70,1 | +6,2 … +143,4 | huonompi kuin vertailukohta | 2 | 6 | 105,2 | 62,7 % |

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
| 2026-11-01..2026-11-30 | climatology_dow | 340,1 | 342,2 | -2,1 | -96,5 … +78,4 | ei havaittavaa eroa vertailukohtaan | 63,7 | 18,6 % | 0,968 | 1,000 |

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
| 2026-11-01..2026-11-30 | 16 603 | 14 271 | +16,3 % | 12 868 – 19 414 | kyllä |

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
| 2026-11-01..2026-11-30 | climatology_dow | 323,2 | 342,2 | -19,0 | -89,9 … +43,4 | ei havaittavaa eroa vertailukohtaan | 50,8 | 14,8 % | 0,625 | 1,000 |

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
| 2026-11-01..2026-11-30 | 15 916 | 14 271 | +11,5 % | 10 882 – 17 280 | kyllä |

## Venue 2 (Kaupungintalo)

### Koosteverdikti

| Malli | Vertailukohta | Ikkunoita | Päiviä | Keskiero d | 95 % väli | Verdikti | Puolesta | Vastaan | MDE | MDE / vertailun MAE |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | climatology_dow | 8 | 244 | +8,5 | -2,3 … +20,9 | ei havaittavaa eroa vertailukohtaan | 3 | 5 | 17,7 | 29,0 % |
| prophet_xgb | climatology_dow | 8 | 244 | +8,4 | +0,8 … +14,4 | huonompi kuin vertailukohta | 1 | 7 | 10,5 | 17,2 % |

### Ikkunakohtaiset tulokset: baseline

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 95,1 | 75,1 | +20,0 | +7,8 … +48,9 | huonompi kuin vertailukohta | 24,7 | 32,9 % | 0,293 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 75,8 | 71,5 | +4,3 | -4,6 … +31,9 | ei havaittavaa eroa vertailukohtaan | 32,3 | 45,2 % | 0,859 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 60,7 | 44,5 | +16,2 | -9,0 … +41,3 | ei havaittavaa eroa vertailukohtaan | 36,7 | 82,5 % | 0,259 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 106,0 | 62,0 | +44,0 | +26,0 … +62,9 | huonompi kuin vertailukohta | 24,1 | 38,9 % | 0,017 | 0,522 |
| 2026-08-01..2026-08-31 | climatology_dow | 37,0 | 36,8 | +0,2 | -10,6 … +8,5 | ei havaittavaa eroa vertailukohtaan | 10,6 | 28,8 % | 0,967 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 62,1 | 63,9 | -1,8 | -6,0 … +3,9 | ei havaittavaa eroa vertailukohtaan | 14,2 | 22,2 % | 0,396 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 42,1 | 55,5 | -13,3 | -26,7 … +1,9 | ei havaittavaa eroa vertailukohtaan | 16,6 | 29,9 % | 0,212 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 76,2 | 78,0 | -1,9 | -5,5 … +2,9 | ei havaittavaa eroa vertailukohtaan | 10,0 | 12,8 % | 0,378 | 1,000 |

#### Jakson kokonaismäärät: baseline

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 6 155 | 3 791 | +62,4 % | 3 666 – 6 155 | kyllä |
| 2026-05-01..2026-05-31 | 3 228 | 5 149 | -37,3 % | 2 926 – 4 685 | ei |
| 2026-06-01..2026-06-30 | 2 900 | 4 254 | -31,8 % | 2 344 – 3 730 | ei |
| 2026-07-01..2026-07-31 | 3 345 | 6 278 | -46,7 % | 2 740 – 4 616 | ei |
| 2026-08-01..2026-08-31 | 4 335 | 4 866 | -10,9 % | 4 166 – 7 382 | kyllä |
| 2026-09-01..2026-09-30 | 4 345 | 4 894 | -11,2 % | 4 345 – 17 058 | kyllä |
| 2026-10-01..2026-10-31 | 4 279 | 3 840 | +11,4 % | 4 005 – 17 466 | ei |
| 2026-11-01..2026-11-30 | 4 550 | 5 925 | -23,2 % | 3 958 – 5 647 | ei |

### Ikkunakohtaiset tulokset: prophet_xgb

| Testijakso | Vertailukohta | Mallin MAE | Vertailun MAE | Keskiero d | 95 % väli | Verdikti | MDE | MDE % | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | climatology_dow | 83,5 | 75,1 | +8,4 | -2,8 … +31,9 | ei havaittavaa eroa vertailukohtaan | 23,6 | 31,4 % | 0,496 | 1,000 |
| 2026-05-01..2026-05-31 | climatology_dow | 73,4 | 71,5 | +1,9 | -9,2 … +27,6 | ei havaittavaa eroa vertailukohtaan | 28,0 | 39,2 % | 0,892 | 1,000 |
| 2026-06-01..2026-06-30 | climatology_dow | 58,9 | 44,5 | +14,3 | -14,3 … +42,7 | ei havaittavaa eroa vertailukohtaan | 36,3 | 81,5 % | 0,461 | 1,000 |
| 2026-07-01..2026-07-31 | climatology_dow | 82,7 | 62,0 | +20,7 | +7,1 … +36,9 | huonompi kuin vertailukohta | 15,6 | 25,1 % | 0,094 | 1,000 |
| 2026-08-01..2026-08-31 | climatology_dow | 51,4 | 36,8 | +14,6 | -2,1 … +23,9 | ei havaittavaa eroa vertailukohtaan | 18,0 | 48,9 % | 0,096 | 1,000 |
| 2026-09-01..2026-09-30 | climatology_dow | 71,9 | 63,9 | +8,0 | -6,7 … +27,1 | ei havaittavaa eroa vertailukohtaan | 23,5 | 36,8 % | 0,452 | 1,000 |
| 2026-10-01..2026-10-31 | climatology_dow | 41,8 | 55,5 | -13,7 | -31,3 … +5,9 | ei havaittavaa eroa vertailukohtaan | 24,5 | 44,1 % | 0,267 | 1,000 |
| 2026-11-01..2026-11-30 | climatology_dow | 91,4 | 78,0 | +13,3 | -1,6 … +36,2 | ei havaittavaa eroa vertailukohtaan | 19,3 | 24,7 % | 0,303 | 1,000 |

#### Jakson kokonaismäärät: prophet_xgb

| Testijakso | Ennuste | Toteuma | Ero % | 80 % väli | Väli osuu |
| --- | --- | --- | --- | --- | --- |
| 2026-04-01..2026-04-30 | 5 302 | 3 791 | +39,9 % | 2 392 – 5 302 | kyllä |
| 2026-05-01..2026-05-31 | 4 926 | 5 149 | -4,3 % | 3 341 – 13 255 | kyllä |
| 2026-06-01..2026-06-30 | 3 776 | 4 254 | -11,2 % | 3 011 – 5 622 | kyllä |
| 2026-07-01..2026-07-31 | 4 252 | 6 278 | -32,3 % | 4 014 – 11 703 | kyllä |
| 2026-08-01..2026-08-31 | 3 948 | 4 866 | -18,9 % | 3 252 – 7 192 | kyllä |
| 2026-09-01..2026-09-30 | 3 966 | 4 894 | -18,9 % | 3 966 – 12 326 | kyllä |
| 2026-10-01..2026-10-31 | 3 056 | 3 840 | -20,4 % | 2 981 – 6 661 | kyllä |
| 2026-11-01..2026-11-30 | 3 526 | 5 925 | -40,5 % | 3 526 – 8 394 | kyllä |

## Rajoitteet

- Kooste bootstrapataan **kokonaisina ikkunoina**, koska ikkuna on riippumattomuuden luonnollinen yksikkö: kaksi saman ikkunan päivää jakavat koulutusjoukon, kaksi eri ikkunaa eivät.
- Ikkunakohtainen verdikti on kuvaileva. Koosteverdikti on se, joka kantaa näyttöä.
- Raakoja p-arvoja on korjattu Holm-Bonferronilla; perheen koko on kerrottu yllä.
- Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta, joten myös kooste lepää ohuen otoksen varassa.
