# Ennusteen arviointiraportti: 2026-09-01 – 2026-09-30

Ajon tunniste: `eval_v1_2026-08-31_2026-09-01_2026-09-30_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-09-01–2026-09-30 (30 vrk), koulutus päättyy 2026-08-31, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 165,3 kävijän päivävirheen, päävertailukohta climatology_dow 185,3. Eroa ei havaittu: -20,0 kävijää päivässä (95 % väli -50,3…+9,0). Tämä otos (30 päivää) olisi erottanut vasta 38,9 kävijän eron, eli 21,0 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 11 885, toteuma 14 437, ero -17,7 %, 80 % väli 10 765–16 322. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 168,6 kävijän päivävirheen, päävertailukohta climatology_dow 185,3. Eroa ei havaittu: -16,6 kävijää päivässä (95 % väli -38,5…+2,2). Tämä otos (30 päivää) olisi erottanut vasta 29,3 kävijän eron, eli 15,8 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 12 631, toteuma 14 437, ero -12,5 %, 80 % väli 11 775–30 664. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 60,2 kävijän päivävirheen, päävertailukohta climatology_dow 63,2. Eroa ei havaittu: -2,9 kävijää päivässä (95 % väli -9,5…+2,3). Tämä otos (30 päivää) olisi erottanut vasta 15,9 kävijän eron, eli 25,1 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 4 310, toteuma 4 894, ero -11,9 %, 80 % väli 4 310–25 896. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 69,9 kävijän päivävirheen, päävertailukohta climatology_dow 63,2. Eroa ei havaittu: +6,8 kävijää päivässä (95 % väli -4,5…+19,5). Tämä otos (30 päivää) olisi erottanut vasta 23,5 kävijän eron, eli 37,2 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 3 919, toteuma 4 894, ero -19,9 %, 80 % väli 3 919–8 002. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-08-31**
- Testijakso: **2026-09-01 – 2026-09-30** (30 vrk, horisontit 1–30)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 243 | 21 | 12 | 168,22 |
| 2 (Kaupungintalo) | 2026-01-01 | 240 | 13 | 12 | 93,49 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 11 885 | 14 437 | -2 552 | -17,7 % | 10 765 – 16 322 | kyllä | 6 797 – 21 657 |
| climatology_dow | 13 589 | 14 437 | -848 | -5,9 % | 13 143 – 16 964 | kyllä | 8 916 – 23 816 |
| moving_average_28d | 13 146 | 14 437 | -1 291 | -8,9 % | 11 729 – 16 008 | kyllä | 7 400 – 21 938 |
| prophet_xgb | 12 631 | 14 437 | -1 806 | -12,5 % | 11 775 – 30 664 | kyllä | 6 670 – 29 876 |
| seasonal_naive | 10 640 | 14 437 | -3 797 | -26,3 % | 10 219 – 14 454 | kyllä | 5 571 – 20 624 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 165,3 | 253,2 | 0,983 | -85,1 | 26,1 | 82,6 | 50,4 | 0,80 | 32,4 | 30 |
| baseline | 1-7 | 80,8 | 94,2 | 0,480 | +76,0 | 9,3 | 40,4 | 27,3 | 0,86 | 25,2 | 7 |
| baseline | 8-14 | 114,8 | 160,9 | 0,683 | -61,4 | 17,9 | 57,4 | 35,6 | 0,86 | 27,0 | 7 |
| baseline | 15-30 | 224,3 | 324,0 | 1,333 | -165,9 | 37,1 | 112,2 | 67,0 | 0,75 | 37,9 | 16 |
| climatology_dow | all | 185,3 | 260,2 | 1,101 | -28,3 | 29,1 | 92,6 | 61,9 | 0,63 | 36,5 | 30 |
| climatology_dow | 1-7 | 136,4 | 149,3 | 0,811 | +136,4 | 13,8 | 68,2 | 43,8 | 0,57 | 36,7 | 7 |
| climatology_dow | 8-14 | 161,6 | 180,7 | 0,961 | +42,4 | 28,9 | 80,8 | 37,5 | 0,57 | 36,3 | 7 |
| climatology_dow | 15-30 | 217,0 | 320,8 | 1,290 | -131,2 | 35,9 | 108,5 | 80,5 | 0,69 | 36,5 | 16 |
| moving_average_28d | all | 189,0 | 259,5 | 1,124 | -43,0 | 28,3 | 94,5 | 59,8 | 0,73 | 38,3 | 30 |
| moving_average_28d | 1-7 | 120,6 | 144,8 | 0,717 | +120,6 | 19,5 | 60,3 | 35,6 | 0,71 | 34,7 | 7 |
| moving_average_28d | 8-14 | 137,1 | 150,8 | 0,815 | +26,6 | 15,7 | 68,5 | 31,4 | 0,86 | 32,8 | 7 |
| moving_average_28d | 15-30 | 241,6 | 327,4 | 1,436 | -145,1 | 37,6 | 120,8 | 82,8 | 0,69 | 42,4 | 16 |
| prophet_xgb | all | 168,6 | 254,9 | 1,002 | -60,2 | 26,9 | 84,3 | 55,6 | 0,87 | 33,1 | 30 |
| prophet_xgb | 1-7 | 90,5 | 107,0 | 0,538 | +90,5 | 9,3 | 45,3 | 70,3 | 1,00 | 26,0 | 7 |
| prophet_xgb | 8-14 | 134,3 | 160,4 | 0,798 | -26,8 | 19,6 | 67,1 | 34,3 | 0,86 | 31,9 | 7 |
| prophet_xgb | 15-30 | 217,8 | 324,9 | 1,295 | -140,8 | 37,8 | 108,9 | 58,5 | 0,81 | 36,7 | 16 |
| seasonal_naive | all | 192,1 | 290,9 | 1,142 | -126,6 | 30,8 | 96,0 | 72,1 | 0,80 | 38,9 | 30 |
| seasonal_naive | 1-7 | 62,3 | 76,6 | 0,370 | +34,9 | 12,4 | 31,1 | 35,5 | 1,00 | 20,9 | 7 |
| seasonal_naive | 8-14 | 110,3 | 162,5 | 0,656 | -59,1 | 22,8 | 55,1 | 27,5 | 1,00 | 24,6 | 7 |
| seasonal_naive | 15-30 | 284,7 | 380,2 | 1,692 | -226,7 | 42,5 | 142,3 | 107,5 | 0,62 | 52,9 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 185,3). Vertailukohtien MAE: seasonal_naive 192,1, moving_average_28d 189,0, climatology_dow 185,3.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -20,0 | -50,3 … +9,0 | ei havaittavaa eroa vertailukohtaan | 0,108 | -0,048 … 0,283 | 38,9 | 21,0 % | -1,03 | 0,330 | 1,000 |
| prophet_xgb | -16,6 | -38,5 … +2,2 | ei havaittavaa eroa vertailukohtaan | 0,090 | -0,011 … 0,210 | 29,3 | 15,8 % | -1,21 | 0,285 | 1,000 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,80 (24/30) | 0,61 … 0,92 | kalibroitu | -85,1 | -238,6 … -6,8 | -17,7 % | aliarvioi systemaattisesti |
| prophet_xgb | 0,87 (26/30) | 0,69 … 0,96 | kalibroitu | -60,2 | -219,6 … +19,1 | -12,5 % | ei systemaattista harhaa |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 178,7 | 165,3 | 167,7 | -11,0 | -6,6 % |
| prophet_xgb | 182,8 | 168,6 | 179,1 | -3,7 | -2,1 % |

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
| 2026-09-17 | torstai | 1 226 | 428 | -798 | malli sai klimatologiasään (horisontti 17 vrk) |
| 2026-09-23 | keskiviikko | 996 | 406 | -590 | malli sai klimatologiasään (horisontti 23 vrk) |
| 2026-09-22 | tiistai | 1 012 | 448 | -564 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-09-18 | perjantai | 845 | 481 | -364 | malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-09-21 | maanantai | 745 | 397 | -348 | malli sai klimatologiasään (horisontti 21 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-09-17 | torstai | 1 226 | 455 | -771 | malli sai klimatologiasään (horisontti 17 vrk) |
| 2026-09-23 | keskiviikko | 996 | 393 | -603 | malli sai klimatologiasään (horisontti 23 vrk) |
| 2026-09-22 | tiistai | 1 012 | 428 | -584 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-09-18 | perjantai | 845 | 446 | -399 | malli sai klimatologiasään (horisontti 18 vrk) |
| 2026-09-10 | torstai | 658 | 340 | -318 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4 310 | 4 894 | -584 | -11,9 % | 4 310 – 25 896 | kyllä | 2 083 – 11 139 |
| climatology_dow | 5 116 | 4 894 | +222 | +4,5 % | 4 501 – 5 825 | kyllä | 2 579 – 8 151 |
| moving_average_28d | 4 798 | 4 894 | -96 | -2,0 % | 4 118 – 5 865 | kyllä | 482 – 8 956 |
| prophet_xgb | 3 919 | 4 894 | -975 | -19,9 % | 3 919 – 8 002 | kyllä | 1 796 – 10 090 |
| seasonal_naive | 4 448 | 4 894 | -446 | -9,1 % | 3 994 – 6 304 | kyllä | 2 162 – 8 020 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

⚠ **Näiden mallien väli ei ole kalibroitu:** baseline (suhteellisten virheiden mediaani 1,28). Sisäkkäisen backtestin mallit on koulutettu lyhyemmällä ja huonommalla aineistolla kuin ulompi malli, joten niiden virheissä on tasosiirtymä eikä pelkkää hajontaa. Väli perii sen. Lue kokonaismäärän ero ja bias erikseen, älä väliä.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 60,2 | 87,2 | 0,644 | -19,5 | 11,8 | 30,1 | 23,1 | 0,90 | 39,5 | 30 |
| baseline | 1-7 | 76,6 | 109,7 | 0,819 | -44,4 | 11,9 | 38,3 | 20,9 | 0,86 | 36,5 | 7 |
| baseline | 8-14 | 51,3 | 87,4 | 0,549 | -29,7 | 11,2 | 25,6 | 24,4 | 1,00 | 31,7 | 7 |
| baseline | 15-30 | 57,0 | 75,2 | 0,610 | -4,1 | 12,0 | 28,5 | 23,5 | 0,88 | 44,3 | 16 |
| climatology_dow | all | 63,2 | 84,9 | 0,676 | +7,4 | 11,8 | 31,6 | 16,4 | 0,73 | 43,6 | 30 |
| climatology_dow | 1-7 | 76,6 | 100,9 | 0,820 | -15,9 | 10,4 | 38,3 | 23,9 | 0,86 | 41,6 | 7 |
| climatology_dow | 8-14 | 45,8 | 72,0 | 0,490 | -11,3 | 9,2 | 22,9 | 16,5 | 0,71 | 31,2 | 7 |
| climatology_dow | 15-30 | 64,9 | 82,5 | 0,694 | +25,8 | 13,6 | 32,4 | 13,1 | 0,69 | 49,8 | 16 |
| moving_average_28d | all | 78,7 | 102,1 | 0,841 | -3,2 | 15,4 | 39,3 | 20,0 | 0,80 | 56,5 | 30 |
| moving_average_28d | 1-7 | 98,8 | 125,7 | 1,057 | -23,8 | 17,0 | 49,4 | 29,3 | 0,71 | 60,7 | 7 |
| moving_average_28d | 8-14 | 75,5 | 101,7 | 0,807 | -19,2 | 17,1 | 37,7 | 21,2 | 0,71 | 50,9 | 7 |
| moving_average_28d | 15-30 | 71,2 | 90,0 | 0,762 | +12,8 | 13,9 | 35,6 | 15,5 | 0,88 | 57,2 | 16 |
| prophet_xgb | all | 69,9 | 94,9 | 0,748 | -32,5 | 12,4 | 35,0 | 23,0 | 0,77 | 68,6 | 30 |
| prophet_xgb | 1-7 | 71,0 | 106,2 | 0,760 | -23,9 | 11,5 | 35,5 | 27,4 | 0,71 | 59,2 | 7 |
| prophet_xgb | 8-14 | 53,5 | 84,5 | 0,572 | -33,3 | 11,3 | 26,7 | 24,2 | 0,86 | 54,8 | 7 |
| prophet_xgb | 15-30 | 76,7 | 94,0 | 0,820 | -35,9 | 13,3 | 38,3 | 20,5 | 0,75 | 78,7 | 16 |
| seasonal_naive | all | 76,1 | 102,7 | 0,814 | -14,9 | 14,1 | 38,1 | 34,6 | 0,70 | 57,8 | 30 |
| seasonal_naive | 1-7 | 95,4 | 126,7 | 1,021 | -33,1 | 10,8 | 47,7 | 50,0 | 0,71 | 61,4 | 7 |
| seasonal_naive | 8-14 | 48,3 | 65,9 | 0,516 | -28,6 | 10,7 | 24,1 | 27,2 | 0,86 | 39,6 | 7 |
| seasonal_naive | 15-30 | 79,9 | 104,2 | 0,854 | -0,9 | 16,9 | 39,9 | 31,2 | 0,62 | 64,2 | 16 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 63,2). Vertailukohtien MAE: seasonal_naive 76,1, moving_average_28d 78,7, climatology_dow 63,2.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -2,9 | -9,5 … +2,3 | ei havaittavaa eroa vertailukohtaan | 0,046 | -0,039 … 0,147 | 15,9 | 25,1 % | -0,79 | 0,280 | 1,000 |
| prophet_xgb | +6,8 | -4,5 … +19,5 | ei havaittavaa eroa vertailukohtaan | -0,107 | -0,371 … 0,066 | 23,5 | 37,2 % | 0,91 | 0,300 | 1,000 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,90 (27/30) | 0,73 … 0,98 | kalibroitu | -19,5 | -42,1 … +6,4 | -11,9 % | ei systemaattista harhaa |
| prophet_xgb | 0,77 (23/30) | 0,58 … 0,90 | kalibroitu | -32,5 | -61,2 … -3,9 | -19,9 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 60,0 | 60,2 | 62,2 | +2,2 | 3,5 % |
| prophet_xgb | 69,4 | 69,9 | 71,5 | +2,1 | 3,0 % |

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
| 2026-09-05 | lauantai | 421 | 166 | -255 | viikonloppu |
| 2026-09-10 | torstai | 363 | 144 | -219 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-09-15 | tiistai | 15 | 172 | +157 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-09-24 | torstai | 292 | 158 | -134 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-09-19 | lauantai | 301 | 176 | -125 | runsas sade 9,3 mm; malli sai klimatologiasään (horisontti 19 vrk); viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-09-05 | lauantai | 421 | 173 | -248 | viikonloppu |
| 2026-09-10 | torstai | 363 | 157 | -206 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-09-24 | torstai | 292 | 124 | -168 | malli sai klimatologiasään (horisontti 24 vrk) |
| 2026-09-19 | lauantai | 301 | 136 | -165 | runsas sade 9,3 mm; malli sai klimatologiasään (horisontti 19 vrk); viikonloppu |
| 2026-09-15 | tiistai | 15 | 163 | +148 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |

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
