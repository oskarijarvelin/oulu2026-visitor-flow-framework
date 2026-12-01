"""The outside inputs: tourism publication lag, and the annual forecast's building blocks."""

from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from ovf_forecast.annual import _shrunk, measure_day_factors
from ovf_forecast.dataset import TOURISM_PUBLICATION_LAG_DAYS, tourism_expected


def _tourism() -> pd.DataFrame:
    months = pd.period_range("2025-01", "2026-12", freq="M")
    # 2025 flat at 100, 2026 at 120: a 20% year-on-year rise in every month.
    hotel = [100.0 if period.year == 2025 else 120.0 for period in months]
    return pd.DataFrame(
        {"month": [str(period) for period in months], "hotel_nights": hotel, "airport_passengers": hotel}
    )


def test_a_month_counts_only_after_its_publication_lag() -> None:
    """On the last day before September is published, August is the newest known month."""
    tourism = _tourism()
    tourism.loc[tourism["month"] == "2026-09", ["hotel_nights", "airport_passengers"]] = 999.0
    published = pd.Timestamp("2026-09-30") + pd.Timedelta(days=TOURISM_PUBLICATION_LAG_DAYS)
    target = pd.Series([pd.Timestamp("2026-12-15")])

    before = tourism_expected(tourism, target, pd.Series([published - pd.Timedelta(days=1)]))
    after = tourism_expected(tourism, target, pd.Series([published]))

    # December 2025 (100) scaled by August's 120/100.
    assert before.iloc[0]["hotel_nights_expected"] == pytest.approx(120.0)
    # From the publication day on, September's outlier is visible.
    assert after.iloc[0]["hotel_nights_expected"] == pytest.approx(999.0)


def test_missing_tourism_leaves_the_feature_empty() -> None:
    empty = pd.DataFrame(columns=["month", "hotel_nights", "airport_passengers"])
    result = tourism_expected(
        empty, pd.Series([pd.Timestamp("2026-06-01")]), pd.Series([pd.Timestamp("2026-05-01")])
    )
    assert result.isna().all().all()


def test_a_ratio_from_few_days_is_pulled_towards_one() -> None:
    assert _shrunk(2.0, 0) == 1.0
    assert _shrunk(2.0, 5) == pytest.approx(1.5)
    assert 1.0 < _shrunk(2.0, 100) < 2.0


def test_day_factors_find_a_weekday_pattern_and_a_school_holiday_dip() -> None:
    days = pd.date_range("2026-02-02", "2026-03-29", freq="D")
    weekday = np.array([0.5, 1.0, 1.0, 1.0, 1.0, 2.0, 1.0])
    school = (days >= pd.Timestamp("2026-03-02")) & (days <= pd.Timestamp("2026-03-08"))
    values = 100.0 * weekday[days.dayofweek] * np.where(school, 0.5, 1.0)
    frame = pd.DataFrame(
        {
            "date": days,
            "y": values,
            "weekday": days.dayofweek,
            "month_key": days.to_period("M"),
            "holiday": False,
            "school": school,
            "temp_anomaly": np.nan,
            "precip_anomaly": np.nan,
        }
    )
    factors = measure_day_factors(frame)
    assert factors.weekday[5] / factors.weekday[0] == pytest.approx(4.0, rel=0.01)
    # A true 0.5 effect measured on 7 days, shrunk towards one.
    assert factors.school_holiday == pytest.approx(1.0 + (0.5 - 1.0) * 7 / 12, rel=0.02)
    assert factors.holiday == 1.0
