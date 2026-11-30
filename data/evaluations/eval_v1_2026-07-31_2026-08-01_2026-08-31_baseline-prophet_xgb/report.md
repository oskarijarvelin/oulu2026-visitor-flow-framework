# Ennusteen arviointiraportti: 2026-08-01 – 2026-08-31

Ajon tunniste: `eval_v1_2026-07-31_2026-08-01_2026-08-31_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-08-01–2026-08-31 (31 vrk), koulutus päättyy 2026-07-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 255,8 kävijän päivävirheen, päävertailukohta climatology_dow 128,0. Malli häviää vertailukohdalle tilastollisesti: ero +127,8 kävijää päivässä (95 % väli +44,2…+184,1). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 70,8 kävijän eron, eli 55,3 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 20 173, toteuma 13 514, ero +49,3 %, 80 % väli 18 620–27 237. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 345,1 kävijän päivävirheen, päävertailukohta climatology_dow 128,0. Malli häviää vertailukohdalle tilastollisesti: ero +217,1 kävijää päivässä (95 % väli +97,8…+301,7). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 91,7 kävijän eron, eli 71,6 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 23 269, toteuma 13 514, ero +72,2 %, 80 % väli 22 204–32 666. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 50,5 kävijän päivävirheen, päävertailukohta climatology_dow 37,4. Malli häviää vertailukohdalle tilastollisesti: ero +13,1 kävijää päivässä (95 % väli +8,1…+22,1). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 13,1 kävijän eron, eli 34,9 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 5 523, toteuma 4 866, ero +13,5 %, 80 % väli 5 523–9 366. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 54,5 kävijän päivävirheen, päävertailukohta climatology_dow 37,4. Malli häviää vertailukohdalle tilastollisesti: ero +17,2 kävijää päivässä (95 % väli +5,7…+27,1). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 18,6 kävijän eron, eli 49,8 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 5 040, toteuma 4 866, ero +3,6 %, 80 % väli 4 435–8 286. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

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
| baseline | 20 173 | 13 514 | +6 659 | +49,3 % | 18 620 – 27 237 | ei | 11 569 – 39 322 |
| climatology_dow | 14 172 | 13 514 | +658 | +4,9 % | 13 066 – 16 902 | kyllä | 8 597 – 25 386 |
| moving_average_28d | 17 464 | 13 514 | +3 950 | +29,2 % | 15 214 – 20 615 | ei | 9 748 – 28 923 |
| prophet_xgb | 23 269 | 13 514 | +9 755 | +72,2 % | 22 204 – 32 666 | ei | 12 768 – 46 684 |
| seasonal_naive | 18 747 | 13 514 | +5 233 | +38,7 % | 18 747 – 26 305 | ei | 9 632 – 38 311 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 255,8 | 281,1 | 1,569 | +214,8 | 35,2 | 127,9 | 83,3 | 0,58 | 49,0 | 31 |
| baseline | 1-7 | 244,8 | 267,4 | 1,501 | +244,8 | 18,0 | 122,4 | 64,0 | 0,71 | 43,6 | 7 |
| baseline | 8-14 | 196,8 | 219,7 | 1,207 | +36,0 | 26,5 | 98,4 | 53,9 | 0,86 | 33,6 | 7 |
| baseline | 15-30 | 284,7 | 307,8 | 1,746 | +276,1 | 45,9 | 142,3 | 103,3 | 0,41 | 57,5 | 17 |
| climatology_dow | all | 128,0 | 180,4 | 0,785 | +21,2 | 20,7 | 64,0 | 50,1 | 0,84 | 27,2 | 31 |
| climatology_dow | 1-7 | 82,8 | 95,4 | 0,508 | +24,4 | 15,0 | 41,4 | 40,2 | 1,00 | 17,6 | 7 |
| climatology_dow | 8-14 | 178,0 | 276,9 | 1,091 | -125,8 | 30,4 | 89,0 | 72,9 | 0,71 | 29,6 | 7 |
| climatology_dow | 15-30 | 126,0 | 155,0 | 0,773 | +80,5 | 19,1 | 63,0 | 44,7 | 0,82 | 30,1 | 17 |
| moving_average_28d | all | 200,8 | 225,6 | 1,231 | +127,4 | 23,0 | 100,4 | 55,7 | 0,74 | 41,7 | 31 |
| moving_average_28d | 1-7 | 131,1 | 145,7 | 0,804 | +131,1 | 12,6 | 65,5 | 47,0 | 1,00 | 27,3 | 7 |
| moving_average_28d | 8-14 | 219,8 | 264,4 | 1,348 | -19,1 | 34,0 | 109,9 | 58,1 | 0,71 | 38,2 | 7 |
| moving_average_28d | 15-30 | 221,7 | 235,1 | 1,360 | +186,2 | 22,7 | 110,9 | 58,3 | 0,65 | 49,0 | 17 |
| prophet_xgb | all | 345,1 | 377,5 | 2,116 | +314,7 | 56,3 | 172,5 | 107,0 | 0,48 | 60,3 | 31 |
| prophet_xgb | 1-7 | 280,4 | 301,9 | 1,719 | +280,4 | 15,6 | 140,2 | 78,4 | 0,71 | 48,0 | 7 |
| prophet_xgb | 8-14 | 264,9 | 273,6 | 1,624 | +130,3 | 24,7 | 132,4 | 78,6 | 0,86 | 43,6 | 7 |
| prophet_xgb | 15-30 | 404,8 | 437,5 | 2,482 | +404,8 | 86,1 | 202,4 | 130,5 | 0,24 | 72,2 | 17 |
| seasonal_naive | all | 218,6 | 271,8 | 1,341 | +168,8 | 29,9 | 109,3 | 80,0 | 0,77 | 42,0 | 31 |
| seasonal_naive | 1-7 | 196,4 | 227,6 | 1,205 | +163,9 | 11,7 | 98,2 | 80,2 | 1,00 | 36,4 | 7 |
| seasonal_naive | 8-14 | 170,3 | 242,1 | 1,044 | +13,7 | 30,9 | 85,1 | 67,2 | 1,00 | 28,6 | 7 |
| seasonal_naive | 15-30 | 247,6 | 298,8 | 1,519 | +234,7 | 37,0 | 123,8 | 85,2 | 0,59 | 49,9 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 128,0). Vertailukohtien MAE: seasonal_naive 218,6, moving_average_28d 200,8, climatology_dow 128,0.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +127,8 | +44,2 … +184,1 | huonompi kuin vertailukohta | -0,998 | -1,664 … -0,273 | 70,8 | 55,3 % | 3,17 | 0,055 | 0,087 |
| prophet_xgb | +217,1 | +97,8 … +301,7 | huonompi kuin vertailukohta | -1,696 | -2,635 … -0,629 | 91,7 | 71,6 % | 3,68 | 0,029 | 0,087 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,58 (18/31) | 0,39 … 0,75 | liian kapea | +214,8 | +84,6 … +306,1 | +49,3 % | yliarvioi systemaattisesti |
| prophet_xgb | 0,48 (15/31) | 0,30 … 0,67 | liian kapea | +314,7 | +167,7 … +424,9 | +72,2 % | yliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 223,5 | 255,8 | 253,0 | +29,5 | 11,7 % |
| prophet_xgb | 311,6 | 345,1 | 337,4 | +25,7 | 7,6 % |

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
| 2026-08-22 | lauantai | 287 | 789 | +502 | malli sai klimatologiasään (horisontti 22 vrk); viikonloppu |
| 2026-08-04 | tiistai | 397 | 835 | +438 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-08-31 | maanantai | 263 | 685 | +422 | malli sai klimatologiasään (horisontti 31 vrk) |
| 2026-08-14 | perjantai | 1 084 | 668 | -416 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-08-24 | maanantai | 313 | 714 | +401 | malli sai klimatologiasään (horisontti 24 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-22 | lauantai | 287 | 1 063 | +776 | malli sai klimatologiasään (horisontti 22 vrk); viikonloppu |
| 2026-08-31 | maanantai | 263 | 820 | +557 | malli sai klimatologiasään (horisontti 31 vrk) |
| 2026-08-29 | lauantai | 450 | 997 | +547 | malli sai klimatologiasään (horisontti 29 vrk); viikonloppu |
| 2026-08-24 | maanantai | 313 | 813 | +500 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-08-18 | tiistai | 360 | 832 | +472 | runsas sade 7,0 mm; malli sai klimatologiasään (horisontti 18 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 5 523 | 4 866 | +657 | +13,5 % | 5 523 – 9 366 | ei | 2 201 – 14 066 |
| climatology_dow | 5 091 | 4 866 | +225 | +4,6 % | 4 307 – 5 684 | kyllä | 2 262 – 7 959 |
| moving_average_28d | 6 586 | 4 866 | +1 720 | +35,3 % | 5 946 – 8 404 | ei | 896 – 12 967 |
| prophet_xgb | 5 040 | 4 866 | +174 | +3,6 % | 4 435 – 8 286 | kyllä | 1 691 – 10 927 |
| seasonal_naive | 6 738 | 4 866 | +1 872 | +38,5 % | 6 475 – 19 007 | ei | 2 911 – 14 059 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 50,5 | 67,1 | 0,513 | +21,2 | 10,8 | 25,2 | 29,8 | 0,94 | 35,6 | 31 |
| baseline | 1-7 | 30,4 | 36,6 | 0,309 | +12,1 | 10,1 | 15,2 | 16,7 | 1,00 | 20,3 | 7 |
| baseline | 8-14 | 39,6 | 42,3 | 0,403 | +13,4 | 10,2 | 19,8 | 30,9 | 0,86 | 31,2 | 7 |
| baseline | 15-30 | 63,2 | 83,3 | 0,642 | +28,1 | 11,2 | 31,6 | 34,7 | 0,94 | 43,7 | 17 |
| climatology_dow | all | 37,4 | 59,6 | 0,380 | +7,3 | 10,8 | 18,7 | 12,5 | 0,81 | 27,8 | 31 |
| climatology_dow | 1-7 | 17,5 | 20,1 | 0,178 | +4,3 | 9,7 | 8,7 | 8,9 | 1,00 | 9,9 | 7 |
| climatology_dow | 8-14 | 25,3 | 38,7 | 0,257 | -7,1 | 9,9 | 12,7 | 9,3 | 0,86 | 19,6 | 7 |
| climatology_dow | 15-30 | 50,6 | 75,5 | 0,514 | +14,4 | 11,6 | 25,3 | 15,4 | 0,71 | 38,6 | 17 |
| moving_average_28d | all | 80,2 | 101,4 | 0,815 | +55,5 | 14,7 | 40,1 | 26,1 | 0,84 | 53,3 | 31 |
| moving_average_28d | 1-7 | 58,2 | 80,7 | 0,592 | +48,0 | 14,4 | 29,1 | 23,7 | 0,86 | 39,0 | 7 |
| moving_average_28d | 8-14 | 60,6 | 79,6 | 0,616 | +36,6 | 14,7 | 30,3 | 23,6 | 1,00 | 37,4 | 7 |
| moving_average_28d | 15-30 | 97,3 | 116,0 | 0,989 | +66,3 | 14,7 | 48,6 | 28,2 | 0,76 | 65,7 | 17 |
| prophet_xgb | all | 54,5 | 74,4 | 0,555 | +5,6 | 12,3 | 27,3 | 19,6 | 0,87 | 44,2 | 31 |
| prophet_xgb | 1-7 | 37,3 | 41,8 | 0,379 | +7,9 | 11,1 | 18,6 | 13,9 | 1,00 | 31,3 | 7 |
| prophet_xgb | 8-14 | 36,0 | 55,5 | 0,366 | +2,8 | 12,5 | 18,0 | 20,6 | 0,86 | 26,0 | 7 |
| prophet_xgb | 15-30 | 69,3 | 90,0 | 0,705 | +5,8 | 12,7 | 34,6 | 21,4 | 0,82 | 57,0 | 17 |
| seasonal_naive | all | 82,7 | 101,9 | 0,841 | +60,4 | 9,6 | 41,4 | 30,3 | 0,90 | 47,1 | 31 |
| seasonal_naive | 1-7 | 59,4 | 72,9 | 0,604 | +56,9 | 9,5 | 29,7 | 32,9 | 1,00 | 32,2 | 7 |
| seasonal_naive | 8-14 | 76,9 | 93,9 | 0,782 | +45,4 | 7,3 | 38,4 | 26,4 | 0,86 | 46,3 | 7 |
| seasonal_naive | 15-30 | 94,7 | 114,6 | 0,963 | +68,0 | 10,6 | 47,4 | 30,8 | 0,88 | 53,6 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 37,4). Vertailukohtien MAE: seasonal_naive 82,7, moving_average_28d 80,2, climatology_dow 37,4.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +13,1 | +8,1 … +22,1 | huonompi kuin vertailukohta | -0,350 | -0,733 … -0,163 | 13,1 | 34,9 % | 2,80 | 0,015 | 0,061 |
| prophet_xgb | +17,2 | +5,7 … +27,1 | huonompi kuin vertailukohta | -0,459 | -0,748 … -0,126 | 18,6 | 49,8 % | 2,68 | 0,037 | 0,087 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,94 (29/31) | 0,79 … 0,99 | kalibroitu | +21,2 | +5,5 … +45,6 | +13,5 % | yliarvioi systemaattisesti |
| prophet_xgb | 0,87 (27/31) | 0,70 … 0,96 | kalibroitu | +5,6 | -9,0 … +31,6 | +3,6 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 53,8 | 50,5 | 52,5 | -1,3 | -2,5 % |
| prophet_xgb | 57,8 | 54,5 | 46,9 | -10,9 | -23,2 % |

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
| 2026-08-26 | keskiviikko | 21 | 210 | +189 | malli sai klimatologiasään (horisontti 26 vrk) |
| 2026-08-19 | keskiviikko | 138 | 292 | +154 | runsas sade 8,3 mm; malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-08-15 | lauantai | 371 | 236 | -135 | runsas sade 8,7 mm; viikonloppu |
| 2026-08-27 | torstai | 317 | 189 | -128 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-08-22 | lauantai | 135 | 208 | +73 | malli sai klimatologiasään (horisontti 22 vrk); viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-08-15 | lauantai | 371 | 172 | -199 | runsas sade 8,7 mm; viikonloppu |
| 2026-08-27 | torstai | 317 | 146 | -171 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-08-16 | sunnuntai | 145 | 303 | +158 | runsas sade 35,2 mm; viikonloppu |
| 2026-08-26 | keskiviikko | 21 | 162 | +141 | malli sai klimatologiasään (horisontti 26 vrk) |
| 2026-08-10 | maanantai | 43 | 144 | +101 | runsas sade 15,9 mm |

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
