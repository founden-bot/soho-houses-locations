"""A local MCP server (stdio) over the open Soho Houses dataset. No dependencies, no network calls, no keys.

Speaks MCP 2026-07-28 (server/discover, per-request versions) and the earlier initialize-based versions back to
2024-11-05. Run it with ``soho-houses-mcp`` or ``python -m soho_houses``.
"""

from __future__ import annotations

import json
import math
import sys
import unicodedata
from typing import Any

from . import SOURCE, __version__, arrivals, city_plans, houses, itineraries

SERVER_INFO = {"name": "soho-houses", "title": "Soho Houses open data", "version": __version__}
STATELESS_VERSIONS = ["2026-07-28"]
SESSION_VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"]
INSTRUCTIONS = (
    "Facts about Soho House members' clubs worldwide: where each House is, whether it is open or announced, "
    "its address and amenities, the nearest Houses to a point, 2027 walking day plans with airport arrivals for "
    "London, New York, Los Angeles, Barcelona and Miami, and multi-city trips between Houses. Every House record "
    "carries a url to its page on sohomap.cc, which has rooms, nearby hotels and visiting without membership."
)
READ_ONLY = {"readOnlyHint": True, "openWorldHint": False}

TOOLS: list[dict[str, Any]] = [
    {
        "name": "search_soho_houses",
        "title": "Search Soho Houses",
        "description": "List Soho House clubs worldwide, optionally filtered by a city, country, region, House name or amenity word (for example 'pool' or 'bedrooms'), and by open or announced status. Returns each House's name, city, country, status, opening year, address, coordinates and its page on sohomap.cc.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "query": {"type": "string", "description": "Optional words to match, e.g. 'London', 'Spain', 'Asia Pacific', 'Farmhouse', 'pool'."},
                "status": {"type": "string", "enum": ["open", "announced", "all"], "description": "Open Houses, announced ones, or all (default all)."},
            },
            "additionalProperties": False,
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "get_soho_house",
        "title": "One Soho House",
        "description": "The full record of one Soho House by its name, page slug or city (e.g. 'Soho House Madrid', 'soho-farmhouse', 'Tokyo'): address, status, opening year, amenities, coordinates and its sohomap.cc page.",
        "inputSchema": {
            "type": "object",
            "properties": {"house": {"type": "string", "description": "House name, slug or city."}},
            "required": ["house"],
            "additionalProperties": False,
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "nearest_soho_houses",
        "title": "Nearest Soho Houses",
        "description": "The Soho Houses nearest to a latitude and longitude, with the straight-line distance in kilometres.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "lat": {"type": "number", "minimum": -90, "maximum": 90},
                "lng": {"type": "number", "minimum": -180, "maximum": 180},
                "limit": {"type": "integer", "minimum": 1, "maximum": 20, "description": "How many Houses (default 5)."},
                "openOnly": {"type": "boolean", "description": "Leave out announced Houses (default true)."},
            },
            "required": ["lat", "lng"],
            "additionalProperties": False,
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "get_city_plan",
        "title": "2027 city plan around the Houses",
        "description": "A 2027 day-by-day walking plan around the Soho Houses of London, New York, Los Angeles, Barcelona or Miami: each day's neighbourhood, its base House, the stops in order with coordinates and suggested visit length, and how to get from each airport to the Houses.",
        "inputSchema": {
            "type": "object",
            "properties": {"city": {"type": "string", "description": "London, New York, Los Angeles, Barcelona or Miami."}},
            "required": ["city"],
            "additionalProperties": False,
        },
        "annotations": READ_ONLY,
    },
    {
        "name": "get_itineraries",
        "title": "Multi-city trips between Houses",
        "description": "2027 multi-city trips between Soho Houses. With no argument it lists every trip (name, region, nights, season, Houses); with a trip name, a House or a region it returns the matching trips day by day, with the transfer between Houses.",
        "inputSchema": {
            "type": "object",
            "properties": {"query": {"type": "string", "description": "Optional trip name, House, city or region, e.g. 'Italy', 'Soho Farmhouse', 'UK & Countryside'."}},
            "additionalProperties": False,
        },
        "annotations": READ_ONLY,
    },
]


class ToolError(Exception):
    pass


def _norm(s: Any) -> str:
    text = unicodedata.normalize("NFD", "" if s is None else str(s))
    return "".join(c for c in text if not unicodedata.combining(c)).lower().strip()


def _find_house(q: Any) -> dict[str, Any] | None:
    n = _norm(q)
    if not n:
        return None
    hs = houses()
    for test in (
        lambda h: _norm(h["name"]) == n or _norm(h["url"].rsplit("/", 1)[-1]) == n,
        lambda h: n in _norm(h["name"]),
        lambda h: _norm(h["city"]) == n,
    ):
        for h in hs:
            if test(h):
                return h
    return None


def _distance_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = math.radians
    h = math.sin(r(lat2 - lat1) / 2) ** 2 + math.cos(r(lat1)) * math.cos(r(lat2)) * math.sin(r(lng2 - lng1) / 2) ** 2
    return round(2 * 6371 * math.asin(math.sqrt(h)), 1)


def run_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "search_soho_houses":
        q = _norm(args.get("query"))
        status = args.get("status") if args.get("status") not in (None, "", "all") else None
        hits = [
            {k: v for k, v in h.items() if k != "amenities"}
            for h in houses()
            if (not status or h["status"] == status)
            and (not q or any(q in _norm(h.get(f)) for f in ("name", "city", "country", "region", "amenities")))
        ]
        return {"count": len(hits), "houses": hits, "source": SOURCE}
    if name == "get_soho_house":
        h = _find_house(args.get("house"))
        if not h:
            raise ToolError(f'No Soho House matches "{args.get("house")}". Try search_soho_houses.')
        return {"house": h, "source": SOURCE}
    if name == "nearest_soho_houses":
        try:
            lat, lng = float(args["lat"]), float(args["lng"])
        except (KeyError, TypeError, ValueError):
            raise ToolError("lat and lng must be numbers.") from None
        try:
            limit = min(20, max(1, int(args.get("limit") or 5)))
        except (TypeError, ValueError):
            limit = 5
        open_only = args.get("openOnly") is not False
        ranked = sorted(
            (
                {"name": h["name"], "city": h["city"], "country": h["country"], "status": h["status"], "url": h["url"],
                 "distanceKm": _distance_km(lat, lng, h["lat"], h["lng"])}
                for h in houses()
                if not open_only or h["status"] == "open"
            ),
            key=lambda x: x["distanceKm"],
        )
        return {"from": {"lat": lat, "lng": lng}, "houses": ranked[:limit], "source": SOURCE}
    if name == "get_city_plan":
        c = _norm(args.get("city"))
        c = {"nyc": "new york", "la": "los angeles"}.get(c, c)
        stops = [s for s in city_plans() if _norm(s["city"]) == c]
        if not stops:
            cities = ", ".join(dict.fromkeys(s["city"] for s in city_plans()))
            raise ToolError(f'No 2027 city plan for "{args.get("city")}". Plans exist for {cities}.')
        days: dict[int, dict[str, Any]] = {}
        for s in stops:
            d = days.setdefault(s["day"], {"day": s["day"], "neighbourhood": s["neighbourhood"], "baseHouse": s["base_house"],
                                           "baseHouseUrl": s["base_house_url"], "stops": []})
            d["stops"].append({"order": s["stop_order"], "stop": s["stop"], "place": s["place"], "lat": s["lat"], "lng": s["lng"],
                               "suggestedVisit": s["suggested_visit"]})
        for d in days.values():
            d["stops"].sort(key=lambda x: x["order"])
        return {
            "city": stops[0]["city"],
            "planUrl": stops[0]["city_plan_url"],
            "days": [days[k] for k in sorted(days)],
            "arrivals": [{"from": a["from"], "how": a["how"]} for a in arrivals() if _norm(a["city"]) == c],
            "source": SOURCE,
        }
    if name == "get_itineraries":
        trips: dict[str, dict[str, Any]] = {}
        for d in itineraries():
            t = trips.setdefault(d["itinerary"], {"itinerary": d["itinerary"], "region": d["region"], "nights": int(d["nights"]),
                                                  "season": d["season"], "url": d["itinerary_url"], "days": []})
            t["days"].append({"day": int(d["day"]), "title": d["day_title"], "house": d["house"], "houseUrl": d["house_url"],
                              "summary": d["summary"], "transfer": d["transfer_note"] or None})
        q = _norm(args.get("query"))
        if not q:
            listed = [{**{k: v for k, v in t.items() if k != "days"}, "houses": list(dict.fromkeys(d["house"] for d in t["days"]))}
                      for t in trips.values()]
            return {"count": len(listed), "itineraries": listed, "source": SOURCE}
        hits = [t for t in trips.values() if any(q in _norm(v) for v in [t["itinerary"], t["region"], *(d["house"] for d in t["days"])])]
        return {"count": len(hits), "itineraries": hits, "source": SOURCE}
    raise KeyError(name)


def _send(msg: dict[str, Any]) -> None:
    sys.stdout.write(json.dumps(msg, ensure_ascii=False) + "\n")
    sys.stdout.flush()


def _reply(id_: Any, result: dict[str, Any], stateless: bool) -> None:
    if stateless:
        result = {"resultType": "complete", "_meta": {"io.modelcontextprotocol/serverInfo": SERVER_INFO}, **result}
    _send({"jsonrpc": "2.0", "id": id_, "result": result})


def _fail(id_: Any, code: int, message: str, data: Any = None) -> None:
    err: dict[str, Any] = {"code": code, "message": message}
    if data is not None:
        err["data"] = data
    _send({"jsonrpc": "2.0", "id": id_, "error": err})


def handle(msg: Any) -> None:
    if not isinstance(msg, dict) or msg.get("jsonrpc") != "2.0" or not isinstance(msg.get("method"), str):
        if isinstance(msg, dict) and "id" in msg and "method" not in msg:
            return
        return _fail(msg.get("id") if isinstance(msg, dict) else None, -32600, "Invalid request")
    id_, method, params = msg.get("id"), msg["method"], msg.get("params") or {}
    if id_ is None:
        return
    requested = (params.get("_meta") or {}).get("io.modelcontextprotocol/protocolVersion")
    if requested and requested not in STATELESS_VERSIONS + SESSION_VERSIONS:
        return _fail(id_, -32022, "Unsupported protocol version", {"supported": STATELESS_VERSIONS + SESSION_VERSIONS, "requested": requested})
    stateless = bool(requested and requested in STATELESS_VERSIONS)
    cache = {"ttlMs": 86400000, "cacheScope": "public"}
    if method == "server/discover":
        return _reply(id_, {"supportedVersions": STATELESS_VERSIONS + SESSION_VERSIONS, "capabilities": {"tools": {}},
                            "instructions": INSTRUCTIONS, **cache}, True)
    if method == "initialize":
        asked = params.get("protocolVersion")
        version = asked if asked in SESSION_VERSIONS else SESSION_VERSIONS[0]
        return _reply(id_, {"protocolVersion": version, "capabilities": {"tools": {}}, "serverInfo": SERVER_INFO,
                            "instructions": INSTRUCTIONS}, False)
    if method == "ping":
        return _reply(id_, {}, stateless)
    if method == "tools/list":
        return _reply(id_, {"tools": TOOLS, **cache} if stateless else {"tools": TOOLS}, stateless)
    if method == "tools/call":
        if params.get("name") not in {t["name"] for t in TOOLS}:
            return _fail(id_, -32602, f"Unknown tool: {params.get('name')}")
        try:
            value = run_tool(params["name"], params.get("arguments") or {})
        except ToolError as e:
            return _reply(id_, {"content": [{"type": "text", "text": str(e)}], "isError": True}, stateless)
        except Exception:
            return _fail(id_, -32603, "Internal error")
        text = json.dumps(value, ensure_ascii=False, indent=2)
        return _reply(id_, {"content": [{"type": "text", "text": text}], "structuredContent": value, "isError": False}, stateless)
    return _fail(id_, -32601, f"Method not found: {method}")


def main() -> None:
    for line in sys.stdin:
        if not line.strip():
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            _fail(None, -32700, "Parse error")
            continue
        for m in msg if isinstance(msg, list) else [msg]:
            handle(m)


if __name__ == "__main__":
    main()
