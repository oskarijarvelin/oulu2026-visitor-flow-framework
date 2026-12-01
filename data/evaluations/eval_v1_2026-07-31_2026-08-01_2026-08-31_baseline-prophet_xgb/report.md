# Ennusteen arviointiraportti: 2026-08-01 – 2026-08-31

Ajon tunniste: `eval_v1_2026-07-31_2026-08-01_2026-08-31_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-08-01–2026-08-31 (31 vrk), koulutus päättyy 2026-07-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 249,4 kävijän päivävirheen, päävertailukohta climatology_dow 128,0. Malli häviää vertailukohdalle tilastollisesti: ero +121,4 kävijää päivässä (95 % väli +52,9…+172,4). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 62,7 kävijän eron, eli 49,0 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 19 715, toteuma 13 514, ero +45,9 %, 80 % väli 18 467–27 349. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 349,0 kävijän päivävirheen, päävertailukohta climatology_dow 128,0. Malli häviää vertailukohdalle tilastollisesti: ero +221,0 kävijää päivässä (95 % väli +101,1…+305,4). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 92,3 kävijän eron, eli 72,1 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 23 429, toteuma 13 514, ero +73,4 %, 80 % väli 22 109–31 345. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 41,3 kävijän päivävirheen, päävertailukohta climatology_dow 37,4. Malli häviää vertailukohdalle tilastollisesti: ero +3,9 kävijää päivässä (95 % väli +0,6…+9,8). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 8,0 kävijän eron, eli 21,5 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 5 092, toteuma 4 866, ero +4,6 %, 80 % väli 5 092–10 308. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 52,1 kävijän päivävirheen, päävertailukohta climatology_dow 37,4. Malli häviää vertailukohdalle tilastollisesti: ero +14,7 kävijää päivässä (95 % väli +0,4…+24,8). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 18,2 kävijän eron, eli 48,8 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 4 748, toteuma 4 866, ero -2,4 %, 80 % väli 4 582–9 852. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-07-31**
- Testijakso: **2026-08-01 – 2026-08-31** (31 vrk, horisontit 1–31)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 212 | 21 | 12 | 163,08 |
| 2 (Kaupungintalo) | 2026-01-01 | 209 | 13 | 12 | 98,33 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 19 715 | 13 514 | +6 201 | +45,9 % | 18 467 – 27 349 | ei | 11 677 – 37 904 |
| climatology_dow | 14 172 | 13 514 | +658 | +4,9 % | 13 066 – 16 902 | kyllä | 8 597 – 25 386 |
| moving_average_28d | 17 464 | 13 514 | +3 950 | +29,2 % | 15 214 – 20 615 | ei | 9 748 – 28 923 |
| prophet_xgb | 23 429 | 13 514 | +9 915 | +73,4 % | 22 109 – 31 345 | ei | 13 052 – 44 558 |
| seasonal_naive | 18 747 | 13 514 | +5 233 | +38,7 % | 18 747 – 26 305 | ei | 9 632 – 38 311 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 249,4 | 269,4 | 1,530 | +200,0 | 38,3 | 124,7 | 78,7 | 0,55 | 48,6 | 31 |
| baseline | 1-7 | 214,8 | 234,9 | 1,317 | +214,8 | 14,0 | 107,4 | 55,0 | 0,86 | 39,7 | 7 |
| baseline | 8-14 | 200,1 | 222,7 | 1,227 | +29,5 | 27,9 | 100,0 | 46,6 | 0,86 | 34,7 | 7 |
| baseline | 15-30 | 284,0 | 298,6 | 1,742 | +264,2 | 52,7 | 142,0 | 101,6 | 0,29 | 58,0 | 17 |
| climatology_dow | all | 128,0 | 180,4 | 0,785 | +21,2 | 20,7 | 64,0 | 50,1 | 0,84 | 27,2 | 31 |
| climatology_dow | 1-7 | 82,8 | 95,4 | 0,508 | +24,4 | 15,0 | 41,4 | 40,2 | 1,00 | 17,6 | 7 |
| climatology_dow | 8-14 | 178,0 | 276,9 | 1,091 | -125,8 | 30,4 | 89,0 | 72,9 | 0,71 | 29,6 | 7 |
| climatology_dow | 15-30 | 126,0 | 155,0 | 0,773 | +80,5 | 19,1 | 63,0 | 44,7 | 0,82 | 30,1 | 17 |
| moving_average_28d | all | 200,8 | 225,6 | 1,231 | +127,4 | 23,0 | 100,4 | 55,7 | 0,74 | 41,7 | 31 |
| moving_average_28d | 1-7 | 131,1 | 145,7 | 0,804 | +131,1 | 12,6 | 65,5 | 47,0 | 1,00 | 27,3 | 7 |
| moving_average_28d | 8-14 | 219,8 | 264,4 | 1,348 | -19,1 | 34,0 | 109,9 | 58,1 | 0,71 | 38,2 | 7 |
| moving_average_28d | 15-30 | 221,7 | 235,1 | 1,360 | +186,2 | 22,7 | 110,9 | 58,3 | 0,65 | 49,0 | 17 |
| prophet_xgb | all | 349,0 | 381,3 | 2,140 | +319,8 | 60,6 | 174,5 | 100,1 | 0,42 | 60,7 | 31 |
| prophet_xgb | 1-7 | 285,1 | 306,1 | 1,748 | +285,1 | 19,8 | 142,6 | 71,8 | 0,57 | 48,7 | 7 |
| prophet_xgb | 8-14 | 260,6 | 270,7 | 1,598 | +131,3 | 24,4 | 130,3 | 71,0 | 0,86 | 43,0 | 7 |
| prophet_xgb | 15-30 | 411,8 | 443,2 | 2,525 | +411,8 | 92,3 | 205,9 | 123,8 | 0,18 | 73,0 | 17 |
| seasonal_naive | all | 218,6 | 271,8 | 1,341 | +168,8 | 29,9 | 109,3 | 80,0 | 0,77 | 42,0 | 31 |
| seasonal_naive | 1-7 | 196,4 | 227,6 | 1,205 | +163,9 | 11,7 | 98,2 | 80,2 | 1,00 | 36,4 | 7 |
| seasonal_naive | 8-14 | 170,3 | 242,1 | 1,044 | +13,7 | 30,9 | 85,1 | 67,2 | 1,00 | 28,6 | 7 |
| seasonal_naive | 15-30 | 247,6 | 298,8 | 1,519 | +234,7 | 37,0 | 123,8 | 85,2 | 0,59 | 49,9 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 128,0). Vertailukohtien MAE: seasonal_naive 218,6, moving_average_28d 200,8, climatology_dow 128,0.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +121,4 | +52,9 … +172,4 | huonompi kuin vertailukohta | -0,949 | -1,520 … -0,333 | 62,7 | 49,0 % | 3,57 | 0,034 | 0,112 |
| prophet_xgb | +221,0 | +101,1 … +305,4 | huonompi kuin vertailukohta | -1,727 | -2,664 … -0,646 | 92,3 | 72,1 % | 3,74 | 0,028 | 0,112 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,55 (17/31) | 0,36 … 0,73 | liian kapea | +200,0 | +71,9 … +294,3 | +45,9 % | yliarvioi systemaattisesti |
| prophet_xgb | 0,42 (13/31) | 0,25 … 0,61 | liian kapea | +319,8 | +173,5 … +428,7 | +73,4 % | yliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 224,0 | 249,4 | 244,3 | +20,3 | 8,3 % |
| prophet_xgb | 318,1 | 349,0 | 340,7 | +22,7 | 6,6 % |

`perfect` on yläraja: mihin malli pystyisi jos sää tiedettäisiin täydellisesti. `climatology` on alaraja: mihin se pystyy ilman sääennustetta. `operational` on realistisin arvio ja se olettaa hyvän sääennusteen. Sään tuoma parannus on `climatology`n MAE miinus `perfect`in MAE: **positiivinen luku tarkoittaa että sään tunteminen auttaa**, ja se on se osa mallin osumatarkkuudesta joka lepää sään tuntemisen varassa.

| Sään tila | Toteutunutta säätä | Klimatologiaa |
| --- | --- | --- |
| perfect (toteutunut sää) | 31 | 0 |
| operational (toteutunut vrk 1-16, klimatologia 17+) | 16 | 15 |
| climatology (klimatologia koko jaksolta) | 0 | 31 |

### 9. Pahiten menneet päivät

**baseline**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-22 | lauantai | 287 | 743 | +456 | malli sai klimatologiasään (horisontti 22 vrk); viikonloppu |
| 2026-08-14 | perjantai | 1 084 | 672 | -412 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-08-04 | tiistai | 397 | 793 | +396 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-08-31 | maanantai | 263 | 644 | +381 | malli sai klimatologiasään (horisontti 31 vrk) |
| 2026-08-21 | perjantai | 268 | 641 | +373 | malli sai klimatologiasään (horisontti 21 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-22 | lauantai | 287 | 1 078 | +791 | malli sai klimatologiasään (horisontti 22 vrk); viikonloppu |
| 2026-08-31 | maanantai | 263 | 833 | +570 | malli sai klimatologiasään (horisontti 31 vrk) |
| 2026-08-29 | lauantai | 450 | 1 016 | +566 | malli sai klimatologiasään (horisontti 29 vrk); viikonloppu |
| 2026-08-24 | maanantai | 313 | 830 | +517 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-08-04 | tiistai | 397 | 863 | +466 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5 092 | 4 866 | +226 | +4,6 % | 5 092 – 10 308 | ei | 2 155 – 16 879 |
| climatology_dow | 5 091 | 4 866 | +225 | +4,6 % | 4 307 – 5 684 | kyllä | 2 262 – 7 959 |
| moving_average_28d | 6 586 | 4 866 | +1 720 | +35,3 % | 5 946 – 8 404 | ei | 896 – 12 967 |
| prophet_xgb | 4 748 | 4 866 | -118 | -2,4 % | 4 582 – 9 852 | kyllä | 1 872 – 11 404 |
| seasonal_naive | 6 738 | 4 866 | +1 872 | +38,5 % | 6 475 – 19 007 | ei | 2 911 – 14 059 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** baseline (suhteellisten virheiden mediaani 1,25). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 41,3 | 60,5 | 0,420 | +7,3 | 10,9 | 20,7 | 38,9 | 0,94 | 31,5 | 31 |
| baseline | 1-7 | 23,9 | 29,6 | 0,243 | +3,6 | 9,9 | 12,0 | 20,2 | 1,00 | 19,7 | 7 |
| baseline | 8-14 | 34,2 | 41,9 | 0,348 | -3,2 | 10,5 | 17,1 | 38,4 | 0,86 | 30,7 | 7 |
| baseline | 15-30 | 51,4 | 74,7 | 0,523 | +13,1 | 11,4 | 25,7 | 46,8 | 0,94 | 36,6 | 17 |
| climatology_dow | all | 37,4 | 59,6 | 0,380 | +7,3 | 10,8 | 18,7 | 12,5 | 0,81 | 27,8 | 31 |
| climatology_dow | 1-7 | 17,5 | 20,1 | 0,178 | +4,3 | 9,7 | 8,7 | 8,9 | 1,00 | 9,9 | 7 |
| climatology_dow | 8-14 | 25,3 | 38,7 | 0,257 | -7,1 | 9,9 | 12,7 | 9,3 | 0,86 | 19,6 | 7 |
| climatology_dow | 15-30 | 50,6 | 75,5 | 0,514 | +14,4 | 11,6 | 25,3 | 15,4 | 0,71 | 38,6 | 17 |
| moving_average_28d | all | 80,2 | 101,4 | 0,815 | +55,5 | 14,7 | 40,1 | 26,1 | 0,84 | 53,3 | 31 |
| moving_average_28d | 1-7 | 58,2 | 80,7 | 0,592 | +48,0 | 14,4 | 29,1 | 23,7 | 0,86 | 39,0 | 7 |
| moving_average_28d | 8-14 | 60,6 | 79,6 | 0,616 | +36,6 | 14,7 | 30,3 | 23,6 | 1,00 | 37,4 | 7 |
| moving_average_28d | 15-30 | 97,3 | 116,0 | 0,989 | +66,3 | 14,7 | 48,6 | 28,2 | 0,76 | 65,7 | 17 |
| prophet_xgb | all | 52,1 | 73,3 | 0,530 | -3,8 | 12,1 | 26,0 | 21,1 | 0,87 | 42,2 | 31 |
| prophet_xgb | 1-7 | 34,9 | 37,9 | 0,355 | +1,2 | 11,0 | 17,4 | 12,3 | 1,00 | 29,8 | 7 |
| prophet_xgb | 8-14 | 38,0 | 54,6 | 0,387 | -7,5 | 12,0 | 19,0 | 30,7 | 0,86 | 27,9 | 7 |
| prophet_xgb | 15-30 | 65,0 | 89,3 | 0,661 | -4,3 | 12,5 | 32,5 | 20,7 | 0,82 | 53,2 | 17 |
| seasonal_naive | all | 82,7 | 101,9 | 0,841 | +60,4 | 9,6 | 41,4 | 30,3 | 0,90 | 47,1 | 31 |
| seasonal_naive | 1-7 | 59,4 | 72,9 | 0,604 | +56,9 | 9,5 | 29,7 | 32,9 | 1,00 | 32,2 | 7 |
| seasonal_naive | 8-14 | 76,9 | 93,9 | 0,782 | +45,4 | 7,3 | 38,4 | 26,4 | 0,86 | 46,3 | 7 |
| seasonal_naive | 15-30 | 94,7 | 114,6 | 0,963 | +68,0 | 10,6 | 47,4 | 30,8 | 0,88 | 53,6 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 37,4). Vertailukohtien MAE: seasonal_naive 82,7, moving_average_28d 80,2, climatology_dow 37,4.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +3,9 | +0,6 … +9,8 | huonompi kuin vertailukohta | -0,105 | -0,351 … -0,012 | 8,0 | 21,5 % | 1,28 | 0,227 | 0,227 |
| prophet_xgb | +14,7 | +0,4 … +24,8 | huonompi kuin vertailukohta | -0,394 | -0,659 … -0,010 | 18,2 | 48,8 % | 1,96 | 0,076 | 0,153 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,94 (29/31) | 0,79 … 0,99 | kalibroitu | +7,3 | -10,9 … +29,8 | +4,6 % | ei systemaattista harhaa |
| prophet_xgb | 0,87 (27/31) | 0,70 … 0,96 | kalibroitu | -3,8 | -18,0 … +20,3 | -2,4 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 45,7 | 41,3 | 42,4 | -3,3 | -7,8 % |
| prophet_xgb | 55,9 | 52,1 | 46,2 | -9,6 | -20,8 % |

`perfect` on yläraja: mihin malli pystyisi jos sää tiedettäisiin täydellisesti. `climatology` on alaraja: mihin se pystyy ilman sääennustetta. `operational` on realistisin arvio ja se olettaa hyvän sääennusteen. Sään tuoma parannus on `climatology`n MAE miinus `perfect`in MAE: **positiivinen luku tarkoittaa että sään tunteminen auttaa**, ja se on se osa mallin osumatarkkuudesta joka lepää sään tuntemisen varassa.

⚠ **Parannus on negatiivinen**, eli malli ennustaa tällä ikkunalla *paremmin* keskiarvosäällä kuin toteutuneella säällä. Se ei ole mittausvirhe vaan tulos: mallin oppima sääriippuvuus ei yleisty tähän jaksoon, vaan toteutunut sää vie ennustetta väärään suuntaan. Sääpiirteet sopivat siis koulutusjakson kohinaan enemmän kuin kävijöiden todelliseen sääkäyttäytymiseen.

| Sään tila | Toteutunutta säätä | Klimatologiaa |
| --- | --- | --- |
| perfect (toteutunut sää) | 31 | 0 |
| operational (toteutunut vrk 1-16, klimatologia 17+) | 16 | 15 |
| climatology (klimatologia koko jaksolta) | 0 | 31 |

### 9. Pahiten menneet päivät

**baseline**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-26 | keskiviikko | 21 | 194 | +173 | malli sai klimatologiasään (horisontti 26 vrk) |
| 2026-08-15 | lauantai | 371 | 220 | -151 | runsas sade 8,7 mm; viikonloppu |
| 2026-08-27 | torstai | 317 | 180 | -137 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-08-19 | keskiviikko | 138 | 248 | +110 | runsas sade 8,3 mm; malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-08-13 | torstai | 284 | 198 | -86 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 | lauantai | 371 | 158 | -213 | runsas sade 8,7 mm; viikonloppu |
| 2026-08-27 | torstai | 317 | 144 | -173 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-08-16 | sunnuntai | 145 | 291 | +146 | runsas sade 35,2 mm; viikonloppu |
| 2026-08-26 | keskiviikko | 21 | 160 | +139 | malli sai klimatologiasään (horisontti 26 vrk) |
| 2026-08-13 | torstai | 284 | 173 | -111 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## 8. Rajoitteet

- **Otoskoko.** Yksi ikkuna on 31 päivää yhdestä origosta. Ne eivät ole 31 riippumatonta havaintoa: kaikki jakavat saman koulutusjoukon ja saman kuukauden sään.
- **Yhden ikkunan verdikti on kuvaileva, ei todistava.** Varsinainen näyttö syntyy usean ikkunan koosteesta (`--sweep monthly` tai `--sweep rolling`).
- **"Ei havaittavaa eroa" ei tarkoita samanveroisuutta.** Lue MDE kohdasta 5 ennen kuin teet siitä johtopäätöksen.
- **sMAPEa ei käytetä verdiktin perustana**, koska nollapäivät rikkovat sen.
- **Aineistoa on noin kahdeksan kuukautta yhdeltä vuodelta.** Vuosikausivaihtelua ei voi oppia, joten vertailu toiseen vuoteen ei ole mahdollinen.
- **Lippudataa ei käytetä piirteenä**, koska sitä ei ole tulevaisuudelle.
- **Venue 1: koulutusikkunan alussa on 21 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
- **Venue 2: koulutusikkunan alussa on 7 nollapäivää** sensorin käyttöönottoa edeltävältä ajalta. Arviointi ei poista niitä, koska koulutusikkuna on se jonka käyttäjä nimesi; `--train-window` rajaa ne pois. Nollat eivät jää alkuun: vuodenaikapiirre `year_sin` on symmetrinen kesäpäivän suhteen, joten tammikuun nollapäivät saavat saman arvon kuin niitä vastaavat kesäkuun päivät ja malli voi lukea kesän tammikuuksi. Jos ennuste romahtaa lähelle nollaa keskellä kesää, tämä on ensimmäinen paikka katsoa.
