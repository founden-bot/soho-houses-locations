export interface Feature<P> { type: "Feature"; geometry: { type: "Point"; coordinates: [number, number] }; properties: P }
export interface FeatureCollection<P> { type: "FeatureCollection"; features: Feature<P>[] }
export interface HouseProperties { name: string; city: string; country: string; region: string; status: string; opened: string; address: string; amenities: string; url: string }
export interface CityPlanPlace { city: string; day: number; neighbourhood: string; base_house: string; base_house_url: string; stop_order: number; stop: string; place: string; suggested_visit: string; city_plan_url: string }
export const houses: FeatureCollection<HouseProperties>;
export const cityPlans: FeatureCollection<CityPlanPlace>;
