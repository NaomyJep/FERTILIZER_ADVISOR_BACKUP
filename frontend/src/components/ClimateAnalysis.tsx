// API-enabled Climate Analysis Component
import {
  CloudRain,
  Thermometer,
  Mountain,
  Droplets,
  TrendingUp,
  Loader2,
} from "lucide-react";
import { Location } from "@/types";
import { Badge } from "@/components/ui/badge";
import { Alert, AlertDescription } from "@/components/ui/alert";
import { useClimateData } from "@/hooks/useLocations";

interface ClimateAnalysisProps {
  location: Location | null;
  wardId?: number;
}

// Fallback climate data generator based on location
const getFallbackClimateData = (location: Location | null) => {
  if (!location) return null;

  const wardId = location.ward_id;

  const isArid = [
    "Garissa",
    "Turkana",
    "Marsabit",
    "Wajir",
    "Mandera",
    "Isiolo",
  ].includes(location.county);
  const isHighland = [
    "Nyeri",
    "Kiambu",
    "Nyandarua",
    "Nakuru",
    "Meru",
    "Embu",
    "Kirinyaga",
    "Murang'a",
    "Laikipia",
  ].includes(location.county);
  const isCoastal = [
    "Mombasa",
    "Kilifi",
    "Kwale",
    "Lamu",
    "Tana River",
    "Taita-Taveta",
  ].includes(location.county);

  return {
    averageRainfall: isArid ? 332 : isHighland ? 1200 : isCoastal ? 950 : 800,
    averageTemperature: isArid ? 28.2 : isHighland ? 18.5 : isCoastal ? 26.8 : 22.5,
    maxTemperature: isArid ? 35.5 : isHighland ? 25.8 : isCoastal ? 32.4 : 28.5,
    minTemperature: isArid ? 22.1 : isHighland ? 12.5 : isCoastal ? 21.2 : 16.8,
    averageElevation: isArid ? 202 : isHighland ? 1850 : isCoastal ? 45 : 1200,
    averagePh: isArid ? 7.7 : isHighland ? 5.8 : isCoastal ? 6.2 : 6.5,
    climateZone: isArid
      ? "Arid Zone"
      : isHighland
        ? "Highland"
        : isCoastal
          ? "Coastal"
          : "Semi-Arid",
    climateType: isArid
      ? "Hot Climate"
      : isHighland
        ? "Cool Climate"
        : isCoastal
          ? "Humid"
          : "Moderate",
    growingConditions: isArid
      ? "Limited rainfall, irrigation recommended"
      : isHighland
        ? "Optimal for temperate crops"
        : isCoastal
          ? "Good for tropical crops"
          : "Suitable for various crops",
  };
};

const ClimateAnalysis = ({
  location,
  // wardId
}: ClimateAnalysisProps) => {
  // console.log("location: ", location);
  // console.log("wardid: ", wardId);

  const wardId = location?.ward_id;

  // API Query
  const { data: apiClimateData, isLoading, error } = useClimateData(wardId);

  // Determine data source
  // const useFallback = !!error || !wardId;
  // const fallbackData = getFallbackClimateData(location);

  // my API data
  const climateData = apiClimateData
    ? {
        averageRainfall: apiClimateData.average_rainfall,
        averageTemperature: apiClimateData.average_temperature,
        maxTemperature: apiClimateData.max_temperature,
        minTemperature: apiClimateData.min_temperature,
        averageElevation: apiClimateData.average_elevation,
        averagePh: apiClimateData.average_ph,
        climateZone: apiClimateData.climate_zone,
        climateType: apiClimateData.climate_type,
        growingConditions: apiClimateData.growing_conditions,
      }
    : [];

  console.log("climatedata: ", climateData);

  if (!location || !climateData) {
    return (
      <div className="bg-card rounded-xl p-8 card-elevated text-center">
        <div className="w-16 h-16 rounded-full bg-muted flex items-center justify-center mx-auto mb-4">
          <CloudRain className="w-8 h-8 text-muted-foreground" />
        </div>
        <h3 className="text-xl font-semibold text-foreground mb-2">Climate Analysis</h3>
        <p className="text-muted-foreground max-w-sm mx-auto">
          Select a location to view climate data for your area.
        </p>
      </div>
    );
  }

  if (isLoading) {
    return (
      <div className="bg-card rounded-xl p-8 card-elevated text-center">
        <Loader2 className="w-8 h-8 animate-spin text-green-700 mx-auto mb-4" />
        <p className="text-muted-foreground">Loading climate data...</p>
      </div>
    );
  }

  return (
    <div className="bg-card rounded-xl card-elevated overflow-hidden">
      {/* Header */}
      <div className="bg-green-700 p-6 text-primary-foreground">
        <div className="flex items-start justify-between">
          <div>
            <h2 className="text-xl font-bold flex items-center gap-2">
              <TrendingUp className="w-5 h-5" />
              Climate Analysis
            </h2>
            <p className="text-primary-foreground/80 mt-1 flex items-center gap-1">
              <span className="text-red-300">📍</span>
              {location.ward}, {location.subCounty}, {location.county.toUpperCase()}
            </p>
          </div>
          {/* <div className="flex gap-2">
            <Badge
              variant="secondary"
              className="bg-green-700-foreground/20 text-primary-foreground border-0"
            >
              {climateData.climateZone}
            </Badge>
            <Badge variant="secondary" className="bg-red-500/80 text-white border-0">
              {climateData.climateType}
            </Badge>
          </div> */}
        </div>
      </div>

      {/* Climate Stats */}
      <div className="p-6 border-b border-border">
        <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
          <div className="bg-muted/50 rounded-xl p-4 text-center">
            <div className="flex items-center justify-center gap-2 text-muted-foreground mb-2">
              <CloudRain className="w-4 h-4 text-green-700" />
              <span className="text-xs font-medium">AVERAGE</span>
            </div>
            <p className="text-xs text-muted-foreground">Average Rainfall</p>
            <p className="text-2xl font-bold text-foreground">
              {climateData.averageRainfall}{" "}
              <span className="text-sm font-normal">mm</span>
            </p>
          </div>
          <div className="bg-muted/50 rounded-xl p-4 text-center">
            <div className="flex items-center justify-center gap-2 text-muted-foreground mb-2">
              <Thermometer className="w-4 h-4 text-destructive" />
              <span className="text-xs font-medium">AVERAGE</span>
            </div>
            <p className="text-xs text-muted-foreground">Average Temperature</p>
            <p className="text-2xl font-bold text-foreground">
              {climateData.averageTemperature}
              <span className="text-sm font-normal">°C</span>
            </p>
          </div>
          <div className="bg-muted/50 rounded-xl p-4 text-center">
            <div className="flex items-center justify-center gap-2 text-muted-foreground mb-2">
              <Mountain className="w-4 h-4 text-foreground" />
              <span className="text-xs font-medium">AVERAGE</span>
            </div>
            <p className="text-xs text-muted-foreground">Average Elevation</p>
            <p className="text-2xl font-bold text-foreground">
              {climateData.averageElevation}{" "}
              <span className="text-sm font-normal">m</span>
            </p>
          </div>
          <div className="bg-muted/50 rounded-xl p-4 text-center">
            <div className="flex items-center justify-center gap-2 text-muted-foreground mb-2">
              <Droplets className="w-4 h-4 text-warning" />
              <span className="text-xs font-medium">AVERAGE</span>
            </div>
            <p className="text-xs text-muted-foreground">Average pH</p>
            <p className="text-2xl font-bold text-foreground">{climateData.averagePh}</p>
          </div>
        </div>
      </div>

      {/* Climate Summary */}
      <div className="p-6 bg-muted/30">
        <h4 className="font-semibold text-foreground mb-4">Climate Summary</h4>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          {/* <div>
            <p className="text-sm font-medium text-foreground">Temperature Range:</p>
            <p className="text-sm text-muted-foreground">
              Max Temperature: {climateData.maxTemperature}°C
            </p>
            <p className="text-sm text-muted-foreground">
              Min Temperature: {climateData.minTemperature}°C
            </p>
          </div> */}
          <div>
            <p className="text-sm font-medium text-foreground">Temperature Range:</p>
            <p className="text-sm text-muted-foreground">
              Average Temperature: {climateData.averageTemperature}°C
            </p>
          </div>
          {/* <div>
            <p className="text-sm font-medium text-foreground">Growing Conditions:</p>
            <p className="text-sm text-muted-foreground">
              {climateData.growingConditions}
            </p>
          </div> */}
          <div>
            <p className="text-sm font-medium text-foreground">Soil Characteristics:</p>
            <p className="text-sm text-muted-foreground">
              Average Elevation: {climateData.averageElevation}m
            </p>
            <p className="text-sm text-muted-foreground">
              Average pH: {climateData.averagePh} (
              {climateData.averagePh > 7
                ? "Alkaline"
                : climateData.averagePh < 6
                  ? "Acidic"
                  : "Neutral"}
              )
            </p>
          </div>
        </div>
      </div>
    </div>
  );
};

export default ClimateAnalysis;
