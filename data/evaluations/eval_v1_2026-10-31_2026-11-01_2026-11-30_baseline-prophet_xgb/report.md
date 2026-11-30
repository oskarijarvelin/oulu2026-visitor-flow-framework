# Ennusteen arviointiraportti: 2026-11-01 – 2026-11-30

Ajon tunniste: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-11-01–2026-11-30 (30 vrk), koulutus päättyy 2026-10-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 248,2 kävijän päivävirheen, päävertailukohta climatology_dow 301,9. Eroa ei havaittu: -53,7 kävijää päivässä (95 % väli -141,0…+23,4). Tämä otos (21 päivää) olisi erottanut vasta 66,6 kävijän eron, eli 22,1 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 11 512, toteuma 14 172, ero -18,8 %, 80 % väli 8 550–14 030. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 247,1 kävijän päivävirheen, päävertailukohta climatology_dow 301,9. Eroa ei havaittu: -54,7 kävijää päivässä (95 % väli -124,8…+14,2). Tämä otos (21 päivää) olisi erottanut vasta 58,1 kävijän eron, eli 19,3 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 11 312, toteuma 14 172, ero -20,2 %, 80 % väli 7 400–12 879. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 84,8 kävijän päivävirheen, päävertailukohta climatology_dow 78,2. Malli häviää vertailukohdalle tilastollisesti: ero +6,6 kävijää päivässä (95 % väli +2,4…+12,2). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 12,7 kävijän eron, eli 16,2 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 4 217, toteuma 5 925, ero -28,8 %, 80 % väli 3 610–5 128. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 96,3 kävijän päivävirheen, päävertailukohta climatology_dow 78,2. Malli häviää vertailukohdalle tilastollisesti: ero +18,1 kävijää päivässä (95 % väli +1,0…+44,3). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 22,4 kävijän eron, eli 28,6 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 3 355, toteuma 5 925, ero -43,4 %, 80 % väli 3 153–5 782. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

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
| baseline | 11 512 | 14 172 | -2 660 | -18,8 % | 8 550 – 14 030 | ei | 5 821 – 16 614 |
| climatology_dow | 9 285 | 14 172 | -4 887 | -34,5 % | 7 569 – 11 150 | ei | 5 373 – 13 772 |
| moving_average_28d | 8 157 | 14 172 | -6 015 | -42,4 % | 6 253 – 9 828 | ei | 4 260 – 12 937 |
| prophet_xgb | 11 312 | 14 172 | -2 860 | -20,2 % | 7 400 – 12 879 | ei | 5 195 – 15 037 |
| seasonal_naive | 7 791 | 14 172 | -6 381 | -45,0 % | 6 285 – 11 024 | ei | 3 582 – 14 341 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** prophet_xgb (suhteellisten virheiden mediaani 0,73). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 248,2 | 357,6 | 1,437 | -126,7 | 52,7 | 124,1 | 86,1 | 0,62 | 40,8 | 21 |
| baseline | 1-7 | 161,3 | 214,9 | 0,934 | +161,3 | 80,2 | 80,6 | 34,7 | 0,50 | 86,3 | 2 |
| baseline | 8-14 | 583,4 | 735,7 | 3,378 | -506,3 | 83,3 | 291,7 | 331,5 | 0,33 | 52,4 | 3 |
| baseline | 15-30 | 196,2 | 246,0 | 1,136 | -91,5 | 43,5 | 98,1 | 46,5 | 0,69 | 32,9 | 16 |
| climatology_dow | all | 301,9 | 432,8 | 1,748 | -232,7 | 54,5 | 150,9 | 139,5 | 0,43 | 50,1 | 21 |
| climatology_dow | 1-7 | 201,1 | 253,2 | 1,164 | +201,1 | 94,7 | 100,5 | 43,1 | 0,50 | 92,8 | 2 |
| climatology_dow | 8-14 | 681,4 | 875,5 | 3,945 | -681,4 | 89,5 | 340,7 | 418,1 | 0,33 | 65,2 | 3 |
| climatology_dow | 15-30 | 243,3 | 306,9 | 1,409 | -202,8 | 42,9 | 121,7 | 99,3 | 0,44 | 42,0 | 16 |
| moving_average_28d | all | 351,9 | 501,8 | 2,037 | -286,4 | 56,2 | 176,0 | 171,1 | 0,38 | 59,0 | 21 |
| moving_average_28d | 1-7 | 231,9 | 263,7 | 1,343 | +231,9 | 85,1 | 116,0 | 46,2 | 0,50 | 101,1 | 2 |
| moving_average_28d | 8-14 | 811,9 | 1 021,5 | 4,701 | -811,9 | 100,5 | 406,0 | 533,7 | 0,33 | 86,2 | 3 |
| moving_average_28d | 15-30 | 280,7 | 355,1 | 1,625 | -252,7 | 44,3 | 140,3 | 118,7 | 0,38 | 48,7 | 16 |
| prophet_xgb | all | 247,1 | 368,7 | 1,431 | -136,2 | 52,1 | 123,6 | 103,8 | 0,52 | 40,8 | 21 |
| prophet_xgb | 1-7 | 162,6 | 198,0 | 0,941 | +113,0 | 68,7 | 81,3 | 28,3 | 0,50 | 91,3 | 2 |
| prophet_xgb | 8-14 | 603,5 | 789,9 | 3,494 | -564,7 | 88,8 | 301,7 | 372,2 | 0,33 | 53,7 | 3 |
| prophet_xgb | 15-30 | 190,9 | 237,7 | 1,105 | -87,0 | 43,1 | 95,4 | 62,8 | 0,56 | 32,1 | 16 |
| seasonal_naive | all | 359,5 | 506,6 | 2,081 | -303,9 | 54,6 | 179,7 | 158,3 | 0,52 | 63,9 | 21 |
| seasonal_naive | 1-7 | 195,5 | 196,0 | 1,132 | +195,5 | 42,0 | 97,8 | 47,3 | 0,50 | 101,5 | 2 |
| seasonal_naive | 8-14 | 799,3 | 1 029,7 | 4,628 | -799,3 | 101,8 | 399,7 | 555,7 | 0,33 | 84,2 | 3 |
| seasonal_naive | 15-30 | 297,5 | 365,1 | 1,722 | -273,4 | 47,3 | 148,8 | 97,6 | 0,56 | 55,3 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 301,9). Vertailukohtien MAE: seasonal_naive 359,5, moving_average_28d 351,9, climatology_dow 301,9.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -53,7 | -141,0 … +23,4 | ei havaittavaa eroa vertailukohtaan | 0,178 | -0,144 … 0,338 | 66,6 | 22,1 % | -1,04 | 0,328 | 0,733 |
| prophet_xgb | -54,7 | -124,8 … +14,2 | ei havaittavaa eroa vertailukohtaan | 0,181 | -0,086 … 0,302 | 58,1 | 19,3 % | -1,28 | 0,264 | 0,733 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,62 (13/21) | 0,38 … 0,82 | kalibroitu | -126,7 | -344,6 … +40,3 | -18,8 % | ei systemaattista harhaa |
| prophet_xgb | 0,52 (11/21) | 0,30 … 0,74 | liian kapea | -136,2 | -372,3 … +48,7 | -20,2 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 243,9 | 248,2 | 254,7 | +10,7 | 4,2 % |
| prophet_xgb | 257,9 | 247,1 | 253,1 | -4,8 | -1,9 % |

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
| 2026-11-14 | lauantai | 2 027 | 839 | -1 188 | viikonloppu |
| 2026-11-15 | sunnuntai | 994 | 425 | -569 | viikonloppu |
| 2026-11-13 | perjantai | 1 040 | 593 | -447 | runsas sade 10,9 mm |
| 2026-11-24 | tiistai | 195 | 605 | +410 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-21 | lauantai | 1 170 | 762 | -408 | malli sai klimatologiasään (horisontti 21 vrk); viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | lauantai | 2 027 | 743 | -1 284 | viikonloppu |
| 2026-11-15 | sunnuntai | 994 | 462 | -532 | viikonloppu |
| 2026-11-13 | perjantai | 1 040 | 572 | -468 | runsas sade 10,9 mm |
| 2026-11-21 | lauantai | 1 170 | 779 | -391 | malli sai klimatologiasään (horisontti 21 vrk); viikonloppu |
| 2026-11-24 | tiistai | 195 | 572 | +377 | malli sai klimatologiasään (horisontti 24 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4 217 | 5 925 | -1 708 | -28,8 % | 3 610 – 5 128 | ei | 2 098 – 7 315 |
| climatology_dow | 4 708 | 5 925 | -1 217 | -20,5 % | 3 878 – 4 942 | ei | 2 332 – 7 157 |
| moving_average_28d | 3 495 | 5 925 | -2 430 | -41,0 % | 2 789 – 3 665 | ei | 402 – 5 629 |
| prophet_xgb | 3 355 | 5 925 | -2 570 | -43,4 % | 3 153 – 5 782 | ei | 1 770 – 7 792 |
| seasonal_naive | 2 471 | 5 925 | -3 454 | -58,3 % | 2 180 – 4 134 | ei | 1 185 – 4 698 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 84,8 | 138,4 | 0,966 | -56,9 | 13,2 | 42,4 | 33,8 | 0,70 | 44,2 | 30 |
| baseline | 1-7 | 85,7 | 118,4 | 0,976 | -58,4 | 12,5 | 42,8 | 33,4 | 0,71 | 46,2 | 7 |
| baseline | 8-14 | 70,3 | 86,5 | 0,801 | -19,8 | 9,7 | 35,2 | 13,5 | 0,71 | 48,5 | 7 |
| baseline | 15-30 | 90,8 | 162,9 | 1,034 | -72,6 | 15,0 | 45,4 | 42,9 | 0,69 | 41,4 | 16 |
| climatology_dow | all | 78,2 | 127,4 | 0,891 | -40,6 | 12,1 | 39,1 | 30,1 | 0,73 | 40,8 | 30 |
| climatology_dow | 1-7 | 78,4 | 96,5 | 0,893 | -23,9 | 10,6 | 39,2 | 19,5 | 0,57 | 45,6 | 7 |
| climatology_dow | 8-14 | 62,7 | 80,1 | 0,714 | -7,3 | 8,9 | 31,4 | 15,1 | 0,86 | 41,8 | 7 |
| climatology_dow | 15-30 | 84,9 | 153,5 | 0,967 | -62,4 | 14,2 | 42,4 | 41,2 | 0,75 | 38,3 | 16 |
| moving_average_28d | all | 118,9 | 169,6 | 1,354 | -81,0 | 18,7 | 59,5 | 60,2 | 0,47 | 70,4 | 30 |
| moving_average_28d | 1-7 | 104,6 | 137,0 | 1,191 | -69,6 | 17,5 | 52,3 | 45,5 | 0,57 | 61,5 | 7 |
| moving_average_28d | 8-14 | 95,8 | 122,0 | 1,091 | -53,1 | 15,9 | 47,9 | 38,9 | 0,43 | 67,5 | 7 |
| moving_average_28d | 15-30 | 135,2 | 198,0 | 1,540 | -98,2 | 20,5 | 67,6 | 75,9 | 0,44 | 75,6 | 16 |
| prophet_xgb | all | 96,3 | 151,8 | 1,097 | -85,7 | 14,0 | 48,2 | 27,8 | 0,67 | 66,7 | 30 |
| prophet_xgb | 1-7 | 74,3 | 110,3 | 0,846 | -56,9 | 13,3 | 37,2 | 28,8 | 0,57 | 59,9 | 7 |
| prophet_xgb | 8-14 | 67,2 | 94,4 | 0,765 | -38,9 | 10,9 | 33,6 | 18,1 | 0,57 | 44,8 | 7 |
| prophet_xgb | 15-30 | 118,7 | 184,4 | 1,352 | -118,7 | 15,6 | 59,4 | 31,6 | 0,75 | 79,2 | 16 |
| seasonal_naive | all | 120,4 | 191,7 | 1,371 | -115,1 | 15,8 | 60,2 | 77,2 | 0,53 | 71,1 | 30 |
| seasonal_naive | 1-7 | 112,7 | 165,4 | 1,283 | -101,9 | 14,0 | 56,4 | 74,2 | 0,43 | 73,3 | 7 |
| seasonal_naive | 8-14 | 90,4 | 144,2 | 1,030 | -85,3 | 12,8 | 45,2 | 54,7 | 0,71 | 57,1 | 7 |
| seasonal_naive | 15-30 | 136,9 | 218,8 | 1,559 | -134,0 | 17,9 | 68,4 | 88,4 | 0,50 | 76,2 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 78,2). Vertailukohtien MAE: seasonal_naive 120,4, moving_average_28d 118,9, climatology_dow 78,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +6,6 | +2,4 … +12,2 | huonompi kuin vertailukohta | -0,085 | -0,166 … -0,031 | 12,7 | 16,2 % | 1,81 | 0,049 | 0,196 |
| prophet_xgb | +18,1 | +1,0 … +44,3 | huonompi kuin vertailukohta | -0,232 | -0,504 … -0,013 | 22,4 | 28,6 % | 1,40 | 0,244 | 0,733 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,70 (21/30) | 0,51 … 0,85 | kalibroitu | -56,9 | -109,1 … -24,2 | -28,8 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,67 (20/30) | 0,47 … 0,83 | kalibroitu | -85,7 | -148,5 … -44,0 | -43,4 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 83,9 | 84,8 | 83,2 | -0,6 | -0,7 % |
| prophet_xgb | 94,9 | 96,3 | 103,6 | +8,7 | 8,4 % |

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
| 2026-11-19 | torstai | 713 | 174 | -539 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 173 | -244 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-04 | keskiviikko | 363 | 133 | -230 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-24 | tiistai | 384 | 194 | -190 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-03 | tiistai | 344 | 161 | -183 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | torstai | 713 | 151 | -562 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 115 | -302 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-24 | tiistai | 384 | 141 | -243 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-04 | keskiviikko | 363 | 147 | -216 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-03 | tiistai | 344 | 161 | -183 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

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
