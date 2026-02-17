import {
  Sprout,
  Clock,
  Leaf,
  DollarSign,
  TrendingUp,
  AlertCircle,
  CheckCircle,
  Zap,
  Droplets,
  Calendar,
  Target,
  Info,
  ChevronRight,
} from "lucide-react";
import { Location, SoilTest, FertilizerRecommendation } from "@/types";
import { crops } from "@/data/kenyaLocations";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";

interface RecommendationsPanelProps {
  location: Location | null;
  selectedCrops: string[];
  soilTest: SoilTest | null;
}

// Detailed recommendation generation based on soil and location
const generateDetailedRecommendations = (
  location: Location | null,
  selectedCrops: string[],
  soilTest: SoilTest | null,
): FertilizerRecommendation[] => {
  if (!location || selectedCrops.length === 0) return [];

  return selectedCrops.map((cropId) => {
    const crop = crops.find((c) => c.id === cropId);
    const cropName = crop?.name || cropId;

    // Adjust recommendations based on soil pH if available
    const phAdjustment = soilTest?.basicProperties.ph
      ? soilTest.basicProperties.ph < 5.5
        ? "Add lime to correct acidity. "
        : soilTest.basicProperties.ph > 7.5
          ? "Consider sulfur to reduce alkalinity. "
          : ""
      : "";

    // Calculate nitrogen needs based on soil test
    const nDeficit = soilTest?.majorNutrients.nitrogen
      ? soilTest.majorNutrients.nitrogen < 20
        ? "high"
        : soilTest.majorNutrients.nitrogen < 40
          ? "moderate"
          : "low"
      : "moderate";

    const baseRecommendations: Record<string, Partial<FertilizerRecommendation>> = {
      maize: {
        fertilizerType: "DAP 18:46:0 + CAN 26% N",
        applicationRate: "125 kg/ha DAP at planting, 150 kg/ha CAN top-dress",
        applicationTiming: "DAP at planting, CAN at knee-height (4-6 WAP)",
        alternatives: ["NPK 23:23:0", "Urea 46% N", "Mavuno Planting"],
        estimatedCost: 12500,
        expectedYieldIncrease: "30-45%",
        roi: "2.8:1",
      },
      beans: {
        fertilizerType: "DAP 18:46:0 + Foliar Feed",
        applicationRate: "100 kg/ha DAP at planting",
        applicationTiming: "Basal at planting, foliar at flowering",
        alternatives: ["TSP", "Sympal", "NPK 10:26:10"],
        estimatedCost: 6500,
        expectedYieldIncrease: "25-35%",
        roi: "2.5:1",
      },
      tea: {
        fertilizerType: "NPK 26:5:5 (Tea Fertilizer)",
        applicationRate: "200 kg/ha per application, 4x yearly",
        applicationTiming: "Quarterly applications after pruning",
        alternatives: ["NPKS 25:5:5:5", "CAN for nitrogen boost"],
        estimatedCost: 45000,
        expectedYieldIncrease: "20-30%",
        roi: "3.5:1",
      },
      coffee: {
        fertilizerType: "NPK 17:17:17 + Zinc Sulphate",
        applicationRate: "300g per tree, twice yearly",
        applicationTiming: "March (before long rains) and September",
        alternatives: ["Coffee Fertilizer Blend", "CAN + SSP"],
        estimatedCost: 28000,
        expectedYieldIncrease: "25-40%",
        roi: "3.0:1",
      },
    };

    const baseRec = baseRecommendations[cropId] || {
      fertilizerType: "NPK 17:17:17 Compound",
      applicationRate: "200 kg/ha at planting, 100 kg/ha top-dress",
      applicationTiming: "Split application at planting and 4 weeks after",
      alternatives: ["DAP + CAN", "Mavuno Basal", "Organic compost"],
      estimatedCost: 8500,
      expectedYieldIncrease: "20-30%",
      roi: "2.0:1",
    };

    return {
      id: cropId,
      cropName,
      ...baseRec,
      environmentalNotes: `${phAdjustment}Nitrogen demand is ${nDeficit}. Apply during cool hours to minimize volatilization.`,
    } as FertilizerRecommendation;
  });
};

const RecommendationsPanel = ({
  location,
  selectedCrops,
  soilTest,
}: RecommendationsPanelProps) => {
  const hasData = location && selectedCrops.length > 0;
  const recommendations = generateDetailedRecommendations(
    location,
    selectedCrops,
    soilTest,
  );

  if (!hasData) {
    return (
      <div className="bg-card rounded-xl p-8 card-elevated h-full flex flex-col items-center justify-center text-center">
        <div className="w-20 h-20 rounded-full bg-gradient-to-br from-primary/20 to-primary/5 flex items-center justify-center mb-6">
          <Sprout className="w-10 h-10 text-green-700" />
        </div>
        <h3 className="text-2xl font-bold text-foreground mb-3">
          Fertilizer Recommendations
        </h3>
        <p className="text-muted-foreground max-w-md mb-8">
          Get personalized fertilizer recommendations based on your location, selected
          crops, and soil test results.
        </p>

        <div className="w-full max-w-md space-y-4">
          <div className="flex items-center gap-4 p-4 rounded-xl bg-muted/50 text-left">
            <div className="w-10 h-10 rounded-full bg-green-700/20 flex items-center justify-center shrink-0">
              <Target className="w-5 h-5 text-green-700" />
            </div>
            <div>
              <p className="font-medium text-foreground">Step 1: Set Location</p>
              <p className="text-sm text-muted-foreground">Select your county and ward</p>
            </div>
            <ChevronRight className="w-5 h-5 text-muted-foreground ml-auto" />
          </div>

          <div className="flex items-center gap-4 p-4 rounded-xl bg-muted/50 text-left">
            <div className="w-10 h-10 rounded-full bg-green-700/20 flex items-center justify-center shrink-0">
              <Leaf className="w-5 h-5 text-green-700" />
            </div>
            <div>
              <p className="font-medium text-foreground">Step 2: Choose Crops</p>
              <p className="text-sm text-muted-foreground">
                Pick the crops you want to grow
              </p>
            </div>
            <ChevronRight className="w-5 h-5 text-muted-foreground ml-auto" />
          </div>

          <div className="flex items-center gap-4 p-4 rounded-xl bg-muted/50 text-left">
            <div className="w-10 h-10 rounded-full bg-green-700/20 flex items-center justify-center shrink-0">
              <Zap classbg-green-700xt-primary" />
            </div>
            <div>
              <p className="font-medium text-foreground">Step 3: Get Recommendations</p>
              <p className="text-sm text-muted-foreground">
                Receive tailored fertilizer advice
              </p>
            </div>
            <ChevronRight className="w-5 h-5 text-muted-foreground ml-auto" />
          </div>
        </div>
      </div>
    );
  }

  // Calculate summary stats
  const totalCost = recommendations.reduce((sum, r) => sum + r.estimatedCost, 0);
  const avgROI =
    recommendations.length > 0
      ? (
          recommendations.reduce(
            (sum, r) => sum + parseFloat(r.roi.replace(":1", "")),
            0,
          ) / recommendations.length
        ).toFixed(1)
      : 0;

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Summary Header */}
      <div className="bg-card rounded-xl card-elevated overflow-hidden">
        <div className="bg-green-700 p-6 text-primary-foreground">
          <div className="flex items-start justify-between">
            <div>
              <h2 className="text-xl font-bold flex items-center gap-2">
                <Leaf className="w-5 h-5" />
                Fertilizer Recommendations
              </h2>
              <p className="text-primary-foreground/80 mt-1">
                Based on {location.county}, {location.ward}
                {soilTest && ` • pH ${soilTest.basicProperties.ph}`}
              </p>
            </div>
            <Badge className="bg-white/20 text-white border-0 text-lg px-4 py-1">
              {selectedCrops.length} Crops
            </Badge>
          </div>
        </div>

        {/* Quick Stats */}
        <div className="p-6 grid grid-cols-3 gap-4">
          <div className="text-center p-4 rounded-xl bg-muted/50">
            <div className="flex items-center justify-center gap-2 mb-2">
              <DollarSign className="w-5 h-5 text-green-700" />
            </div>
            <p className="text-2xl font-bold text-foreground">
              KES {totalCost.toLocaleString()}
            </p>
            <p className="text-sm text-muted-foreground">Total Est. Cost</p>
          </div>
          <div className="text-center p-4 rounded-xl bg-muted/50">
            <div className="flex items-center justify-center gap-2 mb-2">
              <TrendingUp className="w-5 h-5 text-success" />
            </div>
            <p className="text-2xl font-bold text-foreground">{avgROI}:1</p>
            <p className="text-sm text-muted-foreground">Avg. ROI</p>
          </div>
          <div className="text-center p-4 rounded-xl bg-muted/50">
            <div className="flex items-center justify-center gap-2 mb-2">
              <CheckCircle className="w-5 h-5 text-emerald-500" />
            </div>
            <p className="text-2xl font-bold text-foreground">{recommendations.length}</p>
            <p className="text-sm text-muted-foreground">Recommendations</p>
          </div>
        </div>
      </div>

      {/* Recommendations List */}
      <div className="space-y-4">
        {recommendations.map((rec) => (
          <div
            key={rec.id}
            className="bg-card rounded-xl card-elevated overflow-hidden transition-all hover:shadow-lg"
          >
            {/* Crop Header */}
            <div className="bg-gradient-to-r from-emerald-500 to-teal-500 p-5 text-white">
              <div className="flex items-center justify-between">
                <div className="flex items-center gap-3">
                  <div className="w-12 h-12 rounded-full bg-white/20 flex items-center justify-center text-2xl">
                    {crops.find((c) => c.id === rec.id)?.icon || "🌱"}
                  </div>
                  <div>
                    <h3 className="text-xl font-bold">{rec.cropName}</h3>
                    <p className="text-white/80 text-sm">Personalized recommendation</p>
                  </div>
                </div>
                <Badge className="bg-white/20 text-white border-0">
                  <CheckCircle className="w-4 h-4 mr-1" />
                  Recommended
                </Badge>
              </div>
            </div>

            {/* Recommendation Content */}
            <div className="p-5 space-y-5">
              {/* Primary Fertilizer */}
              <div className="bg-green-700/5 rounded-xl p-4 border border-primary/10">
                <div className="flex items-center gap-2 text-green-700 mb-2">
                  <Zap className="w-5 h-5" />
                  <span className="font-semibold">Recommended Fertilizer</span>
                </div>
                <p className="text-xl font-bold text-foreground">{rec.fertilizerType}</p>
              </div>

              {/* Application Details */}
              <div className="grid md:grid-cols-2 gap-4">
                <div className="p-4 rounded-xl bg-muted/50">
                  <div className="flex items-center gap-2 text-muted-foreground mb-2">
                    <Droplets className="w-4 h-4" />
                    <span className="text-sm font-medium">Application Rate</span>
                  </div>
                  <p className="text-foreground">{rec.applicationRate}</p>
                </div>
                <div className="p-4 rounded-xl bg-muted/50">
                  <div className="flex items-center gap-2 text-muted-foreground mb-2">
                    <Calendar className="w-4 h-4" />
                    <span className="text-sm font-medium">Timing</span>
                  </div>
                  <p className="text-foreground">{rec.applicationTiming}</p>
                </div>
              </div>

              {/* Alternatives */}
              <div>
                <p className="text-sm text-muted-foreground mb-2">Alternative Options:</p>
                <div className="flex flex-wrap gap-2">
                  {rec.alternatives.map((alt, idx) => (
                    <Badge key={idx} variant="outline" className="bg-background">
                      {alt}
                    </Badge>
                  ))}
                </div>
              </div>

              {/* Economics */}
              <div className="grid grid-cols-3 gap-3 pt-3 border-t border-border">
                <div className="flex items-center gap-3 p-3 rounded-lg bg-amber-50 border border-amber-200">
                  <DollarSign className="w-5 h-5 text-amber-600" />
                  <div>
                    <p className="text-xs text-amber-700">Est. Cost</p>
                    <p className="font-bold text-amber-800">
                      KES {rec.estimatedCost.toLocaleString()}
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-3 p-3 rounded-lg bg-emerald-50 border border-emerald-200">
                  <TrendingUp className="w-5 h-5 text-emerald-600" />
                  <div>
                    <p className="text-xs text-emerald-700">Yield Increase</p>
                    <p className="font-bold text-emerald-800">
                      {rec.expectedYieldIncrease}
                    </p>
                  </div>
                </div>
                <div className="flex items-center gap-3 p-3 rounded-lg bg-blue-50 border border-blue-200">
                  <Target className="w-5 h-5 text-blue-600" />
                  <div>
                    <p className="text-xs text-blue-700">ROI</p>
                    <p className="font-bold text-blue-800">{rec.roi}</p>
                  </div>
                </div>
              </div>

              {/* Environmental Note */}
              <div className="flex items-start gap-3 p-4 bg-amber-50 rounded-xl border border-amber-200">
                <AlertCircle className="w-5 h-5 text-amber-600 shrink-0 mt-0.5" />
                <div>
                  <p className="font-medium text-amber-800 mb-1">Application Notes</p>
                  <p className="text-sm text-amber-700">{rec.environmentalNotes}</p>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Soil Test Notice */}
      {!soilTest && (
        <div className="bg-blue-50 border border-blue-200 rounded-xl p-4 flex items-start gap-3">
          <Info className="w-5 h-5 text-blue-600 shrink-0 mt-0.5" />
          <div>
            <p className="font-medium text-blue-800">Improve Your Recommendations</p>
            <p className="text-sm text-blue-700">
              Add your soil test results in the Soil Test tab to get more accurate,
              nutrient-specific fertilizer recommendations.
            </p>
          </div>
        </div>
      )}

      {soilTest && (
        <div className="bg-emerald-50 border border-emerald-200 rounded-xl p-4 flex items-start gap-3">
          <CheckCircle className="w-5 h-5 text-emerald-600 shrink-0 mt-0.5" />
          <div>
            <p className="font-medium text-emerald-800">Soil Data Applied</p>
            <p className="text-sm text-emerald-700">
              Recommendations are optimized for your soil: pH{" "}
              {soilTest.basicProperties.ph}, N: {soilTest.majorNutrients.nitrogen} ppm, P:{" "}
              {soilTest.majorNutrients.phosphorus} ppm, K:{" "}
              {soilTest.majorNutrients.potassium} ppm
            </p>
          </div>
        </div>
      )}
    </div>
  );
};

export default RecommendationsPanel;
