// import { useState, useEffect } from "react";
import { useState, useEffect, useMemo } from "react";
import {
  Droplets,
  CheckCircle,
  AlertTriangle,
  Clock,
  Beaker,
  AlertCircle,
} from "lucide-react";
import { Location } from "@/types";
// import { crops } from "@/data/kenyaLocations"; // now we use my api data '/api/crops/'and match with this for icons/images
import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";
import { useBulkRecommendations } from "@/hooks/useRecommendations";
import { useCrop, useAllCrops } from "@/hooks/useCrops";

interface CropRecommendationCardProps {
  location: Location | null;
  selectedCrops: string[];
  wardId?: number;
}

interface CropRecommendation {
  id: string;
  crop: {
    id: string;
    name: string;
  };
  ward?: {
    id: number;
    name: string;
  };
  soil_test?: {
    id: number;
    ph_level: number;
  };
  recommended_fertilizer: {
    id: string;
    name: string;
    type: string;
  };
  application_rate: string;
  application_timing: string;
  estimated_cost_kes: number;
  expected_yield_increase: string;
  roi: string;
  environmental_notes: string;
  reasoning: string;
  suitability_score: number;
  climate_match: number;
  soil_compatibility: number;
  seasonal_fit: number;
  created_at: string;
  saved: boolean;
}

// NEW INTERFACE FOR NUTRIENTS
// interface NutrientRequirements {
//   nitrogen: number;
//   phosphorus: number;
//   potassium: number;
// }

// NEW INTERFACE WITH RECOMMENDATION
// interface CropSuitability {
//   cropId: string;
//   cropName: string;
//   cropIcon: string;
//   cropImage: string;
//   suitabilityScore: "excellent" | "good" | "fair" | "poor";
//   suitabilityText: string;
//   fertilizer: string;
//   nutrients: NutrientRequirements;
//   applicationInstructions: string;
//   season: string;
//   soilInterpretation: string;
//   warnings: string[];
//   recommendation?: CropRecommendation;
// }

// old interface WITH NEWLY ADDED RECOMMENDATION FIELD
interface CropSuitability {
  cropId: string;
  cropName: string;
  cropIcon: string;
  cropImage: string;
  suitabilityScore: "excellent" | "good" | "fair" | "poor";
  suitabilityText: string;
  fertilizer: string;
  nutrients: {
    nitrogen: number;
    phosphorus: number;
    potassium: number;
  };
  applicationInstructions: string;
  season: string;
  soilInterpretation: string;
  warnings: string[];
  // new
  recommendation?: CropRecommendation;
}

// Helper to map API numeric score to UI labels
const getSuitabilityLabel = (score: number): "excellent" | "good" | "fair" | "poor" => {
  if (score >= 80) return "excellent";
  if (score >= 60) return "good";
  if (score >= 40) return "fair";
  return "poor";
};

// Generate crop suitability based on location and crop
const getCropSuitability = (
  location: Location | null,
  cropId: string,
): CropSuitability | null => {
  if (!location) return null;

  const { data: apiAllCrops, isLoading: allCropsLoading } = useAllCrops();

  // Get all crops (API or fallback to empty list)
  const crops =
    apiAllCrops?.map((c) => ({
      id: c.id,
      name: c.name,
      icon: c.icon,
      image: c.image,
      category: c.category_id,
    })) || [];

  const crop = crops.find((c) => c.id === cropId);
  if (!crop) return null;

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
    "Uasin Gishu",
    "Trans-Nzoia",
    "Nandi",
    "Kericho",
    "Bomet",
  ].includes(location.county);
  const isCoastal = [
    "Mombasa",
    "Kilifi",
    "Kwale",
    "Lamu",
    "Tana River",
    "Taita-Taveta",
  ].includes(location.county);
  const isWestern = [
    "Kakamega",
    "Bungoma",
    "Vihiga",
    "Busia",
    "Kisumu",
    "Siaya",
    "Kisii",
    "Nyamira",
    "Homa Bay",
    "Migori",
  ].includes(location.county);

  // Crop-specific suitability logic
  // const cropRecommendations: Record<
  //   string,
  //   {
  //     suitabilityByRegion: Record<string, "excellent" | "good" | "fair" | "poor">;
  //     fertilizer: string;
  //     nutrients: { nitrogen: number; phosphorus: number; potassium: number };
  //     applicationInstructions: string;
  //     season: string;
  //     soilInterpretation: string;
  //     warnings: string[];
  //   }
  // > = {
  //   maize: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "good",
  //       coastal: "fair",
  //       arid: "poor",
  //     },
  //     fertilizer: "DAP + CAN",
  //     nutrients: { nitrogen: 120, phosphorus: 60, potassium: 40 },
  //     applicationInstructions:
  //       "Apply DAP at planting (125 kg/ha), CAN top-dressed at 4 WAP (150 kg/ha)",
  //     season: "Long Rains (March-May)",
  //     soilInterpretation:
  //       "Requires well-drained loamy soil with pH 5.8-7.0. Responds well to organic matter.",
  //     warnings: ["Avoid waterlogged soils", "Monitor for Fall Armyworm"],
  //   },
  //   beans: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "excellent",
  //       coastal: "good",
  //       arid: "poor",
  //     },
  //     fertilizer: "DAP + Foliar Feed",
  //     nutrients: { nitrogen: 40, phosphorus: 80, potassium: 40 },
  //     applicationInstructions:
  //       "Apply DAP at planting (100 kg/ha), foliar spray at flowering",
  //     season: "Both Seasons",
  //     soilInterpretation:
  //       "Prefers well-drained soils with pH 6.0-7.0. Fixes nitrogen naturally.",
  //     warnings: ["Avoid excessive nitrogen", "Rotate with cereals"],
  //   },
  //   tea: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "good",
  //       coastal: "poor",
  //       arid: "poor",
  //     },
  //     fertilizer: "NPK 26:5:5 + Sulphur",
  //     nutrients: { nitrogen: 150, phosphorus: 30, potassium: 30 },
  //     applicationInstructions: "Split application throughout the year (4 applications)",
  //     season: "Year-round",
  //     soilInterpretation:
  //       "Requires acidic soils pH 4.5-5.5 with high organic matter content.",
  //     warnings: ["Maintain soil acidity", "Avoid lime application"],
  //   },
  //   coffee: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "fair",
  //       coastal: "poor",
  //       arid: "poor",
  //     },
  //     fertilizer: "NPK 17:17:17 + Zinc",
  //     nutrients: { nitrogen: 100, phosphorus: 50, potassium: 80 },
  //     applicationInstructions: "Apply in March and September around the drip zone",
  //     season: "Long Rains preferred",
  //     soilInterpretation: "Deep, well-drained volcanic soils with pH 6.0-6.5 are ideal.",
  //     warnings: ["Mulch heavily", "Watch for Coffee Berry Disease"],
  //   },
  //   rice: {
  //     suitabilityByRegion: {
  //       highland: "fair",
  //       western: "good",
  //       coastal: "excellent",
  //       arid: "poor",
  //     },
  //     fertilizer: "Urea + DAP",
  //     nutrients: { nitrogen: 100, phosphorus: 40, potassium: 40 },
  //     applicationInstructions:
  //       "Basal DAP at transplanting, split Urea at tillering and panicle initiation",
  //     season: "Irrigated: Year-round",
  //     soilInterpretation:
  //       "Clay or clay loam soils with good water retention. pH 5.5-7.0.",
  //     warnings: ["Requires controlled flooding", "Monitor water levels"],
  //   },
  //   wheat: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "fair",
  //       coastal: "poor",
  //       arid: "poor",
  //     },
  //     fertilizer: "DAP + CAN",
  //     nutrients: { nitrogen: 80, phosphorus: 60, potassium: 30 },
  //     applicationInstructions:
  //       "DAP at planting (100 kg/ha), CAN top-dress at 30 days (100 kg/ha)",
  //     season: "Short Rains (Oct-Dec)",
  //     soilInterpretation: "Well-drained loamy soils with pH 6.0-7.5. Avoid waterlogging.",
  //     warnings: ["Watch for rust diseases", "Proper seed dressing required"],
  //   },
  //   sugarcane: {
  //     suitabilityByRegion: {
  //       highland: "fair",
  //       western: "excellent",
  //       coastal: "good",
  //       arid: "poor",
  //     },
  //     fertilizer: "NPK 23:23:0 + MOP",
  //     nutrients: { nitrogen: 200, phosphorus: 60, potassium: 100 },
  //     applicationInstructions:
  //       "Basal NPK at planting, MOP and Urea top-dress at 3 months",
  //     season: "Year-round (irrigated)",
  //     soilInterpretation:
  //       "Deep, well-drained loamy soils with pH 5.5-8.0. High organic matter beneficial.",
  //     warnings: ["Long maturity period (18-24 months)", "Heavy feeder crop"],
  //   },
  //   tomato: {
  //     suitabilityByRegion: {
  //       highland: "good",
  //       western: "good",
  //       coastal: "fair",
  //       arid: "fair",
  //     },
  //     fertilizer: "NPK 17:17:17 + Calcium Nitrate",
  //     nutrients: { nitrogen: 150, phosphorus: 100, potassium: 200 },
  //     applicationInstructions:
  //       "Weekly fertigation during fruiting. Calcium spray to prevent blossom end rot.",
  //     season: "Dry season preferred",
  //     soilInterpretation:
  //       "Well-drained sandy loam with pH 6.0-6.8. Good calcium levels essential.",
  //     warnings: ["High disease pressure", "Requires staking and pruning"],
  //   },
  //   cabbage: {
  //     suitabilityByRegion: {
  //       highland: "excellent",
  //       western: "good",
  //       coastal: "fair",
  //       arid: "poor",
  //     },
  //     fertilizer: "CAN + DAP + Boron",
  //     nutrients: { nitrogen: 180, phosphorus: 80, potassium: 100 },
  //     applicationInstructions:
  //       "Basal DAP at transplanting, CAN at 3 and 6 weeks. Boron foliar spray.",
  //     season: "Cool season preferred",
  //     soilInterpretation:
  //       "Rich loamy soil with pH 6.0-7.5. High nitrogen demand during head formation.",
  //     warnings: ["Watch for diamondback moth", "Boron deficiency causes hollow stem"],
  //   },
  //   cassava: {
  //     suitabilityByRegion: {
  //       highland: "fair",
  //       western: "excellent",
  //       coastal: "excellent",
  //       arid: "good",
  //     },
  //     fertilizer: "NPK 15:15:15",
  //     nutrients: { nitrogen: 80, phosphorus: 40, potassium: 100 },
  //     applicationInstructions:
  //       "Apply NPK at planting, additional potassium at 2 months for root development",
  //     season: "Long Rains",
  //     soilInterpretation:
  //       "Sandy loam soils with good drainage. Tolerates low fertility. pH 5.5-7.0.",
  //     warnings: ["Drought tolerant", "High potassium for tuber quality"],
  //   },
  //   mango: {
  //     suitabilityByRegion: {
  //       highland: "poor",
  //       western: "good",
  //       coastal: "excellent",
  //       arid: "fair",
  //     },
  //     fertilizer: "NPK 12:12:17 + Zinc",
  //     nutrients: { nitrogen: 100, phosphorus: 50, potassium: 150 },
  //     applicationInstructions:
  //       "Annual application before flowering. Zinc spray during vegetative growth.",
  //     season: "Flowering: Sept-Nov",
  //     soilInterpretation:
  //       "Deep, well-drained soils with pH 5.5-7.5. Good drainage essential.",
  //     warnings: ["Requires pruning", "Fruit fly management critical"],
  //   },
  //   banana: {
  //     suitabilityByRegion: {
  //       highland: "good",
  //       western: "excellent",
  //       coastal: "excellent",
  //       arid: "poor",
  //     },
  //     fertilizer: "NPK 17:17:17 + Urea",
  //     nutrients: { nitrogen: 300, phosphorus: 50, potassium: 400 },
  //     applicationInstructions:
  //       "Monthly application around the mat. Heavy potassium for bunch development.",
  //     season: "Year-round",
  //     soilInterpretation:
  //       "Deep, well-drained loamy soils with high organic matter. pH 6.0-7.5.",
  //     warnings: ["Very high potassium demand", "Mulching essential"],
  //   },
  // };

  // Default recommendation for crops not specifically defined
  // const defaultRec = {
  //   suitabilityByRegion: {
  //     highland: "good",
  //     western: "good",
  //     coastal: "fair",
  //     arid: "fair",
  //   } as Record<string, "excellent" | "good" | "fair" | "poor">,
  //   fertilizer: "NPK 17:17:17",
  //   nutrients: { nitrogen: 80, phosphorus: 60, potassium: 60 },
  //   applicationInstructions: "Apply at planting and as top-dress at 4-6 weeks",
  //   season: "Long Rains",
  //   soilInterpretation:
  //     "General soil requirements. Conduct specific soil test for optimal results.",
  //   warnings: ["Consult local agronomist for specific guidance"],
  // };

  // // const rec = cropRecommendations[cropId] || defaultRec;
  // const rec = cropRecommendations[cropId] || defaultRec;

  let region = "western";
  if (isArid) region = "arid";
  else if (isHighland) region = "highland";
  else if (isCoastal) region = "coastal";
  else if (isWestern) region = "western";

  // const suitabilityScore = rec.suitabilityByRegion[region] || "fair";

  const suitabilityTexts: Record<string, string> = {
    excellent: "Excellent match for this region - optimal growing conditions",
    good: "Good suitability - will perform well with proper management",
    fair: "Possible with extra care and inputs",
    poor: "Not recommended for this area - consider alternatives",
  };

  // return {
  //   cropId,
  //   cropName: crop.name,
  //   cropIcon: crop.icon || "",
  //   cropImage: crop.image || "",
  //   suitabilityScore,
  //   suitabilityText: suitabilityTexts[suitabilityScore],
  //   fertilizer: rec.fertilizer,
  //   nutrients: rec.nutrients,
  //   applicationInstructions: rec.applicationInstructions,
  //   season: rec.season,
  //   soilInterpretation: rec.soilInterpretation,
  //   warnings: rec.warnings,
  // };
};

const getSuitabilityColor = (score: string) => {
  switch (score) {
    case "excellent":
      return "bg-emerald-500 text-white";
    case "good":
      return "bg-green-700 text-primary-foreground";
    case "fair":
      return "bg-amber-500 text-white";
    case "poor":
      return "bg-destructive text-destructive-foreground";
    default:
      return "bg-muted text-muted-foreground";
  }
};

const getSuitabilityIcon = (score: string) => {
  switch (score) {
    case "excellent":
      return <CheckCircle className="w-4 h-4" />;
    case "good":
      return <CheckCircle className="w-4 h-4" />;
    case "fair":
      return <AlertTriangle className="w-4 h-4" />;
    case "poor":
      return <AlertTriangle className="w-4 h-4" />;
    default:
      return <Clock className="w-4 h-4" />;
  }
};

const getSuitabilityBorderColor = (score: string) => {
  switch (score) {
    case "excellent":
      return "border-emerald-500";
    case "good":
      return "border-primary";
    case "fair":
      return "border-amber-500";
    case "poor":
      return "border-destructive";
    default:
      return "border-muted";
  }
};

const CropRecommendationCard = ({
  location,
  selectedCrops,
  //added for API integration
  // wardId,
  // soilTestId,
}: CropRecommendationCardProps) => {
  const [activeCropId, setActiveCropId] = useState<string | null>(null);

  const { data: apiAllCrops, isLoading: allCropsLoading } = useAllCrops();

  // Get all crops (API or fallback to empty list)
  const crops =
    apiAllCrops?.map((c) => ({
      id: c.id,
      name: c.name,
      icon: c.icon,
      image: c.image,
      category: c.category_id,
    })) || [];

  const wardId = location?.ward_id;
  // console.log("CropRecommendationCard:: Received location:", location);
  // console.log("WARD ID PASSED TO API:", wardId);
  // console.log("QUERY INPUTS", {
  //   wardId: location?.ward_id,
  //   selectedCrops,
  // });

  // 1. Fetch API Data
  const { data: apiRecommendations } = useBulkRecommendations(wardId, selectedCrops);

  const recommendations = apiRecommendations ?? []; // guards .map() against `undefined`
  // console.log("CropRecommendationCard:: API Recommendations:", recommendations);

  // 2. Transform API data to UI format
  const mappedRecommendations = useMemo(() => {
    return recommendations.map((rec) => {
      // console.log("Mapping API rec:", rec);
      // Find local metadata (icon/image) for the crop
      // const localCropMetadata = crops.find((c) => c.id === rec.crop.id);

      // from the local MOCK DATA in KenyaLocations.ts file, same structure as my now usable API data below
      // const localCropMetadata = crops.find((c) => c.id === rec.crop.id);

      // FROM MY API: /api/crops/ - this returns list of crops with id, name, icon, image, category_id
      const apiCropMetadata = crops.find((c) => {
        // console.log("crop: ", c);
        // return c.id === rec.crop_id;
        return c.id === rec.crop.id;
      });
      console.log("apiCropMetadata: ", apiCropMetadata);

      const suitability = getSuitabilityLabel(rec.suitability_score);

      const suitabilityTexts: Record<string, string> = {
        excellent: "Excellent match - optimal growing conditions",
        good: "Good suitability - perform well with proper management",
        fair: "Possible with extra care and inputs",
        poor: "Not recommended for this area",
      };

      return {
        cropId: rec.crop.id,
        cropName: rec.crop.name,
        // cropId: rec.crop_id,
        // cropName: rec.crop_name,
        cropIcon: apiCropMetadata?.icon || "",
        cropImage: apiCropMetadata?.image || "",
        suitabilityScore: suitability,
        suitabilityText: rec.reasoning || suitabilityTexts[suitability],
        // fertilizer: rec.recommended_fertilizer,
        fertilizer: {
          name: rec.recommended_fertilizer?.name ?? "N/A",
          type: rec.recommended_fertilizer?.type ?? "",
        },
        // If API doesn't provide exact NPK, we use defaults or parse them
        nutrients: {
          nitrogen: rec.recommended_fertilizer?.nitrogen ?? 0,
          phosphorus: rec.recommended_fertilizer?.phosphorus ?? 0,
          potassium: rec.recommended_fertilizer?.potassium ?? 0,
        },
        applicationInstructions: `${rec.application_rate} - ${rec.application_timing}`,
        season: "Current Season",
        soilInterpretation: rec.environmental_notes || "Standard soil conditions apply.",
        warnings: rec.suitability_score < 50 ? ["Low suitability for current soil"] : [],
      };
    });
  }, [recommendations]);

  // 3. Handle Active Tab Logic
  useEffect(() => {
    if (mappedRecommendations.length > 0) {
      if (!activeCropId || !selectedCrops.includes(activeCropId)) {
        setActiveCropId(mappedRecommendations[0].cropId);
      }
    }
  }, [mappedRecommendations, activeCropId, selectedCrops]);

  const activeRecommendation =
    mappedRecommendations.find((r) => r.cropId === activeCropId) ||
    mappedRecommendations[0];

  // Set first crop as active when selection changes
  useEffect(() => {
    if (selectedCrops.length > 0) {
      if (!activeCropId || !selectedCrops.includes(activeCropId)) {
        setActiveCropId(selectedCrops[0]);
      }
    } else {
      setActiveCropId(null);
    }
  }, [selectedCrops, activeCropId]);

  if (!location || selectedCrops.length === 0) {
    return (
      <div className="bg-card rounded-xl p-8 card-elevated text-center">
        <div className="w-16 h-16 rounded-full bg-muted flex items-center justify-center mx-auto mb-4">
          <Beaker className="w-8 h-8 text-muted-foreground" />
        </div>
        <h3 className="text-xl font-semibold text-foreground mb-2">
          Fertilizer Recommendations
        </h3>
        <p className="text-muted-foreground max-w-sm mx-auto">
          Select a location and choose crops to see personalized recommendations.
        </p>
      </div>
    );
  }

  // Count suitability scores for summary
  // const counts = {
  //   excellent: recommendations.filter((r) => r.suitabilityScore === "excellent").length,
  //   good: recommendations.filter((r) => r.suitabilityScore === "good").length,
  //   fair: recommendations.filter((r) => r.suitabilityScore === "fair").length,
  //   poor: recommendations.filter((r) => r.suitabilityScore === "poor").length,
  // };
  // Summary counts
  const counts = {
    excellent: mappedRecommendations.filter((r) => r.suitabilityScore === "excellent")
      .length,
    good: mappedRecommendations.filter((r) => r.suitabilityScore === "good").length,
    fair: mappedRecommendations.filter((r) => r.suitabilityScore === "fair").length,
    poor: mappedRecommendations.filter((r) => r.suitabilityScore === "poor").length,
  };

  return (
    <div className="space-y-4">
      <div className="bg-card rounded-xl card-elevated overflow-hidden">
        {/* Header */}
        <div className="bg-green-700 p-5 text-primary-foreground">
          <div className="flex items-start justify-between">
            <div>
              <h2 className="text-xl font-bold flex items-center gap-2">
                <Beaker className="w-5 h-5" />
                Fertilizer Recommendations
              </h2>
              <p className="text-primary-foreground/80 mt-1 text-sm">
                Click on a crop tab below to view its specific recommendations
              </p>
            </div>
            <div className="text-right">
              <p className="text-2xl font-bold">{selectedCrops.length}</p>
              <p className="text-xs text-primary-foreground/80">Crops</p>
            </div>
          </div>
        </div>

        {/* Crop Tabs */}
        {selectedCrops.length > 1 && (
          <div className="border-b border-border bg-muted/30 p-3">
            <div className="flex flex-wrap gap-2">
              {recommendations.map((data) => {
                // console.log("recommendations: ", recommendations);
                // const isActive = data.cropId === activeCropId;
                // const isActive = data.crop_id === activeCropId;
                const isActive = data.crop.id === activeCropId;
                // const hasRec = data.recommendation !== null;
                const hasRec = data.application_timing !== null;
                return (
                  <button
                    // key={data.cropId}
                    key={data.crop.id}
                    // onClick={() => setActiveCropId(data.cropId)}
                    // onClick={() => setActiveCropId(data.crop_id)}
                    onClick={() => setActiveCropId(data.crop.id)}
                    className={cn(
                      "flex items-center gap-2 px-4 py-2 rounded-full text-sm font-medium transition-all duration-200",
                      isActive
                        ? hasRec
                          ? "bg-green-700 text-white shadow-md scale-105"
                          : "bg-muted-foreground text-white shadow-md scale-105"
                        : "bg-background border border-border hover:border-primary/50 hover:bg-muted text-foreground",
                    )}
                  >
                    {/* <span className="text-base">{data.cropIcon}</span> */}
                    {/* <span className="text-base">{data.crop_icon}</span> */}
                    <span>{data.crop.name}</span>
                    {!isActive && (
                      <span
                        className={cn(
                          "w-2 h-2 rounded-full",
                          hasRec ? "bg-emerald-500" : "bg-muted-foreground",
                        )}
                      />
                    )}
                  </button>
                );
              })}
            </div>
          </div>
        )}

        {/* Active Crop Content */}
        {activeRecommendation && (
          <div className="animate-fade-in">
            {/* Crop Image Header */}
            <div className="relative">
              {activeRecommendation.cropImage && (
                <div className="relative h-48 overflow-hidden">
                  <img
                    src={activeRecommendation.cropImage}
                    alt={activeRecommendation.cropName}
                    className="w-full h-full object-cover"
                    onError={(e) => {
                      e.currentTarget.style.display = "none";
                    }}
                  />
                  <div className="absolute inset-0 bg-gradient-to-t from-black/60 via-transparent to-transparent" />
                  <div className="absolute bottom-4 left-4 right-4 flex items-end justify-between">
                    <div className="text-white">
                      <div className="flex items-center gap-2 mb-1">
                        <span className="text-2xl">{activeRecommendation.cropIcon}</span>
                        <h3 className="text-2xl font-bold">
                          {activeRecommendation.cropName}
                        </h3>
                      </div>
                    </div>
                    {/* {activeRecommendation.recommendation ? ( */}
                    {/* {activeRecommendation.fertilizer ? (
                      <Badge className="bg-emerald-500 text-white flex items-center gap-1.5 px-3 py-1.5">
                        <CheckCircle className="w-4 h-4" />
                        <span className="font-medium">Available</span>
                      </Badge>
                    ) : (
                      <Badge className="bg-muted-foreground text-white flex items-center gap-1.5 px-3 py-1.5">
                        <AlertCircle className="w-4 h-4" />
                        <span className="font-medium">Unavailable</span>
                      </Badge>
                    )} */}
                  </div>
                </div>
              )}

              {/* Fallback when no image */}
              {!activeRecommendation.cropImage && (
                <div className="border-l-4 m-4 rounded-lg bg-muted/30 p-5 border-primary">
                  <div className="flex items-center gap-3">
                    <div className="w-14 h-14 rounded-xl bg-background flex items-center justify-center text-3xl shadow-sm">
                      {activeRecommendation.cropIcon}
                    </div>
                    <div>
                      <h3 className="text-xl font-bold text-foreground">
                        {activeRecommendation.cropName}
                      </h3>
                    </div>
                  </div>
                </div>
              )}
            </div>

            {/* Recommendation Content OR Unavailable Message */}
            {activeRecommendation.applicationInstructions ? (
              <RecommendationContent
                recommendation={activeRecommendation}
                cropName={activeRecommendation.cropName}
                county={location.county}
              />
            ) : (
              <UnavailableMessage cropName={activeRecommendation.cropName} />
            )}
          </div>
        )}

        {/* Summary Bar */}
        {/* <div className="border-t border-border bg-muted/20 p-4">
          <div className="flex items-center justify-between text-sm">
            <span className="text-muted-foreground">Data Coverage:</span>
            <div className="flex gap-3">
              {availableCount > 0 && (
                <span className="flex items-center gap-1.5 text-emerald-600">
                  <span className="w-2 h-2 rounded-full bg-emerald-500" />
                  {availableCount} Available
                </span>
              )}
              {unavailableCount > 0 && (
                <span className="flex items-center gap-1.5 text-muted-foreground">
                  <span className="w-2 h-2 rounded-full bg-muted-foreground" />
                  {unavailableCount} Unavailable
                </span>
              )}
            </div>
          </div>
        </div> */}
      </div>
    </div>
  );
};

/** Renders full recommendation details from the JSON data */
const RecommendationContent = ({
  recommendation,
  cropName,
  county,
}: {
  recommendation: CropRecommendation;
  cropName: string;
  county: string;
}) => (
  console.log("recommendationContent:: recommendation", recommendation),
  (
    <div className="px-4 pt-4 pb-4 space-y-4">
      {/* Recommended Fertilizer */}
      <div className="bg-gradient-to-r from-emerald-50 to-green-50 border border-emerald-200 rounded-xl p-5">
        <div className="flex items-center gap-2 text-emerald-700 font-semibold mb-3">
          <Beaker className="w-5 h-5" />
          Recommended Fertilizer
        </div>
        <p className="text-2xl font-bold text-emerald-800 mb-1">
          {recommendation.fertilizer.name}
        </p>
        <p className="text-sm text-emerald-600">
          Optimized for {cropName} in {county}
        </p>
      </div>

      {/* Soil pH Range */}
      {/* <div className="bg-violet-50 border border-violet-200 rounded-xl p-4">
        <p className="text-sm font-medium text-violet-700 mb-1">Suitable Soil pH Range</p>
        <p className="text-2xl font-bold text-violet-800">
          {recommendation.min_pH} – {recommendation.max_pH}
        </p>
      </div> */}

      {/* Nutrient Requirements */}
      <div>
        <p className="text-sm font-medium text-foreground mb-3">
          Nutrient Requirements (kg/ha)
        </p>
        <div className="grid grid-cols-3 gap-3">
          <div className="bg-sky-50 border border-sky-200 rounded-xl p-4 text-center">
            <p className="text-xs text-sky-600 mb-1 font-medium">Nitrogen (N)</p>
            <p className="text-2xl font-bold text-sky-700">
              {recommendation.nutrients.nitrogen}
            </p>
            <p className="text-xs text-sky-500">kg/ha</p>
          </div>
          <div className="bg-amber-50 border border-amber-200 rounded-xl p-4 text-center">
            <p className="text-xs text-amber-600 mb-1 font-medium">Phosphorus (P)</p>
            <p className="text-2xl font-bold text-amber-700">
              {recommendation.nutrients.phosphorus}
            </p>
            <p className="text-xs text-amber-500">kg/ha</p>
          </div>
          <div className="bg-violet-50 border border-violet-200 rounded-xl p-4 text-center">
            <p className="text-xs text-violet-600 mb-1 font-medium">Potassium (K)</p>
            <p className="text-2xl font-bold text-violet-700">
              {recommendation.nutrients.potassium}
            </p>
            <p className="text-xs text-violet-500">kg/ha</p>
          </div>
        </div>
      </div>

      {/* Application Instructions */}
      <div className="bg-green-50 border border-green-200 rounded-xl p-4">
        <div className="flex items-center gap-2 text-green-700 font-medium mb-2">
          <Droplets className="w-4 h-4" />
          Application Instructions
        </div>
        <p className="text-green-800 text-sm">{recommendation.applicationInstructions}</p>
      </div>
    </div>
  )
);

/** Shown when no recommendation data exists for the selected crop */
const UnavailableMessage = ({ cropName }: { cropName: string }) => (
  <div className="px-4 pt-6 pb-6 text-center">
    <div className="w-14 h-14 rounded-full bg-muted flex items-center justify-center mx-auto mb-4">
      <AlertCircle className="w-7 h-7 text-muted-foreground" />
    </div>
    <h4 className="text-lg font-semibold text-foreground mb-2">No Data Available</h4>
    <p className="text-muted-foreground max-w-md mx-auto text-sm">
      Fertilizer recommendation data for{" "}
      <span className="font-medium text-foreground">{cropName}</span> is currently
      unavailable. Please consult your local agricultural extension officer for guidance.
    </p>
  </div>
);

export default CropRecommendationCard;
