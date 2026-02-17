// API-enabled Location Step Component
import { useState, useEffect } from "react";
import { MapPin, Navigation, ChevronRight, Sprout, Loader2 } from "lucide-react";
import { Button } from "@/components/ui/button";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import {
  useCounties,
  useSubCounties,
  useWards,
  useNearestWard,
} from "@/hooks/useLocations";
import { Location } from "@/types";
import { Alert, AlertDescription } from "@/components/ui/alert";
// Fallback imports for when API is unavailable
import {
  counties as fallbackCounties,
  getSubCountiesByCounty,
  getWardsBySubCounty,
  sampleWards,
} from "@/data/kenyaLocations";

interface LocationStepProps {
  selectedLocation: Location | null;
  onLocationSelect: (location: Location) => void;
  onNavigateToCrops?: () => void;
}

const LocationStep = ({
  selectedLocation,
  onLocationSelect,
  onNavigateToCrops,
}: LocationStepProps) => {
  const [selectedCounty, setSelectedCounty] = useState<string>("");
  const [selectedSubCounty, setSelectedSubCounty] = useState<string>("");
  const [selectedWard, setSelectedWard] = useState<string>("");
  const [isDetecting, setIsDetecting] = useState(false);
  const [detectedCoords, setDetectedCoords] = useState<{
    lat: number;
    lng: number;
  } | null>(null);

  // API Queries with fallback
  const {
    data: apiCounties,
    isLoading: countiesLoading,
    error: countiesError,
  } = useCounties();
  const { data: apiSubCounties, isLoading: subCountiesLoading } =
    useSubCounties(selectedCounty);
  const { data: apiWards, isLoading: wardsLoading } = useWards(selectedSubCounty);
  const { data: nearestWard } = useNearestWard(
    detectedCoords?.lat ?? null,
    detectedCoords?.lng ?? null,
  );

  ////////// BEGIN: FROM LOCAL MOCK DATA ///////////////////////////////
  // Use API data or fallback to static data
  const useFallback = !!countiesError;

  // const counties = useFallback
  //   ? fallbackCounties
  //   : apiCounties?.map((c) => c.name) || fallbackCounties;

  // const subCounties = useFallback
  //   ? selectedCounty
  //     ? getSubCountiesByCounty(selectedCounty)
  //     : []
  //   : apiSubCounties?.map((sc) => sc.name) ||
  //     (selectedCounty ? getSubCountiesByCounty(selectedCounty) : []);

  // const wards = useFallback
  //   ? selectedSubCounty
  //     ? getWardsBySubCounty(selectedSubCounty)
  //     : []
  //   : apiWards || (selectedSubCounty ? getWardsBySubCounty(selectedSubCounty) : []);
  ////////// END: FROM LOCAL MOCK DATA ///////////////////////////////

  ////////// BEGIN: FROM API MOCK DATA ///////////////////////////////
  const counties = apiCounties?.map((c) => c.name) || [];

  const subCounties =
    apiSubCounties?.map((sc) => sc.name) ||
    (selectedCounty ? getSubCountiesByCounty(selectedCounty) : []);

  const wards =
    apiWards || (selectedSubCounty ? getWardsBySubCounty(selectedSubCounty) : []);
  ////////// END: FROM API MOCK DATA ///////////////////////////////

  // Handle nearest ward from geolocation
  useEffect(() => {
    if (nearestWard && isDetecting) {
      setSelectedCounty(nearestWard.county_name);
      setSelectedSubCounty(nearestWard.sub_county_name);
      setSelectedWard(nearestWard.name);
      onLocationSelect({
        county: nearestWard.county_name,
        subCounty: nearestWard.sub_county_name,
        ward: nearestWard.name,
        latitude: nearestWard.latitude,
        longitude: nearestWard.longitude,
      });
      setIsDetecting(false);
    }
  }, [nearestWard, isDetecting, onLocationSelect]);

  // Sync state when selectedLocation prop changes
  useEffect(() => {
    if (selectedLocation) {
      setSelectedCounty(selectedLocation.county);
      setSelectedSubCounty(selectedLocation.subCounty);
      setSelectedWard(selectedLocation.ward);
    }
  }, [selectedLocation]);

  const handleCountyChange = (county: string) => {
    console.log("County changing");
    setSelectedCounty(county);
    setSelectedSubCounty("");
    setSelectedWard("");
  };

  const handleSubCountyChange = (subCounty: string) => {
    setSelectedSubCounty(subCounty);
    setSelectedWard("");
  };

  // const handleWardChange = (wardName: string) => {
  //   setSelectedWard(wardName);

  //   // Find ward data
  //   const wardData = useFallback
  //     ? wards.find((w) => w.name === wardName)
  //     : wards.find((w) => w.name === wardName);

  //   if (wardData) {
  //     onLocationSelect({
  //       county: useFallback
  //         ? (wardData as { county: string }).county
  //         : (wardData as { county_name: string }).county_name || selectedCounty,
  //       subCounty: useFallback
  //         ? (wardData as { subCounty: string }).subCounty
  //         : (wardData as { sub_county_name: string }).sub_county_name ||
  //           selectedSubCounty,
  //       ward: wardData.name,
  //       latitude: wardData.latitude,
  //       longitude: wardData.longitude,
  //     });
  //   }
  // };

  const handleWardChange = (wardName: string) => {
    setSelectedWard(wardName);

    // Find ward data
    const wardData = wards.find((w) => w.name === wardName);

    // console.log("handleWardChange:: Selected ward name:", wardName);
    // console.log("handleWardChange:: Found ward data:", wardData);

    // const wardData = wards.find((w) => w.id === wardId);
    if (!wardData) return;

    onLocationSelect({
      county: useFallback ? wardData.county : wardData.county_name,

      county_id: useFallback ? undefined : wardData.county_id,

      subCounty: useFallback ? wardData.subCounty : wardData.sub_county_name,

      subcounty_id: useFallback ? undefined : wardData.sub_county_id,

      ward: wardData.name,
      ward_id: wardData.id, // THIS is the fix for the bug in API Recommendations endpoint
      // - we need to pass the ward ID, not name, to the API for it to work

      latitude: wardData.latitude,
      longitude: wardData.longitude,
    });
  };

  const handleAutoDetect = () => {
    setIsDetecting(true);

    if ("geolocation" in navigator) {
      navigator.geolocation.getCurrentPosition(
        (position) => {
          if (!useFallback) {
            // Use API for nearest ward lookup
            setDetectedCoords({
              lat: position.coords.latitude,
              lng: position.coords.longitude,
            });
          } else {
            // Fallback behavior
            const nearestWard = sampleWards[0];
            setSelectedCounty(nearestWard.county);
            setSelectedSubCounty(nearestWard.subCounty);
            setSelectedWard(nearestWard.name);
            onLocationSelect({
              county: nearestWard.county,
              subCounty: nearestWard.subCounty,
              ward: nearestWard.name,
              latitude: position.coords.latitude,
              longitude: position.coords.longitude,
            });
            setIsDetecting(false);
          }
        },
        () => {
          setIsDetecting(false);
          // Fallback to first ward
          const fallbackWard = sampleWards[0];
          setSelectedCounty(fallbackWard.county);
          setSelectedSubCounty(fallbackWard.subCounty);
          setSelectedWard(fallbackWard.name);
          onLocationSelect({
            county: fallbackWard.county,
            subCounty: fallbackWard.subCounty,
            ward: fallbackWard.name,
            latitude: fallbackWard.latitude,
            longitude: fallbackWard.longitude,
          });
        },
      );
    } else {
      setIsDetecting(false);
    }
  };

  const isLocationValid = selectedCounty && selectedSubCounty && selectedWard;
  const isLoadingAny = countiesLoading || subCountiesLoading || wardsLoading;

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header Card */}
      <div className="bg-green-700 rounded-xl p-6 text-primary-foreground">
        <div className="flex items-center justify-between">
          <div>
            <h2 className="text-xl font-bold flex items-center gap-2">
              <MapPin className="w-5 h-5" />
              Select Your Farm Location
            </h2>
            <p className="text-primary-foreground/80 mt-1">
              47 Counties • 302 Sub-Counties • 1450 Wards
              {/* TODO: need to make this dynamic */}
            </p>
          </div>
          {isLoadingAny && <Loader2 className="w-5 h-5 animate-spin" />}
        </div>
      </div>

      {/* Auto-Detect Section */}
      <div className="space-y-3">
        <Button
          onClick={handleAutoDetect}
          disabled={isDetecting}
          variant="outline"
          className="w-full border-primary text-green-700 hover:bg-green-700/10"
          size="lg"
        >
          {isDetecting ? (
            <Loader2 className="w-4 h-4 mr-2 animate-spin" />
          ) : (
            <Navigation className="w-4 h-4 mr-2" />
          )}
          {isDetecting ? "Detecting..." : "Use My Current Location"}
        </Button>
      </div>

      <div className="relative flex items-center gap-4">
        <div className="flex-1 border-t border-border" />
        <span className="text-sm text-muted-foreground px-2">or select manually</span>
        <div className="flex-1 border-t border-border" />
      </div>

      {/* Cascading Dropdowns */}
      <div className="space-x-4 grid grid-cols-1 lg:grid-cols-3 gap-4">
        {/* County Dropdown */}
        <div className="space-y-2">
          <label className="text-sm font-medium text-foreground flex items-center gap-2">
            <span className="w-6 h-6 rounded-full bg-green-700/10 text-green-700 flex items-center justify-center text-xs font-bold">
              1
            </span>
            County
          </label>
          <Select value={selectedCounty} onValueChange={handleCountyChange}>
            <SelectTrigger className="w-full bg-background">
              <SelectValue
                placeholder={countiesLoading ? "Loading..." : "Select a county..."}
              />
            </SelectTrigger>
            <SelectContent className="max-h-[300px] bg-popover">
              {counties.map((county) => (
                <SelectItem key={county} value={county}>
                  {county}
                </SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>

        {/* Sub-County Dropdown */}
        <div className="space-y-2">
          <label className="text-sm font-medium text-foreground flex items-center gap-2">
            <span className="w-6 h-6 rounded-full bg-green-700/10 text-green-700 flex items-center justify-center text-xs font-bold">
              2
            </span>
            Sub-County
          </label>
          <Select
            value={selectedSubCounty}
            onValueChange={handleSubCountyChange}
            disabled={!selectedCounty}
          >
            <SelectTrigger className="w-full bg-background">
              <SelectValue
                placeholder={
                  subCountiesLoading
                    ? "Loading..."
                    : selectedCounty
                      ? "Select a sub-county..."
                      : "Select county first"
                }
              />
            </SelectTrigger>
            <SelectContent className="max-h-[300px] bg-popover">
              {subCounties.map((subCounty) => (
                <SelectItem
                  key={typeof subCounty === "string" ? subCounty : subCounty}
                  value={typeof subCounty === "string" ? subCounty : subCounty}
                >
                  {typeof subCounty === "string" ? subCounty : subCounty}
                </SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>

        {/* Ward Dropdown */}
        <div className="space-y-2">
          <label className="text-sm font-medium text-foreground flex items-center gap-2">
            <span className="w-6 h-6 rounded-full bg-green-700/10 text-green-700 flex items-center justify-center text-xs font-bold">
              3
            </span>
            Ward
          </label>
          <Select
            value={selectedWard}
            onValueChange={handleWardChange}
            disabled={!selectedSubCounty}
          >
            <SelectTrigger className="w-full bg-background">
              <SelectValue
                placeholder={
                  wardsLoading
                    ? "Loading..."
                    : selectedSubCounty
                      ? "Select a ward..."
                      : "Select sub-county first"
                }
              />
            </SelectTrigger>
            <SelectContent className="max-h-[300px] bg-popover">
              {wards.map((ward) => (
                <SelectItem key={ward.name} value={ward.name}>
                  {ward.name}
                </SelectItem>
              ))}
            </SelectContent>
          </Select>
        </div>
      </div>

      {/* Selected Location Display */}
      {isLocationValid && (
        <div className="bg-green-700/5 border border-primary/20 rounded-xl p-4 animate-fade-in">
          <div className="flex items-start gap-3">
            <div className="w-10 h-10 rounded-full bg-green-700/10 flex items-center justify-center flex-shrink-0">
              <MapPin className="w-5 h-5 text-green-700" />
            </div>
            <div className="flex-1">
              <p className="font-semibold text-foreground">{selectedWard}</p>
              <p className="text-sm text-muted-foreground">
                {selectedSubCounty}, {selectedCounty}
              </p>
              {selectedLocation?.latitude && (
                <p className="text-xs text-muted-foreground mt-1">
                  Coordinates: {selectedLocation.latitude.toFixed(4)},{" "}
                  {selectedLocation.longitude?.toFixed(4)}
                </p>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Navigate to Crops Button */}
      {isLocationValid && onNavigateToCrops && (
        <Button
          onClick={onNavigateToCrops}
          className="w-full bg-green-700 text-primary-foreground hover:opacity-90 transition-opacity"
          size="lg"
        >
          <Sprout className="w-4 h-4 mr-2" />
          Select Crop
          <ChevronRight className="w-4 h-4 ml-2" />
        </Button>
      )}
    </div>
  );
};

export default LocationStep;
