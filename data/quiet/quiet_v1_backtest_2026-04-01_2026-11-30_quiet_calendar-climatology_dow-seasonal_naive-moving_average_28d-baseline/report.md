# Hiljaisten päivien ennustemallin luotettavuus

Ajon tunniste: `quiet_v1_backtest_2026-04-01_2026-11-30_quiet_calendar-climatology_dow-seasonal_naive-moving_average_28d-baseline`

## 1. Verdikti

- Pekuri (1) / `baseline`: valitut päivät olivat 13 % mediaanipäivää hiljaisempia (95 % väli 1 % … 25 %, 8 ikkunaa), hyöty on todennettu; osuvuus 38 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `climatology_dow`: valitut päivät olivat 11 % mediaanipäivää hiljaisempia (95 % väli 3 % … 20 %, 8 ikkunaa), hyöty on todennettu; osuvuus 38 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `moving_average_28d`: valitut päivät olivat -9 % mediaanipäivää hiljaisempia (95 % väli -18 % … 2 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 26 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `quiet_calendar`: valitut päivät olivat 11 % mediaanipäivää hiljaisempia (95 % väli 3 % … 20 %, 8 ikkunaa), hyöty on todennettu; osuvuus 38 % kun satunnaisvalinta antaisi 21 %.
- Pekuri (1) / `seasonal_naive`: valitut päivät olivat 10 % mediaanipäivää hiljaisempia (95 % väli 2 % … 18 %, 8 ikkunaa), hyöty on todennettu; osuvuus 36 % kun satunnaisvalinta antaisi 21 %.
- Kaupungintalo (2) / `baseline`: valitut päivät olivat 3 % mediaanipäivää hiljaisempia (95 % väli -7 % … 16 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 18 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `climatology_dow`: valitut päivät olivat 10 % mediaanipäivää hiljaisempia (95 % väli -2 % … 22 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 35 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `moving_average_28d`: valitut päivät olivat -21 % mediaanipäivää hiljaisempia (95 % väli -37 % … -4 %, 8 ikkunaa), valinta osuu keskimääräistä vilkkaampiin päiviin; osuvuus 22 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `quiet_calendar`: valitut päivät olivat 9 % mediaanipäivää hiljaisempia (95 % väli -4 % … 22 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 33 % kun satunnaisvalinta antaisi 22 %.
- Kaupungintalo (2) / `seasonal_naive`: valitut päivät olivat -14 % mediaanipäivää hiljaisempia (95 % väli -29 % … -2 %, 8 ikkunaa), valinta osuu keskimääräistä vilkkaampiin päiviin; osuvuus 20 % kun satunnaisvalinta antaisi 22 %.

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
| Pekuri | `baseline` | 8 | 13 % | 1 % … 25 % | 38 % | 21 % | 33 % | 0,40 | hyöty on todennettu |
| Pekuri | `climatology_dow` | 8 | 11 % | 3 % … 20 % | 38 % | 21 % | 29 % | 0,38 | hyöty on todennettu |
| Pekuri | `moving_average_28d` | 8 | -9 % | -18 % … 2 % | 26 % | 21 % | -22 % | – | hyötyä ei ole todennettu |
| Pekuri | `quiet_calendar` | 8 | 11 % | 3 % … 20 % | 38 % | 21 % | 28 % | 0,40 | hyöty on todennettu |
| Pekuri | `seasonal_naive` | 8 | 10 % | 2 % … 18 % | 36 % | 21 % | 26 % | 0,30 | hyöty on todennettu |
| Kaupungintalo | `baseline` | 8 | 3 % | -7 % … 16 % | 18 % | 22 % | 8 % | 0,15 | hyötyä ei ole todennettu |
| Kaupungintalo | `climatology_dow` | 8 | 10 % | -2 % … 22 % | 35 % | 22 % | 25 % | 0,22 | hyötyä ei ole todennettu |
| Kaupungintalo | `moving_average_28d` | 8 | -21 % | -37 % … -4 % | 22 % | 22 % | -50 % | – | valinta osuu keskimääräistä vilkkaampiin päiviin |
| Kaupungintalo | `quiet_calendar` | 8 | 9 % | -4 % … 22 % | 33 % | 22 % | 22 % | 0,20 | hyötyä ei ole todennettu |
| Kaupungintalo | `seasonal_naive` | 8 | -14 % | -29 % … -2 % | 20 % | 22 % | -35 % | 0,05 | valinta osuu keskimääräistä vilkkaampiin päiviin |

**Hyöty** on 1 − (valittujen päivien keskiarvo ÷ kuukauden mediaanipäivä): kuinka paljon hiljaisempi suositus oli kuin mielivaltainen päivä. **Talteen** vertaa sitä siihen, mikä olisi ollut mahdollista jälkiviisaasti. **Osuvuus** on osuus nimetyistä päivistä, jotka todella kuuluivat hiljaisimpiin, ja **satunnais** se, minkä arvaus antaisi.

- Pekuri / `moving_average_28d`: pienin havaittava hyöty on 15 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ei eroa satunnaisvalinnasta.
- Kaupungintalo / `baseline`: pienin havaittava hyöty on 18 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ei eroa satunnaisvalinnasta.
- Kaupungintalo / `climatology_dow`: pienin havaittava hyöty on 19 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ylittää satunnaisvalinnan.
- Kaupungintalo / `quiet_calendar`: pienin havaittava hyöty on 20 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ylittää satunnaisvalinnan.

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
| 1 | `baseline` | 2026-05-01 – 2026-05-31 | 31 | 7 | -17 % | 35 % | 29 % | 62 % |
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
| 1 | `baseline` | 2026-08-01 – 2026-08-31 | 31 | 7 | 20 % | 32 % | 43 % | 109 % |
| 1 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 30 | 6 | 4 % | 42 % | 33 % | 75 % |
| 1 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 30 | 6 | 20 % | 42 % | 33 % | 101 % |
| 1 | `baseline` | 2026-09-01 – 2026-09-30 | 30 | 6 | 15 % | 42 % | 33 % | 49 % |
| 1 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 30 | 6 | 6 % | 36 % | 17 % | 57 % |
| 1 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 30 | 6 | -0 % | 36 % | 33 % | 123 % |
| 1 | `baseline` | 2026-10-01 – 2026-10-31 | 30 | 6 | 14 % | 36 % | 33 % | 79 % |
| 1 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 21 | 5 | 28 % | 62 % | 40 % | 42 % |
| 1 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 21 | 5 | 28 % | 62 % | 40 % | 42 % |
| 1 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 21 | 5 | 29 % | 62 % | 40 % | 5 % |
| 1 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 21 | 5 | -18 % | 62 % | 40 % | 42 % |
| 1 | `baseline` | 2026-11-01 – 2026-11-30 | 21 | 5 | 46 % | 62 % | 40 % | 42 % |
| 2 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 24 | 5 | 6 % | 61 % | 20 % | 173 % |
| 2 | `climatology_dow` | 2026-04-01 – 2026-04-30 | 24 | 5 | 6 % | 61 % | 20 % | 173 % |
| 2 | `seasonal_naive` | 2026-04-01 – 2026-04-30 | 24 | 5 | -3 % | 61 % | 20 % | 95 % |
| 2 | `moving_average_28d` | 2026-04-01 – 2026-04-30 | 24 | 5 | -38 % | 61 % | 0 % | 155 % |
| 2 | `baseline` | 2026-04-01 – 2026-04-30 | 24 | 5 | -15 % | 61 % | 0 % | 85 % |
| 2 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-05-01 – 2026-05-31 | 27 | 6 | -30 % | 39 % | 33 % | 151 % |
| 2 | `moving_average_28d` | 2026-05-01 – 2026-05-31 | 27 | 6 | -54 % | 39 % | 17 % | 82 % |
| 2 | `baseline` | 2026-05-01 – 2026-05-31 | 27 | 6 | -18 % | 39 % | 0 % | 71 % |
| 2 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `climatology_dow` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `seasonal_naive` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 40 % | 91 % |
| 2 | `moving_average_28d` | 2026-06-01 – 2026-06-30 | 22 | 5 | 6 % | 28 % | 20 % | 100 % |
| 2 | `baseline` | 2026-06-01 – 2026-06-30 | 22 | 5 | 12 % | 28 % | 20 % | 57 % |
| 2 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 26 | 6 | 17 % | 31 % | 50 % | 63 % |
| 2 | `climatology_dow` | 2026-07-01 – 2026-07-31 | 26 | 6 | 17 % | 31 % | 50 % | 63 % |
| 2 | `seasonal_naive` | 2026-07-01 – 2026-07-31 | 26 | 6 | -5 % | 31 % | 17 % | 88 % |
| 2 | `moving_average_28d` | 2026-07-01 – 2026-07-31 | 26 | 6 | 19 % | 31 % | 67 % | 68 % |
| 2 | `baseline` | 2026-07-01 – 2026-07-31 | 26 | 6 | -1 % | 31 % | 0 % | 85 % |
| 2 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `climatology_dow` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `seasonal_naive` | 2026-08-01 – 2026-08-31 | 26 | 6 | -26 % | 33 % | 0 % | 102 % |
| 2 | `moving_average_28d` | 2026-08-01 – 2026-08-31 | 26 | 6 | -9 % | 33 % | 0 % | 121 % |
| 2 | `baseline` | 2026-08-01 – 2026-08-31 | 26 | 6 | 5 % | 33 % | 50 % | 74 % |
| 2 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 56 % |
| 2 | `climatology_dow` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 56 % |
| 2 | `seasonal_naive` | 2026-09-01 – 2026-09-30 | 26 | 6 | 11 % | 49 % | 33 % | 128 % |
| 2 | `moving_average_28d` | 2026-09-01 – 2026-09-30 | 26 | 6 | -25 % | 49 % | 17 % | 83 % |
| 2 | `baseline` | 2026-09-01 – 2026-09-30 | 26 | 6 | 8 % | 49 % | 17 % | 56 % |
| 2 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 26 | 6 | -10 % | 38 % | 33 % | 134 % |
| 2 | `climatology_dow` | 2026-10-01 – 2026-10-31 | 26 | 6 | -0 % | 38 % | 50 % | 73 % |
| 2 | `seasonal_naive` | 2026-10-01 – 2026-10-31 | 26 | 6 | -15 % | 38 % | 17 % | 200 % |
| 2 | `moving_average_28d` | 2026-10-01 – 2026-10-31 | 26 | 6 | -51 % | 38 % | 17 % | 194 % |
| 2 | `baseline` | 2026-10-01 – 2026-10-31 | 26 | 6 | -5 % | 38 % | 17 % | 70 % |
| 2 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `climatology_dow` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |
| 2 | `seasonal_naive` | 2026-11-01 – 2026-11-30 | 25 | 5 | -52 % | 51 % | 0 % | 174 % |
| 2 | `moving_average_28d` | 2026-11-01 – 2026-11-30 | 25 | 5 | -13 % | 51 % | 40 % | 44 % |
| 2 | `baseline` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |

## 5. Todennäköisyyksien kalibrointi

Jokainen ehdokaspäivä tuottaa yhden parin: mallin antama todennäköisyys ja se, kuuluiko päivä lopulta hiljaisimpiin. Hyvin kalibroidussa mallissa sarakkeet ovat lähellä toisiaan.

| Kohde | Sääntö | Väli | n | Ennustettu | Toteutunut |
| --- | --- | --- | ---: | ---: | ---: |
| Pekuri | `baseline` | 0.00-0.10 | 64 | 5 % | 11 % |
| Pekuri | `baseline` | 0.10-0.25 | 93 | 17 % | 16 % |
| Pekuri | `baseline` | 0.25-0.50 | 59 | 36 % | 34 % |
| Pekuri | `baseline` | 0.50-0.75 | 18 | 55 % | 44 % |
| Pekuri | `climatology_dow` | 0.00-0.10 | 54 | 4 % | 15 % |
| Pekuri | `climatology_dow` | 0.10-0.25 | 103 | 17 % | 15 % |
| Pekuri | `climatology_dow` | 0.25-0.50 | 66 | 38 % | 35 % |
| Pekuri | `climatology_dow` | 0.50-0.75 | 11 | 52 % | 36 % |
| Pekuri | `moving_average_28d` | 0.10-0.25 | 223 | 21 % | 20 % |
| Pekuri | `moving_average_28d` | 0.25-0.50 | 11 | 26 % | 46 % |
| Pekuri | `quiet_calendar` | 0.00-0.10 | 50 | 3 % | 14 % |
| Pekuri | `quiet_calendar` | 0.10-0.25 | 105 | 17 % | 14 % |
| Pekuri | `quiet_calendar` | 0.25-0.50 | 72 | 38 % | 36 % |
| Pekuri | `quiet_calendar` | 0.50-0.75 | 7 | 52 % | 29 % |
| Pekuri | `seasonal_naive` | 0.00-0.10 | 80 | 4 % | 14 % |
| Pekuri | `seasonal_naive` | 0.10-0.25 | 71 | 18 % | 20 % |
| Pekuri | `seasonal_naive` | 0.25-0.50 | 69 | 37 % | 23 % |
| Pekuri | `seasonal_naive` | 0.50-0.75 | 14 | 57 % | 64 % |
| Kaupungintalo | `baseline` | 0.00-0.10 | 7 | 9 % | 0 % |
| Kaupungintalo | `baseline` | 0.10-0.25 | 137 | 18 % | 24 % |
| Kaupungintalo | `baseline` | 0.25-0.50 | 54 | 33 % | 18 % |
| Kaupungintalo | `baseline` | 0.50-0.75 | 4 | 56 % | 50 % |
| Kaupungintalo | `climatology_dow` | 0.00-0.10 | 2 | 9 % | 0 % |
| Kaupungintalo | `climatology_dow` | 0.10-0.25 | 162 | 19 % | 20 % |
| Kaupungintalo | `climatology_dow` | 0.25-0.50 | 38 | 37 % | 34 % |
| Kaupungintalo | `moving_average_28d` | 0.10-0.25 | 192 | 22 % | 22 % |
| Kaupungintalo | `moving_average_28d` | 0.25-0.50 | 10 | 26 % | 20 % |
| Kaupungintalo | `quiet_calendar` | 0.00-0.10 | 3 | 9 % | 33 % |
| Kaupungintalo | `quiet_calendar` | 0.10-0.25 | 160 | 19 % | 19 % |
| Kaupungintalo | `quiet_calendar` | 0.25-0.50 | 38 | 37 % | 34 % |
| Kaupungintalo | `quiet_calendar` | 0.75-0.90 | 1 | 80 % | 0 % |
| Kaupungintalo | `seasonal_naive` | 0.00-0.10 | 55 | 6 % | 18 % |
| Kaupungintalo | `seasonal_naive` | 0.10-0.25 | 73 | 17 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.25-0.50 | 61 | 31 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.50-0.75 | 4 | 64 % | 25 % |
| Kaupungintalo | `seasonal_naive` | 0.75-0.90 | 4 | 88 % | 0 % |
| Kaupungintalo | `seasonal_naive` | 0.90-1.00 | 5 | 91 % | 20 % |

## 6. Mitä tämä ei todista

- **Ikkunoita on vähän.** Koko historia on yksi vuosi, ja kuukausi-ikkunoita mahtuu siihen kourallinen. Pienin havaittava hyöty on kussakin verdiktissä mukana juuri siksi.
- **Yksi kohde ei kerro toisesta.** Verdikti annetaan kohteittain, koska aukioloajat, pyhäpäiväkäytäntö ja kävijäprofiili eroavat.
- **Sääntövalinta on tehty samalla datalla.** Oletussääntö valittiin näiden samojen ikkunoiden perusteella, joten sen etu muihin sääntöihin nähden on yliarvio. Kohdekohtainen hyöty sen sijaan on mitattu opetusjakson ulkopuolelta.
- **Mittaus käyttää kahta jälkiviisautta.** Ehdokasjoukko on ne päivät jotka toteutuivat havaittuina, täysinä ja nollaa suurempina, ja `k` otetaan toteuman ehdokasmäärästä. Molemmat pätevät samalla tavalla sääntöön ja satunnaisvalintaan, mutta sääntöä ei siis rangaista suljetun päivän ehdottamisesta.
- **Menneisyys ei sisällä tapahtumakalenteria.** Jos kohteessa aletaan järjestää aktivointitapahtumia hiljaisina päivinä, ne muuttavat juuri niitä päiviä, joita malli ennustaa, ja mittaus on toistettava.
