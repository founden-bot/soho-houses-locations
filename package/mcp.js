#!/usr/bin/env node
"use strict";
// A local MCP server (stdio) over the open Soho Houses dataset: every House worldwide, the 2027
// city plans with their airport arrivals, and the multi-city itineraries. No dependencies, no
// network calls, no keys. Data CC BY 4.0, credit "Soho Houses Map" (https://sohomap.cc/open-data).
// Speaks MCP 2026-07-28 (server/discover, per-request versions) and the earlier
// initialize-based versions back to 2024-11-05.

const fs = require("fs");
const path = require("path");
const readline = require("readline");

const PKG = require("./package.json");
const SERVER_INFO = { name: "soho-houses", title: "Soho Houses open data", version: PKG.version };
const STATELESS_VERSIONS = ["2026-07-28"];
const SESSION_VERSIONS = ["2025-11-25", "2025-06-18", "2025-03-26", "2024-11-05"];
const SOURCE = "Soho Houses Map, https://sohomap.cc/open-data (CC BY 4.0)";
const INSTRUCTIONS =
  "Facts about Soho House members' clubs worldwide: where each House is, whether it is open or announced, " +
  "its address and amenities, the nearest Houses to a point, 2027 walking day plans with airport arrivals for " +
  "London, New York, Los Angeles, Barcelona and Miami, and multi-city trips between Houses. Every House record " +
  "carries a url to its page on sohomap.cc, which has rooms, nearby hotels and visiting without membership.";

const DATA = path.join(__dirname, "data");
const houses = JSON.parse(fs.readFileSync(path.join(DATA, "soho-houses.geojson.json"), "utf8")).features.map((f) => ({
  ...f.properties,
  lat: f.geometry.coordinates[1],
  lng: f.geometry.coordinates[0],
}));
const planStops = JSON.parse(fs.readFileSync(path.join(DATA, "soho-house-city-plans.geojson.json"), "utf8")).features.map((f) => ({
  ...f.properties,
  lat: f.geometry.coordinates[1],
  lng: f.geometry.coordinates[0],
}));
const arrivals = readCsv("soho-house-city-arrivals.csv");
const itineraryDays = readCsv("soho-house-itineraries.csv");

function readCsv(name) {
  const text = fs.readFileSync(path.join(DATA, name), "utf8");
  const rows = [];
  let row = [], field = "", quoted = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (quoted) {
      if (c === '"' && text[i + 1] === '"') { field += '"'; i++; }
      else if (c === '"') quoted = false;
      else field += c;
    } else if (c === '"') quoted = true;
    else if (c === ",") { row.push(field); field = ""; }
    else if (c === "\n" || c === "\r") {
      if (c === "\r" && text[i + 1] === "\n") i++;
      row.push(field); field = "";
      if (row.some((v) => v !== "")) rows.push(row);
      row = [];
    } else field += c;
  }
  if (field !== "" || row.length) { row.push(field); rows.push(row); }
  const [head, ...body] = rows;
  return body.map((r) => Object.fromEntries(head.map((h, j) => [h, r[j] ?? ""])));
}

const norm = (s) => String(s ?? "").normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase().trim();

function findHouse(q) {
  const n = norm(q);
  if (!n) return undefined;
  return (
    houses.find((h) => norm(h.name) === n || norm(h.url.split("/").pop()) === n) ||
    houses.find((h) => norm(h.name).includes(n)) ||
    houses.find((h) => norm(h.city) === n)
  );
}

function distanceKm(a, b) {
  const r = (d) => (d * Math.PI) / 180;
  const h = Math.sin(r(b.lat - a.lat) / 2) ** 2 + Math.cos(r(a.lat)) * Math.cos(r(b.lat)) * Math.sin(r(b.lng - a.lng) / 2) ** 2;
  return Math.round(2 * 6371 * Math.asin(Math.sqrt(h)) * 10) / 10;
}

const TOOLS = [
  {
    name: "search_soho_houses",
    title: "Search Soho Houses",
    description:
      "List Soho House clubs worldwide, optionally filtered by a city, country, region, House name or amenity word (for example 'pool' or 'bedrooms'), and by open or announced status. Returns each House's name, city, country, status, opening year, address, coordinates and its page on sohomap.cc.",
    inputSchema: {
      type: "object",
      properties: {
        query: { type: "string", description: "Optional words to match, e.g. 'London', 'Spain', 'Asia Pacific', 'Farmhouse', 'pool'." },
        status: { type: "string", enum: ["open", "announced", "all"], description: "Open Houses, announced ones, or all (default all)." },
      },
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: "get_soho_house",
    title: "One Soho House",
    description:
      "The full record of one Soho House by its name, page slug or city (e.g. 'Soho House Madrid', 'soho-farmhouse', 'Tokyo'): address, status, opening year, amenities, coordinates and its sohomap.cc page.",
    inputSchema: {
      type: "object",
      properties: { house: { type: "string", description: "House name, slug or city." } },
      required: ["house"],
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: "nearest_soho_houses",
    title: "Nearest Soho Houses",
    description: "The Soho Houses nearest to a latitude and longitude, with the straight-line distance in kilometres.",
    inputSchema: {
      type: "object",
      properties: {
        lat: { type: "number", minimum: -90, maximum: 90 },
        lng: { type: "number", minimum: -180, maximum: 180 },
        limit: { type: "integer", minimum: 1, maximum: 20, description: "How many Houses (default 5)." },
        openOnly: { type: "boolean", description: "Leave out announced Houses (default true)." },
      },
      required: ["lat", "lng"],
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: "get_city_plan",
    title: "2027 city plan around the Houses",
    description:
      "A 2027 day-by-day walking plan around the Soho Houses of London, New York, Los Angeles, Barcelona or Miami: each day's neighbourhood, its base House, the stops in order with coordinates and suggested visit length, and how to get from each airport to the Houses.",
    inputSchema: {
      type: "object",
      properties: { city: { type: "string", description: "London, New York, Los Angeles, Barcelona or Miami." } },
      required: ["city"],
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
  {
    name: "get_itineraries",
    title: "Multi-city trips between Houses",
    description:
      "2027 multi-city trips between Soho Houses. With no argument it lists every trip (name, region, nights, season, Houses); with a trip name, a House or a region it returns the matching trips day by day, with the transfer between Houses.",
    inputSchema: {
      type: "object",
      properties: { query: { type: "string", description: "Optional trip name, House, city or region, e.g. 'Italy', 'Soho Farmhouse', 'UK & Countryside'." } },
      additionalProperties: false,
    },
    annotations: { readOnlyHint: true, openWorldHint: false },
  },
];

function runTool(name, args) {
  switch (name) {
    case "search_soho_houses": {
      const q = norm(args.query);
      const status = args.status && args.status !== "all" ? args.status : null;
      const list = houses.filter(
        (h) =>
          (!status || h.status === status) &&
          (!q || [h.name, h.city, h.country, h.region, h.amenities].some((v) => norm(v).includes(q))),
      );
      return { count: list.length, houses: list.map(({ amenities, ...h }) => h), source: SOURCE };
    }
    case "get_soho_house": {
      const h = findHouse(args.house);
      if (!h) throw new ToolError(`No Soho House matches "${args.house}". Try search_soho_houses.`);
      return { house: h, source: SOURCE };
    }
    case "nearest_soho_houses": {
      const lat = Number(args.lat), lng = Number(args.lng);
      if (!Number.isFinite(lat) || !Number.isFinite(lng)) throw new ToolError("lat and lng must be numbers.");
      const limit = Math.min(20, Math.max(1, Number(args.limit) || 5));
      const openOnly = args.openOnly !== false;
      const list = houses
        .filter((h) => !openOnly || h.status === "open")
        .map((h) => ({ name: h.name, city: h.city, country: h.country, status: h.status, url: h.url, distanceKm: distanceKm({ lat, lng }, h) }))
        .sort((a, b) => a.distanceKm - b.distanceKm)
        .slice(0, limit);
      return { from: { lat, lng }, houses: list, source: SOURCE };
    }
    case "get_city_plan": {
      const c = norm(args.city).replace(/^nyc$/, "new york").replace(/^la$/, "los angeles");
      const stops = planStops.filter((s) => norm(s.city) === c);
      if (!stops.length) {
        const cities = [...new Set(planStops.map((s) => s.city))].join(", ");
        throw new ToolError(`No 2027 city plan for "${args.city}". Plans exist for ${cities}.`);
      }
      const days = [];
      for (const s of stops) {
        let d = days.find((x) => x.day === s.day);
        if (!d) days.push((d = { day: s.day, neighbourhood: s.neighbourhood, baseHouse: s.base_house, baseHouseUrl: s.base_house_url, stops: [] }));
        d.stops.push({ order: s.stop_order, stop: s.stop, place: s.place, lat: s.lat, lng: s.lng, suggestedVisit: s.suggested_visit });
      }
      days.forEach((d) => d.stops.sort((a, b) => a.order - b.order));
      return {
        city: stops[0].city,
        planUrl: stops[0].city_plan_url,
        days: days.sort((a, b) => a.day - b.day),
        arrivals: arrivals.filter((a) => norm(a.city) === c).map(({ from, how }) => ({ from, how })),
        source: SOURCE,
      };
    }
    case "get_itineraries": {
      const trips = new Map();
      for (const d of itineraryDays) {
        if (!trips.has(d.itinerary)) trips.set(d.itinerary, { itinerary: d.itinerary, region: d.region, nights: Number(d.nights), season: d.season, url: d.itinerary_url, days: [] });
        trips.get(d.itinerary).days.push({ day: Number(d.day), title: d.day_title, house: d.house, houseUrl: d.house_url, summary: d.summary, transfer: d.transfer_note || null });
      }
      const all = [...trips.values()];
      const q = norm(args.query);
      if (!q) {
        return {
          count: all.length,
          itineraries: all.map(({ days, ...t }) => ({ ...t, houses: [...new Set(days.map((d) => d.house))] })),
          source: SOURCE,
        };
      }
      const hits = all.filter((t) => [t.itinerary, t.region, ...t.days.map((d) => d.house)].some((v) => norm(v).includes(q)));
      return { count: hits.length, itineraries: hits, source: SOURCE };
    }
    default:
      return undefined;
  }
}

class ToolError extends Error {}

function toolResult(value) {
  return { content: [{ type: "text", text: JSON.stringify(value, null, 2) }], structuredContent: value, isError: false };
}

function send(msg) {
  process.stdout.write(JSON.stringify(msg) + "\n");
}

function reply(id, result, stateless) {
  const out = stateless ? { resultType: "complete", _meta: { "io.modelcontextprotocol/serverInfo": SERVER_INFO }, ...result } : result;
  send({ jsonrpc: "2.0", id, result: out });
}

function fail(id, code, message, data) {
  send({ jsonrpc: "2.0", id, error: data ? { code, message, data } : { code, message } });
}

function handle(msg) {
  if (!msg || msg.jsonrpc !== "2.0" || typeof msg.method !== "string") {
    if (msg && msg.id !== undefined && msg.method === undefined) return; // a response to nothing we sent
    return fail(msg && msg.id !== undefined ? msg.id : null, -32600, "Invalid request");
  }
  const { id, method } = msg;
  const params = msg.params || {};
  if (id === undefined || id === null) return; // notifications need no answer

  const requested = params._meta && params._meta["io.modelcontextprotocol/protocolVersion"];
  if (requested && !STATELESS_VERSIONS.includes(requested) && !SESSION_VERSIONS.includes(requested)) {
    return fail(id, -32022, "Unsupported protocol version", { supported: [...STATELESS_VERSIONS, ...SESSION_VERSIONS], requested });
  }
  const stateless = Boolean(requested && STATELESS_VERSIONS.includes(requested));
  const cache = { ttlMs: 86400000, cacheScope: "public" };

  switch (method) {
    case "server/discover":
      return reply(id, { supportedVersions: [...STATELESS_VERSIONS, ...SESSION_VERSIONS], capabilities: { tools: {} }, instructions: INSTRUCTIONS, ...cache }, true);
    case "initialize": {
      const asked = params.protocolVersion;
      const version = SESSION_VERSIONS.includes(asked) ? asked : SESSION_VERSIONS[0];
      return reply(id, { protocolVersion: version, capabilities: { tools: {} }, serverInfo: SERVER_INFO, instructions: INSTRUCTIONS }, false);
    }
    case "ping":
      return reply(id, {}, stateless);
    case "tools/list":
      return reply(id, stateless ? { tools: TOOLS, ...cache } : { tools: TOOLS }, stateless);
    case "tools/call": {
      const tool = TOOLS.find((t) => t.name === params.name);
      if (!tool) return fail(id, -32602, `Unknown tool: ${params.name}`);
      try {
        return reply(id, toolResult(runTool(tool.name, params.arguments || {})), stateless);
      } catch (e) {
        if (e instanceof ToolError) return reply(id, { content: [{ type: "text", text: e.message }], isError: true }, stateless);
        return fail(id, -32603, "Internal error");
      }
    }
    default:
      return fail(id, -32601, `Method not found: ${method}`);
  }
}

const rl = readline.createInterface({ input: process.stdin, crlfDelay: Infinity });
rl.on("line", (line) => {
  if (!line.trim()) return;
  let msg;
  try {
    msg = JSON.parse(line);
  } catch {
    return fail(null, -32700, "Parse error");
  }
  if (Array.isArray(msg)) msg.forEach(handle);
  else handle(msg);
});
