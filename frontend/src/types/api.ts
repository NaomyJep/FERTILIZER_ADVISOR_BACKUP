// API Response Types for Django Backend

// ============ Location Types ============
export interface County {
  id: number;
  name: string;
  code: string;
}

export interface SubCounty {
  id: number;
  name: string;
  county_id: number;
  county_name: string;
}

export interface Ward {
  id: number;
  name: string;
  sub_county_id: number;
  sub_county_name: string;
  county_id: number;
  county_name: string;
  latitude: number;
  longitude: number;
}

// ============ Crop Types ============
export interface ApiCropCategory {
  id: string;
  name: string;
  description: string;
  icon: string;
  color: string;
}

export interface ApiCrop {
  id: string;
  name: string;
  icon: string;
  image: string;
  category_id: string;
  category_name: string;
  suitable_regions: string[];
  seasonal_suitability: {
    long_rains: boolean;
    short_rains: boolean;
  };
}

// ============ Seasonal/Climate Types ============
export interface ApiSeasonalPattern {
  id: number;
  ward_id: number;
  long_rains: {
    start_month: string;
    end_month: string;
    avg_rainfall_mm: number;
  };
  short_rains: {
    start_month: string;
    end_month: string;
    avg_rainfall_mm: number;
  };
  annual_rainfall_mm: number;
  temperature_range: {
    min: number;
    max: number;
    avg: number;
  };
  elevation_m: number;
  climate_zone: string;
  soil_ph_avg: number;
}

export interface ApiClimateData {
  ward_id: number;
  ward_name: string;
  county_name: string;
  average_rainfall: number;
  average_temperature: number;
  max_temperature: number;
  min_temperature: number;
  average_elevation: number;
  average_ph: number;
  climate_zone: string;
  climate_type: string;
  growing_conditions: string;
}

// ============ Soil Test Types ============
export interface ApiSoilTestInput {
  ward_id: number;
  test_date: string;
  laboratory_name: string;
  field_name: string;
  sampling_location?: string;
  source: 'manual' | 'lims';
  ph: number;
  organic_matter: number;
  electrical_conductivity: number;
  texture: string;
  nitrogen: number;
  phosphorus: number;
  potassium: number;
  iron?: number;
  zinc?: number;
  manganese?: number;
  copper?: number;
  boron?: number;
}

export interface ApiSoilTest extends ApiSoilTestInput {
  id: number;
  created_at: string;
  updated_at: string;
}

// ============ Fertilizer Types ============
export interface ApiFertilizer {
  id: number;
  name: string;
  type: string;
  nutrient_composition: {
    nitrogen: number;
    phosphorus: number;
    potassium: number;
  };
  recommended_crops: string[];
  application_rate: string;
  price_per_kg_kes: number;
}

// ============ Recommendation Types ============
export interface ApiFertilizerRecommendationInput {
  ward_id: number;
  crop_id: string;
  soil_test_id?: number;
  soil_ph?: number;
  soil_nitrogen?: number;
  soil_phosphorus?: number;
  soil_potassium?: number;
}

export interface ApiFertilizerRecommendation {
  id: string;
  crop_id: string;
  crop_name: string;
  location: {
    ward_id: number;
    ward_name: string;
    county_name: string;
  };
  recommended_fertilizer: {
    id: number;
    name: string;
    type: string;
  };
  application_rate: string;
  application_timing: string;
  alternatives: ApiFertilizer[];
  estimated_cost_kes: number;
  expected_yield_increase: string;
  roi: string;
  environmental_notes: string;
  reasoning: string;
  suitability_score: number;
  suitability_factors: {
    climate_match: number;
    soil_compatibility: number;
    seasonal_fit: number;
  };
}

export interface ApiCropSuitability {
  crop_id: string;
  crop_name: string;
  suitability_score: number;
  climate_match: number;
  soil_compatibility: number;
  seasonal_fit: number;
  recommendation: string;
  optimal_planting_window: {
    long_rains: string;
    short_rains: string;
  };
}

// ============ Generic API Response Types ============
export interface ApiPaginatedResponse<T> {
  count: number;
  next: string | null;
  previous: string | null;
  results: T[];
}

export interface ApiErrorResponse {
  error: string;
  detail?: string;
  field_errors?: Record<string, string[]>;
}

export interface ApiSuccessResponse<T> {
  data: T;
  message?: string;
}

// ============ Market Types ============
export interface ApiMarket {
  id: number;
  name: string;
  market_type: 'agro_dealer' | 'stockist' | 'cooperative' | 'wholesale' | 'retail';
  county_id: number;
  county_name: string;
  sub_county_id: number;
  sub_county_name: string;
  ward_id?: number;
  ward_name?: string;
  address: string;
  latitude: number;
  longitude: number;
  contact_phone?: string;
  contact_email?: string;
  operating_hours?: string;
  distance_km?: number;
}

export interface ApiFertilizerPrice {
  id: number;
  market_id: number;
  market_name: string;
  fertilizer_id: number;
  fertilizer_name: string;
  fertilizer_type: string;
  price_per_kg_kes: number;
  price_per_50kg_kes: number;
  last_updated: string;
  availability_status: 'available' | 'limited_stock' | 'out_of_stock';
  distance_km?: number;
}

export interface ApiMarketPriceComparison {
  fertilizer_id: number;
  fertilizer_name: string;
  prices: ApiFertilizerPrice[];
  lowest_price: number;
  highest_price: number;
  average_price: number;
}

// ============ Distribution Centre Types ============
export interface ApiDistributionCentre {
  id: number;
  name: string;
  centre_type: 'ncpb' | 'agrovet' | 'cooperative' | 'private';
  county_id: number;
  county_name: string;
  sub_county_id: number;
  sub_county_name: string;
  ward_id?: number;
  ward_name?: string;
  address: string;
  latitude: number;
  longitude: number;
  contact_phone?: string;
  contact_email?: string;
  operating_hours?: string;
  services: string[];
  distance_km?: number;
}

export interface ApiCentreProduceMarket {
  id: number;
  centre_id: number;
  centre_name: string;
  crop_id: string;
  crop_name: string;
  buying_price_per_kg_kes: number;
  last_updated: string;
  demand_level: 'high' | 'medium' | 'low';
  distance_km?: number;
}

export interface ApiCentreFertilizerStock {
  id: number;
  centre_id: number;
  centre_name: string;
  fertilizer_id: number;
  fertilizer_name: string;
  availability_status: 'available' | 'limited_stock' | 'out_of_stock';
  price_per_kg_kes: number;
  last_updated: string;
}

// ============ Soil Testing Centre Types ============
export interface ApiSoilTestingCentre {
  id: number;
  name: string;
  centre_type: 'government' | 'private' | 'university' | 'ngo';
  county_id: number;
  county_name: string;
  sub_county_id: number;
  sub_county_name: string;
  address: string;
  latitude: number;
  longitude: number;
  contact_phone: string;
  contact_email?: string;
  website?: string;
  operating_hours: string;
  services_offered: string[];
  turnaround_days: number;
  price_range_kes: {
    basic_test: number;
    full_test: number;
  };
  accreditation?: string;
  distance_km?: number;
}