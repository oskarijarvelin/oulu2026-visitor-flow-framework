# Ennusteen arviointiraportti: 2026-11-01 – 2026-11-30

Ajon tunniste: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-11-01–2026-11-30 (30 vrk), koulutus päättyy 2026-10-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 257,2 kävijän päivävirheen, päävertailukohta climatology_dow 301,9. Eroa ei havaittu: -44,7 kävijää päivässä (95 % väli -122,5…+19,6). Tämä otos (21 päivää) olisi erottanut vasta 57,0 kävijän eron, eli 18,9 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 11 140, toteuma 14 172, ero -21,4 %, 80 % väli 8 314–13 294. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 251,3 kävijän päivävirheen, päävertailukohta climatology_dow 301,9. Eroa ei havaittu: -50,5 kävijää päivässä (95 % väli -111,0…+1,3). Tämä otos (21 päivää) olisi erottanut vasta 49,5 kävijän eron, eli 16,4 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 10 815, toteuma 14 172, ero -23,7 %, 80 % väli 7 021–12 080. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 88,7 kävijän päivävirheen, päävertailukohta climatology_dow 78,2. Malli häviää vertailukohdalle tilastollisesti: ero +10,4 kävijää päivässä (95 % väli +3,0…+24,6). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 16,4 kävijän eron, eli 21,0 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 3 882, toteuma 5 925, ero -34,5 %, 80 % väli 3 405–4 696. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 103,5 kävijän päivävirheen, päävertailukohta climatology_dow 78,2. Malli häviää vertailukohdalle tilastollisesti: ero +25,3 kävijää päivässä (95 % väli +5,0…+54,7). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 25,2 kävijän eron, eli 32,2 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 3 077, toteuma 5 925, ero -48,1 %, 80 % väli 2 928–6 271. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-10-31**
- Testijakso: **2026-11-01 – 2026-11-30** (30 vrk, horisontit 1–30)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 304 | 21 | 12 | 172,73 |
| 2 (Kaupungintalo) | 2026-01-01 | 301 | 13 | 12 | 87,82 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 11 140 | 14 172 | -3 032 | -21,4 % | 8 314 – 13 294 | ei | 5 716 – 15 784 |
| climatology_dow | 9 285 | 14 172 | -4 887 | -34,5 % | 7 569 – 11 150 | ei | 5 373 – 13 772 |
| moving_average_28d | 8 157 | 14 172 | -6 015 | -42,4 % | 6 253 – 9 828 | ei | 4 260 – 12 937 |
| prophet_xgb | 10 815 | 14 172 | -3 357 | -23,7 % | 7 021 – 12 080 | ei | 4 968 – 14 368 |
| seasonal_naive | 7 791 | 14 172 | -6 381 | -45,0 % | 6 285 – 11 024 | ei | 3 582 – 14 341 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** prophet_xgb (suhteellisten virheiden mediaani 0,72). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 257,2 | 374,3 | 1,489 | -144,4 | 52,7 | 128,6 | 95,7 | 0,57 | 42,1 | 21 |
| baseline | 1-7 | 168,3 | 214,5 | 0,975 | +168,3 | 79,6 | 84,2 | 40,7 | 0,50 | 88,8 | 2 |
| baseline | 8-14 | 610,8 | 782,3 | 3,536 | -528,8 | 85,0 | 305,4 | 333,4 | 0,33 | 55,0 | 3 |
| baseline | 15-30 | 202,0 | 251,7 | 1,169 | -111,4 | 43,3 | 101,0 | 58,0 | 0,62 | 33,8 | 16 |
| climatology_dow | all | 301,9 | 432,8 | 1,748 | -232,7 | 54,5 | 150,9 | 139,5 | 0,43 | 50,1 | 21 |
| climatology_dow | 1-7 | 201,1 | 253,2 | 1,164 | +201,1 | 94,7 | 100,5 | 43,1 | 0,50 | 92,8 | 2 |
| climatology_dow | 8-14 | 681,4 | 875,5 | 3,945 | -681,4 | 89,5 | 340,7 | 418,1 | 0,33 | 65,2 | 3 |
| climatology_dow | 15-30 | 243,3 | 306,9 | 1,409 | -202,8 | 42,9 | 121,7 | 99,3 | 0,44 | 42,0 | 16 |
| moving_average_28d | all | 351,9 | 501,8 | 2,037 | -286,4 | 56,2 | 176,0 | 171,1 | 0,38 | 59,0 | 21 |
| moving_average_28d | 1-7 | 231,9 | 263,7 | 1,343 | +231,9 | 85,1 | 116,0 | 46,2 | 0,50 | 101,1 | 2 |
| moving_average_28d | 8-14 | 811,9 | 1 021,5 | 4,701 | -811,9 | 100,5 | 406,0 | 533,7 | 0,33 | 86,2 | 3 |
| moving_average_28d | 15-30 | 280,7 | 355,1 | 1,625 | -252,7 | 44,3 | 140,3 | 118,7 | 0,38 | 48,7 | 16 |
| prophet_xgb | all | 251,3 | 371,6 | 1,455 | -159,9 | 52,7 | 125,7 | 108,7 | 0,43 | 41,9 | 21 |
| prophet_xgb | 1-7 | 149,8 | 191,1 | 0,867 | +118,7 | 67,3 | 74,9 | 31,8 | 0,50 | 87,1 | 2 |
| prophet_xgb | 8-14 | 600,3 | 792,6 | 3,475 | -569,5 | 89,9 | 300,1 | 369,4 | 0,33 | 53,0 | 3 |
| prophet_xgb | 15-30 | 198,6 | 242,6 | 1,150 | -117,9 | 43,9 | 99,3 | 69,4 | 0,44 | 34,2 | 16 |
| seasonal_naive | all | 359,5 | 506,6 | 2,081 | -303,9 | 54,6 | 179,7 | 158,3 | 0,52 | 63,9 | 21 |
| seasonal_naive | 1-7 | 195,5 | 196,0 | 1,132 | +195,5 | 42,0 | 97,8 | 47,3 | 0,50 | 101,5 | 2 |
| seasonal_naive | 8-14 | 799,3 | 1 029,7 | 4,628 | -799,3 | 101,8 | 399,7 | 555,7 | 0,33 | 84,2 | 3 |
| seasonal_naive | 15-30 | 297,5 | 365,1 | 1,722 | -273,4 | 47,3 | 148,8 | 97,6 | 0,56 | 55,3 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 301,9). Vertailukohtien MAE: seasonal_naive 359,5, moving_average_28d 351,9, climatology_dow 301,9.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -44,7 | -122,5 … +19,6 | ei havaittavaa eroa vertailukohtaan | 0,148 | -0,120 … 0,292 | 57,0 | 18,9 % | -1,00 | 0,358 | 0,684 |
| prophet_xgb | -50,5 | -111,0 … +1,3 | ei havaittavaa eroa vertailukohtaan | 0,167 | -0,008 … 0,264 | 49,5 | 16,4 % | -1,39 | 0,261 | 0,684 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,57 (12/21) | 0,34 … 0,78 | liian kapea | -144,4 | -361,0 … +14,9 | -21,4 % | ei systemaattista harhaa |
| prophet_xgb | 0,43 (9/21) | 0,22 … 0,66 | liian kapea | -159,9 | -379,5 … +13,2 | -23,7 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 260,1 | 257,2 | 257,6 | -2,6 | -1,0 % |
| prophet_xgb | 259,6 | 251,3 | 254,1 | -5,5 | -2,2 % |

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
| 2026-11-14 | lauantai | 2 027 | 748 | -1 279 | viikonloppu |
| 2026-11-15 | sunnuntai | 994 | 446 | -548 | viikonloppu |
| 2026-11-21 | lauantai | 1 170 | 705 | -465 | malli sai klimatologiasään (horisontti 21 vrk); viikonloppu |
| 2026-11-13 | perjantai | 1 040 | 609 | -431 | runsas sade 10,9 mm |
| 2026-11-24 | tiistai | 195 | 575 | +380 | malli sai klimatologiasään (horisontti 24 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | lauantai | 2 027 | 735 | -1 292 | viikonloppu |
| 2026-11-15 | sunnuntai | 994 | 454 | -540 | viikonloppu |
| 2026-11-13 | perjantai | 1 040 | 577 | -463 | runsas sade 10,9 mm |
| 2026-11-21 | lauantai | 1 170 | 770 | -400 | malli sai klimatologiasään (horisontti 21 vrk); viikonloppu |
| 2026-11-24 | tiistai | 195 | 550 | +355 | malli sai klimatologiasään (horisontti 24 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 3 882 | 5 925 | -2 043 | -34,5 % | 3 405 – 4 696 | ei | 2 028 – 6 964 |
| climatology_dow | 4 708 | 5 925 | -1 217 | -20,5 % | 3 878 – 4 942 | ei | 2 332 – 7 157 |
| moving_average_28d | 3 495 | 5 925 | -2 430 | -41,0 % | 2 789 – 3 665 | ei | 402 – 5 629 |
| prophet_xgb | 3 077 | 5 925 | -2 848 | -48,1 % | 2 928 – 6 271 | kyllä | 1 618 – 6 601 |
| seasonal_naive | 2 471 | 5 925 | -3 454 | -58,3 % | 2 180 – 4 134 | ei | 1 185 – 4 698 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 88,7 | 146,4 | 1,009 | -68,1 | 13,3 | 44,3 | 36,3 | 0,67 | 45,5 | 30 |
| baseline | 1-7 | 80,1 | 114,5 | 0,912 | -56,8 | 12,1 | 40,0 | 29,0 | 0,71 | 43,1 | 7 |
| baseline | 8-14 | 71,1 | 91,2 | 0,810 | -28,7 | 10,2 | 35,6 | 15,2 | 0,57 | 48,0 | 7 |
| baseline | 15-30 | 100,1 | 175,5 | 1,140 | -90,3 | 15,2 | 50,0 | 48,6 | 0,69 | 45,4 | 16 |
| climatology_dow | all | 78,2 | 127,4 | 0,891 | -40,6 | 12,1 | 39,1 | 30,1 | 0,73 | 40,8 | 30 |
| climatology_dow | 1-7 | 78,4 | 96,5 | 0,893 | -23,9 | 10,6 | 39,2 | 19,5 | 0,57 | 45,6 | 7 |
| climatology_dow | 8-14 | 62,7 | 80,1 | 0,714 | -7,3 | 8,9 | 31,4 | 15,1 | 0,86 | 41,8 | 7 |
| climatology_dow | 15-30 | 84,9 | 153,5 | 0,967 | -62,4 | 14,2 | 42,4 | 41,2 | 0,75 | 38,3 | 16 |
| moving_average_28d | all | 118,9 | 169,6 | 1,354 | -81,0 | 18,7 | 59,5 | 60,2 | 0,47 | 70,4 | 30 |
| moving_average_28d | 1-7 | 104,6 | 137,0 | 1,191 | -69,6 | 17,5 | 52,3 | 45,5 | 0,57 | 61,5 | 7 |
| moving_average_28d | 8-14 | 95,8 | 122,0 | 1,091 | -53,1 | 15,9 | 47,9 | 38,9 | 0,43 | 67,5 | 7 |
| moving_average_28d | 15-30 | 135,2 | 198,0 | 1,540 | -98,2 | 20,5 | 67,6 | 75,9 | 0,44 | 75,6 | 16 |
| prophet_xgb | all | 103,5 | 159,7 | 1,178 | -94,9 | 14,4 | 51,7 | 37,8 | 0,53 | 76,6 | 30 |
| prophet_xgb | 1-7 | 76,0 | 113,7 | 0,865 | -60,7 | 13,4 | 38,0 | 33,3 | 0,57 | 60,1 | 7 |
| prophet_xgb | 8-14 | 71,2 | 104,1 | 0,811 | -49,9 | 11,4 | 35,6 | 28,0 | 0,57 | 47,4 | 7 |
| prophet_xgb | 15-30 | 129,6 | 193,4 | 1,476 | -129,6 | 16,2 | 64,8 | 44,0 | 0,50 | 96,6 | 16 |
| seasonal_naive | all | 120,4 | 191,7 | 1,371 | -115,1 | 15,8 | 60,2 | 77,2 | 0,53 | 71,1 | 30 |
| seasonal_naive | 1-7 | 112,7 | 165,4 | 1,283 | -101,9 | 14,0 | 56,4 | 74,2 | 0,43 | 73,3 | 7 |
| seasonal_naive | 8-14 | 90,4 | 144,2 | 1,030 | -85,3 | 12,8 | 45,2 | 54,7 | 0,71 | 57,1 | 7 |
| seasonal_naive | 15-30 | 136,9 | 218,8 | 1,559 | -134,0 | 17,9 | 68,4 | 88,4 | 0,50 | 76,2 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 78,2). Vertailukohtien MAE: seasonal_naive 120,4, moving_average_28d 118,9, climatology_dow 78,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +10,4 | +3,0 … +24,6 | huonompi kuin vertailukohta | -0,134 | -0,273 … -0,042 | 16,4 | 21,0 % | 1,47 | 0,184 | 0,684 |
| prophet_xgb | +25,3 | +5,0 … +54,7 | huonompi kuin vertailukohta | -0,323 | -0,628 … -0,069 | 25,2 | 32,2 % | 1,74 | 0,171 | 0,684 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,67 (20/30) | 0,47 … 0,83 | kalibroitu | -68,1 | -127,0 … -33,4 | -34,5 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,53 (16/30) | 0,34 … 0,72 | liian kapea | -94,9 | -159,5 … -52,8 | -48,1 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 85,7 | 88,7 | 88,4 | +2,7 | 3,0 % |
| prophet_xgb | 101,9 | 103,5 | 110,7 | +8,8 | 8,0 % |

`perfect` on yläraja: mihin malli pystyisi jos sää tiedettäisiin täydellisesti. `climatology` on alaraja: mihin se pystyy ilman sääennustetta. `operational` on realistisin arvio ja se olettaa hyvän sääennusteen. Sään tuoma parannus on `climatology`n MAE miinus `perfect`in MAE: **positiivinen luku tarkoittaa että sään tunteminen auttaa**, ja se on se osa mallin osumatarkkuudesta joka lepää sään tuntemisen varassa.

| Sään tila | Toteutunutta säätä | Klimatologiaa |
| --- | --- | --- |
| perfect (toteutunut sää) | 30 | 0 |
| operational (toteutunut vrk 1-16, klimatologia 17+) | 16 | 14 |
| climatology (klimatologia koko jaksolta) | 0 | 30 |

### 9. Pahiten menneet päivät

**baseline**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | torstai | 713 | 145 | -568 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 148 | -269 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-24 | tiistai | 384 | 156 | -228 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-04 | keskiviikko | 363 | 143 | -220 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-03 | tiistai | 344 | 156 | -188 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | torstai | 713 | 135 | -578 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 100 | -317 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-24 | tiistai | 384 | 130 | -254 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-04 | keskiviikko | 363 | 142 | -221 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-03 | tiistai | 344 | 151 | -193 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## 8. Rajoitteet

- **Otoskoko.** Yksi ikkuna on 30 päivää yhdestä origosta. Ne eivät ole 30 riippumatonta havaintoa: kaikki jakavat saman koulutusjoukon ja saman kuukauden sään.
- **Yhden ikkunan verdikti on kuvaileva, ei todistava.** Varsinainen näyttö syntyy usean ikkunan koosteesta (`--sweep monthly` tai `--sweep rolling`).
- **"Ei havaittavaa eroa" ei tarkoita samanveroisuutta.** Lue MDE kohdasta 5 ennen kuin teet siitä johtopäätöksen.
- **sMAPEa ei käytetä verdiktin perustana**, koska nollapäivät rikkovat sen.
- **Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta.** Vuosikausivaihtelua ei voi oppia, joten vertailu toiseen vuoteen ei ole mahdollinen.
- **Lippudataa ei käytetä piirteenä**, koska sitä ei ole tulevaisuudelle.
- **Venue 1: koulutusikkunan alussa on 21 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
- **Venue 1: testijaksolta puuttuu 9 päivää**, joilta ei ole havaintoa.
- **Venue 2: koulutusikkunan alussa on 7 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
