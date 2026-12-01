"""Statistics Finland PxWeb: Oulu's monthly hotel nights and airport passengers.

Two POST queries against the open PxWeb API, no key. Each query pins every dimension
except the month, so the answer is a single monthly series in json-stat2. The whole
series is fetched every time: it is small, and Statistics Finland revises recent
months, so a full refresh is the simplest way to stay correct.
"""

from __future__ import annotations

from typing import Any

import requests

from .. import log_event
from ..config import AppConfig, TourismSourceConfig
from . import request_json

TIME_CODE = "timeperiod_m"
TOTAL = "SSS"


def hotel_query(source: TourismSourceConfig) -> dict[str, Any]:
    """Monthly nights spent in hotels in one municipality."""
    return {
        "query": [
            {
                "code": "kunta_86_20190101",
                "selection": {"filter": "item", "values": [source.municipality_code]},
            },
            {"code": "contentscode", "selection": {"filter": "item", "values": ["yopyneet"]}},
            {"code": TIME_CODE, "selection": {"filter": "all", "values": ["*"]}},
        ],
        "response": {"format": "json-stat2"},
    }


def airport_query(source: TourismSourceConfig) -> dict[str, Any]:
    """Monthly passengers at one airport, all flight types, arrivals and departures."""
    return {
        "query": [
            {
                "code": "ilma_2_20200217-lasema",
                "selection": {"filter": "item", "values": [source.airport_code]},
            },
            {"code": "ilma_3_20200217", "selection": {"filter": "item", "values": [TOTAL]}},
            {"code": "ilma_1_20200217", "selection": {"filter": "item", "values": [TOTAL]}},
            {"code": TIME_CODE, "selection": {"filter": "all", "values": ["*"]}},
            {"code": "ilma_2_20200217-lahtopaateasema", "selection": {"filter": "item", "values": [TOTAL]}},
            {"code": "contentscode", "selection": {"filter": "item", "values": ["matkustajat"]}},
        ],
        "response": {"format": "json-stat2"},
    }


class StatFinClient:
    """Fetches the two monthly tourism series."""

    def __init__(self, config: AppConfig, session: requests.Session | None = None) -> None:
        """Bind the client to a configuration and an optional shared session."""
        if config.sources.tourism is None:
            raise ValueError("config/sources.json has no 'tourism' section")
        self.source: TourismSourceConfig = config.sources.tourism
        self.http = config.sources.http
        self.session = session or requests.Session()

    def _post(self, table: str, body: dict[str, Any], description: str) -> dict[str, Any]:
        url = f"{self.source.api_url.rstrip('/')}/{table}"
        log_event("info", self.source.name, "Fetching monthly series", table=table)
        return request_json(
            lambda: self.session.post(url, json=body, timeout=self.http.timeout_seconds),
            self.http,
            source=self.source.name,
            description=description,
        )

    def fetch(self) -> dict[str, Any]:
        """Return both raw json-stat2 answers, keyed ``hotel`` and ``airport``."""
        return {
            "hotel": self._post(self.source.hotel_table, hotel_query(self.source), "hotel nights"),
            "airport": self._post(
                self.source.airport_table, airport_query(self.source), "airport passengers"
            ),
        }
