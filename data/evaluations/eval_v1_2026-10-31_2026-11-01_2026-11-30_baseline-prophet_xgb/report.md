# Ennusteen arviointiraportti: 2026-11-01 – 2026-11-30

Ajon tunniste: `eval_v1_2026-10-31_2026-11-01_2026-11-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-11-01–2026-11-30 (30 vrk), koulutus päättyy 2026-10-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 340,1 kävijän päivävirheen, päävertailukohta climatology_dow 342,2. Eroa ei havaittu: -2,1 kävijää päivässä (95 % väli -96,5…+78,4). Tämä otos (30 päivää) olisi erottanut vasta 63,7 kävijän eron, eli 18,6 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 16 603, toteuma 14 271, ero +16,3 %, 80 % väli 12 868–19 414. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 323,2 kävijän päivävirheen, päävertailukohta climatology_dow 342,2. Eroa ei havaittu: -19,0 kävijää päivässä (95 % väli -89,9…+43,4). Tämä otos (30 päivää) olisi erottanut vasta 50,8 kävijän eron, eli 14,8 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 15 916, toteuma 14 271, ero +11,5 %, 80 % väli 10 882–17 280. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 76,2 kävijän päivävirheen, päävertailukohta climatology_dow 78,0. Eroa ei havaittu: -1,9 kävijää päivässä (95 % väli -5,5…+2,9). Tämä otos (30 päivää) olisi erottanut vasta 10,0 kävijän eron, eli 12,8 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 4 550, toteuma 5 925, ero -23,2 %, 80 % väli 3 958–5 647. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 91,4 kävijän päivävirheen, päävertailukohta climatology_dow 78,0. Eroa ei havaittu: +13,3 kävijää päivässä (95 % väli -1,6…+36,2). Tämä otos (30 päivää) olisi erottanut vasta 19,3 kävijän eron, eli 24,7 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 3 526, toteuma 5 925, ero -40,5 %, 80 % väli 3 526–8 394. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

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
| 2 (Kaupungintalo) | 2026-01-01 | 304 | 13 | 12 | 89,66 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 16 603 | 14 271 | +2 332 | +16,3 % | 12 868 – 19 414 | kyllä | 8 696 – 24 274 |
| climatology_dow | 13 312 | 14 271 | -959 | -6,7 % | 11 210 – 15 457 | kyllä | 7 774 – 20 220 |
| moving_average_28d | 11 653 | 14 271 | -2 618 | -18,4 % | 9 295 – 13 522 | ei | 6 101 – 18 634 |
| prophet_xgb | 15 916 | 14 271 | +1 645 | +11,5 % | 10 882 – 17 280 | kyllä | 7 593 – 22 135 |
| seasonal_naive | 11 064 | 14 271 | -3 207 | -22,5 % | 9 390 – 14 854 | kyllä | 5 143 – 20 252 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** prophet_xgb (suhteellisten virheiden mediaani 0,73). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 340,1 | 429,7 | 1,969 | +77,7 | 120,2 | 170,1 | 85,5 | 0,43 | 86,6 ⚠ | 30 |
| baseline | 1-7 | 462,5 | 512,9 | 2,678 | +462,5 | 244,4 | 231,2 | 75,9 | 0,14 | 167,0 ⚠ | 7 |
| baseline | 8-14 | 546,8 | 624,5 | 3,166 | +79,8 | 171,3 | 273,4 | 184,1 | 0,14 | 129,0 ⚠ | 7 |
| baseline | 15-30 | 196,2 | 246,0 | 1,136 | -91,5 | 43,5 | 98,1 | 46,5 | 0,69 | 32,9 | 16 |
| climatology_dow | all | 342,2 | 436,3 | 1,981 | -32,0 | 107,2 | 171,1 | 118,8 | 0,30 | 92,5 ⚠ | 30 |
| climatology_dow | 1-7 | 404,5 | 436,2 | 2,342 | +404,5 | 214,5 | 202,2 | 69,4 | 0,14 | 168,8 ⚠ | 7 |
| climatology_dow | 8-14 | 506,1 | 640,4 | 2,930 | -78,0 | 146,9 | 253,0 | 212,8 | 0,14 | 131,9 ⚠ | 7 |
| climatology_dow | 15-30 | 243,3 | 306,9 | 1,409 | -202,8 | 42,9 | 121,7 | 99,3 | 0,44 | 42,0 | 16 |
| moving_average_28d | all | 359,6 | 468,2 | 2,082 | -87,3 | 91,6 | 179,8 | 138,4 | 0,27 | 98,6 ⚠ | 30 |
| moving_average_28d | 1-7 | 343,0 | 356,5 | 1,986 | +343,0 | 160,1 | 171,5 | 57,3 | 0,14 | 171,0 ⚠ | 7 |
| moving_average_28d | 8-14 | 556,5 | 724,1 | 3,222 | -139,4 | 131,2 | 278,2 | 264,5 | 0,14 | 140,1 ⚠ | 7 |
| moving_average_28d | 15-30 | 280,7 | 355,1 | 1,625 | -252,7 | 44,3 | 140,3 | 118,7 | 0,38 | 48,7 | 16 |
| prophet_xgb | all | 323,2 | 416,3 | 1,871 | +54,8 | 105,5 | 161,6 | 96,0 | 0,37 | 86,2 ⚠ | 30 |
| prophet_xgb | 1-7 | 431,5 | 476,3 | 2,498 | +417,4 | 207,3 | 215,8 | 70,9 | 0,14 | 168,4 ⚠ | 7 |
| prophet_xgb | 8-14 | 517,2 | 621,8 | 2,994 | +16,5 | 146,1 | 258,6 | 196,7 | 0,14 | 127,8 ⚠ | 7 |
| prophet_xgb | 15-30 | 190,9 | 237,7 | 1,105 | -87,0 | 43,1 | 95,4 | 62,8 | 0,56 | 32,1 | 16 |
| seasonal_naive | all | 357,4 | 469,0 | 2,069 | -106,9 | 82,1 | 178,7 | 130,2 | 0,37 | 102,1 ⚠ | 30 |
| seasonal_naive | 1-7 | 324,6 | 345,5 | 1,879 | +324,6 | 130,9 | 162,3 | 61,7 | 0,14 | 171,0 ⚠ | 7 |
| seasonal_naive | 8-14 | 527,3 | 720,2 | 3,053 | -157,9 | 112,7 | 263,6 | 273,0 | 0,14 | 140,2 ⚠ | 7 |
| seasonal_naive | 15-30 | 297,5 | 365,1 | 1,722 | -273,4 | 47,3 | 148,8 | 97,6 | 0,56 | 55,3 | 16 |

⚠ sMAPE on merkitty epäluotettavaksi: testijaksolla on nollapäiviä (enimmillään 6 korissa). Nollapäivällä symmetrinen suhde saavuttaa kattonsa riippumatta siitä kuinka lähellä ennuste oli. sMAPEa ei käytetä verdiktin perustana.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 342,2). Vertailukohtien MAE: seasonal_naive 357,4, moving_average_28d 359,6, climatology_dow 342,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -2,1 | -96,5 … +78,4 | ei havaittavaa eroa vertailukohtaan | 0,006 | -0,224 … 0,238 | 63,7 | 18,6 % | -0,04 | 0,968 | 1,000 |
| prophet_xgb | -19,0 | -89,9 … +43,4 | ei havaittavaa eroa vertailukohtaan | 0,056 | -0,126 … 0,224 | 50,8 | 14,8 % | -0,50 | 0,625 | 1,000 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,43 (13/30) | 0,25 … 0,63 | liian kapea | +77,7 | -221,8 … +375,3 | +16,3 % | ei systemaattista harhaa |
| prophet_xgb | 0,37 (11/30) | 0,20 … 0,56 | liian kapea | +54,8 | -243,3 … +335,7 | +11,5 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 337,2 | 340,1 | 338,5 | +1,3 | 0,4 % |
| prophet_xgb | 330,7 | 323,2 | 326,5 | -4,2 | -1,3 % |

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
| 2026-11-07 | lauantai | 0 | 746 | +746 | toteuma 0, venue todennäköisesti kiinni; viikonloppu |
| 2026-11-10 | tiistai | 0 | 647 | +647 | toteuma 0, venue todennäköisesti kiinni |
| 2026-11-05 | torstai | 0 | 627 | +627 | toteuma 0, venue todennäköisesti kiinni |
| 2026-11-06 | perjantai | 3 | 581 | +578 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-14 | lauantai | 2 027 | 743 | -1 284 | viikonloppu |
| 2026-11-07 | lauantai | 0 | 723 | +723 | toteuma 0, venue todennäköisesti kiinni; viikonloppu |
| 2026-11-06 | perjantai | 3 | 577 | +574 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-10 | tiistai | 0 | 540 | +540 | toteuma 0, venue todennäköisesti kiinni |
| 2026-11-15 | sunnuntai | 994 | 462 | -532 | viikonloppu |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4 550 | 5 925 | -1 374 | -23,2 % | 3 958 – 5 647 | ei | 2 338 – 8 098 |
| climatology_dow | 4 661 | 5 925 | -1 264 | -21,3 % | 3 891 – 4 904 | ei | 2 297 – 7 213 |
| moving_average_28d | 3 495 | 5 925 | -2 430 | -41,0 % | 2 825 – 3 651 | ei | 395 – 5 668 |
| prophet_xgb | 3 526 | 5 925 | -2 399 | -40,5 % | 3 526 – 8 394 | kyllä | 1 950 – 8 248 |
| seasonal_naive | 2 471 | 5 925 | -3 454 | -58,3 % | 2 306 – 15 150 | kyllä | 1 158 – 4 896 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 76,2 | 128,6 | 0,849 | -45,8 | 12,3 | 38,1 | 27,1 | 0,73 | 39,2 | 30 |
| baseline | 1-7 | 75,5 | 105,0 | 0,842 | -43,7 | 11,6 | 37,7 | 29,1 | 0,71 | 38,3 | 7 |
| baseline | 8-14 | 56,5 | 77,5 | 0,630 | -9,7 | 9,2 | 28,3 | 15,0 | 0,71 | 40,3 | 7 |
| baseline | 15-30 | 85,1 | 153,4 | 0,949 | -62,6 | 14,0 | 42,5 | 31,5 | 0,75 | 39,1 | 16 |
| climatology_dow | all | 78,0 | 127,7 | 0,870 | -42,1 | 12,2 | 39,0 | 29,6 | 0,73 | 40,7 | 30 |
| climatology_dow | 1-7 | 77,9 | 95,9 | 0,868 | -25,5 | 10,8 | 38,9 | 19,6 | 0,57 | 45,3 | 7 |
| climatology_dow | 8-14 | 61,4 | 79,3 | 0,685 | -9,0 | 9,2 | 30,7 | 14,3 | 0,86 | 41,1 | 7 |
| climatology_dow | 15-30 | 85,4 | 154,4 | 0,952 | -63,9 | 14,2 | 42,7 | 40,6 | 0,75 | 38,5 | 16 |
| moving_average_28d | all | 118,9 | 169,6 | 1,326 | -81,0 | 18,7 | 59,5 | 59,7 | 0,47 | 70,4 | 30 |
| moving_average_28d | 1-7 | 104,6 | 137,0 | 1,167 | -69,6 | 17,6 | 52,3 | 44,9 | 0,57 | 61,5 | 7 |
| moving_average_28d | 8-14 | 95,8 | 122,0 | 1,068 | -53,1 | 15,9 | 47,9 | 38,5 | 0,43 | 67,5 | 7 |
| moving_average_28d | 15-30 | 135,2 | 198,0 | 1,508 | -98,2 | 20,5 | 67,6 | 75,5 | 0,44 | 75,6 | 16 |
| prophet_xgb | all | 91,4 | 149,7 | 1,019 | -80,0 | 13,4 | 45,7 | 27,5 | 0,70 | 62,1 | 30 |
| prophet_xgb | 1-7 | 75,8 | 111,2 | 0,846 | -60,7 | 13,4 | 37,9 | 27,5 | 0,57 | 61,2 | 7 |
| prophet_xgb | 8-14 | 62,2 | 87,4 | 0,694 | -35,4 | 9,8 | 31,1 | 11,8 | 0,71 | 41,2 | 7 |
| prophet_xgb | 15-30 | 110,9 | 182,5 | 1,237 | -107,9 | 14,9 | 55,4 | 34,3 | 0,75 | 71,6 | 16 |
| seasonal_naive | all | 120,4 | 191,7 | 1,343 | -115,1 | 15,9 | 60,2 | 75,4 | 0,57 | 71,1 | 30 |
| seasonal_naive | 1-7 | 112,7 | 165,4 | 1,257 | -101,9 | 14,3 | 56,4 | 72,3 | 0,43 | 73,3 | 7 |
| seasonal_naive | 8-14 | 90,4 | 144,2 | 1,009 | -85,3 | 12,9 | 45,2 | 54,2 | 0,71 | 57,1 | 7 |
| seasonal_naive | 15-30 | 136,9 | 218,8 | 1,527 | -134,0 | 17,9 | 68,4 | 86,0 | 0,56 | 76,2 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 78,0). Vertailukohtien MAE: seasonal_naive 120,4, moving_average_28d 118,9, climatology_dow 78,0.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -1,9 | -5,5 … +2,9 | ei havaittavaa eroa vertailukohtaan | 0,024 | -0,041 … 0,065 | 10,0 | 12,8 % | -0,62 | 0,378 | 1,000 |
| prophet_xgb | +13,3 | -1,6 … +36,2 | ei havaittavaa eroa vertailukohtaan | -0,171 | -0,399 … 0,024 | 19,3 | 24,7 % | 1,18 | 0,303 | 1,000 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,73 (22/30) | 0,54 … 0,88 | kalibroitu | -45,8 | -95,6 … -12,5 | -23,2 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,70 (21/30) | 0,51 … 0,85 | kalibroitu | -80,0 | -140,9 … -40,2 | -40,5 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 76,8 | 76,2 | 79,3 | +2,5 | 3,2 % |
| prophet_xgb | 90,4 | 91,4 | 97,0 | +6,6 | 6,8 % |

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
| 2026-11-19 | torstai | 713 | 195 | -518 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 214 | -203 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-04 | keskiviikko | 363 | 161 | -202 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-24 | tiistai | 384 | 192 | -192 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-10 | tiistai | 359 | 187 | -172 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-11-19 | torstai | 713 | 132 | -581 | malli sai klimatologiasään (horisontti 19 vrk) |
| 2026-11-18 | keskiviikko | 417 | 139 | -278 | runsas sade 7,9 mm; malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-11-24 | tiistai | 384 | 147 | -237 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-11-04 | keskiviikko | 363 | 145 | -218 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-11-03 | tiistai | 344 | 158 | -186 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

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
