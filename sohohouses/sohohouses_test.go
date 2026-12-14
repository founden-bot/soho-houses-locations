package sohohouses

import "testing"

func TestData(t *testing.T) {
	hs := Houses()
	if len(hs) < 50 {
		t.Fatalf("expected the full House list, got %d", len(hs))
	}
	for _, h := range hs {
		if h.Name == "" || h.City == "" || h.Lat == 0 || h.Lng == 0 || h.URL == "" {
			t.Errorf("incomplete row: %+v", h)
		}
	}
	if len(CityPlans()) == 0 || len(Arrivals()) == 0 || len(Itineraries()) == 0 {
		t.Fatal("a bundled table is empty")
	}
}

func TestNearestAndSearch(t *testing.T) {
	near := Nearest(51.5136, -0.1365, 1) // Soho, London
	if len(near) != 1 || near[0].City != "London" {
		t.Fatalf("nearest to Soho, London: %+v", near)
	}
	if len(Search("london")) < 3 {
		t.Fatal("expected several London Houses")
	}
	if len(Search("")) != len(Houses()) {
		t.Fatal("empty search should return every House")
	}
}
