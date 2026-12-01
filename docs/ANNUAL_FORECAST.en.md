# The annual monthly forecast

*English translation. Finnish original: [`ANNUAL_FORECAST.md`](ANNUAL_FORECAST.md).*

`python -m ovf_forecast annual --year 2027` produces a provisional monthly forecast for
the whole year at both venues. The result is written to `data/forecasts/annual_2027/`:
`venue_1.csv`, `venue_2.csv` and `summary.json`.

## 1. Why a separate method

The daily models (`docs/FORECAST_MODEL.md`) cannot forecast a year ahead: there is one
year of history, the level features are frozen at the origin, and beyond 16 days the
weather is plain climatology. The annual forecast is therefore deliberately a different
construction: not a fitted model but a transparent multiplication, whose every factor is
written into the output next to the number it produced. A reader can see what each
assumption contributes and replace the one they disagree with.

## 2. The formula

For every month of the target year:

```
p50 = base level (2026, normalised)
      x the target month's calendar (day equivalents)
      x weather normalisation
      x tourism^e x counters^e x population^e x economy^e x programme
```

| Factor | Where from | 2027 assumption |
| --- | --- | --- |
| Base level | Each 2026 month's daily level with the weekday, holiday, school-holiday and weather effects divided out | – |
| Calendar | The target month's weekdays, public holidays (`config/holidays.csv`) and school holidays (`config/school_holidays.csv`), weighted with the 2026 factors | – |
| Weather | 2026's realised deviation from the ten-year normal; the target year gets normal weather | coefficient capped at 2% per degree |
| Tourism | Oulu hotel nights and Oulu airport passengers (Statistics Finland). Target year = 2025 grown by the 2022–2025 trend, so the culture capital year's lift fades | weight 0.5 (0.25–0.75) |
| Counters | City-centre Eco-Counter sites (Eteläinen alikulku, Raatti, Karjasilta), latest four months against a year earlier, median | −21%, weight 0.3 (0–0.5) |
| Population | Statistics Finland population projection 2024, Oulu | +1.0%, weight 1.0 (0.5–1.0) |
| Economy | Real private consumption growth (Ministry of Finance summer 2026, Kuntarahoitus 9/2026, Bank of Finland 9/2026) | +1.5% (0.8–2.0%), elasticity 1.0 (0.5–1.5) |
| Programme | No data on the 2027 programme | 1.0 (low scenario 0.8) |

Every assumption and its source is in `config/annual_assumptions.json`.

## 3. Measured on 2026

Each factor is measured within its own month, so the season does not leak into it. The
school holiday effect is measured only in months that hold both school days and holiday
days, because summer is all holiday and says nothing about the holiday itself. Every
ratio is shrunk towards one with a weight of five days.

| | Pekuri | Kaupungintalo |
| --- | --- | --- |
| Public holiday | 0.86 × an ordinary day | 0.93 × |
| School holiday day | 1.04 × | 0.88 × |
| Saturday | 1.51 × | 1.22 × |
| Monday | 0.71 × | 0.14 × (closed to the public) |
| Weather, per degree | −1.0% | +2.0% (cap) |

Two months borrow their base level from their neighbours because they have no reliable
level of their own: January (the sensor started only on 22 January, and the first 14
days are left out) and December (not yet observed). The borrowed level is scaled by the
previous year's hotel-night ratio between the months.

## 4. The 2027 result

| | p50 | Likely range | Feb–Nov vs 2026 |
| --- | ---: | --- | ---: |
| Pekuri | 170,000 | 109,000 – 214,000 | −6% |
| Kaupungintalo | 54,000 | 32,000 – 72,000 | −10% |

The figures are visitor events (door sensor, in + out). The range combines the other end
of every assumption and widens further by the measured monthly miss (Pekuri 12%,
Kaupungintalo 18%).

## 5. What this does not know

- **The 2027 programme.** The single largest uncertainty. A lighter programme year is
  the low scenario.
- **Pekuri's autumn 2026 exhibition.** The November 2026 opening rush lifts both the
  November and the December 2027 forecast. If the exhibition does not continue, they are
  too high.
- **School holidays from autumn 2027.** The 2027–28 school calendar is not published;
  the autumn and Christmas breaks are assumptions (the `source` column).
- **The elasticities.** The weights of tourism, counters and the economy are assumptions
  that one year of data cannot measure.

The forecast is a planning baseline to be replaced as 2027 data accumulates: re-run
`annual` monthly and update the assumptions file when the programme, group bookings or
new economic forecasts (Bank of Finland, 18 Dec 2026) become available.
