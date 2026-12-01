# Vuoden kuukausiennuste

*Englanninkielinen käännös: [`ANNUAL_FORECAST.en.md`](ANNUAL_FORECAST.en.md).*

`python -m ovf_forecast annual --year 2027` tuottaa alustavan kuukausiennusteen koko
vuodelle kummallekin venuelle. Tulos kirjoitetaan hakemistoon
`data/forecasts/annual_2027/`: `venue_1.csv`, `venue_2.csv` ja `summary.json`.

## 1. Miksi erillinen menetelmä

Päivätason mallit (`docs/FORECAST_MODEL.md`) eivät pysty ennustamaan vuotta eteenpäin:
historiaa on yksi vuosi, tasopiirteet lukitaan origoon ja sää on 16 päivän jälkeen
pelkkää klimatologiaa. Vuosiennuste on siksi tarkoituksella eri rakennelma: se ei ole
sovitettu malli vaan läpinäkyvä kertolasku, jonka jokainen tekijä kirjoitetaan
tulokseen sen luvun viereen, jonka se tuotti. Lukija näkee, mitä kukin oletus vaikuttaa,
ja voi vaihtaa sen, josta on eri mieltä.

## 2. Kaava

Jokaiselle kohdevuoden kuukaudelle:

```
p50 = perustaso (2026, normalisoitu)
      x kohdekuukauden kalenteri (päiväekvivalentit)
      x säänormalisointi
      x matkailu^e x laskurit^e x väestö^e x talous^e x ohjelma
```

| Tekijä | Mistä | Oletus 2027 |
| --- | --- | --- |
| Perustaso | Kunkin vuoden 2026 kuukauden päivätaso, josta on jaettu pois viikonpäivä-, pyhä-, koululoma- ja säävaikutus | – |
| Kalenteri | Kohdekuukauden viikonpäivät, pyhät (`config/holidays.csv`) ja koululomat (`config/school_holidays.csv`) vuoden 2026 kertoimilla | – |
| Sää | Vuoden 2026 toteutuneen sään poikkeama kymmenen vuoden normaalista; kohdevuosi saa normaalin sään | kerroin rajattu 2 %:iin astetta kohden |
| Matkailu | Oulun hotelliyöt ja Oulun lentoaseman matkustajat (Tilastokeskus). Kohdevuosi = vuosi 2025 kasvatettuna vuosien 2022–2025 trendillä, eli kulttuuripääkaupunkivuoden nousu häviää | paino 0,5 (0,25–0,75) |
| Laskurit | Keskustan Eco-Counter-laskurien (Eteläinen alikulku, Raatti, Karjasilta) viimeiset neljä kuukautta vuoden takaiseen verrattuna, mediaani | −21 %, paino 0,3 (0–0,5) |
| Väestö | Tilastokeskuksen väestöennuste 2024, Oulu | +1,0 %, paino 1,0 (0,5–1,0) |
| Talous | Yksityisen kulutuksen määrän kasvu (VM kesä 2026, Kuntarahoitus 9/2026, Suomen Pankki 9/2026) | +1,5 % (0,8–2,0 %), jousto 1,0 (0,5–1,5) |
| Ohjelma | Vuoden 2027 ohjelmasta ei ole dataa | 1,0 (matala skenaario 0,8) |

Kaikki oletukset ja niiden lähteet ovat tiedostossa `config/annual_assumptions.json`.

## 3. Vuodesta 2026 mitattu

Kertoimet mitataan kukin oman kuukautensa sisällä, jotta vuodenaika ei vuoda niihin.
Koululomavaikutus mitataan vain kuukausista, joissa on sekä koulu- että lomapäiviä,
koska kesä on kokonaan lomaa eikä kerro lomasta itsestään mitään. Kaikki suhteet
kutistetaan kohti ykköstä viiden päivän painolla.

| | Pekuri | Kaupungintalo |
| --- | --- | --- |
| Pyhäpäivä | 0,86 × tavallinen päivä | 0,93 × |
| Koululomapäivä | 1,04 × | 0,88 × |
| Lauantai | 1,51 × | 1,22 × |
| Maanantai | 0,71 × | 0,14 × (suljettu yleisöltä) |
| Sää, astetta kohden | −1,0 % | +2,0 % (raja) |

Kaksi kuukautta saa perustasonsa naapureilta, koska omaa luotettavaa tasoa ei ole:
tammikuu (anturi aloitti vasta 22.1., ja ensimmäiset 14 päivää jätetään pois) ja
joulukuu (ei vielä havaittu). Lainattu taso skaalataan edellisen vuoden
hotelliöiden kuukausisuhteella.

## 4. Tulos 2027

| | p50 | Todennäköinen väli | Helmi–marras vs. 2026 |
| --- | ---: | --- | ---: |
| Pekuri | 170 000 | 109 000 – 214 000 | −6 % |
| Kaupungintalo | 54 000 | 32 000 – 72 000 | −10 % |

Luvut ovat kävijätapahtumia (ovianturi, sisään + ulos). Väli yhdistää jokaisen
oletuksen toisen ääripään ja levenee vielä mitatulla kuukausivirheellä (Pekuri 12 %,
Kaupungintalo 18 %).

## 5. Mitä tämä ei tiedä

- **Vuoden 2027 ohjelma.** Suurin yksittäinen epävarmuus. Kevyempi ohjelmavuosi on
  matala skenaario.
- **Pekurin syksyn 2026 näyttely.** Marraskuun 2026 avajaisruuhka nostaa sekä
  marras- että joulukuun 2027 ennustetta. Jos näyttely ei jatku, ne ovat liian korkeita.
- **Koululomat syksystä 2027.** Lukuvuoden 2027–28 kalenteria ei ole julkaistu;
  syys- ja joululoma ovat oletuksia (`source`-sarake).
- **Joustot.** Matkailun, laskurien ja talouden painot ovat oletuksia, joita yhden
  vuoden data ei pysty mittaamaan.

Ennuste on suunnittelun lähtötaso, joka korvataan vuoden 2027 datan kertyessä: aja
`annual` uudelleen kuukausittain ja päivitä oletustiedosto, kun ohjelma, ryhmävaraukset
tai uudet talousennusteet (Suomen Pankki 18.12.2026) tulevat saataville.
