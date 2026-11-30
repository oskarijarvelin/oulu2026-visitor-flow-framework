# Ennusteen arviointiraportti: 2026-06-01 – 2026-06-30

Ajon tunniste: `eval_v1_2026-05-31_2026-06-01_2026-06-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-06-01–2026-06-30 (30 vrk), koulutus päättyy 2026-05-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 305,0 kävijän päivävirheen, päävertailukohta climatology_dow 138,9. Malli häviää vertailukohdalle tilastollisesti: ero +166,1 kävijää päivässä (95 % väli +62,6…+264,5). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 102,0 kävijän eron, eli 73,4 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 2 961, toteuma 11 865, ero -75,0 %, 80 % väli 2 166–3 328. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 228,9 kävijän päivävirheen, päävertailukohta climatology_dow 138,9. Malli häviää vertailukohdalle tilastollisesti: ero +90,0 kävijää päivässä (95 % väli +51,4…+120,3). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 85,7 kävijän eron, eli 61,7 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 5 521, toteuma 11 865, ero -53,5 %, 80 % väli 3 134–5 521. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 73,5 kävijän päivävirheen, päävertailukohta climatology_dow 45,4. Eroa ei havaittu: +28,1 kävijää päivässä (95 % väli -0,9…+57,2). Tämä otos (30 päivää) olisi erottanut vasta 43,3 kävijän eron, eli 95,4 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 2 274, toteuma 4 254, ero -46,5 %, 80 % väli 1 886–2 881. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 64,8 kävijän päivävirheen, päävertailukohta climatology_dow 45,4. Eroa ei havaittu: +19,4 kävijää päivässä (95 % väli -11,7…+50,4). Tämä otos (30 päivää) olisi erottanut vasta 39,4 kävijän eron, eli 86,7 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 2 976, toteuma 4 254, ero -30,0 %, 80 % väli 2 385–5 691. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-05-31**
- Testijakso: **2026-06-01 – 2026-06-30** (30 vrk, horisontit 1–30)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 151 | 21 | 11 | 170,43 |
| 2 (Kaupungintalo) | 2026-01-01 | 149 | 10 | 11 | 114,39 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 2 961 | 11 865 | -8 904 | -75,0 % | 2 166 – 3 328 | ei | 1 695 – 4 228 |
| climatology_dow | 13 327 | 11 865 | +1 462 | +12,3 % | 13 327 – 19 805 | ei | 9 493 – 26 445 |
| moving_average_28d | 14 457 | 11 865 | +2 592 | +21,8 % | 11 717 – 15 181 | kyllä | 7 548 – 21 891 |
| prophet_xgb | 5 521 | 11 865 | -6 344 | -53,5 % | 3 134 – 5 521 | ei | 2 319 – 6 084 |
| seasonal_naive | 13 351 | 11 865 | +1 486 | +12,5 % | 11 444 – 15 998 | kyllä | 7 750 – 20 133 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** prophet_xgb (suhteellisten virheiden mediaani 0,63). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 305,0 | 375,3 | 1,790 | -296,8 | 33,9 | 152,5 | 252,9 | 0,27 | 142,4 | 30 |
| baseline | 1-7 | 97,2 | 121,0 | 0,570 | -61,9 | 19,8 | 48,6 | 23,9 | 0,71 | 26,9 | 7 |
| baseline | 8-14 | 358,6 | 494,9 | 2,104 | -358,6 | 40,4 | 179,3 | 293,5 | 0,43 | 126,2 | 7 |
| baseline | 15-30 | 372,5 | 388,0 | 2,186 | -372,5 | 37,3 | 186,3 | 335,3 | 0,00 | 200,0 | 16 |
| climatology_dow | all | 138,9 | 201,7 | 0,815 | +48,7 | 32,7 | 69,5 | 53,2 | 0,73 | 31,0 | 30 |
| climatology_dow | 1-7 | 110,7 | 124,9 | 0,649 | +71,1 | 21,2 | 55,3 | 54,7 | 0,71 | 28,7 | 7 |
| climatology_dow | 8-14 | 160,2 | 259,1 | 0,940 | -16,9 | 25,0 | 80,1 | 61,8 | 0,71 | 26,6 | 7 |
| climatology_dow | 15-30 | 142,0 | 200,3 | 0,833 | +67,6 | 41,2 | 71,0 | 48,8 | 0,75 | 33,9 | 16 |
| moving_average_28d | all | 150,4 | 191,0 | 0,883 | +86,4 | 21,6 | 75,2 | 46,0 | 0,83 | 35,5 | 30 |
| moving_average_28d | 1-7 | 150,0 | 171,8 | 0,880 | +104,2 | 26,3 | 75,0 | 34,0 | 0,86 | 38,9 | 7 |
| moving_average_28d | 8-14 | 196,5 | 269,4 | 1,153 | +16,2 | 20,6 | 98,2 | 80,9 | 0,86 | 37,4 | 7 |
| moving_average_28d | 15-30 | 130,5 | 153,9 | 0,766 | +109,3 | 20,0 | 65,2 | 36,0 | 0,81 | 33,2 | 16 |
| prophet_xgb | all | 228,9 | 281,2 | 1,343 | -211,5 | 31,8 | 114,5 | 183,9 | 0,07 | 82,3 | 30 |
| prophet_xgb | 1-7 | 181,5 | 198,6 | 1,065 | -181,5 | 27,5 | 90,8 | 139,0 | 0,00 | 68,0 | 7 |
| prophet_xgb | 8-14 | 279,3 | 378,1 | 1,639 | -279,3 | 38,4 | 139,6 | 232,8 | 0,00 | 86,4 | 7 |
| prophet_xgb | 15-30 | 227,6 | 261,5 | 1,335 | -194,9 | 30,8 | 113,8 | 182,1 | 0,12 | 86,7 | 16 |
| seasonal_naive | all | 186,1 | 263,4 | 1,092 | +49,5 | 32,4 | 93,1 | 53,7 | 0,60 | 39,2 | 30 |
| seasonal_naive | 1-7 | 171,7 | 197,3 | 1,008 | +48,0 | 15,8 | 85,9 | 47,8 | 0,71 | 41,7 | 7 |
| seasonal_naive | 8-14 | 267,7 | 374,6 | 1,571 | -40,0 | 56,9 | 133,9 | 107,2 | 0,43 | 49,7 | 7 |
| seasonal_naive | 15-30 | 156,8 | 227,4 | 0,920 | +89,4 | 29,1 | 78,4 | 32,9 | 0,62 | 33,4 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 138,9). Vertailukohtien MAE: seasonal_naive 186,1, moving_average_28d 150,4, climatology_dow 138,9.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +166,1 | +62,6 … +264,5 | huonompi kuin vertailukohta | -1,196 | -1,835 … -0,469 | 102,0 | 73,4 % | 2,63 | 0,043 | 0,131 |
| prophet_xgb | +90,0 | +51,4 … +120,3 | huonompi kuin vertailukohta | -0,647 | -0,860 … -0,304 | 85,7 | 61,7 % | 4,08 | 0,000 | 0,001 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,27 (8/30) | 0,12 … 0,46 | liian kapea | -296,8 | -424,1 … -167,4 | -75,0 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,07 (2/30) | 0,01 … 0,22 | liian kapea | -211,5 | -274,6 … -164,0 | -53,5 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 305,0 | 305,0 | 303,6 | -1,4 | -0,5 % |
| prophet_xgb | 226,0 | 228,9 | 204,6 | -21,4 | -10,4 % |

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
| 2026-06-12 | perjantai | 1 113 | 0 | -1 113 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-22 | maanantai | 620 | 0 | -620 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-06-15 | maanantai | 513 | 0 | -513 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-23 | tiistai | 457 | 0 | -457 | malli sai klimatologiasään (horisontti 23 vrk) |
| 2026-06-13 | lauantai | 449 | 0 | -449 | viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-06-12 | perjantai | 1 113 | 230 | -883 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-22 | maanantai | 620 | 100 | -520 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-06-15 | maanantai | 513 | 25 | -488 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-02 | tiistai | 578 | 251 | -327 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-17 | keskiviikko | 436 | 122 | -314 | runsas sade 7,7 mm; malli sai klimatologiasään (horisontti 17 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 2 274 | 4 254 | -1 980 | -46,5 % | 1 886 – 2 881 | ei | 919 – 4 213 |
| climatology_dow | 4 874 | 4 254 | +620 | +14,6 % | 4 145 – 5 920 | kyllä | 2 112 – 8 810 |
| moving_average_28d | 5 159 | 4 254 | +905 | +21,3 % | 4 058 – 6 046 | kyllä | 901 – 9 592 |
| prophet_xgb | 2 976 | 4 254 | -1 278 | -30,0 % | 2 385 – 5 691 | kyllä | 762 – 6 422 |
| seasonal_naive | 3 401 | 4 254 | -853 | -20,1 % | 3 200 – 10 124 | kyllä | 1 164 – 9 882 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 73,5 | 96,3 | 0,643 | -66,0 | 12,6 | 36,8 | 28,1 | 0,47 | 75,6 ⚠ | 30 |
| baseline | 1-7 | 48,9 | 60,6 | 0,427 | -48,9 | 10,1 | 24,4 | 4,4 | 0,86 | 37,6 | 7 |
| baseline | 8-14 | 50,8 | 74,3 | 0,444 | -50,4 | 12,5 | 25,4 | 17,0 | 0,71 | 38,7 | 7 |
| baseline | 15-30 | 94,3 | 115,6 | 0,824 | -80,3 | 13,7 | 47,1 | 43,4 | 0,19 | 108,3 ⚠ | 16 |
| climatology_dow | all | 45,4 | 71,2 | 0,397 | +20,7 | 14,9 | 22,7 | 15,3 | 0,87 | 38,5 ⚠ | 30 |
| climatology_dow | 1-7 | 25,8 | 33,0 | 0,225 | +25,8 | 6,8 | 12,9 | 17,8 | 1,00 | 18,3 | 7 |
| climatology_dow | 8-14 | 41,9 | 52,2 | 0,366 | -7,6 | 9,8 | 20,9 | 12,3 | 0,86 | 28,3 | 7 |
| climatology_dow | 15-30 | 55,5 | 88,5 | 0,485 | +30,8 | 20,7 | 27,7 | 15,5 | 0,81 | 51,8 ⚠ | 16 |
| moving_average_28d | all | 71,4 | 93,3 | 0,624 | +30,2 | 15,7 | 35,7 | 17,9 | 0,73 | 60,6 ⚠ | 30 |
| moving_average_28d | 1-7 | 42,6 | 65,0 | 0,372 | +32,0 | 12,2 | 21,3 | 18,7 | 0,86 | 36,1 | 7 |
| moving_average_28d | 8-14 | 63,7 | 77,0 | 0,557 | -1,5 | 14,5 | 31,9 | 13,7 | 0,86 | 39,6 | 7 |
| moving_average_28d | 15-30 | 87,4 | 109,0 | 0,764 | +43,2 | 17,7 | 43,7 | 19,4 | 0,62 | 80,5 ⚠ | 16 |
| prophet_xgb | all | 64,8 | 81,8 | 0,567 | -42,6 | 12,9 | 32,4 | 26,0 | 0,60 | 90,7 ⚠ | 30 |
| prophet_xgb | 1-7 | 35,0 | 39,8 | 0,306 | -21,0 | 10,5 | 17,5 | 13,5 | 0,86 | 51,2 | 7 |
| prophet_xgb | 8-14 | 43,7 | 54,1 | 0,382 | -6,4 | 13,5 | 21,9 | 18,9 | 0,86 | 45,8 | 7 |
| prophet_xgb | 15-30 | 87,1 | 102,8 | 0,761 | -67,8 | 13,8 | 43,5 | 34,6 | 0,38 | 130,1 ⚠ | 16 |
| seasonal_naive | all | 62,4 | 76,0 | 0,546 | -28,4 | 14,0 | 31,2 | 19,9 | 0,83 | 57,9 ⚠ | 30 |
| seasonal_naive | 1-7 | 53,1 | 62,3 | 0,465 | -27,7 | 10,3 | 26,6 | 20,7 | 1,00 | 39,7 | 7 |
| seasonal_naive | 8-14 | 61,1 | 72,8 | 0,535 | -61,1 | 13,9 | 30,6 | 14,6 | 0,86 | 48,2 | 7 |
| seasonal_naive | 15-30 | 67,1 | 82,5 | 0,586 | -14,4 | 15,7 | 33,5 | 21,9 | 0,75 | 70,2 ⚠ | 16 |

⚠ sMAPE on merkitty epäluotettavaksi: testijaksolla on nollapäiviä (enimmillään 3 korissa). Nollapäivällä symmetrinen suhde saavuttaa kattonsa riippumatta siitä kuinka lähellä ennuste oli. sMAPEa ei käytetä verdiktin perustana.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 45,4). Vertailukohtien MAE: seasonal_naive 62,4, moving_average_28d 71,4, climatology_dow 45,4.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +28,1 | -0,9 … +57,2 | ei havaittavaa eroa vertailukohtaan | -0,620 | -1,827 … 0,013 | 43,3 | 95,4 % | 1,51 | 0,074 | 0,148 |
| prophet_xgb | +19,4 | -11,7 … +50,4 | ei havaittavaa eroa vertailukohtaan | -0,428 | -1,631 … 0,162 | 39,4 | 86,7 % | 0,95 | 0,410 | 0,410 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,47 (14/30) | 0,28 … 0,66 | liian kapea | -66,0 | -87,0 … -49,8 | -46,5 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,60 (18/30) | 0,41 … 0,77 | liian kapea | -42,6 | -72,7 … -13,6 | -30,0 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 70,5 | 73,5 | 77,2 | +6,7 | 8,6 % |
| prophet_xgb | 70,6 | 64,8 | 84,3 | +13,7 | 16,3 % |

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
| 2026-06-16 | tiistai | 316 | 101 | -215 | runsas sade 9,5 mm |
| 2026-06-18 | torstai | 239 | 42 | -197 | malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-06-09 | tiistai | 309 | 137 | -172 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-27 | lauantai | 207 | 53 | -154 | malli sai klimatologiasään (horisontti 27 vrk); viikonloppu |
| 2026-06-24 | keskiviikko | 204 | 52 | -152 | malli sai klimatologiasään (horisontti 24 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-06-24 | keskiviikko | 204 | 29 | -175 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-06-27 | lauantai | 207 | 45 | -162 | malli sai klimatologiasään (horisontti 27 vrk); viikonloppu |
| 2026-06-28 | sunnuntai | 151 | 0 | -151 | malli sai klimatologiasään (horisontti 28 vrk); viikonloppu |
| 2026-06-17 | keskiviikko | 189 | 57 | -132 | runsas sade 7,7 mm; malli sai klimatologiasään (horisontti 17 vrk) |
| 2026-06-25 | torstai | 183 | 52 | -131 | malli sai klimatologiasään (horisontti 25 vrk) |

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
