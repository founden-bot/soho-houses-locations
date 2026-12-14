# soho_houses (Ruby)

Every Soho House club worldwide as open data for Ruby, with the 2027 city plans, airport arrivals and multi-city trips between Houses. The data is bundled into the package, so it works offline.

```sh
gem install soho_houses
```

```ruby
require "soho_houses"

# The three Houses closest to Soho, London
SohoHouses.nearest(51.5136, -0.1365, 3).each { |h| puts "#{h[:name]} #{h[:distance_km]} km #{h[:url]}" }

# Every House with a rooftop pool
SohoHouses.search("rooftop pool")

# Day-by-day city plans, airport arrivals, multi-city trips
SohoHouses.city_plans; SohoHouses.arrivals; SohoHouses.itineraries
```

Each House has its name, city, country, region, status (open or opening), year opened, street address, coordinates, amenities and its page on [sohomap.cc](https://sohomap.cc), where the map shows every House with the hotels closest to it.

## Licence and credit

- Data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit "Soho Houses Map" with a link to <https://sohomap.cc/open-data>.
- Code: MIT (see `LICENSE`).

The same data: [sohomap.cc/open-data](https://sohomap.cc/open-data), [Zenodo](https://doi.org/10.5281/zenodo.25149725), [Hugging Face](https://huggingface.co/datasets/sohomap/soho-houses-worldwide), [Kaggle](https://www.kaggle.com/datasets/sohohousesmap/soho-houses-worldwide), [npm](https://www.npmjs.com/package/soho-houses), [PyPI](https://pypi.org/project/soho-houses/) and [Go](https://pkg.go.dev/github.com/founden-bot/soho-houses-locations/sohohouses).

Soho Houses Map is independent and not affiliated with Soho House.
