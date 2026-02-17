import { useState, useMemo } from "react";
import {
  Calculator,
  TrendingUp,
  TrendingDown,
  DollarSign,
  Wheat,
  Truck,
  Droplets,
  Users,
  Sprout,
  CheckCircle,
  AlertCircle,
} from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Input } from "@/components/ui/input";
import { Label } from "@/components/ui/label";
import { Badge } from "@/components/ui/badge";
import { cn } from "@/lib/utils";

interface CostInputs {
  seedCost: number;
  fertilizerCost: number;
  laborCost: number;
  irrigationCost: number;
  transportCost: number;
}

interface BenefitInputs {
  yieldKg: number;
  marketPricePerKg: number;
}

const EconomicCalculator = () => {
  const [costs, setCosts] = useState<CostInputs>({
    seedCost: 0,
    fertilizerCost: 0,
    laborCost: 0,
    irrigationCost: 0,
    transportCost: 0,
  });

  const [benefits, setBenefits] = useState<BenefitInputs>({
    yieldKg: 0,
    marketPricePerKg: 0,
  });

  // Calculations
  const calculations = useMemo(() => {
    const totalCost =
      costs.seedCost +
      costs.fertilizerCost +
      costs.laborCost +
      costs.irrigationCost +
      costs.transportCost;
    const totalBenefit = benefits.yieldKg * benefits.marketPricePerKg;
    const netBenefit = totalBenefit - totalCost;
    const bcr = totalCost > 0 ? totalBenefit / totalCost : 0;
    const isViable = bcr > 1;

    return { totalCost, totalBenefit, netBenefit, bcr, isViable };
  }, [costs, benefits]);

  const updateCost = (field: keyof CostInputs, value: string) => {
    setCosts((prev) => ({ ...prev, [field]: parseFloat(value) || 0 }));
  };

  const updateBenefit = (field: keyof BenefitInputs, value: string) => {
    setBenefits((prev) => ({ ...prev, [field]: parseFloat(value) || 0 }));
  };

  const hasInputs = calculations.totalCost > 0 || calculations.totalBenefit > 0;

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Calculator Header */}
      <div className="bg-green-700 rounded-xl p-6 text-white">
        <div className="flex items-start justify-between flex-wrap gap-4">
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-xl bg-white/20 flex items-center justify-center">
              <Calculator className="w-6 h-6" />
            </div>
            <div>
              <h2 className="text-xl font-bold">Cost-Benefit Calculator</h2>
              <p className="text-white/80 mt-1">
                Analyze the economic viability of your farming operation
              </p>
            </div>
          </div>
          {hasInputs && (
            <Badge
              className={cn(
                "text-sm px-3 py-1.5",
                calculations.isViable
                  ? "bg-white/20 text-white"
                  : "bg-red-500/80 text-white",
              )}
            >
              {calculations.isViable ? (
                <>
                  <CheckCircle className="w-4 h-4 mr-1" /> Economically Viable
                </>
              ) : (
                <>
                  <AlertCircle className="w-4 h-4 mr-1" /> Not Economically Viable
                </>
              )}
            </Badge>
          )}
        </div>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Cost Inputs Section */}
        <Card className="card-elevated">
          <CardHeader className="pb-4">
            <CardTitle className="flex items-center gap-2 text-lg text-destructive">
              <TrendingDown className="w-5 h-5" />
              Cost Inputs (KES / acre)
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <Sprout className="w-4 h-4 text-muted-foreground" />
                Seed Cost
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={costs.seedCost || ""}
                onChange={(e) => updateCost("seedCost", e.target.value)}
                className="h-11"
              />
            </div>

            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <DollarSign className="w-4 h-4 text-muted-foreground" />
                Recommended Fertilizer Cost
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={costs.fertilizerCost || ""}
                onChange={(e) => updateCost("fertilizerCost", e.target.value)}
                className="h-11"
              />
            </div>

            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <Users className="w-4 h-4 text-muted-foreground" />
                Labor Cost
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={costs.laborCost || ""}
                onChange={(e) => updateCost("laborCost", e.target.value)}
                className="h-11"
              />
            </div>

            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <Droplets className="w-4 h-4 text-muted-foreground" />
                Irrigation Cost
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={costs.irrigationCost || ""}
                onChange={(e) => updateCost("irrigationCost", e.target.value)}
                className="h-11"
              />
            </div>

            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <Truck className="w-4 h-4 text-muted-foreground" />
                Transport Cost
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={costs.transportCost || ""}
                onChange={(e) => updateCost("transportCost", e.target.value)}
                className="h-11"
              />
            </div>

            {/* Total Cost Display */}
            <div className="pt-4 border-t border-border">
              <div className="flex justify-between items-center">
                <span className="font-medium">Total Cost</span>
                <span className="text-xl font-bold text-destructive">
                  KES {calculations.totalCost.toLocaleString()}
                </span>
              </div>
            </div>
          </CardContent>
        </Card>

        {/* Benefit Inputs Section */}
        <Card className="card-elevated">
          <CardHeader className="pb-4">
            <CardTitle className="flex items-center gap-2 text-lg text-green-700">
              <TrendingUp className="w-5 h-5" />
              Benefit Inputs
            </CardTitle>
          </CardHeader>
          <CardContent className="space-y-4">
            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <Wheat className="w-4 h-4 text-muted-foreground" />
                Expected Yield (Kg / acre)
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={benefits.yieldKg || ""}
                onChange={(e) => updateBenefit("yieldKg", e.target.value)}
                className="h-11"
              />
            </div>

            <div className="space-y-2">
              <Label className="flex items-center gap-2 text-sm">
                <DollarSign className="w-4 h-4 text-muted-foreground" />
                Market Price (KES / Kg)
              </Label>
              <Input
                type="number"
                placeholder="0"
                value={benefits.marketPricePerKg || ""}
                onChange={(e) => updateBenefit("marketPricePerKg", e.target.value)}
                className="h-11"
              />
            </div>

            {/* Total Benefit Display */}
            <div className="pt-4 border-t border-border">
              <div className="flex justify-between items-center">
                <span className="font-medium">Total Benefit (Yield × Price)</span>
                <span className="text-xl font-bold text-green-700">
                  KES {calculations.totalBenefit.toLocaleString()}
                </span>
              </div>
            </div>
          </CardContent>
        </Card>
      </div>

      {/* Economic Analysis Results */}
      <Card
        className={cn(
          "card-elevated border-2",
          hasInputs
            ? calculations.isViable
              ? "border-primary/30 bg-green-700/5"
              : "border-destructive/30 bg-destructive/5"
            : "border-border",
        )}
      >
        <CardHeader className="pb-4">
          <CardTitle className="flex items-center gap-2 text-lg">
            <Calculator className="w-5 h-5 text-green-700" />
            Economic Analysis
          </CardTitle>
        </CardHeader>
        <CardContent>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            {/* Net Benefit */}
            <div className="text-center p-4 rounded-xl bg-background">
              <p className="text-sm text-muted-foreground mb-1">Net Benefit</p>
              <p
                className={cn(
                  "text-2xl font-bold",
                  calculations.netBenefit >= 0 ? "text-green-700" : "text-destructive",
                )}
              >
                KES {calculations.netBenefit.toLocaleString()}
              </p>
              <p className="text-xs text-muted-foreground mt-1">per acre</p>
            </div>

            {/* BCR */}
            <div className="text-center p-4 rounded-xl bg-background">
              <p className="text-sm text-muted-foreground mb-1">
                Benefit-Cost Ratio (BCR)
              </p>
              <p
                className={cn(
                  "text-2xl font-bold",
                  calculations.bcr > 1 ? "text-green-700" : "text-destructive",
                )}
              >
                {calculations.bcr.toFixed(2)}
              </p>
              <p className="text-xs text-muted-foreground mt-1">
                {calculations.bcr > 1 ? "Returns exceed costs" : "Costs exceed returns"}
              </p>
            </div>

            {/* Viability Status */}
            <div
              className={cn(
                "text-center p-4 rounded-xl",
                hasInputs
                  ? calculations.isViable
                    ? "bg-green-700/10"
                    : "bg-destructive/10"
                  : "bg-muted/50",
              )}
            >
              <p className="text-sm text-muted-foreground mb-1">Economic Viability</p>
              <div
                className={cn(
                  "flex items-center justify-center gap-2 text-xl font-bold",
                  hasInputs
                    ? calculations.isViable
                      ? "text-green-700"
                      : "text-destructive"
                    : "text-muted-foreground",
                )}
              >
                {hasInputs ? (
                  calculations.isViable ? (
                    <>
                      <CheckCircle className="w-6 h-6" /> Viable
                    </>
                  ) : (
                    <>
                      <AlertCircle className="w-6 h-6" /> Not Viable
                    </>
                  )
                ) : (
                  "Enter data"
                )}
              </div>
              <p className="text-xs text-muted-foreground mt-1">
                {hasInputs
                  ? calculations.isViable
                    ? "BCR > 1"
                    : "BCR ≤ 1"
                  : "BCR threshold: > 1"}
              </p>
            </div>
          </div>

          {/* Interpretation */}
          {hasInputs && (
            <div
              className={cn(
                "mt-6 p-4 rounded-xl",
                calculations.isViable
                  ? "bg-green-700/5 border border-primary/20"
                  : "bg-destructive/5 border border-destructive/20",
              )}
            >
              <p
                className={cn(
                  "text-sm font-medium",
                  calculations.isViable ? "text-green-700" : "text-destructive",
                )}
              >
                {calculations.isViable ? (
                  <>
                    ✓ This farming operation is economically viable. For every KES 1
                    spent, you can expect to earn KES {calculations.bcr.toFixed(2)} in
                    return.
                  </>
                ) : (
                  <>
                    ✗ This farming operation is not economically viable at current input
                    costs and expected prices. Consider reducing costs or finding better
                    market prices.
                  </>
                )}
              </p>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  );
};

export default EconomicCalculator;
