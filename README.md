# 2027 Soho House Global Directory, Neighborhoods & Nearby Luxury Stay Dataset

An open, coordinate-verified **CC BY 4.0** dataset covering all **58 Soho House clubs worldwide** (open and 2027-2028 announced openings), bedroom access rules, 2026-2027 membership pricing, walking-distance luxury hotels for non-members and overflow travelers, 20 structured 2027 city guides, visual neighborhood cards, and a public CORS-enabled REST JSON API and MCP server.

- **Dataset home page (downloads, citation, every published copy):** https://sohomap.cc/open-data
- **2027 Global Cultural, Fashion, Art & F1 Events Calendar (34 peak weeks, iCal `.ics` feed, pre-dated non-member stays):** https://sohomap.cc/events-2027 (iCal: https://sohomap.cc/events-2027/calendar.ics | API: https://sohomap.cc/api/v1/events-2027 | CSV: `events-2027.csv` | Markdown: `docs/events-2027.md`)
- **2027 City Guides (20 flagship Soho House cities):** https://sohomap.cc/city-guides
- **Q1 2027 Winter & Spring City Breaks (8 flagship cities, 6 holiday windows, SVG walking maps):** https://sohomap.cc/winter-spring-2027 (API: https://sohomap.cc/api/v1/city-breaks-2027)
- **Non-Member Pool, Spa & Rooftop Day Passes (24 cities):** https://sohomap.cc/day-passes
- **Soho House Application Bio Checker & Review Tool:** https://sohomap.cc/soho-house-application
- **Specialty Stay Directories:** [Monthly Stays](https://sohomap.cc/monthly-stays) | [Group Houses (8-16 guests)](https://sohomap.cc/group-houses) | [Places Like Soho Farmhouse](https://sohomap.cc/places-like-soho-farmhouse)
- **Visual Neighborhood Cards & Media RSS 2.0 Feed:** https://sohomap.cc/neighborhood-cards (RSS: https://sohomap.cc/neighborhood-cards/feed.xml)
- **Public REST JSON API (OpenAPI 3.1):** https://sohomap.cc/api/v1/openapi.json (`/api/v1/cities`, `/api/v1/cities/{slug}`, `/api/v1/houses`, `/api/v1/houses/{slug}`)
- **Live MCP Server (JSON-RPC 2.0 Streamable HTTP):** https://sohomap.cc/api/mcp (Official MCP Registry ID: `cc.sohomap/soho-houses-map`, discovery at `https://sohomap.cc/.well-known/mcp.json`)
- **A2A Agent Card (v1):** https://sohomap.cc/.well-known/agent-card.json
- **Permanent DOI (Zenodo):** https://doi.org/10.5281/zenodo.25149725
- **Also on:** [Kaggle](https://www.kaggle.com/datasets/sohohousesmap/soho-houses-worldwide), [Hugging Face](https://huggingface.co/datasets/sohomap/soho-houses-worldwide) (with an [interactive map Space](https://huggingface.co/spaces/sohomap/soho-houses-map)), [Harvard Dataverse](https://doi.org/10.7910/DVN/O9AJMM), [Internet Archive](https://archive.org/details/soho-houses-worldwide-dataset), [DoltHub](https://www.dolthub.com/repositories/sohomap/soho-houses-worldwide) (as SQL tables you can query or clone), a [Datawrapper map](https://datawrapper.dwcdn.net/w95Fc/1/), an [Observable notebook](https://observablehq.com/@sohomap/every-soho-house-on-a-map), a [Flourish marker map](https://public.flourish.studio/visualisation/31238871/), a [SQL walkthrough on Hashnode](https://soho-houses-map.hashnode.dev/every-soho-house-as-a-sql-database-you-can-query), the [hotel near each House on Substack](https://sohohousesmap.substack.com/p/where-to-stay-near-every-soho-house), the [2027 city plans on WordPress.com](https://sohomap.wordpress.com/2026/12/14/soho-house-city-plans-for-2027-one-day-per-neighbourhood/) and a mirror on [Codeberg](https://codeberg.org/sohomap/soho-houses-locations)
- **Interactive Map:** https://sohomap.cc
- **3-Tap Multi-City Trip & Nearby Luxury Stay Planner:** https://sohomap.cc/planner
- **Interactive Membership Cost Calculator (Local vs Every House & Under 27):** https://sohomap.cc/membership-cost-calculator
- **Hotels Directory (All 58 Clubs):** https://sohomap.cc/hotels
- **Machine-Readable LLM Handbook:** https://sohomap.cc/llms-full.txt (short index: https://sohomap.cc/llms.txt)

## 2027 City-by-City Boutique Hotel & Private Club Price Benchmark

> Across 38 Soho House destinations worldwide (327 nearby hotels, 1114 nightly price readings), the median boutique hotel near a Soho House costs $326 for two on Tuesday 9 February 2027. Worldwide, the same hotels near Soho Houses cost 39% more on Saturday 9 October 2027 than on Tuesday 9 February 2027 (median $484 across 252 hotels priced on both nights).

- **Interactive Benchmark & Live Booking Links:** https://sohomap.cc/hotel-price-benchmark
- **GitHub Pages Static Benchmark Mirror:** https://founden-bot.github.io/soho-houses-locations/benchmark-2027.html
- **Machine-Readable Facts JSON:** https://sohomap.cc/facts.json (GitHub Pages mirror: https://founden-bot.github.io/soho-houses-locations/facts.json)
- **Per-City Markdown Tables (38 destinations):** [`benchmarks/2027/README.md`](./benchmarks/2027/README.md) and [`benchmarks/2027/cities/`](./benchmarks/2027/cities/)
- **CSV Datasets:** [`benchmarks/2027/cities-2027.csv`](./benchmarks/2027/cities-2027.csv) (38 cities) | [`benchmarks/2027/hotels-2027.csv`](./benchmarks/2027/hotels-2027.csv) (327 hotels, 1,114 nightly readings)
- **REST JSON & Markdown API:** `GET https://sohomap.cc/api/v1/benchmark-2027?place=london&format=markdown`
- **MCP Tool:** `get_price_benchmark_2027` at `https://sohomap.cc/api/mcp`

## 2027 Dataset Files (Updated 25 December 2026)

| File | Format | Records | Description |
|---|---|---|---|
| `soho-houses-2027.json` | JSON | 58 | Complete 2027 global directory with coordinates, neighborhoods, bedrooms, membership rates, hours, closures, openings, closest luxury hotel, and city guide URLs |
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

## Public REST JSON API (No Auth Required, CORS Enabled)

All endpoints return clean, citation-ready JSON with canonical `sohomap.cc` URLs (no affiliate redirects in API responses):

- `GET https://sohomap.cc/api/v1/openapi.json` (OpenAPI 3.1 specification)
- `GET https://sohomap.cc/api/v1/cities` (all 20 flagship 2027 city guides with House counts, neighborhoods, and closest hotel picks)
- `GET https://sohomap.cc/api/v1/cities/{slug}` (full structured 2027 city guide, e.g. `london`, `new-york`, `madrid`, `tokyo`, `barcelona`, `miami`, `paris`, `amsterdam`)
- `GET https://sohomap.cc/api/v1/houses` (all 58 Houses with query filters `?city=`, `?country=`, `?status=open|announced`, `?non_member_rooms=true`)
- `GET https://sohomap.cc/api/v1/houses/{slug}` (full House dossier: neighborhood, membership rates, bedroom rules, hours, closures, closest hotel)
- `GET https://sohomap.cc/open-data/soho-houses-2027-full.json` and `GET https://sohomap.cc/open-data/city-guides-2027.json` (bulk static JSON snapshots)

## Live MCP Server for AI Agents (`/api/mcp`)

Connect any MCP-compatible AI assistant to `https://sohomap.cc/api/mcp` (Streamable HTTP JSON-RPC 2.0) to call:
- `get_city_guide_2027` (full structured 2027 city guide, neighborhoods, non-member stays, and visual card links)
- `get_q1_2027_city_breaks` (Q1 2027 winter/spring city-break windows, walking-distance boutique hotels, and local day passes)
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

## 2027 Flagship City Guides & Neighborhood Cards

- [All 20 Flagship 2027 City Guides](https://sohomap.cc/city-guides): [London](https://sohomap.cc/city-guides/london), [New York](https://sohomap.cc/city-guides/new-york), [Los Angeles](https://sohomap.cc/city-guides/los-angeles), [Barcelona](https://sohomap.cc/city-guides/barcelona), [Miami](https://sohomap.cc/city-guides/miami), [Paris](https://sohomap.cc/city-guides/paris), [Amsterdam](https://sohomap.cc/city-guides/amsterdam), [Berlin](https://sohomap.cc/city-guides/berlin), [Rome](https://sohomap.cc/city-guides/rome), [Madrid](https://sohomap.cc/city-guides/madrid), [Milan](https://sohomap.cc/city-guides/milan), [Tokyo](https://sohomap.cc/city-guides/tokyo), [Austin](https://sohomap.cc/city-guides/austin), [Chicago](https://sohomap.cc/city-guides/chicago), [Nashville](https://sohomap.cc/city-guides/nashville), [Mexico City](https://sohomap.cc/city-guides/mexico-city), [Istanbul](https://sohomap.cc/city-guides/istanbul), [Copenhagen](https://sohomap.cc/city-guides/copenhagen), [Stockholm](https://sohomap.cc/city-guides/stockholm), [Toronto](https://sohomap.cc/city-guides/toronto)
- [Visual Neighborhood Cards Catalog (1000x1500 & 1200x630 PNGs)](https://sohomap.cc/neighborhood-cards)
- [Can Non-Members Stay at Soho House? Best Nearby Boutique Hotels (2027)](https://sohomap.cc/blog/can-non-members-stay-at-soho-house-best-nearby-boutique-hotels-2027)
- [Soho Farmhouse Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/soho-farmhouse-weekend-transfer-and-car-hire-guide-2027)
- [Babington House Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/babington-house-weekend-transfer-and-car-hire-guide-2027)
- [Little Beach House Malibu Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/little-beach-house-malibu-weekend-transfer-and-car-hire-guide-2027)
- [Soho Farmhouse Ibiza Weekend Transfer & Car Hire Guide (2027)](https://sohomap.cc/blog/soho-farmhouse-ibiza-weekend-transfer-and-car-hire-guide-2027)

## License

Data: Creative Commons Attribution 4.0 International (CC BY 4.0). The MCP server code in `package/` and `python/` is MIT. Independent directory; not affiliated with Soho House & Co.
