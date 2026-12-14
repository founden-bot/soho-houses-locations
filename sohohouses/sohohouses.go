// Package sohohouses is every Soho House club worldwide as open data, with
// the 2027 city plans, airport arrivals and multi-city trips between Houses.
//
// The data is bundled into the package, so it works offline:
//
//	for _, h := range sohohouses.Nearest(51.5136, -0.1365, 3) {
//		fmt.Println(h.Name, h.City, h.URL)
//	}
//
// Data: CC BY 4.0, credit "Soho Houses Map" with a link to
// https://sohomap.cc/open-data. Code: MIT. The same data is on Zenodo
// (doi:10.5281/zenodo.25149725), Hugging Face, Kaggle, npm and PyPI.
// Soho Houses Map is independent and not affiliated with Soho House.
package sohohouses

import (
	"bytes"
	"embed"
	"encoding/csv"
	"math"
	"sort"
	"strconv"
	"strings"
	"sync"
)

//go:embed data/*.csv
var files embed.FS

// Source is the attribution the CC BY 4.0 licence asks for.
const Source = "Soho Houses Map, https://sohomap.cc/open-data (CC BY 4.0)"

// House is one Soho House club.
type House struct {
	Name      string   // e.g. "Soho House Bangkok"
	City      string   // city the House is in
	Country   string   // country name
	Region    string   // e.g. "Europe", "North America", "Asia Pacific"
	Status    string   // "open" or "opening"
	Opened    int      // year opened (or planned), 0 when unknown
	Address   string   // street address
	Lat, Lng  float64  // WGS84 coordinates
	Amenities []string // pools, rooms, gyms and the like
	URL       string   // the House's page on sohomap.cc
}

// Stop is one stop of a 2027 city plan: one day per neighbourhood, based at a House.
type Stop struct {
	City           string
	Day            int
	Neighbourhood  string
	BaseHouse      string
	BaseHouseURL   string
	Order          int
	Stop           string
	Place          string
	Lat, Lng       float64
	SuggestedVisit string
	CityPlanURL    string
}

// Arrival says how to reach the Houses of a plan city from one of its airports.
type Arrival struct {
	City        string
	From        string
	How         string
	CityPlanURL string
}

// TripDay is one day of a multi-city trip between Houses.
type TripDay struct {
	Itinerary    string
	Region       string
	Nights       int
	Season       string
	Day          int
	DayTitle     string
	House        string
	HouseURL     string
	Summary      string
	TransferNote string
	URL          string
}

var (
	once     sync.Once
	houses   []House
	stops    []Stop
	arrivals []Arrival
	trips    []TripDay
)

func rows(name string) []map[string]string {
	b, err := files.ReadFile("data/" + name)
	if err != nil {
		panic("sohohouses: missing bundled file " + name)
	}
	recs, err := csv.NewReader(bytes.NewReader(b)).ReadAll()
	if err != nil {
		panic("sohohouses: bad bundled file " + name + ": " + err.Error())
	}
	out := make([]map[string]string, 0, len(recs))
	for _, r := range recs[1:] {
		m := make(map[string]string, len(recs[0]))
		for i, k := range recs[0] {
			if i < len(r) {
				m[k] = r[i]
			}
		}
		out = append(out, m)
	}
	return out
}

func num(s string) float64 { f, _ := strconv.ParseFloat(strings.TrimSpace(s), 64); return f }
func atoi(s string) int    { i, _ := strconv.Atoi(strings.TrimSpace(s)); return i }

func load() {
	for _, r := range rows("soho-houses.csv") {
		var am []string
		for _, a := range strings.Split(r["amenities"], ";") {
			if a = strings.TrimSpace(a); a != "" {
				am = append(am, a)
			}
		}
		houses = append(houses, House{r["name"], r["city"], r["country"], r["region"], r["status"], atoi(r["opened"]), r["address"], num(r["lat"]), num(r["lng"]), am, r["url"]})
	}
	for _, r := range rows("soho-house-city-plans.csv") {
		stops = append(stops, Stop{r["city"], atoi(r["day"]), r["neighbourhood"], r["base_house"], r["base_house_url"], atoi(r["stop_order"]), r["stop"], r["place"], num(r["lat"]), num(r["lng"]), r["suggested_visit"], r["city_plan_url"]})
	}
	for _, r := range rows("soho-house-city-arrivals.csv") {
		arrivals = append(arrivals, Arrival{r["city"], r["from"], r["how"], r["city_plan_url"]})
	}
	for _, r := range rows("soho-house-itineraries.csv") {
		trips = append(trips, TripDay{r["itinerary"], r["region"], atoi(r["nights"]), r["season"], atoi(r["day"]), r["day_title"], r["house"], r["house_url"], r["summary"], r["transfer_note"], r["itinerary_url"]})
	}
}

// Houses returns every House, open and opening. The slice is a copy.
func Houses() []House { once.Do(load); return append([]House(nil), houses...) }

// CityPlans returns every stop of the 2027 city plans, in plan order.
func CityPlans() []Stop { once.Do(load); return append([]Stop(nil), stops...) }

// Arrivals returns how to reach the Houses from each airport of the plan cities.
func Arrivals() []Arrival { once.Do(load); return append([]Arrival(nil), arrivals...) }

// Itineraries returns the multi-city trips between Houses, one row per day.
func Itineraries() []TripDay { once.Do(load); return append([]TripDay(nil), trips...) }

// Search returns the Houses whose name, city, country, region or amenities
// contain every word of q (case-insensitive). An empty q returns every House.
func Search(q string) []House {
	words := strings.Fields(strings.ToLower(q))
	var out []House
	for _, h := range Houses() {
		hay := strings.ToLower(strings.Join([]string{h.Name, h.City, h.Country, h.Region, strings.Join(h.Amenities, " ")}, " "))
		ok := true
		for _, w := range words {
			if !strings.Contains(hay, w) {
				ok = false
				break
			}
		}
		if ok {
			out = append(out, h)
		}
	}
	return out
}

// Distance is the great-circle distance in kilometres between two points.
func Distance(lat1, lng1, lat2, lng2 float64) float64 {
	const r = 6371.0088
	rad := math.Pi / 180
	dLat, dLng := (lat2-lat1)*rad, (lng2-lng1)*rad
	a := math.Sin(dLat/2)*math.Sin(dLat/2) + math.Cos(lat1*rad)*math.Cos(lat2*rad)*math.Sin(dLng/2)*math.Sin(dLng/2)
	return 2 * r * math.Asin(math.Min(1, math.Sqrt(a)))
}

// Nearest returns up to n Houses closest to the point, nearest first.
func Nearest(lat, lng float64, n int) []House {
	hs := Houses()
	sort.SliceStable(hs, func(i, j int) bool {
		return Distance(lat, lng, hs[i].Lat, hs[i].Lng) < Distance(lat, lng, hs[j].Lat, hs[j].Lng)
	})
	if n >= 0 && n < len(hs) {
		hs = hs[:n]
	}
	return hs
}
