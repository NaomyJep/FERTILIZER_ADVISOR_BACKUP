import { useState, useEffect } from "react";
import {
  FlaskConical,
  Printer,
  Building2,
  Beaker,
  Droplets,
  CheckCircle,
  AlertCircle,
  ArrowRight,
} from "lucide-react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { SoilTest } from "@/types";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

interface SoilTestStepProps {
  soilTest: SoilTest | null;
  onSoilTestChange: (soilTest: SoilTest) => void;
  onNavigateToCentres?: () => void;
}

const SoilTestStep = ({
  soilTest,
  onSoilTestChange,
  onNavigateToCentres,
}: SoilTestStepProps) => {
  const [formData, setFormData] = useState<SoilTest>(
    soilTest || {
      testDate: new Date().toISOString().split("T")[0],
      laboratoryName: "",
      fieldName: "",
      basicProperties: {
        ph: 6.5,
        organicMatter: 2.5,
        electricalConductivity: 0.5,
        texture: "Loam",
      },
      majorNutrients: {
        nitrogen: 0,
        phosphorus: 0,
        potassium: 0,
      },
      micronutrients: {
        iron: 0,
        zinc: 0,
        manganese: 0,
        copper: 0,
        boron: 0,
      },
    },
  );

  // Validation state
  const [isValid, setIsValid] = useState(false);

  // Check validation whenever form data changes
  useEffect(() => {
    const requiredFieldsFilled =
      formData.basicProperties.ph >= 0 &&
      formData.basicProperties.ph <= 14 &&
      formData.majorNutrients.nitrogen >= 0 &&
      formData.majorNutrients.phosphorus >= 0 &&
      formData.majorNutrients.potassium >= 0;

    setIsValid(requiredFieldsFilled);
  }, [formData]);

  const updateFormData = (path: string, value: string | number) => {
    const keys = path.split(".");
    const newData = { ...formData };
    let current: Record<string, unknown> = newData;

    for (let i = 0; i < keys.length - 1; i++) {
      current = current[keys[i]] as Record<string, unknown>;
    }
    current[keys[keys.length - 1]] = value;

    setFormData(newData);
    onSoilTestChange(newData);
  };

  const handlePrint = () => {
    window.print();
  };

  // Completion indicators
  const basicComplete =
    formData.basicProperties.ph > 0 && formData.basicProperties.organicMatter > 0;
  const majorComplete =
    formData.majorNutrients.nitrogen > 0 ||
    formData.majorNutrients.phosphorus > 0 ||
    formData.majorNutrients.potassium > 0;
  const microComplete =
    formData.micronutrients.iron > 0 || formData.micronutrients.zinc > 0;

  const textureOptions = [
    "Sand",
    "Sandy Loam",
    "Loam",
    "Clay Loam",
    "Clay",
    "Silt",
    "Silt Loam",
  ];

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header Card */}
      <div className="bg-green-700 rounded-xl p-6 text-primary-foreground">
        <div className="flex items-start justify-between flex-wrap gap-4">
          <div>
            <h2 className="text-xl font-bold flex items-center gap-2">
              <FlaskConical className="w-5 h-5" />
              Soil Testing Results
            </h2>
            <p className="text-primary-foreground/80 mt-1">
              Enter your soil test results for personalized recommendations
            </p>
          </div>
          <div className="flex gap-2">
            <Button
              variant="secondary"
              size="sm"
              onClick={handlePrint}
              className="bg-green-700-foreground/20 text-primary-foreground hover:bg-green-700-foreground/30 border-0"
            >
              <Printer className="w-4 h-4 mr-1.5" />
              Print
            </Button>
            {onNavigateToCentres && (
              <Button
                variant="secondary"
                size="sm"
                onClick={onNavigateToCentres}
                className="bg-green-700-foreground/20 text-primary-foreground hover:bg-green-700-foreground/30 border-0"
              >
                <Building2 className="w-4 h-4 mr-1.5" />
                Find Centres
                <ArrowRight className="w-4 h-4 ml-1" />
              </Button>
            )}
          </div>
        </div>
      </div>

      {/* Validation Status */}
      <div
        className={cn(
          "rounded-xl p-4 flex items-center gap-3",
          isValid
            ? "bg-green-700/10 border border-primary/20"
            : "bg-amber-50 border border-amber-200",
        )}
      >
        {isValid ? (
          <>
            <CheckCircle className="w-5 h-5 text-green-700 flex-shrink-0" />
            <div>
              <p className="font-medium text-green-700">Soil data entered</p>
              <p className="text-sm text-primary/80">
                Your soil test data is ready for analysis
              </p>
            </div>
          </>
        ) : (
          <>
            <AlertCircle className="w-5 h-5 text-amber-600 flex-shrink-0" />
            <div>
              <p className="font-medium text-amber-700">Enter soil test values</p>
              <p className="text-sm text-amber-600">
                pH and major nutrients are needed for recommendations
              </p>
            </div>
          </>
        )}
      </div>

      {/* Basic Properties Section */}
      <div className="bg-card rounded-xl p-6 card-elevated space-y-5">
        <div className="flex items-center justify-between pb-3 border-b border-border">
          <div className="flex items-center gap-2">
            <Beaker className="w-5 h-5 text-green-700" />
            <h3 className="font-semibold text-foreground text-lg">
              Basic Soil Properties
            </h3>
          </div>
          {basicComplete && <CheckCircle className="w-5 h-5 text-green-700" />}
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-4 gap-5">
          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">
              Soil pH <span className="text-destructive">*</span>
            </label>
            <Input
              type="number"
              step="0.1"
              min="0"
              max="14"
              value={formData.basicProperties.ph}
              onChange={(e) =>
                updateFormData("basicProperties.ph", parseFloat(e.target.value) || 0)
              }
              className="h-11"
            />
            <p className="text-xs text-muted-foreground">Range: 0-14 (ideal: 6.0-7.0)</p>
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">
              Organic Matter (%)
            </label>
            <Input
              type="number"
              step="0.1"
              min="0"
              value={formData.basicProperties.organicMatter}
              onChange={(e) =>
                updateFormData(
                  "basicProperties.organicMatter",
                  parseFloat(e.target.value) || 0,
                )
              }
              className="h-11"
            />
            <p className="text-xs text-muted-foreground">Good: 2-4%</p>
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">E.C. (dS/m)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              value={formData.basicProperties.electricalConductivity}
              onChange={(e) =>
                updateFormData(
                  "basicProperties.electricalConductivity",
                  parseFloat(e.target.value) || 0,
                )
              }
              className="h-11"
            />
            <p className="text-xs text-muted-foreground">Electrical conductivity</p>
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Soil Texture</label>
            <Select
              value={formData.basicProperties.texture}
              onValueChange={(value) => updateFormData("basicProperties.texture", value)}
            >
              <SelectTrigger className="h-11 bg-background">
                <SelectValue placeholder="Select texture" />
              </SelectTrigger>
              <SelectContent className="bg-background border border-border z-50">
                {textureOptions.map((texture) => (
                  <SelectItem key={texture} value={texture}>
                    {texture}
                  </SelectItem>
                ))}
              </SelectContent>
            </Select>
            <p className="text-xs text-muted-foreground">Physical feel of soil</p>
          </div>
        </div>
      </div>

      {/* Major Nutrients Section */}
      <div className="bg-card rounded-xl p-6 card-elevated space-y-5">
        <div className="flex items-center justify-between pb-3 border-b border-border">
          <div className="flex items-center gap-2">
            <span className="text-lg font-bold text-green-700">N-P-K</span>
            <h3 className="font-semibold text-foreground text-lg">Major Nutrients</h3>
          </div>
          {majorComplete && <CheckCircle className="w-5 h-5 text-green-700" />}
        </div>

        <div className="grid grid-cols-1 sm:grid-cols-3 gap-5">
          <div className="bg-sky-50/50 rounded-xl p-4 space-y-3 border border-sky-100">
            <label className="flex items-center gap-2 text-sm font-medium text-sky-700">
              <div className="w-8 h-8 rounded-full bg-sky-100 flex items-center justify-center text-sky-600 font-bold text-sm">
                N
              </div>
              Nitrogen (ppm)
            </label>
            <Input
              type="number"
              step="1"
              min="0"
              placeholder="0"
              value={formData.majorNutrients.nitrogen || ""}
              onChange={(e) =>
                updateFormData("majorNutrients.nitrogen", parseFloat(e.target.value) || 0)
              }
              className="h-12 text-lg font-medium border-sky-200 focus:border-sky-400"
            />
            <p className="text-xs text-sky-600">Essential for leaf growth</p>
          </div>

          <div className="bg-amber-50/50 rounded-xl p-4 space-y-3 border border-amber-100">
            <label className="flex items-center gap-2 text-sm font-medium text-amber-700">
              <div className="w-8 h-8 rounded-full bg-amber-100 flex items-center justify-center text-amber-600 font-bold text-sm">
                P
              </div>
              Phosphorus (ppm)
            </label>
            <Input
              type="number"
              step="1"
              min="0"
              placeholder="0"
              value={formData.majorNutrients.phosphorus || ""}
              onChange={(e) =>
                updateFormData(
                  "majorNutrients.phosphorus",
                  parseFloat(e.target.value) || 0,
                )
              }
              className="h-12 text-lg font-medium border-amber-200 focus:border-amber-400"
            />
            <p className="text-xs text-amber-600">Critical for root development</p>
          </div>

          <div className="bg-violet-50/50 rounded-xl p-4 space-y-3 border border-violet-100">
            <label className="flex items-center gap-2 text-sm font-medium text-violet-700">
              <div className="w-8 h-8 rounded-full bg-violet-100 flex items-center justify-center text-violet-600 font-bold text-sm">
                K
              </div>
              Potassium (ppm)
            </label>
            <Input
              type="number"
              step="1"
              min="0"
              placeholder="0"
              value={formData.majorNutrients.potassium || ""}
              onChange={(e) =>
                updateFormData(
                  "majorNutrients.potassium",
                  parseFloat(e.target.value) || 0,
                )
              }
              className="h-12 text-lg font-medium border-violet-200 focus:border-violet-400"
            />
            <p className="text-xs text-violet-600">Improves disease resistance</p>
          </div>
        </div>
      </div>

      {/* Micronutrients Section */}
      <div className="bg-card rounded-xl p-6 card-elevated space-y-5">
        <div className="flex items-center justify-between pb-3 border-b border-border">
          <div className="flex items-center gap-2">
            <Droplets className="w-5 h-5 text-green-700" />
            <h3 className="font-semibold text-foreground text-lg">Micronutrients</h3>
            <span className="text-xs text-muted-foreground bg-muted px-2 py-0.5 rounded-full">
              Optional
            </span>
          </div>
          {microComplete && <CheckCircle className="w-5 h-5 text-green-700" />}
        </div>

        <div className="grid grid-cols-2 sm:grid-cols-3 lg:grid-cols-5 gap-4">
          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Iron (Fe)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              placeholder="ppm"
              value={formData.micronutrients.iron || ""}
              onChange={(e) =>
                updateFormData("micronutrients.iron", parseFloat(e.target.value) || 0)
              }
              className="h-10"
            />
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Zinc (Zn)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              placeholder="ppm"
              value={formData.micronutrients.zinc || ""}
              onChange={(e) =>
                updateFormData("micronutrients.zinc", parseFloat(e.target.value) || 0)
              }
              className="h-10"
            />
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Manganese (Mn)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              placeholder="ppm"
              value={formData.micronutrients.manganese || ""}
              onChange={(e) =>
                updateFormData(
                  "micronutrients.manganese",
                  parseFloat(e.target.value) || 0,
                )
              }
              className="h-10"
            />
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Copper (Cu)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              placeholder="ppm"
              value={formData.micronutrients.copper || ""}
              onChange={(e) =>
                updateFormData("micronutrients.copper", parseFloat(e.target.value) || 0)
              }
              className="h-10"
            />
          </div>

          <div className="space-y-2">
            <label className="text-sm font-medium text-foreground">Boron (B)</label>
            <Input
              type="number"
              step="0.1"
              min="0"
              placeholder="ppm"
              value={formData.micronutrients.boron || ""}
              onChange={(e) =>
                updateFormData("micronutrients.boron", parseFloat(e.target.value) || 0)
              }
              className="h-10"
            />
          </div>
        </div>
      </div>
    </div>
  );
};

export default SoilTestStep;
