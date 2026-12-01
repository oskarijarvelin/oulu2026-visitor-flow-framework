# Ennusteen arviointiraportti: 2026-04-01 – 2026-04-30

Ajon tunniste: `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-04-01–2026-04-30 (30 vrk), koulutus päättyy 2026-03-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 105,1 kävijän päivävirheen, päävertailukohta climatology_dow 96,2. Eroa ei havaittu: +8,9 kävijää päivässä (95 % väli -0,6…+35,5). Tämä otos (30 päivää) olisi erottanut vasta 31,2 kävijän eron, eli 32,4 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 13 346, toteuma 13 189, ero +1,2 %, 80 % väli 13 346–23 248. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 307,6 kävijän päivävirheen, päävertailukohta climatology_dow 96,2. Malli häviää vertailukohdalle tilastollisesti: ero +211,4 kävijää päivässä (95 % väli +130,2…+273,6). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 102,5 kävijän eron, eli 106,5 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 22 108, toteuma 13 189, ero +67,6 %, 80 % väli 14 188–22 108. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 80,0 kävijän päivävirheen, päävertailukohta climatology_dow 73,7. Malli häviää vertailukohdalle tilastollisesti: ero +6,3 kävijää päivässä (95 % väli +0,7…+14,6). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (29 päivää) olisi erottanut vasta 16,1 kävijän eron, eli 21,8 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 5 558, toteuma 3 764, ero +47,7 %, 80 % väli 3 034–5 558. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 85,6 kävijän päivävirheen, päävertailukohta climatology_dow 73,7. Eroa ei havaittu: +11,9 kävijää päivässä (95 % väli -3,4…+41,1). Tämä otos (29 päivää) olisi erottanut vasta 24,5 kävijän eron, eli 33,2 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 5 548, toteuma 3 764, ero +47,4 %, 80 % väli 2 438–5 548. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-03-31**
- Testijakso: **2026-04-01 – 2026-04-30** (30 vrk, horisontit 1–30)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 90 | 21 | 3 | 141,18 |
| 2 (Kaupungintalo) | 2026-01-01 | 89 | 8 | 3 | 126,86 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 13 346 | 13 189 | +157 | +1,2 % | 13 346 – 23 248 | ei | 8 946 – 31 552 |
| climatology_dow | 13 292 | 13 189 | +103 | +0,8 % | 13 292 – 28 944 | ei | 13 292 – 37 419 |
| moving_average_28d | 17 336 | 13 189 | +4 147 | +31,4 % | 17 336 – 20 813 | ei | 12 546 – 27 846 |
| prophet_xgb | 22 108 | 13 189 | +8 919 | +67,6 % | 14 188 – 22 108 | ei | 11 142 – 23 986 |
| seasonal_naive | 15 172 | 13 189 | +1 983 | +15,0 % | 15 172 – 19 406 | ei | 10 655 – 23 270 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** baseline (suhteellisten virheiden mediaani 1,33), climatology_dow (suhteellisten virheiden mediaani 1,86), prophet_xgb (suhteellisten virheiden mediaani 0,69). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 105,1 | 136,1 | 0,744 | +5,2 | 17,9 | 52,5 | 61,2 | 0,90 | 24,7 | 30 |
| baseline | 1-7 | 83,4 | 103,8 | 0,591 | -29,9 | 15,6 | 41,7 | 42,7 | 0,86 | 20,8 | 7 |
| baseline | 8-14 | 152,1 | 162,4 | 1,077 | +86,5 | 19,2 | 76,1 | 65,6 | 0,71 | 37,0 | 7 |
| baseline | 15-30 | 94,0 | 136,0 | 0,666 | -15,0 | 18,3 | 47,0 | 67,4 | 1,00 | 21,0 | 16 |
| climatology_dow | all | 96,2 | 122,7 | 0,681 | +3,4 | 49,5 | 48,1 | 80,8 | 0,33 | 22,3 | 30 |
| climatology_dow | 1-7 | 100,7 | 105,4 | 0,713 | -8,9 | 46,8 | 50,3 | 73,6 | 0,57 | 22,9 | 7 |
| climatology_dow | 8-14 | 100,5 | 124,1 | 0,712 | +58,0 | 73,5 | 50,3 | 92,9 | 0,14 | 24,3 | 7 |
| climatology_dow | 15-30 | 92,4 | 129,0 | 0,654 | -15,1 | 40,2 | 46,2 | 78,6 | 0,31 | 21,1 | 16 |
| moving_average_28d | all | 197,6 | 219,8 | 1,400 | +138,2 | 56,9 | 98,8 | 48,9 | 0,40 | 41,9 | 30 |
| moving_average_28d | 1-7 | 143,2 | 156,9 | 1,014 | +122,6 | 38,7 | 71,6 | 45,3 | 0,43 | 29,0 | 7 |
| moving_average_28d | 8-14 | 202,9 | 238,7 | 1,437 | +189,4 | 88,2 | 101,4 | 55,7 | 0,29 | 46,8 | 7 |
| moving_average_28d | 15-30 | 219,1 | 234,3 | 1,552 | +122,7 | 51,2 | 109,6 | 47,4 | 0,44 | 45,5 | 16 |
| prophet_xgb | all | 307,6 | 349,5 | 2,178 | +297,3 | 40,9 | 153,8 | 36,0 | 0,60 | 54,6 | 30 |
| prophet_xgb | 1-7 | 150,0 | 192,6 | 1,063 | +106,0 | 27,2 | 75,0 | 24,5 | 0,57 | 27,7 | 7 |
| prophet_xgb | 8-14 | 379,1 | 399,5 | 2,686 | +379,1 | 84,9 | 189,6 | 50,8 | 0,29 | 69,1 | 7 |
| prophet_xgb | 15-30 | 345,2 | 378,1 | 2,445 | +345,2 | 27,7 | 172,6 | 34,5 | 0,75 | 60,1 | 16 |
| seasonal_naive | all | 129,5 | 158,1 | 0,917 | +66,1 | 26,1 | 64,8 | 33,6 | 0,67 | 28,1 | 30 |
| seasonal_naive | 1-7 | 114,7 | 120,2 | 0,813 | +42,7 | 16,0 | 57,4 | 31,6 | 0,57 | 24,8 | 7 |
| seasonal_naive | 8-14 | 146,1 | 164,6 | 1,035 | +109,6 | 27,7 | 73,1 | 35,4 | 0,43 | 33,2 | 7 |
| seasonal_naive | 15-30 | 128,7 | 169,4 | 0,912 | +57,3 | 29,8 | 64,3 | 33,7 | 0,81 | 27,3 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 96,2). Vertailukohtien MAE: seasonal_naive 129,5, moving_average_28d 197,6, climatology_dow 96,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +8,9 | -0,6 … +35,5 | ei havaittavaa eroa vertailukohtaan | -0,092 | -0,370 … 0,006 | 31,2 | 32,4 % | 0,63 | 0,626 | 0,929 |
| prophet_xgb | +211,4 | +130,2 … +273,6 | huonompi kuin vertailukohta | -2,197 | -3,152 … -1,242 | 102,5 | 106,5 % | 3,82 | 0,006 | 0,025 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,90 (27/30) | 0,73 … 0,98 | kalibroitu | +5,2 | -27,4 … +50,1 | +1,2 % | ei systemaattista harhaa |
| prophet_xgb | 0,60 (18/30) | 0,41 … 0,77 | liian kapea | +297,3 | +210,9 … +369,3 | +67,6 % | yliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 112,8 | 105,1 | 111,3 | -1,5 | -1,3 % |
| prophet_xgb | 319,5 | 307,6 | 297,4 | -22,1 | -7,4 % |

`perfect` on yläraja: mihin malli pystyisi jos sää tiedettäisiin täydellisesti. `climatology` on alaraja: mihin se pystyy ilman sääennustetta. `operational` on realistisin arvio ja se olettaa hyvän sääennusteen. Sään tuoma parannus on `climatology`n MAE miinus `perfect`in MAE: **positiivinen luku tarkoittaa että sään tunteminen auttaa**, ja se on se osa mallin osumatarkkuudesta joka lepää sään tuntemisen varassa.

⚠ **Parannus on negatiivinen**, eli malli ennustaa tällä ikkunalla *paremmin* keskiarvosäällä kuin toteutuneella säällä. Se ei ole mittausvirhe vaan tulos: mallin oppima sääriippuvuus ei yleisty tähän jaksoon, vaan toteutunut sää vie ennustetta väärään suuntaan. Sääpiirteet sopivat siis koulutusjakson kohinaan enemmän kuin kävijöiden todelliseen sääkäyttäytymiseen.

| Sään tila | Toteutunutta säätä | Klimatologiaa |
| --- | --- | --- |
| perfect (toteutunut sää) | 30 | 0 |
| operational (toteutunut vrk 1-16, klimatologia 17+) | 16 | 14 |
| climatology (klimatologia koko jaksolta) | 0 | 30 |

### 9. Pahiten menneet päivät

**baseline**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-04-16 | torstai | 788 | 383 | -405 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-04-24 | perjantai | 683 | 428 | -255 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-04-10 | perjantai | 625 | 395 | -230 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-04-11 | lauantai | 556 | 747 | +191 | viikonloppu |
| 2026-04-12 | sunnuntai | 212 | 392 | +180 | viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-04-11 | lauantai | 556 | 1 139 | +583 | viikonloppu |
| 2026-04-30 | torstai | 364 | 929 | +565 | malli sai klimatologiasään (horisontti 30 vrk) |
| 2026-04-28 | tiistai | 284 | 838 | +554 | malli sai klimatologiasään (horisontti 28 vrk) |
| 2026-04-29 | keskiviikko | 254 | 794 | +540 | malli sai klimatologiasään (horisontti 29 vrk) |
| 2026-04-27 | maanantai | 206 | 723 | +517 | malli sai klimatologiasään (horisontti 27 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5 558 | 3 764 | +1 794 | +47,7 % | 3 034 – 5 558 | kyllä | 1 341 – 7 455 |
| climatology_dow | 5 201 | 3 764 | +1 437 | +38,2 % | 5 134 – 7 281 | ei | 2 451 – 11 929 |
| moving_average_28d | 5 608 | 3 764 | +1 844 | +49,0 % | 5 218 – 7 176 | ei | 1 145 – 11 796 |
| prophet_xgb | 5 548 | 3 764 | +1 784 | +47,4 % | 2 438 – 5 548 | kyllä | 1 095 – 7 259 |
| seasonal_naive | 7 275 | 3 764 | +3 511 | +93,3 % | 6 503 – 10 686 | ei | 3 088 – 17 544 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** baseline (suhteellisten virheiden mediaani 0,59), prophet_xgb (suhteellisten virheiden mediaani 0,44). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 80,0 | 99,3 | 0,630 | +61,9 | 12,1 | 40,0 | 16,4 | 0,79 | 61,2 ⚠ | 29 |
| baseline | 1-7 | 78,3 | 95,4 | 0,617 | +28,4 | 19,9 | 39,1 | 18,9 | 0,57 | 79,8 ⚠ | 7 |
| baseline | 8-14 | 53,5 | 63,6 | 0,421 | +38,4 | 9,4 | 26,7 | 8,4 | 0,86 | 32,0 | 7 |
| baseline | 15-30 | 93,1 | 113,7 | 0,734 | +88,5 | 9,8 | 46,6 | 18,9 | 0,87 | 66,2 | 15 |
| climatology_dow | all | 73,7 | 94,1 | 0,581 | +49,6 | 15,9 | 36,8 | 28,9 | 0,72 | 58,9 ⚠ | 29 |
| climatology_dow | 1-7 | 83,5 | 107,0 | 0,658 | +31,1 | 23,0 | 41,7 | 32,4 | 0,71 | 81,5 ⚠ | 7 |
| climatology_dow | 8-14 | 54,1 | 66,2 | 0,427 | +19,9 | 7,8 | 27,1 | 24,5 | 1,00 | 33,5 | 7 |
| climatology_dow | 15-30 | 78,2 | 98,7 | 0,617 | +72,0 | 16,4 | 39,1 | 29,3 | 0,60 | 60,3 | 15 |
| moving_average_28d | all | 85,5 | 103,6 | 0,674 | +63,6 | 14,8 | 42,7 | 27,7 | 0,86 | 65,5 ⚠ | 29 |
| moving_average_28d | 1-7 | 103,9 | 119,5 | 0,819 | +46,0 | 26,0 | 52,0 | 28,7 | 0,71 | 82,1 ⚠ | 7 |
| moving_average_28d | 8-14 | 67,5 | 86,8 | 0,532 | +34,8 | 13,2 | 33,7 | 21,0 | 1,00 | 45,8 | 7 |
| moving_average_28d | 15-30 | 85,3 | 102,8 | 0,672 | +85,3 | 10,4 | 42,6 | 30,4 | 0,87 | 67,0 | 15 |
| prophet_xgb | all | 85,6 | 107,7 | 0,675 | +61,5 | 13,7 | 42,8 | 20,5 | 0,62 | 73,3 ⚠ | 29 |
| prophet_xgb | 1-7 | 98,8 | 126,9 | 0,779 | +68,7 | 23,8 | 49,4 | 31,3 | 0,71 | 81,2 ⚠ | 7 |
| prophet_xgb | 8-14 | 92,6 | 107,4 | 0,730 | +92,6 | 10,9 | 46,3 | 9,3 | 1,00 | 55,7 | 7 |
| prophet_xgb | 15-30 | 76,2 | 97,7 | 0,600 | +43,6 | 10,2 | 38,1 | 20,6 | 0,40 | 77,7 | 15 |
| seasonal_naive | all | 131,1 | 161,4 | 1,034 | +121,1 | 23,4 | 65,6 | 47,7 | 0,66 | 75,6 ⚠ | 29 |
| seasonal_naive | 1-7 | 112,1 | 140,2 | 0,884 | +98,7 | 19,9 | 56,1 | 61,0 | 0,57 | 90,2 ⚠ | 7 |
| seasonal_naive | 8-14 | 105,0 | 127,8 | 0,828 | +87,6 | 7,7 | 52,5 | 46,4 | 1,00 | 45,9 | 7 |
| seasonal_naive | 15-30 | 152,2 | 183,2 | 1,200 | +147,1 | 32,3 | 76,1 | 42,1 | 0,53 | 82,8 | 15 |

⚠ sMAPE on merkitty epäluotettavaksi: testijaksolla on nollapäiviä (enimmillään 2 korissa). Nollapäivällä symmetrinen suhde saavuttaa kattonsa riippumatta siitä kuinka lähellä ennuste oli. sMAPEa ei käytetä verdiktin perustana.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 73,7). Vertailukohtien MAE: seasonal_naive 131,1, moving_average_28d 85,5, climatology_dow 73,7.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +6,3 | +0,7 … +14,6 | huonompi kuin vertailukohta | -0,086 | -0,240 … -0,008 | 16,1 | 21,8 % | 0,99 | 0,310 | 0,929 |
| prophet_xgb | +11,9 | -3,4 … +41,1 | ei havaittavaa eroa vertailukohtaan | -0,162 | -0,666 … 0,047 | 24,5 | 33,2 % | 0,88 | 0,459 | 0,929 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,79 (23/29) | 0,60 … 0,92 | kalibroitu | +61,9 | +39,4 … +90,7 | +47,7 % | yliarvioi systemaattisesti |
| prophet_xgb | 0,62 (18/29) | 0,42 … 0,79 | liian kapea | +61,5 | +18,7 … +107,5 | +47,4 % | yliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 80,3 | 80,0 | 77,3 | -3,0 | -3,9 % |
| prophet_xgb | 96,2 | 85,6 | 66,8 | -29,5 | -44,1 % |

`perfect` on yläraja: mihin malli pystyisi jos sää tiedettäisiin täydellisesti. `climatology` on alaraja: mihin se pystyy ilman sääennustetta. `operational` on realistisin arvio ja se olettaa hyvän sääennusteen. Sään tuoma parannus on `climatology`n MAE miinus `perfect`in MAE: **positiivinen luku tarkoittaa että sään tunteminen auttaa**, ja se on se osa mallin osumatarkkuudesta joka lepää sään tuntemisen varassa.

⚠ **Parannus on negatiivinen**, eli malli ennustaa tällä ikkunalla *paremmin* keskiarvosäällä kuin toteutuneella säällä. Se ei ole mittausvirhe vaan tulos: mallin oppima sääriippuvuus ei yleisty tähän jaksoon, vaan toteutunut sää vie ennustetta väärään suuntaan. Sääpiirteet sopivat siis koulutusjakson kohinaan enemmän kuin kävijöiden todelliseen sääkäyttäytymiseen.

| Sään tila | Toteutunutta säätä | Klimatologiaa |
| --- | --- | --- |
| perfect (toteutunut sää) | 30 | 0 |
| operational (toteutunut vrk 1-16, klimatologia 17+) | 16 | 14 |
| climatology (klimatologia koko jaksolta) | 0 | 30 |

### 9. Pahiten menneet päivät

**baseline**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-04-18 | lauantai | 5 | 241 | +236 | malli sai klimatologiasään (horisontti 18 vrk); viikonloppu |
| 2026-04-21 | tiistai | 51 | 234 | +183 | malli sai klimatologiasään (horisontti 21 vrk) |
| 2026-04-03 | perjantai | 0 | 182 | +182 | pyhäpäivä: Pitkäperjantai; toteuma 0, venue todennäköisesti kiinni |
| 2026-04-15 | keskiviikko | 53 | 229 | +176 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-04-30 | torstai | 100 | 236 | +136 | malli sai klimatologiasään (horisontti 30 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-04-03 | perjantai | 0 | 268 | +268 | pyhäpäivä: Pitkäperjantai; toteuma 0, venue todennäköisesti kiinni |
| 2026-04-18 | lauantai | 5 | 199 | +194 | malli sai klimatologiasään (horisontti 18 vrk); viikonloppu |
| 2026-04-15 | keskiviikko | 53 | 242 | +189 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-04-12 | sunnuntai | 85 | 245 | +160 | viikonloppu |
| 2026-04-10 | perjantai | 142 | 302 | +160 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## 8. Rajoitteet

- **Otoskoko.** Yksi ikkuna on 30 päivää yhdestä origosta. Ne eivät ole 30 riippumatonta havaintoa: kaikki jakavat saman koulutusjoukon ja saman kuukauden sään.
- **Yhden ikkunan verdikti on kuvaileva, ei todistava.** Varsinainen näyttö syntyy usean ikkunan koosteesta (`--sweep monthly` tai `--sweep rolling`).
- **"Ei havaittavaa eroa" ei tarkoita samanveroisuutta.** Lue MDE kohdasta 5 ennen kuin teet siitä johtopäätöksen.
- **sMAPEa ei käytetä verdiktin perustana**, koska nollapäivät rikkovat sen.
- **Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta.** Vuosikausivaihtelua ei voi oppia, joten vertailu toiseen vuoteen ei ole mahdollinen.
- **Lippudataa ei käytetä piirteenä**, koska sitä ei ole tulevaisuudelle.
- **Venue 1: koulutusikkunan alussa on 21 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
- **Venue 2: koulutusikkunan alussa on 7 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
- **Venue 2: testijaksolta puuttuu 1 päivää**, joilta ei ole havaintoa.
