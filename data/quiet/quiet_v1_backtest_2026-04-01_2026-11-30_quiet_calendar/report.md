# Hiljaisten päivien ennustemallin luotettavuus

Ajon tunniste: `quiet_v1_backtest_2026-04-01_2026-11-30_quiet_calendar`

## 1. Verdikti

- Pekuri (1) / `quiet_calendar`: valitut päivät olivat 11 % mediaanipäivää hiljaisempia (95 % väli 3 % … 20 %, 8 ikkunaa), hyöty on todennettu; osuvuus 38 % kun satunnaisvalinta antaisi 21 %.
- Kaupungintalo (2) / `quiet_calendar`: valitut päivät olivat 9 % mediaanipäivää hiljaisempia (95 % väli -4 % … 22 %, 8 ikkunaa), hyötyä ei ole todennettu; osuvuus 33 % kun satunnaisvalinta antaisi 22 %.

## 2. Menetelmä

- Ikkunoita: 8 (2026-04-01 – 2026-11-30)
- Ikkunatyyppi: monthly
- Säännöt: `quiet_calendar`
- Kynnys: hiljaisin 20 % ehdokaspäivistä
- Bootstrap-toistoja: 10 000, siemenluku 20 260 101

Jokainen ikkuna opetetaan origoonsa asti, nimetään sen jälkeen jakson hiljaisimmat päivät ja avataan vasta sitten toteuma. Luottamusväli arvotaan kokonaisista ikkunoista, ei päivistä: saman kuukauden päivät jakavat origon, opetusjakson ja sään, eivätkä ole toisistaan riippumattomia havaintoja.

## 3. Tulokset

| Kohde | Sääntö | Ikkunoita | Hyöty | 95 % väli | Osuvuus | Satunnais | Talteen | Spearman | Verdikti |
| --- | --- | ---: | ---: | --- | ---: | ---: | ---: | ---: | --- |
| Pekuri | `quiet_calendar` | 8 | 11 % | 3 % … 20 % | 38 % | 21 % | 28 % | 0,40 | hyöty on todennettu |
| Kaupungintalo | `quiet_calendar` | 8 | 9 % | -4 % … 22 % | 33 % | 22 % | 22 % | 0,20 | hyötyä ei ole todennettu |

**Hyöty** on 1 − (valittujen päivien keskiarvo ÷ kuukauden mediaanipäivä): kuinka paljon hiljaisempi suositus oli kuin mielivaltainen päivä. **Talteen** vertaa sitä siihen, mikä olisi ollut mahdollista jälkiviisaasti. **Osuvuus** on osuus nimetyistä päivistä, jotka todella kuuluivat hiljaisimpiin, ja **satunnais** se, minkä arvaus antaisi.

- Kaupungintalo / `quiet_calendar`: pienin havaittava hyöty on 20 %, joten 8 ikkunaa erottaa vain tätä suuremman eron. Tulos on "ei todennettua hyötyä", ei "ei hyötyä". Osuvuudesta verdikti on: osuvuus ylittää satunnaisvalinnan.

## 4. Ikkunakohtaiset tulokset

| Kohde | Sääntö | Jakso | Ehdokkaita | k | Hyöty | Paras mahdollinen | Osuvuus | Hiljaisin valinta |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 30 | 6 | 15 % | 38 % | 33 % | 122 % |
| 1 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 31 | 7 | -0 % | 35 % | 43 % | 111 % |
| 1 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 30 | 6 | -1 % | 39 % | 33 % | 79 % |
| 1 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 31 | 7 | -1 % | 24 % | 29 % | 69 % |
| 1 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 31 | 7 | -0 % | 32 % | 43 % | 78 % |
| 1 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 30 | 6 | 32 % | 42 % | 50 % | 49 % |
| 1 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 30 | 6 | 16 % | 36 % | 33 % | 57 % |
| 1 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 21 | 5 | 28 % | 62 % | 40 % | 42 % |
| 2 | `quiet_calendar` | 2026-04-01 – 2026-04-30 | 24 | 5 | 6 % | 61 % | 20 % | 173 % |
| 2 | `quiet_calendar` | 2026-05-01 – 2026-05-31 | 27 | 6 | -27 % | 39 % | 17 % | 56 % |
| 2 | `quiet_calendar` | 2026-06-01 – 2026-06-30 | 22 | 5 | 23 % | 28 % | 40 % | 57 % |
| 2 | `quiet_calendar` | 2026-07-01 – 2026-07-31 | 26 | 6 | 17 % | 31 % | 50 % | 63 % |
| 2 | `quiet_calendar` | 2026-08-01 – 2026-08-31 | 26 | 6 | 16 % | 33 % | 50 % | 92 % |
| 2 | `quiet_calendar` | 2026-09-01 – 2026-09-30 | 26 | 6 | 7 % | 49 % | 17 % | 56 % |
| 2 | `quiet_calendar` | 2026-10-01 – 2026-10-31 | 26 | 6 | -10 % | 38 % | 33 % | 134 % |
| 2 | `quiet_calendar` | 2026-11-01 – 2026-11-30 | 25 | 5 | 41 % | 51 % | 40 % | 44 % |

## 5. Todennäköisyyksien kalibrointi

Jokainen ehdokaspäivä tuottaa yhden parin: mallin antama todennäköisyys ja se, kuuluiko päivä lopulta hiljaisimpiin. Hyvin kalibroidussa mallissa sarakkeet ovat lähellä toisiaan.

| Kohde | Sääntö | Väli | n | Ennustettu | Toteutunut |
| --- | --- | --- | ---: | ---: | ---: |
| Pekuri | `quiet_calendar` | 0.00-0.10 | 50 | 3 % | 14 % |
| Pekuri | `quiet_calendar` | 0.10-0.25 | 105 | 17 % | 14 % |
| Pekuri | `quiet_calendar` | 0.25-0.50 | 72 | 38 % | 36 % |
| Pekuri | `quiet_calendar` | 0.50-0.75 | 7 | 52 % | 29 % |
| Kaupungintalo | `quiet_calendar` | 0.00-0.10 | 3 | 9 % | 33 % |
| Kaupungintalo | `quiet_calendar` | 0.10-0.25 | 160 | 19 % | 19 % |
| Kaupungintalo | `quiet_calendar` | 0.25-0.50 | 38 | 37 % | 34 % |
| Kaupungintalo | `quiet_calendar` | 0.75-0.90 | 1 | 80 % | 0 % |

## 6. Mitä tämä ei todista

- **Ikkunoita on vähän.** Koko historia on yksi vuosi, ja kuukausi-ikkunoita mahtuu siihen kourallinen. Pienin havaittava hyöty on kussakin verdiktissä mukana juuri siksi.
- **Yksi kohde ei kerro toisesta.** Verdikti annetaan kohteittain, koska aukioloajat, pyhäpäiväkäytäntö ja kävijäprofiili eroavat.
- **Sääntövalinta on tehty samalla datalla.** Oletussääntö valittiin näiden samojen ikkunoiden perusteella, joten sen etu muihin sääntöihin nähden on yliarvio. Kohdekohtainen hyöty sen sijaan on mitattu opetusjakson ulkopuolelta.
- **Mittaus käyttää kahta jälkiviisautta.** Ehdokasjoukko on ne päivät jotka toteutuivat havaittuina, täysinä ja nollaa suurempina, ja `k` otetaan toteuman ehdokasmäärästä. Molemmat pätevät samalla tavalla sääntöön ja satunnaisvalintaan, mutta sääntöä ei siis rangaista suljetun päivän ehdottamisesta.
- **Menneisyys ei sisällä tapahtumakalenteria.** Jos kohteessa aletaan järjestää aktivointitapahtumia hiljaisina päivinä, ne muuttavat juuri niitä päiviä, joita malli ennustaa, ja mittaus on toistettava.
