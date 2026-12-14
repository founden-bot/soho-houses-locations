# frozen_string_literal: true

require "csv"
require_relative "soho_houses/version"

# Every Soho House club worldwide as open data, with the 2027 city plans,
# airport arrivals and multi-city trips between Houses. The data is bundled,
# so it works offline.
#
#   SohoHouses.nearest(51.5136, -0.1365, 3).map { |h| h[:name] }
#   SohoHouses.search("rooftop pool")
#
# Data: CC BY 4.0, credit "Soho Houses Map" (https://sohomap.cc/open-data).
# Code: MIT. Soho Houses Map is independent and not affiliated with Soho House.
module SohoHouses
  SOURCE = "Soho Houses Map, https://sohomap.cc/open-data (CC BY 4.0)"
  DATA_DIR = File.expand_path("../data", __dir__)

  class << self
    # Every House (open and opening) as a hash with symbol keys:
    # name, city, country, region, status, opened, address, lat, lng, amenities, url.
    def houses
      @houses ||= rows("soho-houses.csv").map do |r|
        r.merge(
          opened: r[:opened].to_s.empty? ? nil : r[:opened].to_i,
          lat: r[:lat].to_f,
          lng: r[:lng].to_f,
          amenities: r[:amenities].to_s.split(";").map(&:strip).reject(&:empty?)
        ).freeze
      end.freeze
    end

    # Every stop of the 2027 city plans (one day per neighbourhood, based at a House).
    def city_plans
      @city_plans ||= rows("soho-house-city-plans.csv").map do |r|
        r.merge(day: r[:day].to_i, stop_order: r[:stop_order].to_i, lat: r[:lat].to_f, lng: r[:lng].to_f).freeze
      end.freeze
    end

    # How to reach the Houses from each airport of the plan cities.
    def arrivals
      @arrivals ||= rows("soho-house-city-arrivals.csv").map(&:freeze).freeze
    end

    # The multi-city trips between Houses, one row per day.
    def itineraries
      @itineraries ||= rows("soho-house-itineraries.csv").map do |r|
        r.merge(nights: r[:nights].to_i, day: r[:day].to_i).freeze
      end.freeze
    end

    # Houses whose name, city, country, region or amenities contain every word of +query+.
    def search(query = "")
      words = query.to_s.downcase.split
      houses.select do |h|
        hay = [h[:name], h[:city], h[:country], h[:region], h[:amenities].join(" ")].join(" ").downcase
        words.all? { |w| hay.include?(w) }
      end
    end

    # Great-circle distance in kilometres.
    def distance(lat1, lng1, lat2, lng2)
      rad = Math::PI / 180
      d_lat = (lat2 - lat1) * rad
      d_lng = (lng2 - lng1) * rad
      a = Math.sin(d_lat / 2)**2 + Math.cos(lat1 * rad) * Math.cos(lat2 * rad) * Math.sin(d_lng / 2)**2
      2 * 6371.0088 * Math.asin([1.0, Math.sqrt(a)].min)
    end

    # Up to +limit+ Houses nearest to the point, nearest first, each with :distance_km.
    def nearest(lat, lng, limit = 5)
      houses.map { |h| h.merge(distance_km: distance(lat, lng, h[:lat], h[:lng]).round(2)) }
            .sort_by { |h| h[:distance_km] }
            .first(limit)
    end

    private

    def rows(name)
      CSV.read(File.join(DATA_DIR, name), headers: true, encoding: "UTF-8")
         .map { |r| r.to_h.transform_keys(&:to_sym) }
    end
  end
end
