package sohohouses_test

import (
	"fmt"

	"github.com/founden-bot/soho-houses-locations/sohohouses"
)

// The three Houses closest to Soho, London.
func ExampleNearest() {
	for _, h := range sohohouses.Nearest(51.5136, -0.1365, 3) {
		fmt.Println(h.Name)
	}
}

// Every House with a rooftop pool.
func ExampleSearch() {
	for _, h := range sohohouses.Search("rooftop pool") {
		fmt.Println(h.Name, "-", h.City)
	}
}
