# 2027 Soho House Global Directory, Neighborhoods & Nearby Luxury Stay Dataset

[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-founden-bot-soho-houses-locations-7dff3ff5/badge.svg)](https://www.tensorblock.co/mcp/servers/github-founden-bot-soho-houses-locations-7dff3ff5)

An open, coordinate-verified **CC BY 4.0** dataset covering all **58 Soho House clubs worldwide** (open and 2027-2028 announced openings), bedroom access rules, 2026-2027 membership pricing, walking-distance luxury hotels for non-members and overflow travelers, and airport transfer / car hire logistics.

- **Dataset home page (downloads, citation, every published copy):** https://sohomap.cc/open-data
- **Permanent DOI (Zenodo):** https://doi.org/10.5281/zenodo.25149725
- **Also on:** [Kaggle](https://www.kaggle.com/datasets/sohohousesmap/soho-houses-worldwide), [Hugging Face](https://huggingface.co/datasets/sohomap/soho-houses-worldwide) (with an [interactive map Space](https://huggingface.co/spaces/sohomap/soho-houses-map)), [Harvard Dataverse](https://doi.org/10.7910/DVN/O9AJMM), [Internet Archive](https://archive.org/details/soho-houses-worldwide-dataset), [DoltHub](https://www.dolthub.com/repositories/sohomap/soho-houses-worldwide) (as SQL tables you can query or clone), a [Datawrapper map](https://datawrapper.dwcdn.net/w95Fc/1/), an [Observable notebook](https://observablehq.com/@sohomap/every-soho-house-on-a-map), a [Flourish marker map](https://public.flourish.studio/visualisation/31238871/), a [SQL walkthrough on Hashnode](https://soho-houses-map.hashnode.dev/every-soho-house-as-a-sql-database-you-can-query), the [hotel near each House on Substack](https://sohohousesmap.substack.com/p/where-to-stay-near-every-soho-house), the [2027 city plans on WordPress.com](https://sohomap.wordpress.com/2026/12/14/soho-house-city-plans-for-2027-one-day-per-neighbourhood/) and a mirror on [Codeberg](https://codeberg.org/sohomap/soho-houses-locations)
- **Interactive Map:** https://sohomap.cc
- **3-Tap Multi-City Trip & Nearby Luxury Stay Planner:** https://sohomap.cc/planner
- **Interactive Membership Cost Calculator (Local vs Every House & Under 27):** https://sohomap.cc/membership-cost-calculator
- **Live MCP Server (JSON-RPC 2.0 Streamable HTTP):** https://sohomap.cc/api/mcp (Official MCP Registry ID: `cc.sohomap/soho-houses-map`, discovery at `https://sohomap.cc/.well-known/mcp.json`)
- **Hotels Directory (All 58 Clubs):** https://sohomap.cc/hotels
- **Machine-Readable LLM Handbook:** https://sohomap.cc/llms-full.txt

## 2027 Dataset Files

| File | Format | Records | Description |
|---|---|---|---|
| `soho-houses-2027.json` | JSON | 58 | Complete 2027 global directory with coordinates, bedrooms, membership rates, closest luxury hotel, transport & planner URLs |
| `soho-houses-2027.csv` | CSV | 58 | Tabular 2027 global directory ready for pandas, R, DuckDB, or GIS import |
| `nearby-luxury-hotels-2027.json` | JSON | 58 | Curated walking-distance luxury hotel paired with every Soho House worldwide |
| `nearby-luxury-hotels-2027.csv` | CSV | 58 | Tabular nearby luxury hotel matrix with addresses and walking times |
| `neighborhood-stay-guide-2027.md` | Markdown | 58 | Full readable 2027 neighborhood & stay reference table |
| `soho-houses.geojson` | GeoJSON | 58 | RFC 7946 point layer of all 58 Soho Houses |
| `soho-houses-membership-prices-2026.csv` | CSV | 48 | Membership pricing by House |
| `private-members-clubs-alternatives.csv` | CSV | 49 | Private members' clubs alternatives across major cities |
| `soho-house-city-plans.csv` | CSV | 59 | 2027 neighbourhood day plans around the Houses of London, New York, Los Angeles, Barcelona and Miami: the places to walk to each day, coordinates and suggested visit length |
| `soho-house-city-plans.geojson` | GeoJSON | 58 | The same places as an RFC 7946 point layer |
| `soho-house-city-arrivals.csv` | CSV | 8 | How to reach the Houses from each airport of those five cities |
| `soho-house-itineraries.csv` | CSV | 51 | 12 multi-city 2027 trips between Houses, one row per day, with the transfer between them |

## Live MCP Server for AI Agents (`/api/mcp`)

Connect any MCP-compatible AI assistant to `https://sohomap.cc/api/mcp` (Streamable HTTP JSON-RPC 2.0) to call:
- `search_soho_houses`
- `get_house_details`
- `plan_soho_house_trip`
- `find_nearby_luxury_hotels`
- `list_non_member_houses`

## Local MCP Server (`package/`, npm and PyPI)

`package/mcp.js` is an open-source MCP server (stdio, no dependencies, no network, no keys) that answers from this dataset, so any MCP client can use it offline. It ships as the npm package [`soho-houses`](https://www.npmjs.com/package/soho-houses), and the same server in Python (`python/`) as the PyPI package [`soho-houses`](https://pypi.org/project/soho-houses/):

```json
{ "mcpServers": { "soho-houses": { "command": "npx", "args": ["-y", "soho-houses"] } } }
```

or `"command": "uvx", "args": ["--from", "soho-houses", "soho-houses-mcp"]`, or from a clone `node package/mcp.js`.

Tools:
- `search_soho_houses`: Houses by city, country, region, name or amenity, open or announced
- `get_soho_house`: one House's full record (address, opening year, amenities, coordinates, page)
- `nearest_soho_houses`: the Houses nearest to a latitude and longitude, with distances
- `get_city_plan`: the 2027 day plans for London, New York, Los Angeles, Barcelona and Miami, with airport arrivals
- `get_itineraries`: the 12 multi-city 2027 trips between Houses, day by day

It speaks MCP 2026-07-28 (`server/discover`) and the earlier `initialize` versions back to 2024-11-05. Node 18 or later, or Python 3.9 or later.

## Go package (`sohohouses/`)

The same data as a Go module with the files bundled in, so it works offline ([pkg.go.dev](https://pkg.go.dev/github.com/founden-bot/soho-houses-locations/sohohouses)):

```sh
go get github.com/founden-bot/soho-houses-locations/sohohouses
```

`sohohouses.Houses()`, `Search("rooftop pool")`, `Nearest(lat, lng, n)`, `CityPlans()`, `Arrivals()` and `Itineraries()`.

## Ruby gem (`soho_houses`)

The same data for Ruby ([RubyGems](https://rubygems.org/gems/soho_houses)):

```sh
gem install soho_houses
```

`SohoHouses.houses`, `search("rooftop pool")`, `nearest(lat, lng, n)`, `city_plans`, `arrivals` and `itineraries`.

## 2027 City Luxury Stay & Transfer Guides

- [Best Luxury Hotels Walking Distance to Soho House London (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-london-2027)
- [Best Luxury Hotels Walking Distance to Soho House New York (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-new-york-2027)
- [Best Luxury Hotels Walking Distance to Soho House Los Angeles (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-los-angeles-2027)
- [Best Luxury Hotels Walking Distance to Soho House Miami (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-miami-2027)
- [Best Luxury Hotels Walking Distance to Soho House Paris (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-paris-2027)
- [Best Luxury Hotels Walking Distance to Soho House Tokyo (2027)](https://sohomap.cc/blog/best-luxury-hotels-walking-distance-to-soho-house-tokyo-2027)
- [Can Non-Members Stay at Soho House? Best Nearby Boutique Hotels (2027)](https://sohomap.cc/blog/can-non-members-stay-at-soho-house-best-nearby-boutique-hotels-2027)
- [Soho Farmhouse Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/soho-farmhouse-weekend-transfer-and-car-hire-guide-2027)
- [Babington House Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/babington-house-weekend-transfer-and-car-hire-guide-2027)
- [Little Beach House Malibu Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/little-beach-house-malibu-weekend-transfer-and-car-hire-guide-2027)
- [Soho Farmhouse Ibiza Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/soho-farmhouse-ibiza-weekend-transfer-and-car-hire-guide-2027)

## License

Data: Creative Commons Attribution 4.0 International (CC BY 4.0). The MCP server code in `package/` and `python/` is MIT. Independent directory; not affiliated with Soho House & Co.
