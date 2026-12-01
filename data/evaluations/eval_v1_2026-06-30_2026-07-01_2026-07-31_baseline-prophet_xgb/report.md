# Ennusteen arviointiraportti: 2026-07-01 – 2026-07-31

Ajon tunniste: `eval_v1_2026-06-30_2026-07-01_2026-07-31_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-07-01–2026-07-31 (31 vrk), koulutus päättyy 2026-06-30, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 169,7 kävijän päivävirheen, päävertailukohta climatology_dow 156,2. Eroa ei havaittu: +13,4 kävijää päivässä (95 % väli -23,7…+62,2). Tämä otos (31 päivää) olisi erottanut vasta 44,6 kävijän eron, eli 28,6 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 12 124, toteuma 16 994, ero -28,7 %, 80 % väli 9 861–13 606. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 161,8 kävijän päivävirheen, päävertailukohta climatology_dow 156,2. Eroa ei havaittu: +5,6 kävijää päivässä (95 % väli -11,9…+29,6). Tämä otos (31 päivää) olisi erottanut vasta 23,6 kävijän eron, eli 15,1 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 13 075, toteuma 16 994, ero -23,1 %, 80 % väli 9 163–28 942. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 132,3 kävijän päivävirheen, päävertailukohta climatology_dow 56,8. Malli häviää vertailukohdalle tilastollisesti: ero +75,6 kävijää päivässä (95 % väli +54,7…+95,9). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 26,3 kävijän eron, eli 46,3 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 2 421, toteuma 6 276, ero -61,4 %, 80 % väli 2 315–3 630. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 86,6 kävijän päivävirheen, päävertailukohta climatology_dow 56,8. Malli häviää vertailukohdalle tilastollisesti: ero +29,9 kävijää päivässä (95 % väli +14,1…+49,7). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (30 päivää) olisi erottanut vasta 19,2 kävijän eron, eli 33,9 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 3 804, toteuma 6 276, ero -39,4 %, 80 % väli 3 443–8 929. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-06-30**
- Testijakso: **2026-07-01 – 2026-07-31** (31 vrk, horisontit 1–31)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 181 | 21 | 12 | 170,78 |
| 2 (Kaupungintalo) | 2026-01-01 | 179 | 13 | 12 | 107,29 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 12 124 | 16 994 | -4 870 | -28,7 % | 9 861 – 13 606 | ei | 6 492 – 18 854 |
| climatology_dow | 13 653 | 16 994 | -3 341 | -19,7 % | 12 632 – 16 257 | ei | 8 698 – 23 914 |
| moving_average_28d | 12 174 | 16 994 | -4 820 | -28,4 % | 9 329 – 12 220 | ei | 6 036 – 17 391 |
| prophet_xgb | 13 075 | 16 994 | -3 919 | -23,1 % | 9 163 – 28 942 | kyllä | 5 391 – 29 617 |
| seasonal_naive | 11 228 | 16 994 | -5 766 | -33,9 % | 9 806 – 14 102 | ei | 5 617 – 20 263 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 169,7 | 209,7 | 0,993 | -157,1 | 33,9 | 84,8 | 40,2 | 0,61 | 34,3 | 31 |
| baseline | 1-7 | 108,3 | 164,5 | 0,634 | -102,1 | 28,2 | 54,1 | 28,1 | 0,86 | 20,6 | 7 |
| baseline | 8-14 | 153,0 | 169,0 | 0,896 | -129,1 | 28,9 | 76,5 | 29,7 | 0,57 | 33,8 | 7 |
| baseline | 15-30 | 201,8 | 239,3 | 1,182 | -191,3 | 38,3 | 100,9 | 49,5 | 0,53 | 40,3 | 17 |
| climatology_dow | all | 156,2 | 194,9 | 0,915 | -107,8 | 27,7 | 78,1 | 37,5 | 0,84 | 30,4 | 31 |
| climatology_dow | 1-7 | 167,5 | 225,4 | 0,981 | -58,8 | 25,1 | 83,7 | 50,1 | 0,71 | 31,5 | 7 |
| climatology_dow | 8-14 | 162,1 | 175,4 | 0,949 | -62,5 | 21,8 | 81,0 | 32,8 | 1,00 | 33,5 | 7 |
| climatology_dow | 15-30 | 149,2 | 188,9 | 0,874 | -146,6 | 31,2 | 74,6 | 34,2 | 0,82 | 28,8 | 17 |
| moving_average_28d | all | 164,7 | 209,2 | 0,964 | -155,5 | 35,3 | 82,3 | 57,8 | 0,55 | 31,9 | 31 |
| moving_average_28d | 1-7 | 137,6 | 200,5 | 0,805 | -106,9 | 28,7 | 68,8 | 56,9 | 0,71 | 26,6 | 7 |
| moving_average_28d | 8-14 | 120,7 | 148,6 | 0,707 | -110,6 | 29,8 | 60,3 | 16,9 | 0,71 | 25,1 | 7 |
| moving_average_28d | 15-30 | 194,0 | 232,8 | 1,136 | -194,0 | 40,3 | 97,0 | 75,0 | 0,41 | 37,0 | 17 |
| prophet_xgb | all | 161,8 | 201,0 | 0,948 | -126,4 | 37,4 | 80,9 | 46,5 | 0,87 | 33,2 | 31 |
| prophet_xgb | 1-7 | 150,2 | 195,8 | 0,879 | -84,7 | 30,2 | 75,1 | 53,3 | 1,00 | 29,4 | 7 |
| prophet_xgb | 8-14 | 170,8 | 183,8 | 1,000 | -104,9 | 32,3 | 85,4 | 34,3 | 0,57 | 38,0 | 7 |
| prophet_xgb | 15-30 | 163,0 | 209,7 | 0,954 | -152,4 | 42,5 | 81,5 | 48,7 | 0,94 | 32,7 | 17 |
| seasonal_naive | all | 188,8 | 227,4 | 1,105 | -186,0 | 36,7 | 94,4 | 29,7 | 0,77 | 38,5 | 31 |
| seasonal_naive | 1-7 | 145,9 | 214,3 | 0,854 | -137,9 | 31,0 | 72,9 | 31,9 | 0,71 | 28,9 | 7 |
| seasonal_naive | 8-14 | 145,9 | 171,2 | 0,854 | -141,6 | 33,0 | 72,9 | 16,0 | 1,00 | 32,1 | 7 |
| seasonal_naive | 15-30 | 224,1 | 251,6 | 1,312 | -224,1 | 40,6 | 112,1 | 34,5 | 0,71 | 45,0 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 156,2). Vertailukohtien MAE: seasonal_naive 188,8, moving_average_28d 164,7, climatology_dow 156,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +13,4 | -23,7 … +62,2 | ei havaittavaa eroa vertailukohtaan | -0,086 | -0,406 … 0,129 | 44,6 | 28,6 % | 0,52 | 0,632 | 1,000 |
| prophet_xgb | +5,6 | -11,9 … +29,6 | ei havaittavaa eroa vertailukohtaan | -0,036 | -0,193 … 0,065 | 23,6 | 15,1 % | 0,46 | 0,651 | 1,000 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,61 (19/31) | 0,42 … 0,78 | liian kapea | -157,1 | -216,0 … -137,6 | -28,7 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,87 (27/31) | 0,70 … 0,96 | kalibroitu | -126,4 | -178,5 … -108,5 | -23,1 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 159,0 | 169,7 | 179,8 | +20,9 | 11,6 % |
| prophet_xgb | 151,4 | 161,8 | 167,3 | +16,0 | 9,5 % |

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
| 2026-07-27 | maanantai | 804 | 343 | -461 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-07-15 | keskiviikko | 703 | 317 | -386 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-07-18 | lauantai | 826 | 464 | -362 | malli sai klimatologiasään (horisontti 18 vrk); viikonloppu |
| 2026-07-25 | lauantai | 788 | 440 | -348 | runsas sade 12,6 mm; malli sai klimatologiasään (horisontti 25 vrk); viikonloppu |
| 2026-07-06 | maanantai | 755 | 413 | -342 | runsas sade 5,8 mm |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-07-27 | maanantai | 804 | 322 | -482 | malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-07-15 | keskiviikko | 703 | 296 | -407 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-07-06 | maanantai | 755 | 388 | -367 | runsas sade 5,8 mm |
| 2026-07-20 | maanantai | 610 | 286 | -324 | malli sai klimatologiasään (horisontti 20 vrk) |
| 2026-07-13 | maanantai | 573 | 287 | -286 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 2 421 | 6 276 | -3 855 | -61,4 % | 2 315 – 3 630 | ei | 996 – 5 546 |
| climatology_dow | 4 921 | 6 276 | -1 355 | -21,6 % | 4 110 – 5 682 | ei | 2 113 – 8 214 |
| moving_average_28d | 4 341 | 6 276 | -1 935 | -30,8 % | 3 296 – 4 877 | ei | 611 – 7 732 |
| prophet_xgb | 3 804 | 6 276 | -2 472 | -39,4 % | 3 443 – 8 929 | kyllä | 1 267 – 10 114 |
| seasonal_naive | 4 548 | 6 276 | -1 728 | -27,5 % | 4 145 – 12 086 | kyllä | 1 578 – 10 847 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 132,3 | 154,9 | 1,233 | -128,5 | 18,0 | 66,2 | 44,0 | 0,37 | 87,9 | 30 |
| baseline | 1-7 | 70,3 | 90,7 | 0,655 | -60,9 | 13,9 | 35,1 | 14,6 | 0,57 | 63,2 | 7 |
| baseline | 8-14 | 111,9 | 130,6 | 1,043 | -109,5 | 16,2 | 56,0 | 49,0 | 0,43 | 77,0 | 7 |
| baseline | 15-30 | 168,4 | 184,1 | 1,570 | -166,4 | 20,6 | 84,2 | 54,8 | 0,25 | 103,4 | 16 |
| climatology_dow | all | 56,8 | 72,4 | 0,529 | -45,2 | 14,2 | 28,4 | 8,9 | 0,83 | 36,5 | 30 |
| climatology_dow | 1-7 | 37,9 | 50,4 | 0,354 | -2,5 | 10,2 | 19,0 | 11,2 | 0,86 | 39,4 | 7 |
| climatology_dow | 8-14 | 42,1 | 57,6 | 0,392 | -34,8 | 12,4 | 21,0 | 8,0 | 0,86 | 29,8 | 7 |
| climatology_dow | 15-30 | 71,4 | 85,2 | 0,666 | -68,3 | 16,7 | 35,7 | 8,3 | 0,81 | 38,2 | 16 |
| moving_average_28d | all | 100,9 | 115,6 | 0,941 | -64,5 | 20,3 | 50,5 | 22,5 | 0,50 | 63,3 | 30 |
| moving_average_28d | 1-7 | 62,8 | 90,8 | 0,586 | -20,1 | 17,1 | 31,4 | 17,7 | 0,71 | 48,6 | 7 |
| moving_average_28d | 8-14 | 90,6 | 101,6 | 0,845 | -52,4 | 19,2 | 45,3 | 14,0 | 0,71 | 61,0 | 7 |
| moving_average_28d | 15-30 | 122,1 | 130,1 | 1,138 | -89,2 | 22,2 | 61,0 | 28,4 | 0,31 | 70,8 | 16 |
| prophet_xgb | all | 86,6 | 106,8 | 0,808 | -82,4 | 16,7 | 43,3 | 27,3 | 0,77 | 61,4 | 30 |
| prophet_xgb | 1-7 | 57,9 | 74,2 | 0,539 | -41,6 | 12,9 | 28,9 | 16,2 | 0,71 | 66,1 | 7 |
| prophet_xgb | 8-14 | 94,9 | 119,5 | 0,884 | -94,9 | 15,9 | 47,4 | 43,5 | 0,43 | 84,8 | 7 |
| prophet_xgb | 15-30 | 95,6 | 112,9 | 0,891 | -94,8 | 18,7 | 47,8 | 25,0 | 0,94 | 49,1 | 16 |
| seasonal_naive | all | 68,9 | 89,5 | 0,642 | -57,6 | 15,8 | 34,4 | 17,1 | 0,93 | 40,4 | 30 |
| seasonal_naive | 1-7 | 55,4 | 78,2 | 0,517 | -14,0 | 12,0 | 27,7 | 26,8 | 0,86 | 47,3 | 7 |
| seasonal_naive | 8-14 | 49,7 | 63,0 | 0,463 | -46,3 | 14,1 | 24,9 | 14,0 | 1,00 | 31,1 | 7 |
| seasonal_naive | 15-30 | 83,1 | 102,9 | 0,775 | -81,6 | 18,2 | 41,6 | 14,2 | 0,94 | 41,5 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 56,8). Vertailukohtien MAE: seasonal_naive 68,9, moving_average_28d 100,9, climatology_dow 56,8.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | +75,6 | +54,7 … +95,9 | huonompi kuin vertailukohta | -1,331 | -1,532 … -1,004 | 26,3 | 46,3 % | 5,44 | 0,000 | 0,002 |
| prophet_xgb | +29,9 | +14,1 … +49,7 | huonompi kuin vertailukohta | -0,526 | -0,933 … -0,197 | 19,2 | 33,9 % | 2,88 | 0,056 | 0,168 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,37 (11/30) | 0,20 … 0,56 | liian kapea | -128,5 | -166,7 … -98,7 | -61,4 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,77 (23/30) | 0,58 … 0,90 | kalibroitu | -82,4 | -109,1 … -71,3 | -39,4 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 131,4 | 132,3 | 128,5 | -2,9 | -2,2 % |
| prophet_xgb | 87,1 | 86,6 | 76,9 | -10,2 | -13,3 % |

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
| 2026-07-28 | tiistai | 387 | 81 | -306 | runsas sade 13,9 mm; malli sai klimatologiasään (horisontti 28 vrk) |
| 2026-07-15 | keskiviikko | 309 | 73 | -236 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-07-22 | keskiviikko | 304 | 84 | -220 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-07-17 | perjantai | 281 | 68 | -213 | malli sai klimatologiasään (horisontti 17 vrk) |
| 2026-07-21 | tiistai | 291 | 81 | -210 | malli sai klimatologiasään (horisontti 21 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-07-15 | keskiviikko | 309 | 80 | -229 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-07-08 | keskiviikko | 315 | 92 | -223 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-07-28 | tiistai | 387 | 208 | -179 | runsas sade 13,9 mm; malli sai klimatologiasään (horisontti 28 vrk) |
| 2026-07-12 | sunnuntai | 203 | 38 | -165 | viikonloppu |
| 2026-07-19 | sunnuntai | 231 | 83 | -148 | malli sai klimatologiasään (horisontti 19 vrk); viikonloppu |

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
- **Venue 2: testijaksolta puuttuu 1 päivää**, joilta ei ole havaintoa.
