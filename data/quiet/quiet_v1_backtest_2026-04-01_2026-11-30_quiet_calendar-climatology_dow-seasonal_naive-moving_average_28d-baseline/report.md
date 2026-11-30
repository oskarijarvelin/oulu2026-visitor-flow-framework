# Hiljaisten päivien ennustemallin luotettavuus

Ajon tunniste: `quiet_v1_backtest_2026-04-01_2026-11-30_quiet_calendar-climatology_dow-seasonal_naive-moving_average_28d-baseline`

## 1. Verdikti

- Pekuri (1) / `baseline`: valitut päivät olivat 14 % mediaanipäivää hiljaisempia (95 % väli 5 % … 22 %, 8 ikkunaa), hyöty on todennettu; osuvuus 38 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `climatology_dow`: valitut päivät olivat 9 % mediaanipäivää hiljaisempia (95 % väli 2 % … 17 %, 8 ikkunaa), hyöty on todennettu; osuvuus 36 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `moving_average_28d`: valitut päivät olivat 4 % mediaanipäivää hiljaisempia (95 % väli -15 % … 30 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 31 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `quiet_calendar`: valitut päivät olivat 9 % mediaanipäivää hiljaisempia (95 % väli 2 % … 17 %, 8 ikkunaa), hyöty on todennettu; osuvuus 36 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `seasonal_naive`: valitut päivät olivat 8 % mediaanipäivää hiljaisempia (95 % väli 1 % … 14 %, 8 ikkunaa), hyöty on todennettu; osuvuus 34 % kun satunnaisvalinta antaisi 21 %.
- Kaupungintalo (2) / `baseline`: valitut päivät olivat 10 % mediaanipäivää hiljaisempia (95 % väli -0 % … 21 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 27 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `climatology_dow`: valitut päivät olivat 6 % mediaanipäivää hiljaisempia (95 % väli -9 % … 20 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 33 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `moving_average_28d`: valitut päivät olivat -22 % mediaanipäivää hiljaisempia (95 % väli -39 % … -4 %, 8 ikkunaa), valinta osuu keskimääräistä vilkkaampiin päiviin; osuvuus 22 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `quiet_calendar`: valitut päivät olivat 5 % mediaanipäivää hiljaisempia (95 % väli -9 % … 20 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 33 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `seasonal_naive`: valitut päivät olivat -14 % mediaanipäivää hiljaisempia (95 % väli -28 % … -2 %, 8 ikkunaa), valinta osuu keskimääräistä vilkkaampiin päiviin; osuvuus 20 % kun satunnaisvalinta antaisi 22 %.

## 2. Menetelmä

- Ikkunoita: 8 (2026-04-01 – 2026-11-30)
- Ikkunatyyppi: monthly
- Säännöt: `quiet_calendar`, `climatology_dow`, `seasonal_naive`, `moving_average_28d`, `baseline`
- Kynnys: hiljaisin 20 % ehdokaspäivistä
- Bootstrap-toistoja: 10 000, siemenluku 20 260 101

Jokainen ikkuna opetetaan origoonsa asti, nimetään sen jälkeen jakson hiljaisimmat päivät ja avataan vasta sitten toteuma. Luottamusväli arvotaan kokonaisista ikkunoista, ei päivistä: saman kuukauden päivät jakavat origon, opetusjakson ja sään, eivätkä ole toisistaan riippumattomia havaintoja.

## 3. Tulokset

| Kohde | Sääntö | Ikkunoita | Hyöty | 95 % väli | Osuvuus | Satunnais | Talteen | Spearman | Verdikti |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| Pekuri | `baseline` | 8 | 14 % | 5 % … 22 % | 38 % | 21 % | 33 % | 0,36 | hyöty on todennettu |
| Pekuri | `climatology_dow` | 8 | 9 % | 2 % … 17 % | 36 % | 21 % | 22 % | 0,37 | hyöty on todennettu |
| Pekuri | `moving_average_28d` | 8 | 4 % | -15 % … 30 % | 31 % | 21 % | 10 % | – | hyötyä ei ole todennettu |
| Pekuri | `quiet_calendar` | 8 | 9 % | 2 % … 17 % | 36 % | 21 % | 21 % | 0,38 | hyöty on todennettu |
| Pekuri | `seasonal_naive` | 8 | 8 % | 1 % … 14 % | 34 % | 21 % | 19 % | 0,29 | hyöty on todennettu |
| Kaupungintalo | `baseline` | 8 | 10 % | -0 % … 21 % | 27 % | 22 % | 22 % | 0,28 | hyötyä ei ole todennettu |
| Kaupungintalo | `climatology_dow` | 8 | 6 % | -9 % … 20 % | 33 % | 22 % | 13 % | 0,18 | hyötyä ei ole todennettu |
| Kaupungintalo | `moving_average_28d` | 8 | -22 % | -39 % … -4 % | 22 % | 22 % | -49 % | – | valinta osuu keskimääräistä vilkkaampiin päiviin |
| Kaupungintalo | `quiet_calendar` | 8 | 5 % | -9 % … 20 % | 33 % | 22 % | 12 % | 0,16 | hyötyä ei ole todennettu |
| Kaupungintalo | `seasonal_naive` | 8 | -14 % | -28 % … -2 % | 20 % | 22 % | -32 % | 0,01 | valinta osuu keskimääräistä vilkkaampiin päiviin |

**Hyöty** on 1 − (valittujen päivien keskiarvo ÷ kuukauden mediaanipäivä): kuinka paljon hiljaisempi suositus oli kuin mielivaltainen päivä. **Talteen** vertaa sitä siihen, mikä olisi ollut mahdollista jälkiviisaasti. **Osuvuus** on osuus nimetyistä päivistä, jotka todella kuuluivat hiljaisimpiin, ja **satunnais** se, minkä arvaus antaisi.

- Pekuri / `moving_average_28d`: pienin havaittava hyöty on 35 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ei eroa satunnaisvalinnasta.
- Kaupungintalo / `baseline`: pienin havaittava hyöty on 16 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ei eroa satunnaisvalinnasta.
- Kaupungintalo / `climatology_dow`: pienin havaittava hyöty on 22 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ylittää satunnaisvalinnan.
- Kaupungintalo / `quiet_calendar`: pienin havaittava hyöty on 22 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ylittää satunnaisvalinnan.

## 4. Ikkunakohtaiset tulokset

| Kohde | Sääntö | Jakso | Ehdokkaita | k | Hyöty | Paras mahdollinen | Osuvuus | Hiljaisin valinta |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `climatology_dow` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `seasonal_naive` | 2026-04-01 – 2026-04-30 | 30 | 6 | 22 % | 38 % | 50 % | 104 % |
| 1 | `moving_average_28d` | 2026-04-01 – 2026-04-30 | 30 | 6 | -21 % | 38 % | 0 % | 114 % |
| 1 | `baseline` | 2026-04-01 – 2026-04-30 | 30 | 6 | 27 % | 38 % | 50 % | 122 % |
| 1 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 31 | 7 | -0 % | 35 % | 43 % | 111 % |
| 1 | `climatology_dow` | 2026-05-01 – 2026-05-31 | 31 | 7 | 2 % | 35 % | 43 % | 84 % |
| 1 | `seasonal_naive` | 2026-05-01 – 2026-05-31 | 31 | 7 | -14 % | 35 % | 29 % | 84 % |
| 1 | `moving_average_28d` | 2026-05-01 – 2026-05-31 | 31 | 7 | -28 % | 35 % | 14 % | 97 % |
| 1 | `baseline` | 2026-05-01 – 2026-05-31 | 31 | 7 | 1 % | 35 % | 29 % | 62 % |
| 1 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `climatology_dow` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `seasonal_naive` | 2026-06-01 – 2026-06-30 | 30 | 6 | 11 % | 39 % | 50 % | 44 % |
| 1 | `moving_average_28d` | 2026-06-01 – 2026-06-30 | 30 | 6 | -12 % | 39 % | 17 % | 79 % |
| 1 | `baseline` | 2026-06-01 – 2026-06-30 | 30 | 6 | -4 % | 39 % | 33 % | 79 % |
| 1 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `climatology_dow` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `seasonal_naive` | 2026-07-01 – 2026-07-31 | 31 | 7 | 14 % | 24 % | 43 % | 69 % |
| 1 | `moving_average_28d` | 2026-07-01 – 2026-07-31 | 31 | 7 | 1 % | 24 % | 57 % | 66 % |
| 1 | `baseline` | 2026-07-01 – 2026-07-31 | 31 | 7 | 1 % | 24 % | 43 % | 88 % |
| 1 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `climatology_dow` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `seasonal_naive` | 2026-08-01 – 2026-08-31 | 31 | 7 | 8 % | 32 % | 29 % | 131 % |
| 1 | `moving_average_28d` | 2026-08-01 – 2026-08-31 | 31 | 7 | -9 % | 32 % | 14 % | 120 % |
| 1 | `baseline` | 2026-08-01 – 2026-08-31 | 31 | 7 | 17 % | 32 % | 43 % | 109 % |
| 1 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 30 | 6 | 4 % | 42 % | 33 % | 75 % |
| 1 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 30 | 6 | 20 % | 42 % | 33 % | 101 % |
| 1 | `baseline` | 2026-09-01 – 2026-09-30 | 30 | 6 | 15 % | 42 % | 33 % | 77 % |
| 1 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 30 | 6 | 6 % | 36 % | 17 % | 57 % |
| 1 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 30 | 6 | -0 % | 36 % | 33 % | 123 % |
| 1 | `baseline` | 2026-10-01 – 2026-10-31 | 30 | 6 | 21 % | 36 % | 50 % | 57 % |
| 1 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 24 | 5 | 12 % | 88 % | 20 % | 52 % |
| 1 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 24 | 5 | 12 % | 88 % | 20 % | 52 % |
| 1 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 24 | 5 | 13 % | 88 % | 20 % | 6 % |
| 1 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 24 | 5 | 85 % | 88 % | 80 % | 52 % |
| 1 | `baseline` | 2026-11-01 – 2026-11-30 | 24 | 5 | 33 % | 88 % | 20 % | 52 % |
| 2 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 25 | 5 | 1 % | 69 % | 20 % | 182 % |
| 2 | `climatology_dow` | 2026-04-01 – 2026-04-30 | 25 | 5 | 1 % | 69 % | 20 % | 182 % |
| 2 | `seasonal_naive` | 2026-04-01 – 2026-04-30 | 25 | 5 | -9 % | 69 % | 20 % | 100 % |
| 2 | `moving_average_28d` | 2026-04-01 – 2026-04-30 | 25 | 5 | -45 % | 69 % | 0 % | 163 % |
| 2 | `baseline` | 2026-04-01 – 2026-04-30 | 25 | 5 | -7 % | 69 % | 20 % | 89 % |
| 2 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-05-01 – 2026-05-31 | 27 | 6 | -30 % | 39 % | 33 % | 151 % |
| 2 | `moving_average_28d` | 2026-05-01 – 2026-05-31 | 27 | 6 | -54 % | 39 % | 17 % | 82 % |
| 2 | `baseline` | 2026-05-01 – 2026-05-31 | 27 | 6 | 18 % | 39 % | 33 % | 98 % |
| 2 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `climatology_dow` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `seasonal_naive` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 40 % | 91 % |
| 2 | `moving_average_28d` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 20 % | 100 % |
| 2 | `baseline` | 2026-06-01 – 2026-06-30 | 22 | 5 | 7 % | 28 % | 20 % | 114 % |
| 2 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 27 | 6 | 17 % | 44 % | 50 % | 63 % |
| 2 | `climatology_dow` | 2026-07-01 – 2026-07-31 | 27 | 6 | 17 % | 44 % | 50 % | 63 % |
| 2 | `seasonal_naive` | 2026-07-01 – 2026-07-31 | 27 | 6 | -5 % | 44 % | 0 % | 89 % |
| 2 | `moving_average_28d` | 2026-07-01 – 2026-07-31 | 27 | 6 | 19 % | 44 % | 67 % | 68 % |
| 2 | `baseline` | 2026-07-01 – 2026-07-31 | 27 | 6 | 8 % | 44 % | 17 % | 86 % |
| 2 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `climatology_dow` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `seasonal_naive` | 2026-08-01 – 2026-08-31 | 26 | 6 | -19 % | 33 % | 17 % | 121 % |
| 2 | `moving_average_28d` | 2026-08-01 – 2026-08-31 | 26 | 6 | -9 % | 33 % | 0 % | 121 % |
| 2 | `baseline` | 2026-08-01 – 2026-08-31 | 26 | 6 | 13 % | 33 % | 50 % | 84 % |
| 2 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 26 | 6 | -18 % | 49 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 26 | 6 | -18 % | 49 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 26 | 6 | 11 % | 49 % | 33 % | 128 % |
| 2 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 26 | 6 | -25 % | 49 % | 17 % | 83 % |
| 2 | `baseline` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 70 % |
| 2 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 26 | 6 | -10 % | 38 % | 33 % | 134 % |
| 2 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 26 | 6 | -8 % | 38 % | 33 % | 73 % |
| 2 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 26 | 6 | -15 % | 38 % | 17 % | 200 % |
| 2 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 26 | 6 | -51 % | 38 % | 17 % | 194 % |
| 2 | `baseline` | 2026-10-01 – 2026-10-31 | 26 | 6 | -11 % | 38 % | 17 % | 84 % |
| 2 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 25 | 5 | -52 % | 51 % | 0 % | 174 % |
| 2 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 25 | 5 | -13 % | 51 % | 40 % | 44 % |
| 2 | `baseline` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |

## 5. Todennäköisyyksien kalibrointi

Jokainen ehdokaspäivä tuottaa yhden parin: mallin antama todennäköisyys ja se, kuuluiko päivä lopulta hiljaisimpiin. Hyvin kalibroidussa mallissa sarakkeet ovat lähellä toisiaan.

| Kohde | Sääntö | Väli | n | Ennustettu | Toteutunut |
| --- | --- | --- | ---: | ---: | ---: |
| Pekuri | `baseline` | 0.00-0.10 | 63 | 5 % | 13 % |
| Pekuri | `baseline` | 0.10-0.25 | 92 | 16 % | 18 % |
| Pekuri | `baseline` | 0.25-0.50 | 69 | 36 % | 28 % |
| Pekuri | `baseline` | 0.50-0.75 | 13 | 54 % | 46 % |
| Pekuri | `climatology_dow` | 0.00-0.10 | 55 | 4 % | 16 % |
| Pekuri | `climatology_dow` | 0.10-0.25 | 105 | 17 % | 15 % |
| Pekuri | `climatology_dow` | 0.25-0.50 | 70 | 38 % | 31 % |
| Pekuri | `climatology_dow` | 0.50-0.75 | 7 | 51 % | 43 % |
| Pekuri | `moving_average_28d` | 0.10-0.25 | 227 | 21 % | 21 % |
| Pekuri | `moving_average_28d` | 0.25-0.50 | 10 | 26 % | 30 % |
| Pekuri | `quiet_calendar` | 0.00-0.10 | 51 | 3 % | 16 % |
| Pekuri | `quiet_calendar` | 0.10-0.25 | 107 | 17 % | 15 % |
| Pekuri | `quiet_calendar` | 0.25-0.50 | 76 | 38 % | 33 % |
| Pekuri | `quiet_calendar` | 0.50-0.75 | 3 | 52 % | 33 % |
| Pekuri | `seasonal_naive` | 0.00-0.10 | 84 | 4 % | 14 % |
| Pekuri | `seasonal_naive` | 0.10-0.25 | 69 | 19 % | 19 % |
| Pekuri | `seasonal_naive` | 0.25-0.50 | 72 | 37 % | 25 % |
| Pekuri | `seasonal_naive` | 0.50-0.75 | 12 | 58 % | 58 % |
| Kaupungintalo | `baseline` | 0.00-0.10 | 10 | 8 % | 0 % |
| Kaupungintalo | `baseline` | 0.10-0.25 | 133 | 18 % | 22 % |
| Kaupungintalo | `baseline` | 0.25-0.50 | 58 | 32 % | 24 % |
| Kaupungintalo | `baseline` | 0.50-0.75 | 2 | 55 % | 50 % |
| Kaupungintalo | `baseline` | 0.75-0.90 | 1 | 79 % | 100 % |
| Kaupungintalo | `climatology_dow` | 0.00-0.10 | 2 | 8 % | 0 % |
| Kaupungintalo | `climatology_dow` | 0.10-0.25 | 165 | 19 % | 19 % |
| Kaupungintalo | `climatology_dow` | 0.25-0.50 | 37 | 36 % | 35 % |
| Kaupungintalo | `moving_average_28d` | 0.10-0.25 | 199 | 22 % | 22 % |
| Kaupungintalo | `moving_average_28d` | 0.25-0.50 | 5 | 25 % | 20 % |
| Kaupungintalo | `quiet_calendar` | 0.00-0.10 | 3 | 9 % | 33 % |
| Kaupungintalo | `quiet_calendar` | 0.10-0.25 | 163 | 19 % | 19 % |
| Kaupungintalo | `quiet_calendar` | 0.25-0.50 | 37 | 36 % | 35 % |
| Kaupungintalo | `quiet_calendar` | 0.75-0.90 | 1 | 78 % | 0 % |
| Kaupungintalo | `seasonal_naive` | 0.00-0.10 | 76 | 7 % | 21 % |
| Kaupungintalo | `seasonal_naive` | 0.10-0.25 | 62 | 17 % | 23 % |
| Kaupungintalo | `seasonal_naive` | 0.25-0.50 | 48 | 30 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.50-0.75 | 4 | 62 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.75-0.90 | 9 | 88 % | 11 % |
| Kaupungintalo | `seasonal_naive` | 0.90-1.00 | 5 | 91 % | 20 % |

## 6. Mitä tämä ei todista

- **Ikkunoita on vähän.** Koko historia on yksi vuosi, ja kuukausi-ikkunoita mahtuu siihen kourallinen. Pienin havaittava hyöty on kussakin verdiktissä mukana juuri siksi.
- **Yksi kohde ei kerro toisesta.** Verdikti annetaan kohteittain, koska aukioloajat, pyhäpäiväkäytäntö ja kävijäprofiili eroavat.
- **Sääntövalinta on tehty samalla datalla.** Oletussääntö valittiin näiden samojen ikkunoiden perusteella, joten sen etu muihin sääntöihin nähden on yliarvio. Kohdekohtainen hyöty sen sijaan on mitattu opetusjakson ulkopuolelta.
- **Mittaus käyttää kahta jälkiviisautta.** Ehdokasjoukko on ne päivät jotka toteutuivat havaittuina, täysinä ja nollaa suurempina, ja `k` otetaan toteuman ehdokasmäärästä. Molemmat pätevät samalla tavalla sääntöön ja satunnaisvalintaan, mutta sääntöä ei siis rangaista suljetun päivän ehdottamisesta.
- **Menneisyys ei sisällä tapahtumakalenteria.** Jos kohteessa aletaan järjestää aktivointitapahtumia hiljaisina päivinä, ne muuttavat juuri niitä päiviä, joita malli ennustaa, ja mittaus on toistettava.
