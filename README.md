# Oulu2026 Visitor Flow Framework

Data pipeline and published site for venue visitor forecasting. All three parts live
here:

| Part | Package | What it does |
| --- | --- | --- |
| 1 | `packages/ingest` | Fetches three external APIs, caches every response unmodified, rebuilds the canonical CSV tables plus a run manifest |
| 3 | `packages/forecast` | Reads those tables and writes 7-day hourly and 30-day daily forecasts for two models, with measured quality metrics, plus the quiet-day recommendation |
| 2 | `packages/web` | Astro site that packages those files into JSON at build time and publishes a static, bilingual (Finnish and English) dashboard |

The parts share no code. Their only connection is the file contract in
`docs/FRAMEWORK_PLAN.md` chapters 4.2 and 4.3, and the web build fails loudly when that
contract changes. Run order is **1 → 3 → 2**.

`ovf_forecast` never calls an API. It reads `data/processed/` and writes
`data/forecasts/`. The models and their measured backtest numbers are documented in
[`docs/FORECAST_MODEL.md`](docs/FORECAST_MODEL.md). Its `annual` command, a provisional
monthly forecast for a whole year, is a separate and transparent construction rather than
a fitted model; [`docs/ANNUAL_FORECAST.md`](docs/ANNUAL_FORECAST.md) explains every factor
and its source.

`packages/web` calls nothing at all, at build time or in the browser. It reads the same
two directories from disk, writes six JSON files, and renders them into static HTML.

The documents under `docs/` and `tools/` are written in Finnish. Each one has an English
translation next to it under the same name with an `.en.md` suffix, for example
[`docs/EVALUATION.en.md`](docs/EVALUATION.en.md). The Finnish file is the source of truth:
when one changes, update the translation with it.

**Everything a run writes is bilingual.** A stored report is `report.md` in Finnish and
`report.en.md` in English, rendered from the same payload at the same moment rather than
translated afterwards. The prose that travels inside the data files — the verdict paragraph
in `verdicts.json`, the caveats in `metrics.json`, the quality-gate warnings in
`manifest.json` — is stored as `{"fi": ..., "en": ...}`, so the site renders the reader's own
language instead of guessing a translation from the wording. What a command prints follows
`--lang fi|en`; both files are always written regardless.

---

## Installation

Requires Python 3.12.

```bash
make install
```

That creates `.venv/` and installs the `ingest`, `forecast` and `dev` dependency
groups. The equivalent manual steps:

```bash
python3.12 -m venv .venv && .venv/bin/python -m pip install -e ".[ingest,forecast,dev]"
```

The `prophet_xgb` comparison model needs one more group, kept separate because Prophet
builds cmdstan and the install takes minutes:

```bash
make install-prophet          # or: pip install -e ".[prophet]"
brew install libomp           # macOS only: XGBoost needs an OpenMP runtime
```

Without it, `python -m ovf_forecast run` skips `prophet_xgb` with a warning and produces
the baseline forecast as normal. Nothing fails.

## Environment variables

Only the visitor API needs credentials. Copy `.env.example` to `.env` and fill it in:

```bash
cp .env.example .env
```

| Variable | Used by | Required |
| --- | --- | --- |
| `JASKARETAIL_BASIC_AUTH_USERNAME` | Jaskaretail IoT, HTTP Basic | yes |
| `JASKARETAIL_BASIC_AUTH_PASSWORD` | Jaskaretail IoT, HTTP Basic | yes |
| `OVF_ROOT` | Overrides repository root detection | no |

Real values are read from the process environment first, and from a repository-root
`.env` (or `.env.local`) only as a fallback. Both are gitignored; `.env.example` is
the template and holds no secrets. Open-Meteo, Eco-Counter and Statistics Finland need no authentication.

## Commands

```bash
python -m ovf_ingest run --days-back 7                  # daily incremental run
python -m ovf_ingest run --start 2026-01-01 --end 2026-08-22
python -m ovf_ingest run --source weather --venue 1     # limit what gets fetched
python -m ovf_ingest climatology --years 2016-2025      # run once
python -m ovf_ingest verify                             # quality gates, no fetching
```

Forecasting reads only what ingest already wrote:

```bash
python -m ovf_forecast run                      # both models, every venue
python -m ovf_forecast run --model baseline     # skip the slow comparison model
python -m ovf_forecast run --venue 1 --horizon-days 30
python -m ovf_forecast backtest --origins 12    # validate, write nothing
python -m ovf_forecast report                   # print the last run's metrics
python -m ovf_forecast annual --year 2027       # provisional monthly forecast for a whole year
```

Accuracy evaluation trains on a window you choose, forecasts another, and says whether
the difference from the best simple baseline is real. Results accumulate under
`data/evaluations/`. [Part 3 below](#part-3-measuring-forecast-accuracy) is the usage
guide; [docs/EVALUATION.md](docs/EVALUATION.md) has the leakage rules, the statistics and
what the results do not prove.

```bash
python -m ovf_forecast evaluate --test 2026-04                    # train to 31 March, forecast April
python -m ovf_forecast evaluate --train-end 2026-03-31 --test 2026-04-01:2026-04-30
python -m ovf_forecast evaluate --sweep monthly --from 2026-04 --to 2026-08
python -m ovf_forecast evaluate --sweep rolling --step 14 --horizon 30
python -m ovf_forecast evaluate report --id <run_id>              # a stored report
python -m ovf_forecast evaluate report --pooled                   # every stored run, pooled
python -m ovf_forecast evaluate list                              # what has been evaluated
```

The quiet-day tool answers a different question with the same tables: **which days of next
month will be the quietest ones**, so an activation event can be put where the free
capacity is. Results accumulate under `data/quiet/`.
[Part 4 below](#part-4-the-quietest-days-of-the-month) is the usage guide;
[docs/QUIET_DAYS.md](docs/QUIET_DAYS.md) has where the threshold comes from, how the
probabilities are simulated and what the measured results do not prove.

```bash
python -m ovf_forecast quiet backtest                             # measure first
python -m ovf_forecast quiet                                      # then ask for next month
python -m ovf_forecast quiet --month 2026-10 --top-k 3            # a three-day shortlist
python -m ovf_forecast quiet backtest --sweep rolling --step 14   # a second window shape
python -m ovf_forecast quiet report --latest                      # a stored report
python -m ovf_forecast quiet list                                 # what has been produced
```

Or through the Makefile: `make ingest`, `make ingest-full`, `make climatology`,
`make verify`, `make forecast`, `make forecast-baseline`, `make backtest`,
`make report`, `make evaluate`, `make evaluate-sweep`, `make evaluate-list`,
`make quiet`, `make quiet-backtest`, `make quiet-list`,
`make test`, `make lint`, `make typecheck`, `make check`.

| Flag | Meaning |
| --- | --- |
| `--days-back N` | Window is the last N days, ending today. Default 7. |
| `--start` / `--end` | Explicit local day window. `--end` requires `--start` and defaults to today. |
| `--source` | Repeatable or comma-separated: `visitors`, `weather`, `traffic`, `tourism`, `tickets`, `calendar`. |
| `--venue` | Repeatable venue id. Limits *fetching* only, see below. |
| `--today` | Override today's date, for reproducible runs. |
| `--log-level` | `debug`, `info` (default), `warning`, `error`. |
| `--root` | Repository root. Defaults to autodetect, then `OVF_ROOT`. |

`--source` and `--venue` narrow what is fetched, never what is written: the canonical
tables are always rebuilt from every day file on disk, so a partial run never truncates
history that a previous run collected.

### Exit codes

| Code | Meaning |
| --- | --- |
| 0 | Everything succeeded |
| 1 | A quality gate failed; the affected tables were written as `.rejected` |
| 2 | Every attempted source failed, or the run could not start |

Logs go to stdout as one JSON object per line, with `level`, `ts`, `source` and
`message` plus any structured fields.

---

## The time zone contract

The most serious defect in the previous implementation was mixed time zones
(`docs/DATA_MODEL.md` §7.1): Eco-Counter answers in UTC, and its offset was stripped
without converting, so traffic data landed two to three hours off. This package
replaces that with an explicit contract.

**Every timestamped row carries two columns:**

| Column | Format | Role |
| --- | --- | --- |
| `ts_utc` | `2026-05-22T04:00:00Z` | **The join key.** Every table joins on this and nothing else. |
| `ts_local` | `2026-05-22T07:00:00+03:00` | Europe/Helsinki with a real offset. What a user interface shows. |

Daily rows use a `date` column, which is always the **local calendar day**.

All conversion goes through `zoneinfo`, never a fixed offset. On the spring-forward
day an hourly series has **23 rows**, and on the autumn day **25**. That is correct,
not a bug: for 1 Jan – 22 May 2026 the visitor series has **3407** rows per venue,
not 3408, because 03:00 local on 29 March 2026 does not exist.

### What each upstream actually sends

| Source | What it sends | How this package reads it |
| --- | --- | --- |
| Jaskaretail | Naive wall-clock local time, `%d/%m/%Y %H:%M:%S`, 24 labels per calendar day | Localized with `zoneinfo`. The label for the hour the clock skips is dropped with a warning. |
| Open-Meteo | Labels stamped with **one constant offset for the whole range**, reported in `utc_offset_seconds` | The reported offset is applied, not the zone rules — see below. |
| Eco-Counter | ISO 8601 in UTC, with `begin`/`end` also interpreted as UTC and **inclusive at both ends** | Converted with the offset honoured. The extra boundary hour falls into the next day and is discarded. |

**Open-Meteo needs care.** Asking it for `timezone=Europe/Helsinki` does not get
wall-clock Helsinki time back. It applies a single offset to the entire requested
range and reports it in `utc_offset_seconds`: a January window still comes back
stamped `GMT+3`. Reading those labels as local time puts every winter hour one hour
late — exactly the class of bug this rewrite exists to remove. So the request is sent
with the documented `timezone=Europe/Helsinki` parameter, but the response is decoded
using the offset the response itself declares, and `ts_local` is then derived through
`zoneinfo`. Verified against an independent `timezone=UTC` request: all 24 hours of
15 January 2026 land on the same UTC instant, to the value.

Because that offset depends on when the request is made, each weather window is
requested one day wider on each side, so a differing offset can never shave hours off
the boundaries.

---

## Outputs

### Raw cache

One JSON file per source, key and **local** calendar day, holding an unmodified copy
of the upstream response(s) for that day. Written *before* any normalization: if
normalization crashes, nothing fetched is lost.

```
data/raw/visitors/venue_{id}/{YYYY-MM-DD}.json    {"in": <response>, "out": <response>}
data/raw/weather/venue_{id}/{YYYY-MM-DD}.json     {"archive"|"forecast": <response>}
data/raw/traffic/{site_id}/{YYYY-MM-DD}.json      {"JK_IN": <response>, ... }
data/raw/tickets/venue_{id}/tickets.csv           maintained by hand
```

Each file is the day's slice of the response(s) with the surrounding structure intact.
The one field removed is Open-Meteo's `generationtime_ms`, which is server-side request
timing rather than data and would otherwise make every re-run dirty the cache.

### Canonical tables

CSV, UTF-8, `.` as the decimal separator, LF line endings, no index column. Booleans
are written as `True`/`False`, and missing values as an empty field.

| File | Key | Columns |
| --- | --- | --- |
| `data/processed/visitors_hourly.csv` | `venue_id, ts_utc` | `venue_id, ts_utc, ts_local, visitors_in, visitors_out, visitors_total, is_imputed` |
| `data/processed/visitors_daily.csv` | `venue_id, date` | `venue_id, date, visitors_in, visitors_out, visitors_total, observed_hours, is_complete` |
| `data/processed/weather_hourly.csv` | `venue_id, ts_utc` | `venue_id, ts_utc, ts_local, temperature_2m, precipitation, wind_speed_10m, relative_humidity_2m, weathercode, weathercode_str, is_precipitation, is_cold, is_windy, source` |
| `data/processed/weather_daily.csv` | `venue_id, date` | `venue_id, date, temp_mean, temp_min, temp_max, precip_sum, precip_hours, wind_mean, weathercode_mode, weathercode_str, source` |
| `data/processed/traffic_hourly.csv` | `site_id, ts_utc` | `site_id, site_name, ts_utc, ts_local, jk_in, jk_out, pp_in, pp_out` |
| `data/processed/tickets_daily.csv` | `venue_id, date` | `venue_id, date, tickets_sold, groups_sold, tickets_total` |
| `data/processed/calendar_daily.csv` | `date` | `date, holiday_name, is_holiday, is_weekend, day_of_week, days_before_next_holiday, is_last_workday_before_holiday, week_of_year, month, year` |
| `data/processed/manifest.json` | | run metadata, see below |
| `data/reference/climatology/venue_{id}.csv` | `day_of_year, hour` | `day_of_year, hour, temp_mean, temp_min, temp_max, precip_mean, wind_mean` |

### `visitors_total` is **not** a headcount

`visitors_total = visitors_in + visitors_out`. It is the number of counted **crossing
events**, so one person who walks in and later walks out contributes 2. It is not a
count of unique visitors and not a net occupancy. A rough visitor estimate is
`visitors_total / 2`. This matches the previous implementation, and is stated here
because the name invites the wrong reading.

### `is_imputed` separates a real zero from a missing hour

The previous implementation reindexed onto a dense hourly grid with `fill_value=0`, so
a genuine quiet hour and an hour the API never answered for became indistinguishable
(`docs/DATA_MODEL.md` §7.3). Here the densification still happens — a dense series is
what downstream modelling wants — but it is labelled:

- `is_imputed = False` — the API returned a value for this hour. A `0` here is a real,
  observed zero.
- `is_imputed = True` — the API returned nothing for this hour. The counts are `0` so
  sums stay well defined, but the row is *not evidence of anything*. Filter it out
  before computing rates, averages or model targets.

`visitors_daily` carries the same information per day as `observed_hours` (how many
hours were actually answered) and `is_complete` (whether that equals the number of
hours the local day has, 23, 24 or 25).

Weather and traffic have no imputation flag: their missing hours are left as empty
fields, i.e. `NaN`. Nothing is ever filled with a median or any other estimate.

### Traffic is site data, not venue data

`traffic_hourly.csv` is keyed on `site_id`, never on `venue_id`. The previous
implementation attached the single Karjasilta counter to *both* venues, which made
identical pedestrian and cycling figures appear as if they described each venue
(`docs/DATA_MODEL.md` §7.2). Karjasilta is one measurement point elsewhere in Oulu, not at
either venue's door, and the configuration does not even record where it is: `sites.json`
holds its sensor ids and nothing that would let anyone compute a distance. Any link to a
venue belongs in the presentation layer and must be labelled as ambient context.

Three sites are configured. The original `raatti` site reads the **Karjasilta** sensors
(1.3 km from the venues; the id predates the naming and is kept so the raw cache stays
valid). `etelainen_alikulku` (Eteläinen alikulku, 0.7 km) and `raatti_kapy` (the actual
Raatti counter, 0.8 km) are the nearest city-centre counters that report the whole of 2026;
Pikisaarensilta, Hollihaka, Patosilta and Erkkolan silta were checked and return little or
no 2026 data. The forecast reads only the two centre sites, as their combined daily total
(`ovf_forecast.dataset.TRAFFIC_FEATURE_SITES`).

### Monthly tourism and school holidays

`tourism_monthly.csv` holds `month, hotel_nights, airport_passengers` for Oulu: hotel nights
from Statistics Finland table `matk/11lm` (municipality 564) and passengers at Oulu airport
(EFOU) from `ilma/12ib`, both through the open PxWeb API. Every `run` that includes the
`tourism` source refetches the whole series, because recent months get revised, and caches
it under `data/raw/tourism/statfin/<fetch day>.json`; the table is built from the newest
file. Figures appear about a month after the month ends.

`config/school_holidays.csv` lists school breaks as `from, to, name, source` ranges.
`calendar_daily.csv` carries them as `school_holiday_name` and `is_school_holiday`, and
the calendar now reaches 45 days past the last data day, so a 30-day forecast knows its
holidays. The `source` column says where each range comes from; spring 2026's winter
break is inferred (week 10, as in 2027), and summer 2027's end is a placeholder.

### `weather_hourly.source`

| Value | Meaning |
| --- | --- |
| `archive` | Reanalysis history, from `/v1/archive` |
| `forecast` | From `/v1/forecast`, which also covers recent days the archive has not caught up with |
| `climatology` | Long-term normals, for horizons past the 16-day forecast limit |

The last hours of the forecast horizon can legitimately come back empty from
Open-Meteo; those stay `NaN`.

### `manifest.json`

```json
{
  "generated_at": "2026-08-23T04:20:11Z",
  "pipeline": "ingest",
  "version": "1.0.0",
  "sources": [
    {"name": "jaskaretail", "status": "ok", "rows": 6816, "window": ["2026-08-16", "2026-08-23"]},
    {"name": "eco-counter", "status": "degraded", "rows": 0, "error": "HTTP 503"}
  ],
  "coverage": {
    "visitors_hourly": {"first": "...", "last": "...", "missing_hours": 12}
  },
  "quality_gates": {"passed": true, "warnings": []}
}
```

`status` is `ok`, `degraded` (some units failed), `failed` (all units failed) or
`skipped` (not selected by `--source`).

---

## How the pipeline behaves

1. **Incremental by default.** `--days-back 7`; a full rebuild is `--start 2026-01-01`.
2. **Raw response first, normalize second.** Nothing fetched is lost to a parsing bug.
3. **Idempotent.** Day files are overwritten and the canonical tables are always rebuilt
   from *every* day file, never appended to. Two consecutive runs over unchanged
   upstream data produce byte-identical files and an empty `git diff` — including
   `manifest.json`, which is left untouched when the only thing that would change is
   `generated_at`.
4. **Partial failure does not stop the run.** If Eco-Counter is down, visitors and
   weather are still fetched and the manifest records `degraded` or `failed`.
5. **Retries.** Three attempts with exponential backoff (1 s, 4 s, 16 s) on HTTP 5xx
   and timeouts. HTTP 4xx is a client mistake and is never retried.

### Quality gates

Gates run against the freshly built tables, before anything is written.

| Gate | Condition |
| --- | --- |
| `visitor_gap` | No run of unanswered visitor hours longer than 48 h within the last 30 days |
| `weather_coverage` | Weather covers at least 99 % of the fetched period |
| `negative_counts` | No negative counter values (negatives are rejected and logged during normalization) |
| `daily_capacity` | No day exceeds `capacity * 24 * 4` counted events — an obvious sensor fault |

When a gate fails, the tables it covers are written as `<name>.csv.rejected`, the
previous version is **left in place and stays authoritative**, the manifest records the
failure, and the run exits with code 1. Tables the gate does not cover are still
written normally.

`.rejected` files are gitignored: they are diagnostic output, not data.

**A note on non-contiguous windows.** Because the tables are densified across the whole
span of the day cache, days that were never fetched appear as `is_imputed` rows rather
than being silently skipped — a series with an invisible hole would hide the gap from
every downstream consumer. So backfilling January–May and then jumping straight to a
window in August will trip `visitor_gap` on the months in between, which is the gate
doing its job. The fix is to fetch the missing range, not to loosen the gate.

---

## Climatology

Open-Meteo forecasts at most 16 days ahead, so days 17–30 of a forecast need long-term
normals instead. Run this once:

```bash
python -m ovf_ingest climatology --years 2016-2025
```

It fetches ten years of hourly history per venue and reduces it to
`(day_of_year, hour) -> temp_mean, temp_min, temp_max, precip_mean, wind_mean` in
`data/reference/climatology/venue_{id}.csv`. `day_of_year` is on a common-year scale:
29 February is folded into 28 February, so day 60 means 1 March in every year.

---

## Configuration

| File | Contents |
| --- | --- |
| `config/venues.json` | Venue id, name, city, coordinates, capacity, `location_hierarchy_id`, ticket file path |
| `config/sites.json` | Eco-Counter sites: `site_id`, display name, GraphQL `domain`, and the four sensor ids |
| `config/sources.json` | Endpoints, cache directories, default window, HTTP timeout and retry policy, quality-gate thresholds |
| `config/holidays.csv` | Maintained Finnish holiday calendar |
| `config/school_holidays.csv` | Maintained Oulu school breaks as date ranges, with their source |

Venues:

| id | name | city | lat | lon | capacity | `location_hierarchy_id` |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pekuri | Oulu | 65.0120 | 25.4688 | 160 | 178 |
| 2 | Kaupungintalo | Oulu | 65.0140 | 25.4726 | 20 | 183 |

Both venues are in central Oulu, a few hundred metres apart. Open-Meteo answers from the
same grid cell for both, so their weather series are identical value for value. The fetch is
still per venue, because the contract is per venue and the coordinates could move; the
consequence for the models is that **weather cannot tell the two venues apart**. Any
difference between them comes from the calendar, the level and the weekday rhythm.

Ticket CSVs are matched case-insensitively against English and Finnish column aliases:
`DATE`/`pvm`, `TICKETS`/`liput`, `GROUPS`/`ryhmat`/`ryhmät`, `TOTAL`/`yhteensa`/`yhteensä`.
Dates are parsed with explicit formats only (`d.m.YYYY`, then `YYYY-MM-DD`), never by
inference. When the total column is absent it is derived as `tickets_sold + groups_sold`.

### Producing the ticket CSVs

The ticket files are the one input nothing fetches: the opening team maintains a
spreadsheet and exports it as CSV. `tools/tickets-parser.html` converts that export into
the per-venue file this pipeline reads. Open it straight from the filesystem, no server
and no install:

```bash
open tools/tickets-parser.html
```

One self-contained file, zero external requests, everything processed in the browser.
It auto-detects the encoding (the export is windows-1252, not UTF-8), the delimiter and
the venue profile, sums the multi-column channel totals, and reports every skipped row
and every anomaly rather than dropping anything silently. `?selftest=1` runs its test
suite. Column mappings, the known source-data problems and the regression results are
documented in [`tools/README.md`](tools/README.md).

Note that these columns are visitor **channels** (booking, web shop, door, phone,
groups, house guests), not ticket products. `tickets_sold` and `groups_sold` mean
individual and group visitors here; they are not a sales report.

---

## Development

```bash
make check      # ruff + mypy + pytest
```

Tests never touch the network. `packages/ingest/tests/fixtures/` holds responses
captured from the live APIs, and the end-to-end tests drive the pipeline through
offline stand-ins for the three clients. Covered: each client's parsing, both 2026
daylight saving transitions, the `is_imputed` logic, every quality gate firing,
manifest structure, partial-failure handling, and byte-level idempotency.

The forecast tests run on a synthetic dataset with a known weekly rhythm, known opening
hours and a known weather response (`packages/forecast/tests/synthetic.py`), so they
assert what a model *should* have learned rather than whatever it happens to produce.
Covered: that no feature reads an observation from after the forecast origin, that the
hourly forecasts sum to the daily one in the exported files, that `p10 <= p50 <= p90`
everywhere, that the profile shares sum to 1 per weekday, that the backtest never trains
on data after its origin, that a missing prophet install is skipped cleanly, and that two
runs differ only in `generated_at`. `test_acceptance.py` additionally measures the real
committed data and fails if the baseline stops beating the seasonal-naive benchmark.


---

## Part 3: measuring forecast accuracy

`python -m ovf_forecast evaluate` answers one question at a time: **train on everything
up to this day, forecast that period, did it land, and is the difference from a simple
rule real?**

It is not the same thing as `backtest`. `backtest` is part of the production pipeline:
it sweeps origins to derive the prediction intervals a forecast ships with. `evaluate`
is a measuring instrument you point at a period you choose, and it ends in a verdict
rather than a set of intervals.

Everything it prints and writes is in Finnish, including the verdict paragraph and the
stored reports. Only this README and the code are in English.

### Two ways to run it

One window, the common case. Train on everything up to 31 March, forecast April:

```bash
python -m ovf_forecast evaluate --test 2026-04
```

`--test` also takes `2026-04-15` for a single day and `2026-04-01:2026-04-30` for an
explicit range. `--train-end` is optional: without it the origin is the day before the
test period starts, which is what you almost always want.

Many windows, which is what actually constitutes evidence:

```bash
python -m ovf_forecast evaluate --sweep monthly --from 2026-04 --to 2026-08 --models baseline
```

That runs one window per month, stores each separately, and writes a pooled verdict on
top. About a minute without Prophet installed. `--sweep rolling --step 14 --horizon 30`
does the same with origins stepping back a fortnight at a time instead of by calendar
month.

Sweeps skip any window with fewer than 60 training days. With history starting on
1 January 2026, April is the first month that can be evaluated.

Through the Makefile: `make evaluate`, `make evaluate-sweep`, `make evaluate-list`.

### What you get back

The command prints the verdict as one paragraph and tells you where it was stored. Each
run writes six files under `data/evaluations/{run_id}/`:

| File | Contents |
| --- | --- |
| `report.md` | The readable report, nine sections, verdict first, in Finnish |
| `report.en.md` | The same report in English |
| `metrics.json` | Every metric, per venue, model, horizon bucket and weather mode |
| `verdicts.json` | The same verdicts a machine can read |
| `predictions.csv` | `venue_id, date, horizon_days, model, weather_mode, y_true, p10, p50, p90` |
| `config.json` | Every parameter the run used |

`data/evaluations/index.json` is the registry. Run ids are deterministic and readable,
for example `eval_v1_2026-03-31_2026-04-01_2026-04-30_baseline`, so re-running the same
window overwrites its directory instead of accumulating near-duplicates.

To read stored results:

```bash
python -m ovf_forecast evaluate list                  # what has been evaluated
python -m ovf_forecast evaluate report --id <run_id>  # one stored report
python -m ovf_forecast evaluate report --pooled       # every stored run as one verdict
```

### Reading a result in thirty seconds

The report opens with a paragraph that already contains the answer. If you want to check
it yourself, four numbers carry the whole thing:

1. **The verdict and its interval.** `d` is the model's mean daily absolute error minus
   the reference's. Negative means the model is closer. The verdict is `parempi`,
   `huonompi` or `ei havaittavaa eroa`, decided by whether the 95 % bootstrap interval
   clears zero.
2. **MDE, the smallest detectable difference.** Only meaningful when the verdict is
   `ei havaittavaa eroa`, and then it is essential: it separates "the two are equally
   good" from "this sample was too small to tell". On one month of this data it runs
   around 30 % of the reference MAE, so a single month can only prove large differences.
3. **The period total.** Forecast total against actual, in visitors and per cent. This
   is a different question from daily accuracy and the two regularly disagree. In April
   the `climatology_dow` rule hit venue 1's monthly total to within 0.8 % while its daily
   MAE was 22 % of the daily mean.
4. **Coverage and bias.** Coverage says whether the p10–p90 band is honest; the target is
   0.80 and the report gives an exact binomial interval around what was observed. Bias
   says whether the model is systematically high or low rather than merely noisy.

### Flags

| Flag | Default | Meaning |
| --- | --- | --- |
| `--test` | — | `YYYY-MM`, `YYYY-MM-DD` or `YYYY-MM-DD:YYYY-MM-DD`. Required unless `--sweep` is given |
| `--train-end` | day before `--test` | Last day the model may see |
| `--sweep` | — | `monthly` (needs `--from` and `--to`) or `rolling` |
| `--step`, `--horizon`, `--max-windows` | 14, 30, 12 | Rolling sweeps only |
| `--models` | `baseline,prophet_xgb` | Comma separated. Prophet is skipped with a warning if not installed |
| `--reference` | `best` | `best` picks the hardest baseline per window. Also `seasonal_naive`, `moving_average_28d`, `climatology_dow` |
| `--weather` | all three | `perfect`, `operational`, `climatology`. The verdict uses `operational` |
| `--train-window` | `all` | `all`, or a number of days for a sliding training window |
| `--venue` | every venue | Repeatable |
| `--resamples`, `--seed` | 10000, 20260101 | Bootstrap. The run is deterministic |

Exit codes match the rest of the CLI: 0 succeeded, 1 a venue could not be evaluated,
2 nothing could be produced.

### Four ways to fool yourself

**Quoting the `perfect` weather number.** Every window is scored three times: with the
observed weather, with a forecast out to 16 days and climatology after that, and with
climatology throughout. `perfect` is an upper bound on what the model could do if the
weather were known, not a result. `operational` is the headline. The gap between
`perfect` and `climatology` is itself worth reading: it is the share of the model's
accuracy that rests on knowing the weather.

**Choosing an easy reference.** The default `best` grades the model against whichever of
the three baselines won that window, which is deliberately the hardest opponent
available. `--reference seasonal_naive` will produce friendlier numbers that mean less.

**Treating one window as proof.** A single origin's thirty errors share one training set
and one state of the world, so they are nowhere near thirty independent observations.
The per-window verdict is descriptive. The pooled verdict across a sweep, which
resamples whole windows, is the evidence.

**Trusting the period-total interval when it is flagged.** That interval comes from a
nested backtest run entirely inside the training window, and on short histories it has
few origins to work with. April has three. When the nested models are biased rather than
merely noisy, the report says so explicitly per model and tells you to read the total's
error and the bias separately instead.

### Where the numbers stand

The monthly sweep from April to August 2026 is committed under `data/evaluations/`. On
both venues **the baseline model loses to the best simple rule**. Pooled across five
windows the model is worse by 60.0 visitors per day on venue 1 (95 % interval +3.1 to
+124.4) and by 17.1 on venue 2 (+3.7 to +32.7). By sign it was ahead in one window of
five, and two individual windows were significantly worse.

That is a real result, not a broken pipeline. Roughly eight months of history from a
single year is not enough to learn a seasonal pattern, and a weekday mean computed from
the training data is a genuinely strong opponent on that much data. The most promising
next step is an event calendar as a feature, since neither the model nor the baselines
currently know that anything is happening on a given day.

[`docs/EVALUATION.md`](docs/EVALUATION.md) covers the leakage rules, the statistics and,
in chapter 11, what these results specifically do not prove.

---

## Part 4: the quietest days of the month

`python -m ovf_forecast quiet` answers the question the forecast does not:
**which days of next month will be the quietest ones**, so a customer activation event can
be scheduled where the free capacity is.

It is a ranking problem rather than a level problem, and that is why it is a separate
command rather than a flag on `run`. A level forecast has to know how busy October will
be; a ranking only has to know which Wednesday in October is the slow one. Every number
the command produces is divided by the month's own median day, so an error in the level
cancels instead of accumulating.

Everything it prints and writes is in Finnish, as with `evaluate`. Only this README and
the code are in English.

### Measure before you recommend

```bash
python -m ovf_forecast quiet backtest    # slide a window over the history and score it
python -m ovf_forecast quiet             # then name next month's quiet days
```

In that order. The forecast quotes whatever the newest stored sweep measured for that
venue and rule, and when nothing has been measured it says so instead of implying it has
been validated.

### What counts as a quiet day

Three decisions, all in `ovf_forecast.quiet.threshold`:

1. **Which days can be chosen.** A day the venue is closed is the quietest day of every
   month and useless for an event. A weekday whose median sits below 15 % of the venue's
   own median is treated as closed — venue 2's Mondays land at 14 % — and so are public
   holidays at a venue that shuts on them. On the truth side two more exclusions apply,
   because both need the observation: a day with no visitors at all, and a day the counter
   did not answer for the whole of.
2. **Where the line falls.** The quiet set is the lowest 20 % of a month's eligible days,
   clamped to between 3 and 10 days. On the committed history that line sits at 0.70 x the
   month's median day.
3. **Whether the answer is worth acting on.** A set that is less than 15 % below the month
   median is reported as a month the model cannot separate, not as a recommendation.

The 20 % is a measured trade-off rather than a constant, and
[docs/QUIET_DAYS.md](docs/QUIET_DAYS.md) chapter 3 has the table behind it. A tighter
threshold gives quieter days and a shorter list: at 10 % the chosen days average 41 %
below the median day against 26 % at 20 %. If you only need one or two dates, ask for
`--top-k 3`.

### What you get back

The report is the whole month, not six dates. Whoever schedules the event has constraints
the model knows nothing about, and the sixth-quietest day being nearly as good as the
second is what lets them trade one against the other. Every eligible day carries:

- its **rank** and its ratio to the month's median day,
- a **selection probability**: how often it landed in the quiet set across 10 000
  simulated months, drawn by block bootstrap from the rule's own measured errors,
- a **tie count**, because the default rule gives every Sunday of a month the same score.
  Tied days share one probability, and when the cut runs through a tie group the report
  says the choice among them is yours,
- the forecast **weather**, as context. It is deliberately not in the score: it was tested
  and did not improve the ranking.

Each run writes `report.md`, `report.en.md`, `days.csv`, `metrics.json`, `verdicts.json`
and `config.json` under `data/quiet/{run_id}/`, plus a line in `index.json`. A sweep also
writes `windows.csv`. Run ids are deterministic, so re-running a month overwrites its own
directory, and nothing inside one carries a wall clock time.

### The test tool

`quiet backtest` trains to the end of a month, names that month's quiet days, and opens
the month only then. The default sweep is monthly because the question is monthly and
calendar months do not overlap; `--sweep rolling` is available and the report discloses
that its windows share days.

The headline is **benefit**: `1 - (mean of the named days / the month's median day)`, with
a 95 % bootstrap interval that resamples whole windows rather than days. Alongside it the
report gives the hit rate against what naming days at random would score, the share of the
achievable quietness captured, a rank correlation, and a calibration table that checks the
published probabilities against how often those days really landed in the quiet set.

### Where the numbers stand

Monthly sweep, April to August 2026, committed under `data/quiet/`:

| Venue | Benefit | 95 % interval | Hit rate | Chance | Captured | Verdict |
| --- | ---: | --- | ---: | ---: | ---: | --- |
| Pekuri (1) | 7 % | -1 % to 17 % | 40 % | 21 % | 20 % | no detectable benefit |
| Kaupungintalo (2) | 45 % | 25 % to 65 % | 67 % | 22 % | 72 % | **useful** |

**On venue 2 the method works.** The named days were 45 % quieter than a median day, which
is 72 % of everything hindsight could have collected. Most of that signal is calendar
structure: the closed Mondays are filtered out of the candidates, and the days around
public holidays are genuinely and predictably quiet.

**On venue 1 it does not.** The interval spans zero, and the reason is not that venue 1's
weekly rhythm is weaker — it is stronger. It goes in three steps. There is less to win:
1.4 % of venue 1's candidate days fall below half the month's median and none below 0.3 x,
against 14.5 % and 11.6 % at venue 2, so perfect hindsight would collect 35 % rather than
63 %. Weekday carries less of what is there: a rule that knew the month's true weekday
means in advance would get 17 % of that 35 %, against 44 % of 63 %. And the rule does not
reach even that ceiling, because venue 1's weekday rhythm drifts — Monday is the quietest
day of January at 0.56 x the median and among the busiest of July at 1.36 x — so a mean
over the training window describes a rhythm the forecast month no longer has. The
remainder is day-level variation this dataset cannot explain: weather correlates about 0.1
with the residual, and there is no event calendar. Venue 1's three busiest days are
Fridays at 319 %, 302 % and 252 % of the median, and nothing in the data marks them.
[docs/QUIET_DAYS.md](docs/QUIET_DAYS.md) chapter 7.1 has the decomposition.

That is a result, not a broken pipeline, and the verdict says so every time venue 1's next
month is asked for. [docs/QUIET_DAYS.md](docs/QUIET_DAYS.md) chapters 7 and 11 cover it,
and chapter 12 lists what would move it.

---

## Part 2: the web section

`packages/web` is an Astro 5 site with `output: 'static'`. It has no server routes, no
API endpoints and no CDN scripts: every dependency comes from npm and is bundled. The
browser never fetches data at runtime, because there is nothing to fetch.

The interface is bilingual. Finnish is the default and lives at the root; English sits
behind `/en`. Every count carries its unit in both languages, because `visitors_total` is
the sum of entries and exits rather than a headcount.

Timestamps are Finnish local time in both languages. The English pages describe the same
instants, they do not convert them: a venue that closes at 19:00 closes at 19:00 on both
sites. Only the spelling changes, from `22.5.2026` to `22 May 2026` and from `1 234` to
`1,234`.

### Requirements

Node 20.11 or newer, and npm 10 or newer. From the repository root:

```bash
npm install
```

The workspace is declared in the root `package.json`, so this installs
`packages/web` as well.

### Commands

Run these from the repository root. Each one forwards to the `@ovf/web` workspace.

```bash
npm run dev        # package the data, then start the dev server on :4321
npm run data       # only rebuild packages/web/src/data/*.json
npm run build      # prebuild runs npm run data, then astro build into packages/web/dist
npm run preview    # serve the built dist/ locally
npm run check      # astro check: TypeScript in strict mode across pages, islands and scripts
npm test           # vitest: build-data transforms plus schema validation against the real files
npm run test:e2e   # playwright smoke test against a freshly built dist/
```

The Makefile wraps the same steps: `make web`, `make web-dev`, `make web-data`,
`make web-check`, `make web-test`. `make all` runs ingest, forecast and the web build in
that order.

Playwright needs its browser once: `npx playwright install chromium` inside
`packages/web`.

### Build-time data packaging

`scripts/build-data.ts` runs as the npm `prebuild` step. It reads `data/processed/`,
`data/forecasts/latest/` and `data/evaluations/`, computes the aggregates, and writes
seven files into `packages/web/src/data/`, which is gitignored because it is derived:

| File | Contents |
| --- | --- |
| `meta.json` | Venues, run timestamps, coverage, quality warnings |
| `daily.json` | Per-venue daily series: visitors, weather, tickets, holidays |
| `hourly.json` | Hourly series, the last 120 days only |
| `profile.json` | Weekday x hour matrix, mean and median |
| `forecast.json` | 7-day hourly and 30-day daily, both models |
| `quality.json` | Backtest metrics and the forecast-versus-actual series |
| `accuracy.json` | Stored evaluation runs: verdicts, metrics, daily series |

Total under 500 kB, of which `accuracy.json` is under 150 kB. Floats are rounded to one
decimal and shares to three, counts to integers, and the largest files are
column-oriented rather than arrays of objects, so the payload does not grow out of budget
as the history lengthens. The script prints the size of each file.

The data contract is typed in `src/lib/types.ts` and the input columns are listed in
`scripts/lib/schema.ts`. Both are checked, never assumed.

`accuracy.json` reads the verdicts out of each run's `verdicts.json` as they stand and
never recomputes them; only the things a verdict does not contain, the daily metrics, the
horizon buckets, the worst days and the daily series, are derived from `predictions.csv`
at build time. It is kept small by three rules: only the rows in the run's primary
weather mode, daily series from at most the twelve newest window runs plus every run a
sweep refers to, and a sweep drawing its series from its member windows rather than
storing a second copy.

### Build gates

The build fails, with a message rather than a stack trace, when:

- `data/processed/manifest.json` is missing, or older than 48 hours
- the forecast files are missing or empty
- any input file's columns differ from `scripts/lib/schema.ts`
- a stored evaluation run's `verdicts.json` is not `schema_version: v1`

Evaluation data is the one exception to the first rule. It is an optional step, unlike
ingest and forecast, so a missing or empty `data/evaluations/` writes an `accuracy.json`
with no runs and `/accuracy` renders its empty state. A run whose schema version is
unknown still fails the build, and the message names the run and the version it read:
rendering an unknown version silently would be worse than not deploying.

A failed build is the correct outcome: a site that silently shows week-old numbers as
current is worse than one that does not deploy. The age limit can be relaxed for a
deliberate run against an old dataset:

```bash
OVF_MAX_MANIFEST_AGE_HOURS=720 npm run build
```

`OVF_NOW` overrides the clock, `OVF_HOURLY_DAYS` the hourly window and
`OVF_EVALUATIONS_DIR` the evaluation directory; all three exist for tests and
reproducible runs.

### Pages

| Path | Contents |
| --- | --- |
| `/` | Both venues side by side, last 30 days, next 7 days, key figures, data freshness |
| `/venue/[id]` | Hourly and daily series, weekday x hour heatmap, capacity, ticket comparison |
| `/weather` | Temperature scatter with a linear fit, rainy versus dry, weather-class distribution |
| `/forecast` | 7-day hourly and 30-day daily, p10 to p90 band, model comparison, weather source marked |
| `/quality` | Backtest by horizon, MAE and coverage, comparison to seasonal naive, known limits |
| `/accuracy` | Stored evaluation runs: verdict, difference against the reference, period total, calibration |
| `/about` | Where the data comes from, what the numbers mean, what they do not mean |

Each of those exists twice: at the path above in Finnish, and under `/en` in English, so
`/venue/1` and `/en/venue/1` are the same page in two languages. That is 16 pages in all.

#### `/quality` and `/accuracy` answer different questions

The two are easy to confuse, so each page opens with a short note and a link to the
other.

`/quality` measures **the production pipeline**: the rolling origin backtest that the
prediction intervals a published forecast carries are derived from. It moves on every
run.

`/accuracy` measures **chosen windows**: train up to here, forecast that period, did the
model beat a simple rule. It moves only when somebody runs `evaluate`, and it ends in a
verdict rather than a set of intervals. The run selector lists every stored run, sweeps
first, and keeps the selected one in the address as `#run=<run_id>` so a single run can
be shared as a link. Without JavaScript the page shows the newest sweep. Verdicts are
shown as they stand, including when they go against the model, and a
"no detectable difference" verdict always carries its MDE, because without it the reader
cannot tell an honest tie from a sample too small to decide. Part 3 above and
[`docs/EVALUATION.md`](docs/EVALUATION.md) chapter 11 are what the page's closing section
condenses.

### Two languages, one page each

A page is written once, as a component in `src/views/`, and takes `lang` as a prop. The
files in `src/pages/` are three-line route stubs that pick the language:

```
src/pages/venue/[id].astro      -> <VenueView lang="fi" venue={venue} />
src/pages/en/venue/[id].astro   -> <VenueView lang="en" venue={venue} />
```

The two route trees mirror each other one to one. That is what lets the language switch
in the header stay on the page you are reading instead of dropping you on the front page:
`localizedPath()` in `src/i18n/index.ts` maps any path to its counterpart, and the same
function generates the `hreflang` alternates in the head.

The switch is two ordinary links. It works with the keyboard and without JavaScript, and
the choice is not remembered in `localStorage`, so a shared URL always opens in the
language it names.

| File | Contents |
| --- | --- |
| `src/i18n/index.ts` | Locales, path mapping, `hreflang` codes |
| `src/i18n/ui/fi.ts` | Finnish page text. This is the source of truth |
| `src/i18n/ui/en.ts` | English page text, typed as `Translation` against the Finnish file |
| `src/i18n/charts.ts` | The strings the chart islands need, both languages |

Two things follow from typing `en.ts` against `fi.ts`. A missing key fails `npm run check`
rather than rendering `undefined`, and a string that gained a parameter cannot be left
behind with the old signature. `tests/i18n.test.ts` covers what types cannot see: that no
English value is still verbatim Finnish, that no value is empty, and that every route maps
to its counterpart and back.

Chart strings live apart from the page dictionary because islands are bundled for the
browser. Only `charts.ts` ships to the client; the long prose in `ui/` runs at build time
and never reaches it.

To add a string: put it in `fi.ts`, run `npm run check`, and the type error tells you
exactly what `en.ts` is missing. Use a function rather than concatenation whenever a
number or a date is involved, so word order can differ between the two languages.

### Charts

Charts are Observable Plot drawn by vanilla TypeScript islands, loaded with
`client:visible`. There is no React, Vue or Svelte integration; `src/renderer/`
registers a small Astro renderer instead, so `client:visible` works against a plain
`(element, props) => void` function. The server-rendered placeholder is not decoration:
`client:visible` observes the island's children, so an island that renders nothing on
the server never hydrates.

Every chart has a text alternative and a table underneath it, both rendered on the
server. Colour scales are sequential and keep their order in greyscale, series differ by
dash pattern as well as colour, selectors are ordinary buttons, and no view depends on
`localStorage`. Wide content scrolls inside its own container; the page itself never
scrolls sideways.

Measured on the built output: Lighthouse performance 99-100 and accessibility 100 on every
page in both languages, and the front page weighs about 100 kB gzipped including the Plot
bundle.

### Deployment

Cloudflare Pages, configured against the repository root:

| Setting | Value |
| --- | --- |
| Root directory | repository root |
| Build command | `npm run build` |
| Output directory | `packages/web/dist` |
| Node version | Read from `.node-version` at the repository root (currently 22) |

`.github/workflows/deploy.yml` builds, runs both test suites and publishes on every push
to `main`. Pull requests are built and tested but not published. It needs two secrets,
`CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID`, and optionally the repository
variable `CLOUDFLARE_PAGES_PROJECT` when the Pages project is not named
`oulu2026-visitor-flow`.

The workflow builds from the files in the repository, so the daily run has to commit
`data/processed/` and `data/forecasts/latest/` for the published site to move forward.
Push the data and the site follows; do not push it and the 48-hour gate stops the deploy
rather than publishing stale numbers.

The pages carry `<meta name="robots" content="noindex">`. The site is meant to be shared
as a link inside the organisation, not indexed.

---

## Repository layout

```
config/                          venues, sites, sources, holidays
packages/ingest/src/ovf_ingest/
  cli.py         command line entry point and run orchestration
  config.py      pydantic models for config/
  normalize.py   time zone contract, payload parsing, canonical table builders
  store.py       raw cache and canonical table I/O
  validate.py    quality gates and manifest construction
  climatology.py long-term weather normals
  clients/       jaskaretail.py, openmeteo.py, ecocounter.py, shared retry policy
packages/ingest/tests/
packages/forecast/src/ovf_forecast/
  cli.py         command line entry point and run orchestration
  dataset.py     reads data/processed, builds history and future covariate frames
  features.py    daily features; the layer that guarantees no future leaks in
  profile.py     shared hourly profile, so hourly forecasts sum to the daily one
  backtest.py    rolling origin validation and the metrics computed from it
  intervals.py   empirical prediction intervals from measured backtest error
  export.py      writes data/forecasts deterministically
  models/        base.py (protocol + registry), baseline.py, prophet_xgb.py
  evaluation/    windows.py (what is evaluated), runner.py (leak-free forecasting),
                 baselines.py, metrics.py, significance.py (bootstrap, DM, power),
                 totals.py (period total, simulated not summed), store.py, report.py
packages/forecast/tests/
packages/web/
  astro.config.mjs               static output, Tailwind, the vanilla island renderer
  scripts/build-data.ts          data/ -> src/data/*.json, with the build gates
  scripts/lib/                   csv.ts, schema.ts, transform.ts, accuracy.ts, read.ts, paths.ts
  src/lib/                       types.ts (the data contract), dates, format, weather, series
  src/i18n/                      locales and path mapping, ui/fi.ts + ui/en.ts, charts.ts
  src/renderer/                  the Astro renderer that makes client:visible work without a framework
  src/charts/                    Observable Plot islands: timeseries, heatmap, scatter, bars, lines, forecast, backtest
  src/components/                Layout, SiteNav, LanguageSwitch, QualityBanner, Figure, TableScroll, StatCard, Callout
  src/views/                     one component per page, rendered once per language
  src/pages/                     Finnish routes, plus src/pages/en for the English ones
  tests/                         vitest unit and schema tests, tests/e2e Playwright smoke test
data/raw/        immutable per-day response cache
data/processed/  canonical tables and manifest.json
data/reference/  climatology
data/forecasts/  latest/ plus one dated archive per run
docs/            DATA_MODEL.md, FRAMEWORK_PLAN.md, FORECAST_MODEL.md, EVALUATION.md,
                 QUIET_DAYS.md, CLAUDE_CODE_PROMPTS.md, MUUNNOSRAPORTTI.md
                 every one of them also as <NAME>.en.md, an English translation
tools/
  tickets-parser.html            browser tool: opening-team CSV export -> per-venue tickets file
  README.md                      column mappings, known source-data problems, regression results
  MUUNNOSRAPORTTI.md             report from the hand-run conversion, the regression baseline
  fixtures/                      real source files and the expected output
.github/workflows/deploy.yml     build, test and publish to Cloudflare Pages
```
