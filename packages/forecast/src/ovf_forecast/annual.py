"""A provisional monthly forecast for a whole calendar year, built from named factors.

The daily models in this package cannot forecast a year ahead: there is one year of
history, the level features freeze at the origin, and weather beyond 16 days is
climatology anyway. So the annual forecast is deliberately a different, transparent
construction. Every month of the target year is

    p50 = base level (2026, normalised) x calendar of the target month
          x tourism^e x traffic^e x population^e x economy^e x programme x weather

and every factor is written to the output next to the number it produced, so a reader
can see exactly what each assumption contributes and replace one they disagree with.

* **Base level.** For each month of 2026, the mean daily count after dividing out the
  day-of-week pattern, public holidays and school holidays (all measured on 2026), and
  the weather's measured deviation from its ten-year normal. December 2026 is not yet
  observed; it is November's level times last year's December/November hotel-night ratio.
* **Calendar.** The target month's own days: its weekday mix, public holidays and school
  holidays, each weighted by the same 2026 factors.
* **Drivers.** Monthly tourism (hotel nights, airport passengers), the city-centre
  counters' year-on-year trend, the population projection and the private consumption
  forecast, each raised to an elasticity from ``config/annual_assumptions.json``.
* **Range.** A low and a high scenario take the other end of every assumption range,
  then widen by the measured monthly error of the replay.

None of this is a fitted model, and the output says so. It is a structured way of
writing down what the data and the published forecasts imply.
"""

from __future__ import annotations

import calendar as pycalendar
import json
import math
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from typing import Any

import numpy as np
import pandas as pd

from . import log_event
from .dataset import (
    TOURISM_SERIES,
    TRAFFIC_COLUMNS,
    ProcessedData,
    normalized_day_of_year,
    venue_history,
)
from .features import TARGET

ANNUAL_DIR = "data/forecasts"
ASSUMPTIONS_PATH = "config/annual_assumptions.json"
SCENARIOS = ("low", "central", "high")
SHRINK_DAYS = 5.0
FACTOR_FLOOR, FACTOR_CEILING = 0.2, 3.0
WEATHER_COEF_LIMIT = 0.02
# The first two weeks after a sensor or venue starts are not a level (FORECAST_MODEL ch. 7).
START_UP_DAYS = 14
# A month needs this many usable days to set its own base level.
MIN_BASE_DAYS = 14

OUTPUT_COLUMNS = [
    "venue_id",
    "month",
    "days",
    "public_holidays",
    "school_holiday_days",
    "temp_normal",
    "precip_normal",
    "base_daily_level",
    "calendar_days_equivalent",
    "weather_factor",
    "tourism_factor",
    "traffic_factor",
    "population_factor",
    "economy_factor",
    "programme_factor",
    "low",
    "p50",
    "high",
    "actual_2026",
]


@dataclass(frozen=True)
class DayFactors:
    """The 2026 day-level pattern a month total is built from."""

    weekday: dict[int, float]
    holiday: float
    school_holiday: float
    weather_temp: float
    weather_precip: float


def maintained_days(root: Path) -> tuple[set[date], set[date]]:
    """Public holidays and school-holiday days straight from the maintained config files.

    The ingest calendar only reaches a few weeks past the data, so a whole target year
    has to read the sources the calendar is built from.
    """
    holidays: set[date] = set()
    school: set[date] = set()
    holiday_path = root / "config" / "holidays.csv"
    if holiday_path.is_file():
        frame = pd.read_csv(holiday_path, dtype=str, keep_default_na=False)
        holidays = {date.fromisoformat(value.strip()) for value in frame["date"] if value.strip()}
    school_path = root / "config" / "school_holidays.csv"
    if school_path.is_file():
        frame = pd.read_csv(school_path, dtype=str, keep_default_na=False)
        for first, last in zip(frame["from"], frame["to"], strict=True):
            day, end = date.fromisoformat(first.strip()), date.fromisoformat(last.strip())
            while day <= end:
                school.add(day)
                day = date.fromordinal(day.toordinal() + 1)
    return holidays, school


def load_assumptions(root: Path) -> dict[str, Any]:
    """Read ``config/annual_assumptions.json``."""
    path = root / ASSUMPTIONS_PATH
    if not path.is_file():
        raise FileNotFoundError(f"Missing {path}; the annual forecast needs its assumptions file")
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, dict):
        raise ValueError(f"{path} must hold a JSON object")
    return payload


# --------------------------------------------------------------------------------------
# Day-level pattern measured on the history
# --------------------------------------------------------------------------------------


def _shrunk(ratio: float, n: int) -> float:
    """Pull a ratio measured on ``n`` days towards 1 so a handful of days cannot dominate."""
    if not np.isfinite(ratio) or n <= 0:
        return 1.0
    return float(1.0 + (ratio - 1.0) * n / (n + SHRINK_DAYS))


def _normals(data: ProcessedData, venue_id: int) -> pd.DataFrame:
    normals = data.climatology.get(venue_id)
    if normals is None or normals.empty:
        return pd.DataFrame(columns=["day_of_year", "temp_mean", "precip_sum"])
    return normals[["day_of_year", "temp_mean", "precip_sum"]]


def _history_frame(data: ProcessedData, venue_id: int) -> pd.DataFrame:
    """Observed open days with calendar flags and weather anomalies."""
    history = venue_history(data, venue_id)
    frame = history.loc[pd.to_numeric(history[TARGET], errors="coerce") > 0].copy()
    frame["y"] = pd.to_numeric(frame[TARGET], errors="coerce").astype("float64")
    frame["weekday"] = frame["date"].dt.dayofweek
    frame["month_key"] = frame["date"].dt.to_period("M")
    frame["holiday"] = frame["is_holiday"].astype(str).isin(["True", "1", "1.0"])
    frame["school"] = frame["is_school_holiday"].astype(str).isin(["True", "1", "1.0"])
    normals = _normals(data, venue_id).set_index("day_of_year")
    doy = [normalized_day_of_year(day.date()) for day in frame["date"]]
    temp_normal = normals["temp_mean"].reindex(doy).to_numpy(dtype="float64")
    precip_normal = normals["precip_sum"].reindex(doy).to_numpy(dtype="float64")
    frame["temp_anomaly"] = pd.to_numeric(frame["temp_mean"], errors="coerce") - temp_normal
    frame["precip_anomaly"] = pd.to_numeric(frame["precip_sum"], errors="coerce") - precip_normal
    return frame


def measure_day_factors(frame: pd.DataFrame) -> DayFactors:
    """Weekday, holiday, school-holiday and weather effects, each within its month.

    Every ratio is taken against the day's own month, so the season does not leak into
    the weekday or holiday effect. School holidays are compared only in months that hold
    both school days and holiday days, for the same reason: summer is all holiday and
    says nothing about the holiday itself.
    """
    month_mean = frame.groupby("month_key")["y"].transform("mean")
    relative = frame["y"] / month_mean
    plain = ~frame["holiday"] & ~frame["school"]
    weekday = relative[plain].groupby(frame.loc[plain, "weekday"]).mean()
    weekday = weekday / weekday.mean()
    weekday_map = {int(day): float(weekday.get(day, 1.0)) for day in range(7)}

    expected = frame["weekday"].map(weekday_map) * month_mean
    ratio = frame["y"] / expected
    holiday_days = frame["holiday"]
    holiday = _shrunk(float(ratio[holiday_days].median()), int(holiday_days.sum()))

    school_ratios: list[float] = []
    school_n = 0
    for _, group in frame.loc[~frame["holiday"]].groupby("month_key"):
        if group["school"].any() and (~group["school"]).any():
            g_ratio = ratio.loc[group.index]
            school_ratios.append(float(g_ratio[group["school"]].mean() / g_ratio[~group["school"]].mean()))
            school_n += int(group["school"].sum())
    school = _shrunk(float(np.mean(school_ratios)) if school_ratios else 1.0, school_n)

    # Weather: log of the calendar-adjusted ratio on temperature and precipitation
    # anomalies, month-demeaned. Coefficients are clipped: one year of days cannot
    # support a large weather elasticity, and the daily models measured it as small.
    adjusted = ratio / np.where(frame["school"], school, 1.0) / np.where(frame["holiday"], holiday, 1.0)
    usable = frame.assign(log_ratio=np.log(adjusted)).dropna(subset=["temp_anomaly", "precip_anomaly"])
    temp_coef = precip_coef = 0.0
    if len(usable) > 60:
        centred = usable.groupby("month_key")[["log_ratio", "temp_anomaly", "precip_anomaly"]].transform(
            lambda values: values - values.mean()
        )
        design = centred[["temp_anomaly", "precip_anomaly"]].to_numpy(dtype="float64")
        target = centred["log_ratio"].to_numpy(dtype="float64")
        coefficients, *_ = np.linalg.lstsq(design, target, rcond=None)
        temp_coef = float(np.clip(coefficients[0], -WEATHER_COEF_LIMIT, WEATHER_COEF_LIMIT))
        precip_coef = float(np.clip(coefficients[1], -WEATHER_COEF_LIMIT, WEATHER_COEF_LIMIT))
    return DayFactors(weekday_map, holiday, school, temp_coef, precip_coef)


def _day_weight(day: date, factors: DayFactors, holidays: set[date], school: set[date]) -> float:
    weight = factors.weekday.get(day.weekday(), 1.0)
    if day in holidays:
        weight *= factors.holiday
    if day in school:
        weight *= factors.school_holiday
    return weight


# --------------------------------------------------------------------------------------
# Drivers
# --------------------------------------------------------------------------------------


def _tourism_lookup(data: ProcessedData) -> dict[str, dict[pd.Period, float]]:
    tourism = data.tourism_monthly
    return {
        name: {
            pd.Period(str(month), freq="M"): float(value)
            for month, value in zip(tourism["month"], tourism[name], strict=True)
            if pd.notna(value)
        }
        for name in TOURISM_SERIES
    }


def _trend_growth(series: dict[pd.Period, float], years: list[int]) -> float:
    """Annual growth of the yearly totals between the first and last trend year."""
    totals = {
        year: sum(value for period, value in series.items() if period.year == year) for year in years
    }
    first, last = years[0], years[-1]
    if totals.get(first, 0) <= 0 or totals.get(last, 0) <= 0:
        return 0.0
    return float((totals[last] / totals[first]) ** (1.0 / (last - first)) - 1.0)


def tourism_factor(data: ProcessedData, year: int, month: int, assumptions: dict[str, Any]) -> float:
    """Target month's projected tourism over the base year's, both series combined.

    The target month is the year before the base year grown by the pre-base trend, so a
    one-off bump in the base year fades. A base month not yet published is estimated as
    the year before times the mean year-on-year change of the last three published months.
    """
    lookup = _tourism_lookup(data)
    trend_years = [int(value) for value in assumptions["tourism"]["trend_years"]]
    base_year, reference_year = year - 1, year - 2
    ratios: list[float] = []
    for name in TOURISM_SERIES:
        series = lookup[name]
        if not series:
            continue
        growth = _trend_growth(series, trend_years)
        reference = series.get(pd.Period(year=reference_year, month=month, freq="M"))
        base = series.get(pd.Period(year=base_year, month=month, freq="M"))
        if base is None and reference is not None:
            published = sorted(period for period in series if period.year == base_year)[-3:]
            yoy = [
                series[period] / series[period - 12]
                for period in published
                if series.get(period - 12)
            ]
            base = reference * float(np.mean(yoy)) if yoy else None
        if reference is None or not base:
            continue
        ratios.append(reference * (1.0 + growth) ** (year - reference_year) / base)
    return float(math.prod(ratios) ** (1.0 / len(ratios))) if ratios else 1.0


def traffic_trend(root: Path, assumptions: dict[str, Any]) -> float:
    """Latest complete months of the counter total against the same months a year earlier."""
    path = root / "data" / "processed" / "traffic_hourly.csv"
    if not path.is_file():
        return 1.0
    frame = pd.read_csv(path)
    sites = list(assumptions["traffic"]["sites"])
    frame = frame.loc[frame["site_id"].isin(sites)].copy()
    if frame.empty:
        return 1.0
    frame["date"] = pd.to_datetime(frame["ts_local"].astype(str).str.slice(0, 10))
    frame["total"] = frame[list(TRAFFIC_COLUMNS)].apply(pd.to_numeric, errors="coerce").sum(axis=1)
    summed = frame.groupby(["site_id", "date"])["total"].sum()
    daily = summed[summed > 0].reset_index()
    last_day = daily["date"].max()
    last_month = (last_day + pd.Timedelta(days=1)).to_period("M") - 1
    months = [last_month - offset for offset in range(int(assumptions["traffic"]["recent_months"]))]
    ratios: list[float] = []
    for site, group in daily.groupby("site_id"):
        by_month = group.groupby(group["date"].dt.to_period("M"))["total"].mean()
        pairs: list[tuple[float, float]] = []
        for period in months:
            now, before = by_month.get(period), by_month.get(period - 12)
            if now and before:
                pairs.append((float(now), float(before)))
        if pairs:
            ratios.append(sum(now for now, _ in pairs) / sum(before for _, before in pairs))
            log_event("info", "annual", "Traffic trend", site=str(site), ratio=round(ratios[-1], 3))
    return float(np.median(ratios)) if ratios else 1.0


# --------------------------------------------------------------------------------------
# Assembly
# --------------------------------------------------------------------------------------


def _elastic(value: float, elasticity: float) -> float:
    return float(np.clip(value**elasticity, FACTOR_FLOOR, FACTOR_CEILING))


def build_annual(
    data: ProcessedData, venue_id: int, year: int, assumptions: dict[str, Any], traffic_ratio: float
) -> tuple[pd.DataFrame, dict[str, Any]]:
    """The monthly forecast for one venue, and the measured factors behind it."""
    frame = _history_frame(data, venue_id)
    factors = measure_day_factors(frame)
    base_year = year - 1

    # Base level per base-year month: calendar-adjusted, then weather-adjusted.
    weights = (
        frame["weekday"].map(factors.weekday).to_numpy(dtype="float64")
        * np.where(frame["holiday"], factors.holiday, 1.0)
        * np.where(frame["school"], factors.school_holiday, 1.0)
    )
    frame["level"] = frame["y"].to_numpy(dtype="float64") / weights
    frame["weather"] = np.exp(
        factors.weather_temp * frame["temp_anomaly"].fillna(0.0)
        + factors.weather_precip * frame["precip_anomaly"].fillna(0.0)
    )
    settled = frame["date"] >= frame["date"].min() + pd.Timedelta(days=START_UP_DAYS)
    in_year = frame["date"].dt.year == base_year
    base = frame.loc[settled & in_year].groupby(frame.loc[settled & in_year, "date"].dt.month)
    counts = base["level"].count()
    level = base["level"].mean()[counts >= MIN_BASE_DAYS]
    weather = base["weather"].mean()[counts >= MIN_BASE_DAYS]

    hotel = _tourism_lookup(data)["hotel_nights"]

    def hotel_month(month: int) -> float | None:
        return hotel.get(pd.Period(year=base_year - 1, month=month, freq="M"))

    # A month without its own base level borrows from neighbours that have one, scaled by
    # the previous year's hotel-night seasonality between the months.
    derived: dict[int, list[int]] = {}
    measured = [int(m) for m in level.index]
    for month in range(1, 13):
        if month in measured:
            continue
        neighbours = sorted(measured, key=lambda m: (min(abs(m - month), 12 - abs(m - month)), -m))[:2]
        estimates = []
        for neighbour in neighbours:
            target_hotel, source_hotel = hotel_month(month), hotel_month(int(neighbour))
            scale = float(target_hotel / source_hotel) if target_hotel and source_hotel else 1.0
            estimates.append(float(level.loc[neighbour]) * scale)
        level.loc[month] = float(np.mean(estimates))
        weather.loc[month] = 1.0
        derived[month] = [int(n) for n in neighbours]
    level = level.sort_index()

    holidays, school = maintained_days(data.root)
    normals = _normals(data, venue_id).set_index("day_of_year")
    actual = frame.loc[frame["date"].dt.year == base_year].groupby(frame["date"].dt.month)["y"].sum()
    venue = data.venue(venue_id)

    population = assumptions["population"]
    pop_ratio = float(population["values"][str(year)]) / float(population["values"][str(base_year)])
    economy = assumptions["economy"]

    rows: list[dict[str, Any]] = []
    for month in range(1, 13):
        days = [date(year, month, day) for day in range(1, pycalendar.monthrange(year, month)[1] + 1)]
        open_days = [day for day in days if day not in venue.closed_dates]
        equivalent = sum(_day_weight(day, factors, holidays, school) for day in open_days)
        doy = [normalized_day_of_year(day) for day in days]
        temp_normal = float(normals["temp_mean"].reindex(doy).mean()) if not normals.empty else float("nan")
        precip_normal = float(normals["precip_sum"].reindex(doy).sum()) if not normals.empty else float("nan")
        base_level = float(level.get(month, level.mean()))
        weather_factor = 1.0 / float(weather.get(month, 1.0))
        tourism = tourism_factor(data, year, month, assumptions)

        scenario_values: dict[str, float] = {}
        factor_values: dict[str, dict[str, float]] = {}
        for scenario in SCENARIOS:
            f = {
                "tourism": _elastic(tourism, float(assumptions["tourism"]["elasticity"][scenario])),
                "traffic": _elastic(traffic_ratio, float(assumptions["traffic"]["elasticity"][scenario])),
                "population": _elastic(pop_ratio, float(population["elasticity"][scenario])),
                "economy": _elastic(
                    1.0 + float(economy["real_private_consumption_growth_2027"][scenario]),
                    float(economy["elasticity"][scenario]),
                ),
                "programme": float(assumptions["programme"]["factor"][scenario]),
            }
            factor_values[scenario] = f
            scenario_values[scenario] = base_level * equivalent * weather_factor * math.prod(f.values())
        error = float(assumptions["monthly_error"].get(str(venue_id), 0.15))
        central = factor_values["central"]
        rows.append(
            {
                "venue_id": venue_id,
                "month": f"{year}-{month:02d}",
                "days": len(open_days),
                "public_holidays": sum(1 for day in open_days if day in holidays),
                "school_holiday_days": sum(1 for day in open_days if day in school),
                "temp_normal": round(temp_normal, 1),
                "precip_normal": round(precip_normal, 1),
                "base_daily_level": round(base_level, 1),
                "calendar_days_equivalent": round(equivalent, 2),
                "weather_factor": round(weather_factor, 4),
                "tourism_factor": round(central["tourism"], 4),
                "traffic_factor": round(central["traffic"], 4),
                "population_factor": round(central["population"], 4),
                "economy_factor": round(central["economy"], 4),
                "programme_factor": round(central["programme"], 4),
                "low": round(min(scenario_values.values()) * (1.0 - error)),
                "p50": round(scenario_values["central"]),
                "high": round(max(scenario_values.values()) * (1.0 + error)),
                "actual_2026": round(float(actual[month])) if month in actual.index else None,
            }
        )
    table = pd.DataFrame(rows, columns=OUTPUT_COLUMNS)
    meta = {
        "venue_id": venue_id,
        "venue_name": venue.name,
        "series": "visitor_events",
        "base_year": base_year,
        "weekday_factors": {str(k): round(v, 3) for k, v in factors.weekday.items()},
        "holiday_factor": round(factors.holiday, 3),
        "school_holiday_factor": round(factors.school_holiday, 3),
        "weather_coefficients": {
            "per_degree": round(factors.weather_temp, 4),
            "per_mm": round(factors.weather_precip, 4),
        },
        "tourism_ratio_by_month": {
            f"{month:02d}": round(tourism_factor(data, year, month, assumptions), 4) for month in range(1, 13)
        },
        "traffic_ratio": round(traffic_ratio, 4),
        "population_ratio": round(pop_ratio, 4),
        "derived_base_months": {f"{m:02d}": [f"{n:02d}" for n in ns] for m, ns in derived.items()},
        "total": {
            "low": int(table["low"].sum()),
            "p50": int(table["p50"].sum()),
            "high": int(table["high"].sum()),
            "actual_base_year_observed_months": int(sum(v for v in actual.values)),
        },
    }
    return table, meta


def run_annual(data: ProcessedData, year: int) -> Path:
    """Build the annual forecast for every venue and write it under ``data/forecasts``."""
    assumptions = load_assumptions(data.root)
    traffic_ratio = traffic_trend(data.root, assumptions)
    out_dir = data.root / ANNUAL_DIR / f"annual_{year}"
    out_dir.mkdir(parents=True, exist_ok=True)
    summary: dict[str, Any] = {
        "year": year,
        "kind": "provisional monthly forecast from named factors, not a fitted model",
        "assumptions_file": ASSUMPTIONS_PATH,
        "venues": [],
    }
    for venue in data.venues:
        table, meta = build_annual(data, venue.venue_id, year, assumptions, traffic_ratio)
        table.to_csv(out_dir / f"venue_{venue.venue_id}.csv", index=False, lineterminator="\n")
        summary["venues"].append(meta)
        log_event("info", "annual", "Annual forecast written", venue_id=venue.venue_id, total=meta["total"])
    (out_dir / "summary.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    return out_dir
