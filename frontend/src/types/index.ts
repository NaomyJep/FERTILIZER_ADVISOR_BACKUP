// export interface Location {
//   county: string;
//   subCounty: string;
//   ward: string;
//   latitude?: number;
//   longitude?: number;
// }

export interface Location {
  county: string;
  county_id: number;
  subCounty: string;
  subcounty_id: number;
  ward: string;
  ward_id: number;
  latitude?: number;
  longitude?: number;
}

export interface Crop {
  id: string;
  name: string;
  icon: string;
}

export interface SoilTest {
  testDate: string;
  laboratoryName: string;
  fieldName: string;
  samplingLocation?: string;
  basicProperties: {
    ph: number;
    organicMatter: number;
    electricalConductivity: number;
    texture: string;
  };
  majorNutrients: {
    nitrogen: number;
    phosphorus: number;
    potassium: number;
  };
  micronutrients: {
    iron: number;
    zinc: number;
    manganese: number;
    copper: number;
    boron: number;
  };
}

export interface ClimateData {
  longRainsSeason: { start: string; end: string };
  shortRainsSeason: { start: string; end: string };
  rainfallDistribution: string;
  temperatureRange: { min: number; max: number };
  riskLevel: "low" | "medium" | "high";
}

export interface FertilizerRecommendation {
  id: string;
  cropName: string;
  fertilizerType: string;
  applicationRate: string;
  applicationTiming: string;
  alternatives: string[];
  estimatedCost: number;
  expectedYieldIncrease: string;
  roi: string;
  environmentalNotes: string;
}

export interface FarmerProfile {
  id: string;
  fullName: string;
  phoneNumber: string;
  preferredLanguage: string;
  location: Location;
  farmSize: number;
  farmSizeUnit: "acres" | "hectares";
  farmingType: "subsistence" | "commercial" | "mixed";
  irrigationType: "rain-fed" | "irrigated";
  historicalCrops: string[];
}

export type UserRole = "farmer" | "agronomist" | "laboratory" | "admin";

export interface WizardState {
  currentStep: number;
  location: Location | null;
  selectedCrops: string[];
  soilTest: SoilTest | null;
}
