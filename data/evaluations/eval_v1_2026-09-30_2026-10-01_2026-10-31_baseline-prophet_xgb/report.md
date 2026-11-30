# Ennusteen arviointiraportti: 2026-10-01 – 2026-10-31

Ajon tunniste: `eval_v1_2026-09-30_2026-10-01_2026-10-31_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-10-01–2026-10-31 (31 vrk), koulutus päättyy 2026-09-30, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 100,9 kävijän päivävirheen, päävertailukohta climatology_dow 112,0. Eroa ei havaittu: -11,1 kävijää päivässä (95 % väli -20,9…+15,5). Tämä otos (31 päivää) olisi erottanut vasta 39,7 kävijän eron, eli 35,4 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 12 493, toteuma 12 198, ero +2,4 %, 80 % väli 11 319–18 665. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 149,7 kävijän päivävirheen, päävertailukohta climatology_dow 112,0. Malli häviää vertailukohdalle tilastollisesti: ero +37,7 kävijää päivässä (95 % väli +2,9…+100,0). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 46,9 kävijän eron, eli 41,9 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 16 245, toteuma 12 198, ero +33,2 %, 80 % väli 13 196–21 232. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 49,0 kävijän päivävirheen, päävertailukohta climatology_dow 57,1. Eroa ei havaittu: -8,2 kävijää päivässä (95 % väli -18,6…+6,1). Tämä otos (31 päivää) olisi erottanut vasta 15,7 kävijän eron, eli 27,5 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 4 446, toteuma 3 840, ero +15,8 %, 80 % väli 4 161–29 819. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 42,5 kävijän päivävirheen, päävertailukohta climatology_dow 57,1. Eroa ei havaittu: -14,6 kävijää päivässä (95 % väli -29,4…+1,9). Tämä otos (31 päivää) olisi erottanut vasta 22,9 kävijän eron, eli 40,1 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 3 149, toteuma 3 840, ero -18,0 %, 80 % väli 2 925–6 345. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

## 2. Ikkuna ja asetelma

- Origo (viimeinen koulutuspäivä): **2026-09-30**
- Testijakso: **2026-10-01 – 2026-10-31** (31 vrk, horisontit 1–31)
- Koulutusikkuna: `all`
- Mallit: baseline, prophet_xgb
- Vertailukohdat: seasonal_naive, moving_average_28d, climatology_dow
- Päävertailukohdan valinta: `best`
- Sään tilat: perfect, operational, climatology (verdikti tilasta `operational`)
- Bootstrap: 10 000 uudelleenotantaa, lohkon pituus 7 vrk, siemen 20260101

| Venue | Koulutus alkaa | Koulutuspäiviä | Nollapäiviä | Sisäkkäisiä origoja | MASE-nimittäjä |
| --- | --- | --- | --- | --- | --- |
| 1 (Pekuri) | 2026-01-01 | 273 | 21 | 12 | 178,35 |
| 2 (Kaupungintalo) | 2026-01-01 | 270 | 13 | 12 | 92,93 |

Ennustevälien kvantiilit tulevat sisäkkäisestä backtestistä, joka ajetaan kokonaan koulutusikkunan sisällä: sen viimeinen sisäorigo on origo miinus horisontti, joten yksikään sisäennuste ei ylety testijaksoon.

## Venue 1 (Pekuri)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 12 493 | 12 198 | +295 | +2,4 % | 11 319 – 18 665 | kyllä | 6 974 – 26 171 |
| climatology_dow | 14 380 | 12 198 | +2 182 | +17,9 % | 13 568 – 18 141 | ei | 8 872 – 24 859 |
| moving_average_28d | 15 304 | 12 198 | +3 106 | +25,5 % | 13 161 – 18 911 | ei | 8 570 – 26 253 |
| prophet_xgb | 16 245 | 12 198 | +4 047 | +33,2 % | 13 196 – 21 232 | ei | 8 245 – 28 850 |
| seasonal_naive | 13 874 | 12 198 | +1 676 | +13,7 % | 12 618 – 18 808 | ei | 7 555 – 25 952 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 100,9 | 121,6 | 0,566 | +9,5 | 21,0 | 50,5 | 45,1 | 0,97 | 25,2 | 31 |
| baseline | 1-7 | 86,9 | 92,5 | 0,487 | +29,5 | 14,4 | 43,5 | 27,1 | 1,00 | 25,0 | 7 |
| baseline | 8-14 | 121,9 | 152,2 | 0,683 | +93,9 | 24,4 | 60,9 | 44,2 | 0,86 | 30,3 | 7 |
| baseline | 15-30 | 98,1 | 118,0 | 0,550 | -33,5 | 22,3 | 49,0 | 52,8 | 1,00 | 23,3 | 17 |
| climatology_dow | all | 112,0 | 132,9 | 0,628 | +70,4 | 16,5 | 56,0 | 40,8 | 0,81 | 27,9 | 31 |
| climatology_dow | 1-7 | 102,0 | 120,8 | 0,572 | +89,6 | 12,2 | 51,0 | 37,1 | 0,71 | 28,4 | 7 |
| climatology_dow | 8-14 | 131,4 | 151,0 | 0,737 | +95,2 | 18,6 | 65,7 | 39,6 | 0,86 | 32,6 | 7 |
| climatology_dow | 15-30 | 108,2 | 129,6 | 0,607 | +52,3 | 17,4 | 54,1 | 42,9 | 0,82 | 25,7 | 17 |
| moving_average_28d | all | 134,0 | 157,7 | 0,751 | +100,2 | 19,2 | 67,0 | 45,3 | 0,84 | 32,6 | 31 |
| moving_average_28d | 1-7 | 146,7 | 179,7 | 0,823 | +126,2 | 26,7 | 73,4 | 39,2 | 0,71 | 38,2 | 7 |
| moving_average_28d | 8-14 | 131,8 | 151,4 | 0,739 | +131,8 | 15,3 | 65,9 | 41,0 | 0,86 | 32,6 | 7 |
| moving_average_28d | 15-30 | 129,6 | 150,4 | 0,726 | +76,4 | 17,6 | 64,8 | 49,7 | 0,88 | 30,3 | 17 |
| prophet_xgb | all | 149,7 | 187,7 | 0,839 | +130,5 | 21,2 | 74,9 | 53,7 | 0,87 | 33,8 | 31 |
| prophet_xgb | 1-7 | 93,8 | 113,5 | 0,526 | +74,5 | 12,7 | 46,9 | 32,8 | 1,00 | 26,4 | 7 |
| prophet_xgb | 8-14 | 273,5 | 303,0 | 1,534 | +273,5 | 37,8 | 136,8 | 66,3 | 0,43 | 54,8 | 7 |
| prophet_xgb | 15-30 | 121,8 | 145,4 | 0,683 | +94,7 | 17,9 | 60,9 | 57,2 | 1,00 | 28,1 | 17 |
| seasonal_naive | all | 113,4 | 143,5 | 0,636 | +54,1 | 21,1 | 56,7 | 44,4 | 0,90 | 27,4 | 31 |
| seasonal_naive | 1-7 | 117,4 | 142,4 | 0,658 | +68,0 | 16,7 | 58,7 | 39,0 | 0,86 | 30,8 | 7 |
| seasonal_naive | 8-14 | 131,3 | 168,2 | 0,736 | +73,6 | 28,2 | 65,6 | 41,7 | 0,86 | 32,0 | 7 |
| seasonal_naive | 15-30 | 104,3 | 132,5 | 0,585 | +40,3 | 19,9 | 52,1 | 47,7 | 0,94 | 24,2 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 112,0). Vertailukohtien MAE: seasonal_naive 113,4, moving_average_28d 134,0, climatology_dow 112,0.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -11,1 | -20,9 … +15,5 | ei havaittavaa eroa vertailukohtaan | 0,099 | -0,157 … 0,176 | 39,7 | 35,4 % | -0,81 | 0,511 | 0,815 |
| prophet_xgb | +37,7 | +2,9 … +100,0 | huonompi kuin vertailukohta | -0,336 | -0,923 … -0,027 | 46,9 | 41,9 % | 1,31 | 0,272 | 0,815 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,97 (30/31) | 0,83 … 1,00 | liian leveä | +9,5 | -44,0 … +65,5 | +2,4 % | ei systemaattista harhaa |
| prophet_xgb | 0,87 (27/31) | 0,70 … 0,96 | kalibroitu | +130,5 | +77,0 … +207,3 | +33,2 % | yliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 110,0 | 100,9 | 108,6 | -1,4 | -1,3 % |
| prophet_xgb | 151,2 | 149,7 | 156,5 | +5,3 | 3,4 % |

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
| 2026-10-09 | perjantai | 232 | 546 | +314 | runsas sade 6,8 mm |
| 2026-10-17 | lauantai | 691 | 459 | -232 | malli sai klimatologiasään (horisontti 17 vrk); viikonloppu |
| 2026-10-22 | torstai | 660 | 451 | -209 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-10-25 | sunnuntai | 464 | 295 | -169 | malli sai klimatologiasään (horisontti 25 vrk); viikonloppu |
| 2026-10-23 | perjantai | 509 | 350 | -159 | malli sai klimatologiasään (horisontti 23 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-10-09 | perjantai | 232 | 686 | +454 | runsas sade 6,8 mm |
| 2026-10-10 | lauantai | 455 | 820 | +365 | viikonloppu |
| 2026-10-13 | tiistai | 297 | 649 | +352 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-14 | keskiviikko | 345 | 665 | +320 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-26 | maanantai | 240 | 483 | +243 | malli sai klimatologiasään (horisontti 26 vrk) |

Tämä on raportin käytännöllisin osa: se kertoo mitä mallista puuttuu. Toistuva syy samassa sarakkeessa on suora ehdotus seuraavaksi piirteeksi.

## Venue 2 (Kaupungintalo)

### 3. Jakson kokonaismäärä

| Malli | Ennuste | Toteuma | Ero | Ero % | 80 % väli | Väli osuu | Naiivi päiväsummaväli |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 4 446 | 3 840 | +606 | +15,8 % | 4 161 – 29 819 | ei | 2 003 – 10 196 |
| climatology_dow | 5 278 | 3 840 | +1 438 | +37,5 % | 4 740 – 5 967 | ei | 2 736 – 8 566 |
| moving_average_28d | 5 023 | 3 840 | +1 183 | +30,8 % | 4 307 – 6 170 | ei | 450 – 9 638 |
| prophet_xgb | 3 149 | 3 840 | -691 | -18,0 % | 2 925 – 6 345 | kyllä | 1 058 – 7 534 |
| seasonal_naive | 5 313 | 3 840 | +1 473 | +38,4 % | 4 913 – 7 922 | ei | 2 359 – 9 498 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 49,0 | 60,4 | 0,527 | +19,6 | 8,0 | 24,5 | 20,5 | 0,90 | 39,0 | 31 |
| baseline | 1-7 | 54,1 | 62,4 | 0,582 | -10,3 | 11,0 | 27,1 | 28,0 | 1,00 | 36,2 | 7 |
| baseline | 8-14 | 29,9 | 36,9 | 0,322 | +29,1 | 3,3 | 14,9 | 20,8 | 0,86 | 21,3 | 7 |
| baseline | 15-30 | 54,7 | 67,0 | 0,589 | +27,9 | 8,7 | 27,4 | 17,3 | 0,88 | 47,4 | 17 |
| climatology_dow | all | 57,1 | 70,7 | 0,615 | +46,4 | 8,6 | 28,6 | 15,4 | 0,81 | 42,1 | 31 |
| climatology_dow | 1-7 | 43,2 | 48,3 | 0,465 | -4,4 | 8,1 | 21,6 | 9,9 | 0,86 | 31,2 | 7 |
| climatology_dow | 8-14 | 45,6 | 61,0 | 0,491 | +45,6 | 9,2 | 22,8 | 15,3 | 0,57 | 30,7 | 7 |
| climatology_dow | 15-30 | 67,6 | 81,4 | 0,727 | +67,6 | 8,6 | 33,8 | 17,7 | 0,88 | 51,3 | 17 |
| moving_average_28d | all | 62,5 | 75,0 | 0,673 | +38,2 | 10,9 | 31,3 | 18,7 | 1,00 | 52,0 | 31 |
| moving_average_28d | 1-7 | 75,1 | 79,9 | 0,809 | -9,4 | 15,9 | 37,6 | 12,1 | 1,00 | 50,0 | 7 |
| moving_average_28d | 8-14 | 55,7 | 68,6 | 0,600 | +40,6 | 10,3 | 27,9 | 18,2 | 1,00 | 47,5 | 7 |
| moving_average_28d | 15-30 | 60,1 | 75,4 | 0,647 | +56,7 | 9,2 | 30,1 | 21,6 | 1,00 | 54,6 | 17 |
| prophet_xgb | all | 42,5 | 49,5 | 0,457 | -22,3 | 9,1 | 21,3 | 20,1 | 0,74 | 64,7 | 31 |
| prophet_xgb | 1-7 | 54,6 | 58,7 | 0,588 | -38,2 | 13,4 | 27,3 | 17,2 | 0,86 | 56,2 | 7 |
| prophet_xgb | 8-14 | 32,7 | 37,5 | 0,352 | -16,2 | 6,1 | 16,3 | 20,7 | 0,71 | 60,1 | 7 |
| prophet_xgb | 15-30 | 41,6 | 49,8 | 0,447 | -18,2 | 8,6 | 20,8 | 21,1 | 0,71 | 70,2 | 17 |
| seasonal_naive | all | 71,0 | 89,4 | 0,764 | +47,5 | 9,2 | 35,5 | 21,8 | 0,68 | 54,6 | 31 |
| seasonal_naive | 1-7 | 78,0 | 90,2 | 0,839 | -7,1 | 11,2 | 39,0 | 28,3 | 0,71 | 61,1 | 7 |
| seasonal_naive | 8-14 | 51,7 | 72,3 | 0,556 | +42,9 | 9,0 | 25,9 | 16,6 | 0,57 | 43,4 | 7 |
| seasonal_naive | 15-30 | 76,1 | 95,3 | 0,818 | +71,9 | 8,5 | 38,0 | 21,3 | 0,71 | 56,5 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 57,1). Vertailukohtien MAE: seasonal_naive 71,0, moving_average_28d 62,5, climatology_dow 57,1.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -8,2 | -18,6 … +6,1 | ei havaittavaa eroa vertailukohtaan | 0,143 | -0,136 … 0,317 | 15,7 | 27,5 % | -1,05 | 0,326 | 0,815 |
| prophet_xgb | -14,6 | -29,4 … +1,9 | ei havaittavaa eroa vertailukohtaan | 0,256 | -0,043 … 0,425 | 22,9 | 40,1 % | -1,41 | 0,187 | 0,748 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,90 (28/31) | 0,74 … 0,98 | kalibroitu | +19,6 | -5,9 … +44,4 | +15,8 % | ei systemaattista harhaa |
| prophet_xgb | 0,74 (23/31) | 0,55 … 0,88 | kalibroitu | -22,3 | -34,6 … -12,3 | -18,0 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 48,2 | 49,0 | 51,1 | +2,9 | 5,7 % |
| prophet_xgb | 42,3 | 42,5 | 47,3 | +4,9 | 10,4 % |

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
| 2026-10-27 | tiistai | 21 | 164 | +143 | runsas sade 5,1 mm; malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-10-29 | torstai | 67 | 199 | +132 | malli sai klimatologiasään (horisontti 29 vrk) |
| 2026-10-22 | torstai | 109 | 220 | +111 | malli sai klimatologiasään (horisontti 22 vrk) |
| 2026-10-07 | keskiviikko | 233 | 145 | -88 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-03 | lauantai | 123 | 207 | +84 | viikonloppu |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-10-18 | sunnuntai | 108 | 7 | -101 | malli sai klimatologiasään (horisontti 18 vrk); viikonloppu |
| 2026-10-07 | keskiviikko | 233 | 141 | -92 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-27 | tiistai | 21 | 99 | +78 | runsas sade 5,1 mm; malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-10-29 | torstai | 67 | 141 | +74 | malli sai klimatologiasään (horisontti 29 vrk) |
| 2026-10-25 | sunnuntai | 97 | 23 | -74 | malli sai klimatologiasään (horisontti 25 vrk); viikonloppu |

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
