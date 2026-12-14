# frozen_string_literal: true

require_relative "lib/soho_houses/version"

Gem::Specification.new do |s|
  s.name        = "soho_houses"
  s.version     = SohoHouses::VERSION
  s.summary     = "Every Soho House worldwide as open data, with 2027 city plans and multi-city trips"
  s.description = "The open Soho Houses Map dataset for Ruby: all 58 Soho House clubs (open and opening) with addresses, " \
                  "coordinates, amenities and pages, plus the 2027 city plans, airport arrivals and multi-city trips " \
                  "between Houses. Bundled, offline, with search and nearest-House helpers. Data CC BY 4.0, code MIT."
  s.authors     = ["Soho Houses Map"]
  s.email       = ["hello@sohomap.cc"]
  s.homepage    = "https://sohomap.cc/open-data"
  s.license     = "MIT"
  s.files       = Dir["lib/**/*.rb", "data/*.csv", "README.md", "LICENSE"]
  s.require_paths = ["lib"]
  s.required_ruby_version = ">= 2.6"
  s.metadata = {
    "homepage_uri" => "https://sohomap.cc/open-data",
    "source_code_uri" => "https://github.com/founden-bot/soho-houses-locations",
    "documentation_uri" => "https://sohomap.cc/open-data",
    "rubygems_mfa_required" => "false"
  }
end
