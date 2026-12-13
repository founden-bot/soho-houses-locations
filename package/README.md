# soho-houses

Every Soho House club worldwide as open data: all 58 Houses (49 open, 9 announced) in 44 cities, with city, country, region, status, opening year, street address, coordinates and amenities, plus the 2027 city plans (places to walk to around the Houses of London, New York, Los Angeles, Barcelona and Miami) and 12 multi-city itineraries between Houses.

```js
const { houses, cityPlans } = require("soho-houses");
console.log(houses.features.length); // 58
```

## As an MCP server

The package is also a local MCP server (stdio, no dependencies, no network, no keys) so an assistant can answer from the dataset: search Houses, one House's full record, the nearest Houses to a point, the 2027 city plans with airport arrivals, and the multi-city trips. Add it to your client's MCP config:

```json
{ "mcpServers": { "soho-houses": { "command": "npx", "args": ["-y", "soho-houses"] } } }
```

Tools: `search_soho_houses`, `get_soho_house`, `nearest_soho_houses`, `get_city_plan`, `get_itineraries`. It speaks MCP 2026-07-28 and the earlier versions back to 2024-11-05. A hosted version with rooms and stays near each House runs at `https://sohomap.cc/api/mcp` (Streamable HTTP).

## Files

Files in `data/`: `soho-houses.geojson`, `soho-houses.csv`, `soho-house-city-plans.geojson`, `soho-house-city-plans.csv`, `soho-house-city-arrivals.csv`, `soho-house-itineraries.csv`.

- Dataset home page, always current: https://sohomap.cc/open-data
- Interactive map of every House with stays nearby: https://sohomap.cc
- Cite all versions: https://doi.org/10.5281/zenodo.25149725

License: the data is CC BY 4.0, credit "Soho Houses Map"; the code (`index.js`, `index.d.ts`, `mcp.js`) is MIT. Soho Houses Map is independent and not affiliated with Soho House & Co.
