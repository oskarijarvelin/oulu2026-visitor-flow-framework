"""Command line entry point and run orchestration.

``run`` backtests, fits and exports; ``backtest`` validates without writing forecasts;
``report`` prints what the last run measured. Exit codes: 0 all good, 1 a venue could
not be forecast, 2 nothing could be produced at all.

The run is deterministic. Every model has a fixed random state, nothing samples, and the
only value that changes between two runs on identical input is ``generated_at``.
"""

from __future__ import annotations

import argparse
from collections.abc import Callable
from datetime import UTC, date, datetime, timedelta
from pathlib import Path
from typing import Any

import pandas as pd

from . import LogLevel, __version__, log_event, set_log_level
from .backtest import (
    BacktestConfig,
    build_origins,
    compare_to_benchmarks,
    compute_metrics,
    origin_count,
    production_bands,
    run_backtest,
)
from .backtest import backtest_window as backtest_window_of
from .cli_strings import text as cli_text
from .dataset import (
    MAX_WEATHER_FORECAST_DAYS,
    WEATHER_SOURCE_CLIMATOLOGY,
    ProcessedData,
    Venue,
    calendar_gap,
    hourly_weather,
    load_dataset,
    venue_future,
    venue_history,
)
from .evaluation import (
    DEFAULT_WEATHER_MODE,
    REFERENCE_CHOICES,
    TRAIN_WINDOW_ALL,
    WEATHER_MODES,
    EvaluationConfig,
    WindowError,
    evaluate,
    history_bounds,
    list_runs,
    load_run,
    make_window,
    monthly_sweep,
    pooled_report,
    resolve_weather_modes,
    rolling_sweep,
    utc_now,
)
from .evaluation.report import localised
from .evaluation.significance import N_RESAMPLES, RANDOM_SEED
from .evaluation.windows import (
    DEFAULT_MAX_WINDOWS,
    DEFAULT_ROLLING_HORIZON_DAYS,
    DEFAULT_ROLLING_STEP_DAYS,
    MIN_TRAINING_DAYS,
    Window,
    month_bounds,
    parse_month,
)
from .export import (
    LATEST_DIR,
    METRICS_NAME,
    RunStamp,
    archive_latest,
    build_daily_rows,
    build_hourly_rows,
    build_manifest,
    forecast_root,
    series_dir,
    write_manifest,
    write_outputs,
)
from .features import build_future_frame, build_training_frame
from .i18n import DEFAULT_LANG, LANGUAGES, Lang, normalise
from .intervals import BUCKET_LABELS, Band, apply_bands, bands_to_dict
from .models.base import BENCHMARK_NAMES, MODEL_NAMES, ForecastModel, resolve_models
from .notes import do_not_trust, note
from .profile import build_profile
from .quiet import (
    DEFAULT_QUIET_SHARE,
    DEFAULT_SCORE_MODEL,
    SCORE_MODELS,
    QuietBacktestConfig,
    QuietForecastConfig,
    next_month,
    quiet_backtest,
    quiet_forecast,
    quiet_history_bounds,
    resolve_score_models,
)
from .quiet import list_runs as list_quiet_runs
from .quiet import load_run as load_quiet_run
from .quiet import monthly_sweep as quiet_monthly_sweep
from .quiet import rolling_sweep as quiet_rolling_sweep
from .quiet import utc_now as quiet_utc_now
from .quiet.backtest import SWEEP_SIMULATIONS
from .quiet.model import N_SIMULATIONS
from .series import DEFAULT_SERIES, SERIES_IDS, Series, resolve_series

EXIT_OK = 0
EXIT_PARTIAL = 1
EXIT_FAILED = 2

DEFAULT_HORIZON_DAYS = 30
DEFAULT_HOURLY_DAYS = 7
MIN_COVERAGE = 0.70
MAX_COVERAGE = 0.90
NEAR_HORIZON_BUCKET = BUCKET_LABELS[0]



# --------------------------------------------------------------------------------------
# One venue
# --------------------------------------------------------------------------------------


def forecast_venue(
    data: ProcessedData,
    venue: Venue,
    model_names: tuple[str, ...],
    config: BacktestConfig,
    stamp: RunStamp,
    *,
    series: Series = DEFAULT_SERIES,
    hourly_days: int = DEFAULT_HOURLY_DAYS,
) -> dict[str, Any] | None:
    """Backtest, fit and export one venue-and-series. Returns its manifest entry."""
    history = venue_history(data, venue.venue_id, series=series)
    if history.empty:
        log_event(
            "error",
            "run",
            "No observed history",
            venue_id=venue.venue_id,
            series=series.series_id,
        )
        return None
    origin: date = history["date"].max().date()
    warnings: list[dict[str, str]] = []

    def factory() -> list[ForecastModel]:
        models, _ = resolve_models((*model_names, *BENCHMARK_NAMES))
        return models

    backtest = run_backtest(data, venue.venue_id, history, factory, config)
    metrics = compute_metrics(backtest)
    comparison = compare_to_benchmarks(metrics, model_names, BENCHMARK_NAMES)
    bands = production_bands(backtest)

    models, _ = resolve_models(model_names)
    if not models:
        log_event("error", "run", "No usable model", venue_id=venue.venue_id)
        return None

    training = build_training_frame(history, origin)
    covariates = venue_future(data, venue.venue_id, origin, config.horizon_days)
    future = build_future_frame(history, covariates, origin)
    future_days = pd.to_datetime(future["date"]).dt.date
    closed_mask = pd.Series(future_days.isin(venue.closed_dates).to_numpy(), index=future.index)
    if closed_mask.any():
        closed_in_horizon = sorted(day.isoformat() for day in future_days[closed_mask])
        warnings.append(note("closed_in_horizon", dates=", ".join(closed_in_horizon)))

    predictions: dict[str, pd.Series] = {}
    intervals: dict[str, tuple[pd.Series, pd.Series]] = {}
    for model in models:
        model.fit(training)
        predicted = model.predict(future)
        p10, p90 = apply_bands(predicted, future["horizon_days"], bands, model.name)
        # A configured closure is known in advance: the venue takes no visitors that day.
        predictions[model.name] = predicted.where(~closed_mask, 0.0)
        intervals[model.name] = (p10.where(~closed_mask, 0.0), p90.where(~closed_mask, 0.0))

    daily = build_daily_rows(venue.venue_id, future, predictions, intervals, stamp)
    # A series with no hourly measurement gets no hourly file; see ``series.Series``.
    profile = build_profile(
        data.visitors_hourly,
        venue.venue_id,
        origin,
        column=series.hourly_column or DEFAULT_SERIES.column,
        closed_dates=venue.closed_dates,
    )
    hourly: pd.DataFrame | None = None
    if series.has_hourly:
        hourly_days_stamps = [
            pd.Timestamp(day) for day in future.loc[future["horizon_days"] <= hourly_days, "date"]
        ]
        hourly = build_hourly_rows(
            venue.venue_id,
            future,
            predictions,
            intervals,
            profile,
            hourly_weather(data, venue.venue_id, hourly_days_stamps),
            stamp,
            days=hourly_days,
        )

    warnings.extend(_venue_warnings(data, venue, metrics, backtest, origin, config, profile.observed_days))
    metrics_payload = _metrics_payload(
        venue=venue,
        series=series,
        origin=origin,
        history=history,
        backtest=backtest,
        metrics=metrics,
        comparison=comparison,
        bands=bands,
        model_names=tuple(predictions),
        profile_days=profile.observed_days,
        open_hours=profile.open_hours,
        future=future,
        warnings=warnings,
        stamp=stamp,
    )
    write_outputs(
        data.root,
        venue.venue_id,
        daily,
        hourly,
        metrics_payload,
        backtest,
        stamp,
        series=series,
    )
    _log_honesty_gate(venue, metrics, comparison, series)
    return {
        "venue_id": venue.venue_id,
        "name": venue.name,
        "series": series.series_id,
        "series_label": {"fi": series.label_fi, "en": series.label_en},
        "origin_date": origin.isoformat(),
        "n_training_days": len(history),
        "n_origins": origin_count(backtest),
        "models": sorted(predictions),
        "horizon_days": config.horizon_days,
        "hourly_days": hourly_days if series.has_hourly else 0,
        "warnings": warnings,
    }


def _venue_warnings(
    data: ProcessedData,
    venue: Venue,
    metrics: dict[str, dict[str, dict[str, float | int]]],
    backtest: pd.DataFrame,
    origin: date,
    config: BacktestConfig,
    profile_days: int,
) -> list[dict[str, str]]:
    """Everything about this run a reader should know before believing the numbers.

    Each warning is stored in every language, because the site renders it in whichever one
    the reader chose and a caveat that reaches only half the readers is worse than none.
    """
    warnings: list[dict[str, str]] = []
    origins = origin_count(backtest)
    if origins < config.min_origins:
        warnings.append(
            note(
                "thin_origins",
                origins=origins,
                training_days=config.min_training_days,
                minimum=config.min_origins,
            )
        )
    for model, buckets in metrics.items():
        coverage = buckets.get(NEAR_HORIZON_BUCKET, {}).get("coverage_80")
        if coverage is None or not isinstance(coverage, float) or coverage != coverage:
            continue
        if coverage < MIN_COVERAGE or coverage > MAX_COVERAGE:
            warnings.append(
                note(
                    "coverage_out_of_range",
                    model=model,
                    coverage=f"{coverage:.0%}",
                    bucket=NEAR_HORIZON_BUCKET,
                    low=f"{MIN_COVERAGE:.0%}",
                    high=f"{MAX_COVERAGE:.0%}",
                )
            )
    missing_calendar = calendar_gap(data, origin, config.horizon_days)
    if missing_calendar:
        warnings.append(note("calendar_gap", date=missing_calendar[0]))
    stale_days = (date.today() - origin).days
    if stale_days > 7:
        warnings.append(note("stale_origin", date=origin.isoformat(), days=stale_days))
    if profile_days < 28:
        warnings.append(note("thin_profile", days=profile_days))
    degraded = [
        source.get("name")
        for source in (data.ingest_manifest or {}).get("sources", [])
        if source.get("status") not in (None, "ok")
    ]
    if degraded:
        warnings.append(note("degraded_sources", sources=", ".join(map(str, degraded))))
    return warnings


def _metrics_payload(
    *,
    venue: Venue,
    series: Series,
    origin: date,
    history: pd.DataFrame,
    backtest: pd.DataFrame,
    metrics: dict[str, dict[str, dict[str, float | int]]],
    comparison: dict[str, dict[str, dict[str, bool | float]]],
    bands: dict[tuple[str, str], Band],
    model_names: tuple[str, ...],
    profile_days: int,
    open_hours: tuple[int, ...],
    future: pd.DataFrame,
    warnings: list[dict[str, str]],
    stamp: RunStamp,
) -> dict[str, Any]:
    """Assemble ``metrics.json`` for one venue."""
    window = backtest_window_of(backtest)
    climatology_days = int((future["weather_source"] == WEATHER_SOURCE_CLIMATOLOGY).sum())
    return {
        "venue_id": venue.venue_id,
        "venue_name": venue.name,
        "series": series.series_id,
        "series_label": {"fi": series.label_fi, "en": series.label_en},
        "series_unit": {"fi": series.unit_fi, "en": series.unit_en},
        "series_source": f"{series.source}.{series.column}",
        "generated_at": stamp.generated_at,
        "trained_at": stamp.generated_at,
        "origin_date": origin.isoformat(),
        "n_training_days": len(history),
        "training_window": [
            str(history["date"].min().date()),
            str(history["date"].max().date()),
        ],
        "n_origins": origin_count(backtest),
        "backtest_window": list(window) if window else None,
        "horizon_buckets": list(BUCKET_LABELS),
        "models": list(model_names),
        "benchmarks": list(BENCHMARK_NAMES),
        "metrics": metrics,
        "benchmark_comparison": comparison,
        "coverage_method": "leave_one_origin_out",
        "interval_bands": {model: bands_to_dict(bands, model) for model in metrics},
        "hourly_profile": {
            "lookback_days": 56,
            "observed_days": profile_days,
            "open_hours": list(open_hours),
        },
        "weather": {
            "forecast_days": len(future) - climatology_days,
            "climatology_days": climatology_days,
            "max_forecast_days": MAX_WEATHER_FORECAST_DAYS,
        },
        "do_not_trust": do_not_trust(),
        "warnings": warnings,
    }


def _log_honesty_gate(
    venue: Venue,
    metrics: dict[str, dict[str, dict[str, float | int]]],
    comparison: dict[str, dict[str, dict[str, bool | float]]],
    series: Series = DEFAULT_SERIES,
) -> None:
    """Log, per model, whether the near horizon actually beats the naive benchmarks."""
    for model, buckets in comparison.items():
        entry = buckets.get(NEAR_HORIZON_BUCKET, {})
        beaten = [
            benchmark
            for benchmark in BENCHMARK_NAMES
            if entry.get(f"beats_{benchmark}") is False
        ]
        mae = metrics.get(model, {}).get(NEAR_HORIZON_BUCKET, {}).get("mae")
        if beaten:
            log_event(
                "warning",
                "quality-gate",
                "Model does not beat every benchmark at the near horizon",
                venue_id=venue.venue_id,
                series=series.series_id,
                model=model,
                bucket=NEAR_HORIZON_BUCKET,
                mae=mae,
                lost_to=beaten,
            )
        else:
            log_event(
                "info",
                "quality-gate",
                "Model beats every benchmark at the near horizon",
                venue_id=venue.venue_id,
                series=series.series_id,
                model=model,
                bucket=NEAR_HORIZON_BUCKET,
                mae=mae,
            )


# --------------------------------------------------------------------------------------
# Commands
# --------------------------------------------------------------------------------------


def command_run(data: ProcessedData, args: argparse.Namespace) -> int:
    """Backtest, fit and export every selected venue."""
    stamp = RunStamp.now(_parse_moment(args.as_of))
    config = BacktestConfig(horizon_days=args.horizon_days, max_origins=args.origins)
    model_names = _selected_models(args.model)
    _, skipped = resolve_models(model_names)
    usable = tuple(name for name in model_names if name not in skipped)
    if not usable:
        log_event("error", "run", "No model available", requested=list(model_names))
        return EXIT_FAILED
    requested = resolve_series(tuple(args.series) if args.series else None)
    series_list = _available_series(data, requested, explicit=bool(args.series))
    if not series_list:
        log_event("error", "run", "No series has any data", requested=[s.series_id for s in requested])
        return EXIT_FAILED
    entries: list[dict[str, Any]] = []
    failed: list[str] = []
    # Venue outer, series inner: one venue's three series land next to each other on
    # disk and in the log, which is the order a reader follows them in.
    for venue in data.select_venues(args.venue):
        for series in series_list:
            entry = forecast_venue(
                data,
                venue,
                usable,
                config,
                stamp,
                series=series,
                hourly_days=args.hourly_days,
            )
            if entry is None:
                failed.append(f"{venue.venue_id}/{series.series_id}")
            else:
                entries.append(entry)
    if not entries:
        return EXIT_FAILED
    warnings = _unique_notes(
        [warning for entry in entries for warning in entry["warnings"]]
        + [note("skipped_model", model=name) for name in skipped]
    )
    manifest = build_manifest(
        stamp,
        entries,
        list(usable),
        skipped,
        warnings,
        data.ingest_manifest,
        series=[series.series_id for series in series_list],
    )
    write_manifest(data.root, manifest)
    if not args.no_archive:
        archive_latest(data.root, stamp)
    log_event(
        "info",
        "run",
        "Run complete",
        venues=sorted({entry["venue_id"] for entry in entries}),
        series=[series.series_id for series in series_list],
        failed=failed,
    )
    return EXIT_PARTIAL if failed else EXIT_OK


def _available_series(
    data: ProcessedData, requested: tuple[Series, ...], *, explicit: bool
) -> tuple[Series, ...]:
    """Drop the series whose source table is not in this repository at all.

    Ticket sales are maintained by hand, so a checkout without them is ordinary rather
    than broken, and the visitor forecasts should still run and still exit zero. A
    series the caller named explicitly is never dropped silently: asking for it and
    getting nothing is an error worth an exit code.
    """
    available: list[Series] = []
    for series in requested:
        table = data.visitors_daily if series.source == "visitors_daily" else data.tickets_daily
        if not table.empty and "venue_id" in table.columns:
            available.append(series)
            continue
        if explicit:
            available.append(series)
            continue
        log_event(
            "warning",
            "run",
            "Skipping series, its source table is missing",
            series=series.series_id,
            table=series.source,
        )
    return tuple(available)


def command_annual(data: ProcessedData, args: argparse.Namespace) -> int:
    """Write ``data/forecasts/annual_<year>/``: one monthly table per venue plus a summary."""
    from .annual import run_annual

    year = args.year or (max(data.visitors_daily["date"]).year + 1)
    out_dir = run_annual(data, int(year))
    log_event("info", "annual", "Annual forecast finished", path=str(out_dir))
    return EXIT_OK


def command_backtest(data: ProcessedData, args: argparse.Namespace) -> int:
    """Run the rolling origin backtest and print the metrics, writing nothing."""
    config = BacktestConfig(horizon_days=args.horizon_days, max_origins=args.origins)
    model_names = _selected_models(args.model)
    _, skipped = resolve_models(model_names)
    usable = tuple(name for name in model_names if name not in skipped)
    if not usable:
        return EXIT_FAILED
    produced = 0
    for venue in data.select_venues(args.venue):
        history = venue_history(data, venue.venue_id)
        if history.empty:
            continue

        def factory() -> list[ForecastModel]:
            models, _ = resolve_models((*usable, *BENCHMARK_NAMES))
            return models

        origins = build_origins(history, config)
        backtest = run_backtest(data, venue.venue_id, history, factory, config)
        metrics = compute_metrics(backtest)
        comparison = compare_to_benchmarks(metrics, usable, BENCHMARK_NAMES)
        _print_metrics(venue, metrics, comparison, len(origins))
        _log_honesty_gate(venue, metrics, comparison)
        produced += 1
    return EXIT_OK if produced else EXIT_FAILED


def command_report(data: ProcessedData, args: argparse.Namespace) -> int:
    """Print the metrics of the last run in a readable form."""
    import json

    base = forecast_root(data.root) / LATEST_DIR
    series_list = resolve_series(tuple(args.series) if args.series else None)
    found = 0
    for venue in data.select_venues(args.venue):
        for series in series_list:
            path = series_dir(base, venue.venue_id, series) / METRICS_NAME
            if not path.is_file():
                # Only complain about a series that was actually asked for; the default
                # run writes all of them, but an older archive may hold just the one.
                if args.series or series.series_id == DEFAULT_SERIES.series_id:
                    print(say(args, "no_metrics", venue_id=venue.venue_id))
                continue
            payload = json.loads(path.read_text(encoding="utf-8"))
            _print_report(payload, args)
            found += 1
    return EXIT_OK if found else EXIT_FAILED


def command_evaluate(data: ProcessedData, args: argparse.Namespace) -> int:
    """Train on a chosen period, forecast another, and say whether the difference is real."""
    try:
        config, windows, sweep_kind = _evaluation_plan(data, args)
    except (WindowError, KeyError, ValueError) as exc:
        log_event("error", "evaluation", "Could not build the evaluation", error=str(exc))
        print(say(args, "error", message=exc))
        return EXIT_FAILED
    if not config.models:
        log_event("error", "evaluation", "No usable model", requested=list(_evaluate_models(args)))
        return EXIT_FAILED
    result = evaluate(data, windows, config, sweep_kind=sweep_kind, moment=utc_now())
    if not result.produced_anything:
        return EXIT_FAILED
    print()
    print(result.summary(_lang(args)))
    print()
    for run_id in result.run_ids:
        print(say(args, "saved", path=f"data/evaluations/{run_id}/"))
    if result.sweep_run_id:
        print(say(args, "pooled_saved", path=f"data/evaluations/{result.sweep_run_id}/"))
    return EXIT_PARTIAL if result.failed_venues else EXIT_OK


def command_evaluate_report(data: ProcessedData, args: argparse.Namespace) -> int:
    """Print a stored evaluation report, or the pooled view across every stored run."""
    if args.pooled:
        config = _evaluation_config(data, args, TRAIN_WINDOW_ALL)
        pooled = pooled_report(data.root, config, _lang(args))
        if pooled is None:
            print(say(args, "no_eval_runs_hint"))
            return EXIT_FAILED
        print(pooled[0])
        return EXIT_OK
    if not args.id:
        print(say(args, "need_id_or_pooled"))
        return EXIT_FAILED
    artifacts = load_run(data.root, args.id)
    if artifacts is None:
        print(say(args, "unknown_run", run_id=args.id))
        return EXIT_FAILED
    print(artifacts.report(_lang(args)))
    return EXIT_OK


def command_evaluate_list(data: ProcessedData, args: argparse.Namespace) -> int:
    """List the stored evaluation runs, newest first."""
    runs = list_runs(data.root)
    if not runs:
        print(say(args, "no_eval_runs"))
        return EXIT_FAILED
    print(
        f"{'run_id':<72}{say(args, 'column_kind'):>8}"
        f"{say(args, 'column_created'):>22}  {say(args, 'column_verdict')}"
    )
    for entry in runs[: args.limit]:
        verdicts = ", ".join(
            f"v{item['venue_id']}/{item['model']} vs {item['reference']}: {item['verdict']}"
            for item in entry.get("verdicts", [])
        )
        print(
            f"{entry.get('run_id', '')!s:<72}{entry.get('kind', '')!s:>8}"
            f"{entry.get('created_at', '')!s:>22}  {verdicts}"
        )
    return EXIT_OK


def command_quiet(data: ProcessedData, args: argparse.Namespace) -> int:
    """Name the quietest days of one month and store the answer."""
    try:
        year, month = _quiet_month(data, args)
        config = QuietForecastConfig(
            score_model=args.score_model,
            quiet_share=_quiet_share(args.quiet_share),
            top_k=_top_k(args.top_k),
            venues=tuple(args.venue) if args.venue else None,
            n_simulations=args.simulations,
            seed=args.seed,
        )
    except (WindowError, KeyError, ValueError) as exc:
        log_event("error", "quiet", "Could not build the forecast", error=str(exc))
        print(say(args, "error", message=exc))
        return EXIT_FAILED
    result = quiet_forecast(data, year, month, config, moment=quiet_utc_now())
    if not result.produced_anything:
        return EXIT_FAILED
    print()
    print(result.summary(_lang(args)))
    print()
    print(say(args, "saved", path=f"data/quiet/{result.run_id}/"))
    return EXIT_PARTIAL if result.failed_venues else EXIT_OK


def command_quiet_backtest(data: ProcessedData, args: argparse.Namespace) -> int:
    """Slide a window over the history and measure what the recommendation was worth."""
    try:
        config = QuietBacktestConfig(
            score_models=resolve_score_models(_split(args.models)),
            quiet_share=_quiet_share(args.quiet_share),
            top_k=_top_k(args.top_k),
            venues=tuple(args.venue) if args.venue else None,
            n_resamples=args.resamples,
            n_simulations=args.simulations,
            seed=args.seed,
        )
        windows, sweep_kind = _quiet_windows(data, args, config)
    except (WindowError, KeyError, ValueError) as exc:
        log_event("error", "quiet", "Could not build the sweep", error=str(exc))
        print(say(args, "error", message=exc))
        return EXIT_FAILED
    result = quiet_backtest(data, windows, config, sweep_kind=sweep_kind, moment=quiet_utc_now())
    if not result.produced_anything:
        print(say(args, "no_windows_scored"))
        return EXIT_FAILED
    print()
    print(result.summary(_lang(args)))
    print()
    print(say(args, "saved", path=f"data/quiet/{result.run_id}/"))
    return EXIT_OK


def command_quiet_report(data: ProcessedData, args: argparse.Namespace) -> int:
    """Print a stored quiet-day report."""
    run_id = args.id
    if not run_id and args.latest:
        runs = list_quiet_runs(data.root)
        run_id = str(runs[0]["run_id"]) if runs else None
    if not run_id:
        print(say(args, "need_id_or_latest"))
        return EXIT_FAILED
    artifacts = load_quiet_run(data.root, run_id)
    if artifacts is None:
        print(say(args, "unknown_run", run_id=run_id))
        return EXIT_FAILED
    print(artifacts.report(_lang(args)))
    return EXIT_OK


def command_quiet_list(data: ProcessedData, args: argparse.Namespace) -> int:
    """List the stored quiet-day runs, newest first."""
    runs = list_quiet_runs(data.root)
    if not runs:
        print(say(args, "no_quiet_runs"))
        return EXIT_FAILED
    print(
        f"{'run_id':<64}{say(args, 'column_kind'):>10}"
        f"{say(args, 'column_created'):>22}  {say(args, 'column_content')}"
    )
    for entry in runs[: args.limit]:
        if entry.get("kind") == "backtest":
            detail = ", ".join(
                f"v{item['venue_id']}/{item['model']}: {item['verdict']}"
                for item in entry.get("verdicts", [])
            )
        else:
            detail = "; ".join(
                f"v{venue_id}: {', '.join(days)}"
                for venue_id, days in (entry.get("quiet_days") or {}).items()
            )
        print(
            f"{entry.get('run_id', '')!s:<64}{entry.get('kind', '')!s:>10}"
            f"{entry.get('created_at', '')!s:>22}  {detail}"
        )
    return EXIT_OK


def _quiet_month(data: ProcessedData, args: argparse.Namespace) -> tuple[int, int]:
    """The month to rank: what ``--month`` says, or the one after the last observation."""
    if args.month:
        return parse_month(args.month)
    _, last_day = quiet_history_bounds(data, tuple(args.venue) if args.venue else None)
    return next_month(last_day)


def _quiet_share(value: float) -> float:
    """Validate ``--quiet-share`` as a share strictly inside (0, 1)."""
    if not 0.0 < value < 1.0:
        raise ValueError(f"--quiet-share on osuus välillä 0-1, ei {value}.")
    return value


def _top_k(value: int | None) -> int | None:
    """Validate ``--top-k`` as a positive day count."""
    if value is not None and value <= 0:
        raise ValueError(f"--top-k on positiivinen päivien lukumäärä, ei {value}.")
    return value


def _quiet_windows(
    data: ProcessedData, args: argparse.Namespace, config: QuietBacktestConfig
) -> tuple[list[Window], str]:
    """The windows a sweep runs, defaulting to every month the history can support.

    Monthly is the default because the question is monthly: "the quietest days of the
    month" is answered once per month, and calendar months do not overlap, so the pooled
    interval does not have to apologise for reusing days.
    """
    first_day, last_day = quiet_history_bounds(data, config.venues)
    if args.sweep == "rolling":
        return (
            quiet_rolling_sweep(
                history_first_day=first_day,
                history_last_day=last_day,
                step_days=args.step,
                horizon_days=args.horizon,
                max_windows=args.max_windows,
            ),
            "rolling",
        )
    first_month = args.from_month or _first_evaluable_month(first_day)
    last_month = args.to_month or f"{last_day.year}-{last_day.month:02d}"
    windows = [
        window
        for window in quiet_monthly_sweep(
            first_month=first_month, last_month=last_month, history_last_day=last_day
        )
        if window.training_days(first_day) >= MIN_TRAINING_DAYS
    ]
    if not windows:
        raise WindowError(
            f"Yksikään kuukausi välillä {first_month}-{last_month} ei saa {MIN_TRAINING_DAYS} "
            "päivän opetusjaksoa."
        )
    return windows, "monthly"


def _first_evaluable_month(history_first_day: date) -> str:
    """The earliest month whose origin already has a long enough training window."""
    year, month = history_first_day.year, history_first_day.month
    for _ in range(24):
        year, month = (year + 1, 1) if month == 12 else (year, month + 1)
        origin = month_bounds(year, month)[0] - timedelta(days=1)
        if (origin - history_first_day).days + 1 >= MIN_TRAINING_DAYS:
            return f"{year}-{month:02d}"
    raise WindowError("Historiassa ei ole yhtään kuukautta, jolle mahtuu opetusjakso.")


def _evaluation_plan(
    data: ProcessedData, args: argparse.Namespace
) -> tuple[EvaluationConfig, list[Any], str | None]:
    """Turn the evaluate arguments into a configuration and a list of windows."""
    train_window = args.train_window or TRAIN_WINDOW_ALL
    config = _evaluation_config(data, args, train_window)
    if args.sweep == "monthly":
        if not (args.from_month and args.to_month):
            raise WindowError("--sweep monthly tarvitsee sekä --from että --to (YYYY-MM).")
        _, last_day = history_bounds(data, config.venues)
        return config, monthly_sweep(
            first_month=args.from_month,
            last_month=args.to_month,
            history_last_day=last_day,
            train_window=train_window,
        ), "monthly"
    if args.sweep == "rolling":
        first_day, last_day = history_bounds(data, config.venues)
        return config, rolling_sweep(
            history_first_day=first_day,
            history_last_day=last_day,
            step_days=args.step,
            horizon_days=args.horizon,
            train_window=train_window,
            max_windows=args.max_windows,
        ), "rolling"
    if not args.test:
        raise WindowError(
            "Anna joko --test (esim. --test 2026-04) tai --sweep monthly|rolling."
        )
    window = make_window(test=args.test, train_end=args.train_end, train_window=train_window)
    return config, [window], None


def _evaluation_config(
    data: ProcessedData, args: argparse.Namespace, train_window: str
) -> EvaluationConfig:
    """Build the evaluation configuration, dropping models whose extras are missing."""
    requested = _evaluate_models(args)
    _, skipped = resolve_models(requested)
    usable = tuple(name for name in requested if name not in skipped)
    modes = resolve_weather_modes(_split(getattr(args, "weather", None)))
    primary = DEFAULT_WEATHER_MODE if DEFAULT_WEATHER_MODE in modes else modes[0]
    venues = tuple(args.venue) if args.venue else None
    if venues:
        for venue_id in venues:
            data.venue(venue_id)
    return EvaluationConfig(
        models=usable,
        weather_modes=modes,
        primary_weather_mode=primary,
        reference=args.reference,
        venues=venues,
        train_window=train_window,
        n_resamples=args.resamples,
        seed=args.seed,
    )


def _evaluate_models(args: argparse.Namespace) -> tuple[str, ...]:
    """The models the caller asked for, defaulting to every production model."""
    requested = _split(getattr(args, "models", None))
    return tuple(dict.fromkeys(requested)) if requested else MODEL_NAMES


def _split(text: str | None) -> tuple[str, ...] | None:
    """Split a comma separated CLI value."""
    if not text:
        return None
    return tuple(part.strip() for part in text.split(",") if part.strip())


def _print_metrics(
    venue: Venue,
    metrics: dict[str, dict[str, dict[str, float | int]]],
    comparison: dict[str, dict[str, dict[str, bool | float]]],
    origins: int,
) -> None:
    """Print a metrics table for one venue."""
    print(f"\nvenue {venue.venue_id} ({venue.name}), {origins} origins")
    print(f"{'model':<20}{'horizon':>9}{'MAE':>10}{'RMSE':>10}{'sMAPE':>9}{'bias':>10}{'cover80':>9}{'n':>6}")
    for model, buckets in metrics.items():
        for bucket, values in buckets.items():
            print(
                f"{model:<20}{bucket:>9}{values['mae']:>10.1f}{values['rmse']:>10.1f}"
                f"{values['smape']:>9.1f}{values['bias']:>10.1f}{values['coverage_80']:>9.2f}"
                f"{values['n']:>6}"
            )
    for model, buckets in comparison.items():
        for bucket, entry in buckets.items():
            verdicts = [
                f"{key.removeprefix('beats_')}: {'wins' if value else 'LOSES'}"
                for key, value in entry.items()
                if key.startswith("beats_")
            ]
            if verdicts:
                print(f"  {model} @ {bucket} vs benchmarks -> {', '.join(verdicts)}")


def _print_report(payload: dict[str, Any], args: argparse.Namespace) -> None:
    """Print one venue's stored metrics file."""
    print(f"\nvenue {payload['venue_id']} ({payload.get('venue_name')})")
    print(
        f"  origin {payload['origin_date']}, {payload['n_training_days']} training days, "
        f"{payload['n_origins']} backtest origins, generated {payload['generated_at']}"
    )
    print(f"{'model':<20}{'horizon':>9}{'MAE':>10}{'RMSE':>10}{'sMAPE':>9}{'bias':>10}{'cover80':>9}{'n':>6}")
    for model, buckets in payload.get("metrics", {}).items():
        for bucket, values in buckets.items():
            print(
                f"{model:<20}{bucket:>9}{values['mae']:>10.1f}{values['rmse']:>10.1f}"
                f"{values['smape']:>9.1f}{values['bias']:>10.1f}"
                f"{(values['coverage_80'] if values['coverage_80'] is not None else float('nan')):>9.2f}"
                f"{values['n']:>6}"
            )
    for model, buckets in payload.get("benchmark_comparison", {}).items():
        for bucket, entry in buckets.items():
            verdicts = [
                f"{key.removeprefix('beats_')}: {'wins' if value else 'LOSES'}"
                for key, value in entry.items()
                if key.startswith("beats_")
            ]
            if verdicts:
                print(f"  {model} @ {bucket} vs benchmarks -> {', '.join(verdicts)}")
    for warning in payload.get("warnings", []):
        print(f"  warning: {localised(warning, _lang(args))}")


def _unique_notes(notes: list[dict[str, str]]) -> list[dict[str, str]]:
    """Deduplicate bilingual notes, ordered by the default language so runs stay stable."""
    seen: dict[str, dict[str, str]] = {}
    for item in notes:
        seen.setdefault(item.get(DEFAULT_LANG, ""), item)
    return [seen[key] for key in sorted(seen)]


def _selected_models(requested: list[str] | None) -> tuple[str, ...]:
    """The models to run, defaulting to both."""
    if not requested:
        return MODEL_NAMES
    return tuple(dict.fromkeys(requested))


def _parse_moment(text: str | None) -> datetime | None:
    """Parse the ``--as-of`` override used to make a run byte-reproducible."""
    if not text:
        return None
    return datetime.fromisoformat(text.replace("Z", "+00:00")).astimezone(UTC)


def _add_language_argument(parser: argparse.ArgumentParser, *, default: str | None) -> None:
    """``--lang`` on the top level and on every subcommand.

    Argparse puts a top-level flag before the subcommand, which is not where anyone types
    it. Repeating it on the subparsers accepts both positions; the subparsers suppress
    their default so that leaving it out there keeps whatever the top level resolved.
    """
    parser.add_argument(
        "--lang",
        choices=list(LANGUAGES),
        default=default if default is not None else argparse.SUPPRESS,
        help="Language this command prints in; every run writes its report in both",
    )


def _lang(args: argparse.Namespace) -> Lang:
    """The language this invocation prints in."""
    return normalise(getattr(args, "lang", DEFAULT_LANG))


def say(args: argparse.Namespace, key: str, **values: object) -> str:
    """One command-line message in the language this invocation asked for."""
    return cli_text(_lang(args), key, **values)


def build_parser() -> argparse.ArgumentParser:
    """Build the ``python -m ovf_forecast`` argument parser."""
    parser = argparse.ArgumentParser(prog="ovf_forecast", description="Oulu2026 visitor flow forecast")
    parser.add_argument("--version", action="version", version=__version__)
    parser.add_argument(
        "--log-level", choices=["debug", "info", "warning", "error"], default="info", help="Minimum log level"
    )
    parser.add_argument("--root", type=Path, default=None, help="Repository root (defaults to autodetect)")
    _add_language_argument(parser, default=DEFAULT_LANG)
    subparsers = parser.add_subparsers(dest="command", required=True)

    run_parser = subparsers.add_parser("run", help="Backtest, fit and export the forecasts")
    _add_shared_arguments(run_parser)
    run_parser.add_argument(
        "--hourly-days", type=int, default=DEFAULT_HOURLY_DAYS, help="Days covered by the hourly export"
    )
    run_parser.add_argument(
        "--series",
        action="append",
        default=None,
        choices=SERIES_IDS,
        help=f"Forecast one series; repeatable. Default: all of {', '.join(SERIES_IDS)}",
    )
    run_parser.add_argument("--no-archive", action="store_true", help="Skip the dated archive copy")
    run_parser.add_argument("--as-of", default=None, help="Override the run timestamp, for reproducible runs")
    _add_language_argument(run_parser, default=None)
    run_parser.set_defaults(handler=command_run)

    annual_parser = subparsers.add_parser(
        "annual", help="Provisional monthly forecast for a whole year, from named factors"
    )
    annual_parser.add_argument("--year", type=int, default=None, help="Target year (default: next year)")
    annual_parser.set_defaults(handler=command_annual)

    backtest_parser = subparsers.add_parser("backtest", help="Validate without writing forecasts")
    _add_shared_arguments(backtest_parser)
    _add_language_argument(backtest_parser, default=None)
    backtest_parser.set_defaults(handler=command_backtest)

    report_parser = subparsers.add_parser("report", help="Print the metrics of the last run")
    report_parser.add_argument("--venue", action="append", type=int, default=None, help="Limit to one venue")
    report_parser.add_argument(
        "--series",
        action="append",
        default=None,
        choices=SERIES_IDS,
        help="Report one series; repeatable. Default: every series the run wrote",
    )
    _add_language_argument(report_parser, default=None)
    report_parser.set_defaults(handler=command_report)

    _add_evaluate_parser(subparsers)
    _add_quiet_parser(subparsers)
    return parser


def _add_quiet_parser(subparsers: Any) -> None:
    """Wire ``quiet``, plus its ``backtest``, ``report`` and ``list`` sub-actions."""
    parser = subparsers.add_parser(
        "quiet", help="Name the quietest days of a month and measure what that is worth"
    )
    parser.add_argument(
        "--month", default=None, help="Target month YYYY-MM; defaults to the month after the last observation"
    )
    parser.add_argument(
        "--score-model",
        choices=list(SCORE_MODELS),
        default=DEFAULT_SCORE_MODEL,
        help="Ranking rule",
    )
    parser.add_argument(
        "--quiet-share",
        type=float,
        default=DEFAULT_QUIET_SHARE,
        help="Share of the month's eligible days the quiet set holds",
    )
    parser.add_argument(
        "--top-k", type=int, default=None, help="Fixed number of quiet days, overriding --quiet-share"
    )
    parser.add_argument("--venue", action="append", type=int, default=None, help="Limit to one venue")
    parser.add_argument(
        "--simulations", type=int, default=N_SIMULATIONS, help="Simulations behind each probability"
    )
    parser.add_argument("--seed", type=int, default=RANDOM_SEED, help="Simulation seed")
    parser.set_defaults(handler=command_quiet, id=None, latest=False, limit=20)

    _add_language_argument(parser, default=None)
    actions = parser.add_subparsers(dest="quiet_action", required=False)
    backtest_action = actions.add_parser(
        "backtest", help="Measure the ranking on a sliding window of the history"
    )
    backtest_action.add_argument(
        "--sweep", choices=["monthly", "rolling"], default="monthly", help="Window shape"
    )
    backtest_action.add_argument("--from", dest="from_month", default=None, help="First month, YYYY-MM")
    backtest_action.add_argument("--to", dest="to_month", default=None, help="Last month, YYYY-MM")
    backtest_action.add_argument(
        "--step", type=int, default=DEFAULT_ROLLING_STEP_DAYS, help="Days between rolling origins"
    )
    backtest_action.add_argument(
        "--horizon", type=int, default=DEFAULT_ROLLING_HORIZON_DAYS, help="Rolling test period length"
    )
    backtest_action.add_argument(
        "--max-windows", type=int, default=DEFAULT_MAX_WINDOWS, help="Cap on rolling windows"
    )
    backtest_action.add_argument(
        "--models", default=None, help=f"Comma separated rules: {', '.join(SCORE_MODELS)}"
    )
    backtest_action.add_argument(
        "--quiet-share", type=float, default=DEFAULT_QUIET_SHARE, help="Share of days in the quiet set"
    )
    backtest_action.add_argument("--top-k", type=int, default=None, help="Fixed quiet-set size")
    backtest_action.add_argument(
        "--venue", action="append", type=int, default=None, help="Limit to one venue"
    )
    backtest_action.add_argument("--resamples", type=int, default=N_RESAMPLES, help="Bootstrap resamples")
    backtest_action.add_argument(
        "--simulations", type=int, default=SWEEP_SIMULATIONS, help="Simulations per window"
    )
    backtest_action.add_argument(
        "--seed", type=int, default=RANDOM_SEED, help="Bootstrap and simulation seed"
    )
    _add_language_argument(backtest_action, default=None)
    backtest_action.set_defaults(handler=command_quiet_backtest)

    report_action = actions.add_parser("report", help="Print a stored quiet-day report")
    report_action.add_argument("--id", default=None, help="Run id to print")
    report_action.add_argument("--latest", action="store_true", help="Print the newest stored run")
    _add_language_argument(report_action, default=None)
    report_action.set_defaults(handler=command_quiet_report)

    list_action = actions.add_parser("list", help="List the stored quiet-day runs")
    list_action.add_argument("--limit", type=int, default=20, help="How many runs to show")
    _add_language_argument(list_action, default=None)
    list_action.set_defaults(handler=command_quiet_list)


def _add_evaluate_parser(subparsers: Any) -> None:
    """Wire ``evaluate``, plus its ``report`` and ``list`` sub-actions."""
    parser = subparsers.add_parser(
        "evaluate", help="Measure forecast accuracy on a chosen window and store the result"
    )
    parser.add_argument("--train-end", default=None, help="Last training day, YYYY-MM-DD")
    parser.add_argument(
        "--test", default=None, help="Test period: YYYY-MM, YYYY-MM-DD or YYYY-MM-DD:YYYY-MM-DD"
    )
    parser.add_argument("--sweep", choices=["monthly", "rolling"], default=None, help="Run many windows")
    parser.add_argument("--from", dest="from_month", default=None, help="First month of a monthly sweep")
    parser.add_argument("--to", dest="to_month", default=None, help="Last month of a monthly sweep")
    parser.add_argument(
        "--step", type=int, default=DEFAULT_ROLLING_STEP_DAYS, help="Days between rolling origins"
    )
    parser.add_argument(
        "--horizon", type=int, default=DEFAULT_ROLLING_HORIZON_DAYS, help="Rolling test period length"
    )
    parser.add_argument(
        "--max-windows", type=int, default=DEFAULT_MAX_WINDOWS, help="Cap on rolling windows"
    )
    parser.add_argument(
        "--models", default=None, help=f"Comma separated: {', '.join(MODEL_NAMES)}"
    )
    parser.add_argument(
        "--reference",
        choices=list(REFERENCE_CHOICES),
        default="best",
        help="Reference for the verdict; 'best' picks the hardest baseline per window",
    )
    parser.add_argument(
        "--weather", default=None, help=f"Comma separated weather modes: {', '.join(WEATHER_MODES)}"
    )
    parser.add_argument(
        "--train-window", default=TRAIN_WINDOW_ALL, help="'all' or a number of days"
    )
    parser.add_argument("--venue", action="append", type=int, default=None, help="Limit to one venue")
    parser.add_argument("--resamples", type=int, default=N_RESAMPLES, help="Bootstrap resamples")
    parser.add_argument("--seed", type=int, default=RANDOM_SEED, help="Bootstrap seed")
    parser.set_defaults(handler=command_evaluate, pooled=False, id=None, limit=20)

    _add_language_argument(parser, default=None)
    actions = parser.add_subparsers(dest="evaluate_action", required=False)
    report_action = actions.add_parser("report", help="Print a stored evaluation report")
    report_action.add_argument("--id", default=None, help="Run id to print")
    report_action.add_argument(
        "--pooled", action="store_true", help="Pool every stored run into one verdict"
    )
    _add_language_argument(report_action, default=None)
    report_action.set_defaults(handler=command_evaluate_report)

    list_action = actions.add_parser("list", help="List the stored evaluation runs")
    list_action.add_argument("--limit", type=int, default=20, help="How many runs to show")
    _add_language_argument(list_action, default=None)
    list_action.set_defaults(handler=command_evaluate_list)


def _add_shared_arguments(parser: argparse.ArgumentParser) -> None:
    """Arguments shared by ``run`` and ``backtest``."""
    parser.add_argument(
        "--model", action="append", default=None, help=f"Limit to one model: {', '.join(MODEL_NAMES)}"
    )
    parser.add_argument("--venue", action="append", type=int, default=None, help="Limit to one venue")
    parser.add_argument(
        "--horizon-days", type=int, default=DEFAULT_HORIZON_DAYS, help="Daily forecast horizon"
    )
    parser.add_argument(
        "--origins", type=int, default=BacktestConfig().max_origins, help="Maximum rolling origins"
    )


def main(argv: list[str] | None = None) -> int:
    """Entry point for ``python -m ovf_forecast``."""
    parser = build_parser()
    args = parser.parse_args(argv)
    level: LogLevel = args.log_level
    set_log_level(level)
    try:
        data = load_dataset(args.root)
        handler: Callable[[ProcessedData, argparse.Namespace], int] = args.handler
        return int(handler(data, args))
    except KeyboardInterrupt:
        log_event("error", "cli", "Interrupted")
        return EXIT_FAILED
    except Exception as exc:
        log_event("error", "cli", "Run failed", error=str(exc), error_type=type(exc).__name__)
        return EXIT_FAILED
