# Ennusteen arviointiraportti: 2026-10-01 – 2026-10-31

Ajon tunniste: `eval_v1_2026-09-30_2026-10-01_2026-10-31_baseline-prophet_xgb`

## 1. Verdikti

Ikkuna 2026-10-01–2026-10-31 (31 vrk), koulutus päättyy 2026-09-30, koulutusikkuna all, sään tila operational. Venue 1 (Pekuri): malli baseline teki keskimäärin 100,9 kävijän päivävirheen, päävertailukohta climatology_dow 112,0. Eroa ei havaittu: -11,1 kävijää päivässä (95 % väli -20,9…+15,5). Tämä otos (31 päivää) olisi erottanut vasta 39,7 kävijän eron, eli 35,4 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 12 493, toteuma 12 198, ero +2,4 %, 80 % väli 11 319–18 665. Venue 1 (Pekuri): malli prophet_xgb teki keskimäärin 149,7 kävijän päivävirheen, päävertailukohta climatology_dow 112,0. Malli häviää vertailukohdalle tilastollisesti: ero +37,7 kävijää päivässä (95 % väli +2,9…+100,0). Yksinkertainen sääntö climatology_dow on tällä ikkunalla parempi kuin malli. Tämä otos (31 päivää) olisi erottanut vasta 46,9 kävijän eron, eli 41,9 % vertailukohdan MAE:sta. Jakson kokonaismäärä: ennuste 16 245, toteuma 12 198, ero +33,2 %, 80 % väli 13 196–21 232. Venue 2 (Kaupungintalo): malli baseline teki keskimäärin 42,1 kävijän päivävirheen, päävertailukohta climatology_dow 55,5. Eroa ei havaittu: -13,3 kävijää päivässä (95 % väli -26,7…+1,9). Tämä otos (31 päivää) olisi erottanut vasta 16,6 kävijän eron, eli 29,9 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 4 279, toteuma 3 840, ero +11,4 %, 80 % väli 4 005–17 466. Venue 2 (Kaupungintalo): malli prophet_xgb teki keskimäärin 41,8 kävijän päivävirheen, päävertailukohta climatology_dow 55,5. Eroa ei havaittu: -13,7 kävijää päivässä (95 % väli -31,3…+5,9). Tämä otos (31 päivää) olisi erottanut vasta 24,5 kävijän eron, eli 44,1 % vertailukohdan MAE:sta; "ei eroa" ei siis tarkoita samanveroisuutta. Jakson kokonaismäärä: ennuste 3 056, toteuma 3 840, ero -20,4 %, 80 % väli 2 981–6 661. Yhden ikkunan tulos on kuvaileva, ei todistava: varsinainen näyttö syntyy usean ikkunan koosteesta.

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
| 2 (Kaupungintalo) | 2026-01-01 | 273 | 13 | 12 | 94,87 |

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
| baseline | -11,1 | -20,9 … +15,5 | ei havaittavaa eroa vertailukohtaan | 0,099 | -0,157 … 0,176 | 39,7 | 35,4 % | -0,81 | 0,511 | 0,847 |
| prophet_xgb | +37,7 | +2,9 … +100,0 | huonompi kuin vertailukohta | -0,336 | -0,923 … -0,027 | 46,9 | 41,9 % | 1,31 | 0,272 | 0,847 |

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
| baseline | 4 279 | 3 840 | +439 | +11,4 % | 4 005 – 17 466 | ei | 2 011 – 10 358 |
| climatology_dow | 5 210 | 3 840 | +1 370 | +35,7 % | 4 718 – 5 857 | ei | 2 510 – 8 457 |
| moving_average_28d | 5 023 | 3 840 | +1 183 | +30,8 % | 4 350 – 6 095 | ei | 427 – 9 618 |
| prophet_xgb | 3 056 | 3 840 | -784 | -20,4 % | 2 981 – 6 661 | kyllä | 1 116 – 7 571 |
| seasonal_naive | 5 313 | 3 840 | +1 473 | +38,4 % | 5 101 – 31 725 | ei | 2 274 – 9 891 |

Kokonaismäärän väli on simuloitu: koulutusikkunan sisäisen backtestin päivätason suhteellisia virheitä bootstrapataan lohkoina kokonaisiksi jaksoiksi, jokainen simuloitu polku summataan ja väli luetaan summien jakaumasta. Viimeinen sarake näyttää, mihin päivien p10- ja p90-arvojen summaaminen olisi johtanut; se olettaa kaikkien päivien virheiden osuvan samaan suuntaan eikä ole kokonaismäärän väli.

### 4. Päivätason mittarit

Sään tila `operational`. Pinball-tappio kvantiileille 0,1 / 0,5 / 0,9.

| Malli | Horisontti | MAE | RMSE | MASE | Bias | Pinball 0,1 | Pinball 0,5 | Pinball 0,9 | Peittävyys 80 % | sMAPE | n |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | all | 42,1 | 54,8 | 0,444 | +14,1 | 8,5 | 21,1 | 21,0 | 0,94 | 34,7 | 31 |
| baseline | 1-7 | 51,5 | 57,3 | 0,543 | -14,3 | 11,2 | 25,7 | 22,3 | 1,00 | 35,4 | 7 |
| baseline | 8-14 | 23,6 | 32,2 | 0,249 | +19,7 | 3,5 | 11,8 | 27,5 | 1,00 | 18,4 | 7 |
| baseline | 15-30 | 45,9 | 60,7 | 0,484 | +23,6 | 9,4 | 23,0 | 17,8 | 0,88 | 41,2 | 17 |
| climatology_dow | all | 55,5 | 69,2 | 0,585 | +44,2 | 8,3 | 27,7 | 15,0 | 0,84 | 41,3 | 31 |
| climatology_dow | 1-7 | 43,7 | 47,9 | 0,461 | -6,3 | 9,3 | 21,8 | 9,5 | 0,86 | 31,4 | 7 |
| climatology_dow | 8-14 | 43,7 | 59,7 | 0,461 | +43,7 | 7,2 | 21,8 | 15,1 | 0,71 | 29,7 | 7 |
| climatology_dow | 15-30 | 65,2 | 79,5 | 0,687 | +65,2 | 8,4 | 32,6 | 17,3 | 0,88 | 50,2 | 17 |
| moving_average_28d | all | 62,5 | 75,0 | 0,659 | +38,2 | 11,0 | 31,3 | 18,6 | 1,00 | 52,0 | 31 |
| moving_average_28d | 1-7 | 75,1 | 79,9 | 0,792 | -9,4 | 16,0 | 37,6 | 11,9 | 1,00 | 50,0 | 7 |
| moving_average_28d | 8-14 | 55,7 | 68,6 | 0,587 | +40,6 | 10,3 | 27,9 | 18,2 | 1,00 | 47,5 | 7 |
| moving_average_28d | 15-30 | 60,1 | 75,4 | 0,634 | +56,7 | 9,2 | 30,1 | 21,6 | 1,00 | 54,6 | 17 |
| prophet_xgb | all | 41,8 | 49,6 | 0,440 | -25,3 | 9,5 | 20,9 | 19,4 | 0,77 | 63,5 | 31 |
| prophet_xgb | 1-7 | 54,0 | 59,2 | 0,570 | -40,8 | 14,9 | 27,0 | 16,9 | 0,86 | 55,7 | 7 |
| prophet_xgb | 8-14 | 35,9 | 41,9 | 0,378 | -25,1 | 6,4 | 17,9 | 20,6 | 0,71 | 64,2 | 7 |
| prophet_xgb | 15-30 | 39,1 | 48,2 | 0,412 | -19,0 | 8,6 | 19,6 | 20,0 | 0,76 | 66,4 | 17 |
| seasonal_naive | all | 71,0 | 89,4 | 0,748 | +47,5 | 8,9 | 35,5 | 22,9 | 0,68 | 54,6 | 31 |
| seasonal_naive | 1-7 | 78,0 | 90,2 | 0,822 | -7,1 | 11,3 | 39,0 | 28,3 | 0,71 | 61,1 | 7 |
| seasonal_naive | 8-14 | 51,7 | 72,3 | 0,545 | +42,9 | 8,5 | 25,9 | 17,0 | 0,57 | 43,4 | 7 |
| seasonal_naive | 15-30 | 76,1 | 95,3 | 0,802 | +71,9 | 8,0 | 38,0 | 23,1 | 0,71 | 56,5 | 17 |

Testijaksolla ei ole nollapäiviä, joten sMAPE on tässä ikkunassa luettavissa.

### 5. Tilastollinen arvio

Päävertailukohta tällä ikkunalla: **climatology_dow** (MAE 55,5). Vertailukohtien MAE: seasonal_naive 71,0, moving_average_28d 62,5, climatology_dow 55,5.

| Malli | Keskiero d | 95 % väli | Verdikti | Taitopistemäärä | Taidon 95 % väli | MDE | MDE / vertailun MAE | DM | DM p (raaka) | DM p (Holm) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | -13,3 | -26,7 … +1,9 | ei havaittavaa eroa vertailukohtaan | 0,240 | -0,044 … 0,468 | 16,6 | 29,9 % | -1,55 | 0,212 | 0,847 |
| prophet_xgb | -13,7 | -31,3 … +5,9 | ei havaittavaa eroa vertailukohtaan | 0,247 | -0,143 … 0,468 | 24,5 | 44,1 % | -1,16 | 0,267 | 0,847 |

`d` on mallin ja vertailukohdan absoluuttisten päivävirheiden erotus; negatiivinen tarkoittaa että malli on lähempänä. Väli on liikkuvan lohkon bootstrapista (lohko 7 vrk), joka on tämän arvion ensisijainen menetelmä.

**MDE eli pienin havaittava ero** kertoo kuinka suuri eron olisi pitänyt olla, jotta tämä otos olisi sen erottanut. Kun verdikti on "ei havaittavaa eroa", MDE erottaa kaksi eri asiaa: mallit ovat yhtä hyviä, tai otos on liian pieni. Yhden kuukauden ikkunassa MDE on tällä aineistolla suuruusluokkaa 30 % vertailukohdan MAE:sta, eli kuukausi pystyy todistamaan vain suuret parannukset.

**Diebold-Mariano on toissijainen.** Yhden origon 30 virhettä eivät ole riippumattomia havaintoja: ne jakavat saman koulutusjoukon ja saman maailmantilan, joten DM:n oletukset ovat venytettyjä. p-arvo lasketaan uudelleenkeskitetystä bootstrapista, ei t-jakaumasta. Holm-korjattu p-arvo on laskettu perheelle, jonka koko on 4.

### 6. Kalibrointi ja bias

| Malli | Peittävyys 80 % | Clopper-Pearson 95 % | Kalibrointi | Bias | Bias 95 % väli | Bias % toteumasta | Biasin verdikti |
| --- | --- | --- | --- | --- | --- | --- | --- |
| baseline | 0,94 (29/31) | 0,79 … 0,99 | kalibroitu | +14,1 | -9,2 … +35,7 | +11,4 % | ei systemaattista harhaa |
| prophet_xgb | 0,77 (24/31) | 0,59 … 0,90 | kalibroitu | -25,3 | -40,0 … -12,1 | -20,4 % | aliarvioi systemaattisesti |

Kalibrointi on "kalibroitu", jos 0,80 on Clopper-Pearsonin eksaktin binomivälin sisällä. Bias on keskivirhe etumerkillä (ennuste miinus toteuma); jos sen väli ei sisällä nollaa, malli yli- tai aliarvioi systemaattisesti.

### 7. Sään kolmen tilan vertailu

| Malli | perfect MAE | operational MAE | climatology MAE | Sään tuoma parannus (climatology − perfect) | Osuus climatologyn MAE:sta |
| --- | --- | --- | --- | --- | --- |
| baseline | 41,3 | 42,1 | 43,9 | +2,6 | 5,9 % |
| prophet_xgb | 43,5 | 41,8 | 47,7 | +4,1 | 8,7 % |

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
| 2026-10-27 | tiistai | 21 | 166 | +145 | runsas sade 5,1 mm; malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-10-29 | torstai | 67 | 207 | +140 | malli sai klimatologiasään (horisontti 29 vrk) |
| 2026-10-07 | keskiviikko | 233 | 150 | -83 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-03 | lauantai | 123 | 200 | +77 | viikonloppu |
| 2026-10-22 | torstai | 109 | 186 | +77 | malli sai klimatologiasään (horisontti 22 vrk) |

**prophet_xgb**

| Päivä | Viikonpäivä | Toteuma | Ennuste | Virhe | Mahdollinen syy |
| --- | --- | --- | --- | --- | --- |
| 2026-10-18 | sunnuntai | 108 | 5 | -103 | malli sai klimatologiasään (horisontti 18 vrk); viikonloppu |
| 2026-10-07 | keskiviikko | 233 | 135 | -98 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-27 | tiistai | 21 | 115 | +94 | runsas sade 5,1 mm; malli sai klimatologiasään (horisontti 27 vrk) |
| 2026-10-15 | torstai | 182 | 107 | -75 | ei tunnistettua syytä, mahdollisesti tapahtuma jota malli ei tunne |
| 2026-10-11 | sunnuntai | 90 | 18 | -72 | viikonloppu |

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
