"use strict";
// Every Soho House as a GeoJSON FeatureCollection, and the 2027 city plan places as a second one.
// Data CC BY 4.0, credit "Soho Houses Map" (https://sohomap.cc/open-data).
const houses = require("./data/soho-houses.geojson.json");
const cityPlans = require("./data/soho-house-city-plans.geojson.json");
module.exports = { houses, cityPlans };
