"""Every Soho House club worldwide as open data, plus the 2027 city plans, airport arrivals and multi-city trips.

Data CC BY 4.0, credit "Soho Houses Map" (https://sohomap.cc/open-data). Code MIT.

    >>> import soho_houses
    >>> len(soho_houses.houses())
    58

``python -m soho_houses`` (or the ``soho-houses-mcp`` command) runs a local MCP server over the same files.
"""

from __future__ import annotations

import csv
import io
import json
from functools import lru_cache
from importlib import resources
from typing import Any

__version__ = "2026.12.1"
__all__ = ["houses", "houses_geojson", "city_plans", "city_plans_geojson", "arrivals", "itineraries", "data_path", "__version__"]

SOURCE = "Soho Houses Map, https://sohomap.cc/open-data (CC BY 4.0)"


def _read(name: str) -> str:
    return resources.files(__package__).joinpath("data", name).read_text(encoding="utf-8")


def _csv(name: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(_read(name))))


def data_path(name: str):
    """A Traversable for one of the bundled files, e.g. data_path("soho-houses.csv")."""
    return resources.files(__package__).joinpath("data", name)


@lru_cache(maxsize=None)
def houses_geojson() -> dict[str, Any]:
    """Every House as a GeoJSON FeatureCollection (RFC 7946 points)."""
    return json.loads(_read("soho-houses.geojson"))


@lru_cache(maxsize=None)
def city_plans_geojson() -> dict[str, Any]:
    """The 2027 city plan stops as a GeoJSON FeatureCollection."""
    return json.loads(_read("soho-house-city-plans.geojson"))


def _flatten(fc: dict[str, Any]) -> list[dict[str, Any]]:
    out = []
    for f in fc["features"]:
        lng, lat = f["geometry"]["coordinates"]
        out.append({**f["properties"], "lat": lat, "lng": lng})
    return out


def houses() -> list[dict[str, Any]]:
    """Every House as a dict: name, city, country, region, status, opened, address, amenities, url, lat, lng."""
    return _flatten(houses_geojson())


def city_plans() -> list[dict[str, Any]]:
    """Every 2027 city plan stop as a dict, with lat and lng."""
    return _flatten(city_plans_geojson())


def arrivals() -> list[dict[str, str]]:
    """How to reach the Houses from each airport of the five plan cities."""
    return _csv("soho-house-city-arrivals.csv")


def itineraries() -> list[dict[str, str]]:
    """The multi-city 2027 trips between Houses, one row per day."""
    return _csv("soho-house-itineraries.csv")
