# Ennusteen arviointiraportti: 2026-06-01 – 2026-06-30

Ajon tunniste: `eval_v1_2026-05-31_2026-06-01_2026-06-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-06-01–2026-06-30 (30 vrk), koulutus päättyy 2026-05-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 300,6 kävijän päivävirheen, päävertailukohta climatology_dow 138,9. Malli häviää vertailukohdalle tilastollisesti: ero +161,7 kävijää päivässä (95 % väli +54,9…+261,7). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 103,8 kävijän eron, eli 74,7 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 3 107, toteuma 11 865, ero -73,8 %, 80 % väli 2 234–3 594. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 193,8 kävijän päivävirheen, päävertailukohta climatology_dow 138,9. Malli häviää vertailukohdalle tilastollisesti: ero +54,8 kävijää päivässä (95 % väli +20,6…+83,2). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 79,7 kävijän eron, eli 57,3 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 6 650, toteuma 11 865, ero -44,0 %, 80 % väli 3 741–6 650. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 86,7 kävijän päivävirheen, päävertailukohta climatology_dow 45,4. Malli häviää vertailukohdalle tilastollisesti: ero +41,3 kävijää päivässä (95 % väli +8,1…+71,4). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 45,8 kävijän eron, eli 100,9 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 1 825, toteuma 4 254, ero -57,1 %, 80 % väli 1 378–2 134. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 60,8 kävijän päivävirheen, päävertailukohta climatology_dow 45,4. Eroa ei havaittu: +15,4 kävijää päivässä (95 % väli -16,4…+46,8). Tämä otos (30 päivää) olisi erottanut vasta 39,5 kävijän eron, eli 87,0 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 2 907, toteuma 4 254, ero -31,7 %, 80 % väli 2 461–5 684. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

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
| baseline | 3 107 | 11 865 | -8 758 | -73,8 % | 2 234 – 3 594 | ei | 1 788 – 4 400 |
| climatology_dow | 13 327 | 11 865 | +1 462 | +12,3 % | 13 327 – 19 805 | ei | 9 493 – 26 445 |
| moving_average_28d | 14 457 | 11 865 | +2 592 | +21,8 % | 11 717 – 15 181 | kyllä | 7 548 – 21 891 |
| prophet_xgb | 6 650 | 11 865 | -5 216 | -44,0 % | 3 741 – 6 650 | ei | 2 697 – 7 109 |
| seasonal_naive | 13 351 | 11 865 | +1 486 | +12,5 % | 11 444 – 15 998 | kyllä | 7 750 – 20 133 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** prophet_xgb (suhteellisten virheiden mediaani 0,63). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 300,6 | 374,3 | 1,764 | -291,9 | 33,6 | 150,3 | 253,0 | 0,30 | 140,9 | 30 |
| baseline | 1-7 | 94,3 | 116,7 | 0,553 | -57,0 | 19,1 | 47,1 | 22,1 | 0,86 | 26,1 | 7 |
| baseline | 8-14 | 342,7 | 492,7 | 2,011 | -342,7 | 39,7 | 171,3 | 295,7 | 0,43 | 120,6 | 7 |
| baseline | 15-30 | 372,5 | 388,0 | 2,186 | -372,5 | 37,3 | 186,3 | 335,2 | 0,00 | 199,9 | 16 |
| climatology_dow | all | 138,9 | 201,7 | 0,815 | +48,7 | 32,7 | 69,5 | 53,2 | 0,73 | 31,0 | 30 |
| climatology_dow | 1-7 | 110,7 | 124,9 | 0,649 | +71,1 | 21,2 | 55,3 | 54,7 | 0,71 | 28,7 | 7 |
| climatology_dow | 8-14 | 160,2 | 259,1 | 0,940 | -16,9 | 25,0 | 80,1 | 61,8 | 0,71 | 26,6 | 7 |
| climatology_dow | 15-30 | 142,0 | 200,3 | 0,833 | +67,6 | 41,2 | 71,0 | 48,8 | 0,75 | 33,9 | 16 |
| moving_average_28d | all | 150,4 | 191,0 | 0,883 | +86,4 | 21,6 | 75,2 | 46,0 | 0,83 | 35,5 | 30 |
| moving_average_28d | 1-7 | 150,0 | 171,8 | 0,880 | +104,2 | 26,3 | 75,0 | 34,0 | 0,86 | 38,9 | 7 |
| moving_average_28d | 8-14 | 196,5 | 269,4 | 1,153 | +16,2 | 20,6 | 98,2 | 80,9 | 0,86 | 37,4 | 7 |
| moving_average_28d | 15-30 | 130,5 | 153,9 | 0,766 | +109,3 | 20,0 | 65,2 | 36,0 | 0,81 | 33,2 | 16 |
| prophet_xgb | all | 193,8 | 252,1 | 1,137 | -173,9 | 30,6 | 96,9 | 153,5 | 0,10 | 63,2 | 30 |
| prophet_xgb | 1-7 | 147,8 | 169,1 | 0,867 | -147,8 | 26,2 | 73,9 | 104,9 | 0,00 | 49,9 | 7 |
| prophet_xgb | 8-14 | 241,8 | 356,4 | 1,419 | -241,8 | 37,2 | 120,9 | 199,8 | 0,00 | 66,5 | 7 |
| prophet_xgb | 15-30 | 192,8 | 226,0 | 1,132 | -155,5 | 29,5 | 96,4 | 154,5 | 0,19 | 67,6 | 16 |
| seasonal_naive | all | 186,1 | 263,4 | 1,092 | +49,5 | 32,4 | 93,1 | 53,7 | 0,60 | 39,2 | 30 |
| seasonal_naive | 1-7 | 171,7 | 197,3 | 1,008 | +48,0 | 15,8 | 85,9 | 47,8 | 0,71 | 41,7 | 7 |
| seasonal_naive | 8-14 | 267,7 | 374,6 | 1,571 | -40,0 | 56,9 | 133,9 | 107,2 | 0,43 | 49,7 | 7 |
| seasonal_naive | 15-30 | 156,8 | 227,4 | 0,920 | +89,4 | 29,1 | 78,4 | 32,9 | 0,62 | 33,4 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 138,9). Vertailukohtien MAE: seasonal_naive 186,1, moving_average_28d 150,4, climatology_dow 138,9.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +161,7 | +54,9 … +261,7 | huonompi kuin vertailukohta | -1,164 | -1,814 … -0,412 | 103,8 | 74,7 % | 2,51 | 0,050 | 0,099 |
| prophet_xgb | +54,8 | +20,6 … +83,2 | huonompi kuin vertailukohta | -0,395 | -0,564 … -0,127 | 79,7 | 57,3 % | 2,73 | 0,002 | 0,006 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,30 (9/30) | 0,15 … 0,49 | liian kapea | -291,9 | -421,3 … -158,4 | -73,8 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,10 (3/30) | 0,02 … 0,27 | liian kapea | -173,9 | -236,9 … -126,7 | -44,0 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 300,6 | 300,6 | 299,0 | -1,7 | -0,6 % |
| prophet_xgb | 190,9 | 193,8 | 177,6 | -13,3 | -7,5 % |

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
| 2026-06-12 | perjantai | 1 113 | 249 | -864 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-22 | maanantai | 620 | 152 | -468 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-06-15 | maanantai | 513 | 91 | -422 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-02 | tiistai | 578 | 276 | -302 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-17 | keskiviikko | 436 | 161 | -275 | runsas sade 7,7 mm; malli sai klimatologiasään (horisontti 17 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 1 825 | 4 254 | -2 429 | -57,1 % | 1 378 – 2 134 | ei | 700 – 3 086 |
| climatology_dow | 4 874 | 4 254 | +620 | +14,6 % | 4 145 – 5 920 | kyllä | 2 112 – 8 810 |
| moving_average_28d | 5 159 | 4 254 | +905 | +21,3 % | 4 058 – 6 046 | kyllä | 901 – 9 592 |
| prophet_xgb | 2 907 | 4 254 | -1 347 | -31,7 % | 2 461 – 5 684 | kyllä | 834 – 6 534 |
| seasonal_naive | 3 401 | 4 254 | -853 | -20,1 % | 3 200 – 10 124 | kyllä | 1 164 – 9 882 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 86,7 | 108,6 | 0,758 | -81,0 | 13,0 | 43,3 | 46,5 | 0,27 | 91,5 ⚠ | 30 |
| baseline | 1-7 | 63,8 | 73,6 | 0,558 | -63,8 | 11,1 | 31,9 | 18,9 | 0,43 | 53,5 | 7 |
| baseline | 8-14 | 72,9 | 92,8 | 0,637 | -72,9 | 13,6 | 36,4 | 29,5 | 0,43 | 56,7 | 7 |
| baseline | 15-30 | 102,7 | 126,4 | 0,898 | -92,0 | 13,5 | 51,4 | 65,9 | 0,12 | 123,4 ⚠ | 16 |
| climatology_dow | all | 45,4 | 71,2 | 0,397 | +20,7 | 14,9 | 22,7 | 15,3 | 0,87 | 38,5 ⚠ | 30 |
| climatology_dow | 1-7 | 25,8 | 33,0 | 0,225 | +25,8 | 6,8 | 12,9 | 17,8 | 1,00 | 18,3 | 7 |
| climatology_dow | 8-14 | 41,9 | 52,2 | 0,366 | -7,6 | 9,8 | 20,9 | 12,3 | 0,86 | 28,3 | 7 |
| climatology_dow | 15-30 | 55,5 | 88,5 | 0,485 | +30,8 | 20,7 | 27,7 | 15,5 | 0,81 | 51,8 ⚠ | 16 |
| moving_average_28d | all | 71,4 | 93,3 | 0,624 | +30,2 | 15,7 | 35,7 | 17,9 | 0,73 | 60,6 ⚠ | 30 |
| moving_average_28d | 1-7 | 42,6 | 65,0 | 0,372 | +32,0 | 12,2 | 21,3 | 18,7 | 0,86 | 36,1 | 7 |
| moving_average_28d | 8-14 | 63,7 | 77,0 | 0,557 | -1,5 | 14,5 | 31,9 | 13,7 | 0,86 | 39,6 | 7 |
| moving_average_28d | 15-30 | 87,4 | 109,0 | 0,764 | +43,2 | 17,7 | 43,7 | 19,4 | 0,62 | 80,5 ⚠ | 16 |
| prophet_xgb | all | 60,8 | 77,1 | 0,531 | -44,9 | 12,8 | 30,4 | 24,8 | 0,60 | 88,9 ⚠ | 30 |
| prophet_xgb | 1-7 | 36,4 | 39,3 | 0,318 | -25,3 | 10,5 | 18,2 | 11,1 | 0,86 | 53,3 | 7 |
| prophet_xgb | 8-14 | 37,1 | 45,5 | 0,324 | -18,0 | 13,5 | 18,5 | 18,3 | 0,86 | 43,7 | 7 |
| prophet_xgb | 15-30 | 81,8 | 97,8 | 0,715 | -65,2 | 13,5 | 40,9 | 33,6 | 0,38 | 126,7 ⚠ | 16 |
| seasonal_naive | all | 62,4 | 76,0 | 0,546 | -28,4 | 14,0 | 31,2 | 19,9 | 0,83 | 57,9 ⚠ | 30 |
| seasonal_naive | 1-7 | 53,1 | 62,3 | 0,465 | -27,7 | 10,3 | 26,6 | 20,7 | 1,00 | 39,7 | 7 |
| seasonal_naive | 8-14 | 61,1 | 72,8 | 0,535 | -61,1 | 13,9 | 30,6 | 14,6 | 0,86 | 48,2 | 7 |
| seasonal_naive | 15-30 | 67,1 | 82,5 | 0,586 | -14,4 | 15,7 | 33,5 | 21,9 | 0,75 | 70,2 ⚠ | 16 |

⚠ sMAPE on merkitty epäluotettavaksi: testijaksolla on nollapäiviä (enimmillään 3 korissa). Nollapäivällä symmetrinen suhde saavuttaa kattonsa riippumatta siitä kuinka lähellä ennuste oli. sMAPEa ei käytetä verdiktin perustana.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 45,4). Vertailukohtien MAE: seasonal_naive 62,4, moving_average_28d 71,4, climatology_dow 45,4.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +41,3 | +8,1 … +71,4 | huonompi kuin vertailukohta | -0,910 | -2,335 … -0,109 | 45,8 | 100,9 % | 2,06 | 0,014 | 0,041 |
| prophet_xgb | +15,4 | -16,4 … +46,8 | ei havaittavaa eroa vertailukohtaan | -0,339 | -1,515 … 0,228 | 39,5 | 87,0 % | 0,74 | 0,524 | 0,524 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,27 (8/30) | 0,12 … 0,46 | liian kapea | -81,0 | -101,9 … -64,9 | -57,1 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,60 (18/30) | 0,41 … 0,77 | liian kapea | -44,9 | -72,2 … -20,9 | -31,7 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 85,1 | 86,7 | 90,0 | +4,9 | 5,4 % |
| prophet_xgb | 68,6 | 60,8 | 84,2 | +15,6 | 18,6 % |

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
| 2026-06-16 | tiistai | 316 | 81 | -235 | runsas sade 9,5 mm |
| 2026-06-09 | tiistai | 309 | 106 | -203 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-06-18 | torstai | 239 | 37 | -202 | malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-06-27 | lauantai | 207 | 37 | -170 | malli sai klimatologiasään (horisontti 27 vrk); viikonloppu |
| 2026-06-23 | tiistai | 219 | 51 | -168 | malli sai klimatologiasään (horisontti 23 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-06-27 | lauantai | 207 | 40 | -167 | malli sai klimatologiasään (horisontti 27 vrk); viikonloppu |
| 2026-06-24 | keskiviikko | 204 | 42 | -162 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-06-28 | sunnuntai | 151 | 0 | -151 | malli sai klimatologiasään (horisontti 28 vrk); viikonloppu |
| 2026-06-17 | keskiviikko | 189 | 55 | -134 | runsas sade 7,7 mm; malli sai klimatologiasään (horisontti 17 vrk) |
| 2026-06-25 | torstai | 183 | 50 | -133 | malli sai klimatologiasään (horisontti 25 vrk) |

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
