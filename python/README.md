# soho-houses

Every Soho House club worldwide as open data: all 58 Houses (49 open, 9 announced) in 44 cities, with city, country, region, status, opening year, street address, coordinates and amenities, plus the 2027 city plans (places to walk to around the Houses of London, New York, Los Angeles, Barcelona and Miami), how to reach them from each airport, and 12 multi-city trips between Houses.

```python
import soho_houses

houses = soho_houses.houses()          # list of dicts, one per House
print(len(houses))                      # 58
geo = soho_houses.houses_geojson()      # GeoJSON FeatureCollection
plans = soho_houses.city_plans()        # 2027 city plan stops
trips = soho_houses.itineraries()       # multi-city trips, one row per day

import pandas as pd
df = pd.read_csv(soho_houses.data_path("soho-houses.csv"))
```

## As an MCP server

The package is also a local MCP server (stdio, no dependencies, no network, no keys), so an assistant can answer from the dataset:

```json
{ "mcpServers": { "soho-houses": { "command": "uvx", "args": ["--from", "soho-houses", "soho-houses-mcp"] } } }
```

Tools: `search_soho_houses`, `get_soho_house`, `nearest_soho_houses`, `get_city_plan`, `get_itineraries`. It speaks MCP 2026-07-28 and the earlier versions back to 2024-11-05. The same server is on npm as `soho-houses`, and a hosted version with rooms and stays near each House runs at `https://sohomap.cc/api/mcp`.

## Links

- Dataset home page, always current: https://sohomap.cc/open-data
- Interactive map of every House with stays nearby: https://sohomap.cc
- Cite all versions: https://doi.org/10.5281/zenodo.25149725

License: the data is CC BY 4.0, credit "Soho Houses Map"; the code is MIT. Soho Houses Map is independent and not affiliated with Soho House & Co.

<!-- mcp-name: cc.sohomap/soho-houses-map -->
