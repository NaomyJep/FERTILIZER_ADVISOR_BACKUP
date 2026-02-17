// API-enabled Crops Step Component
import { useState } from "react";
import { Sprout, Check, ArrowLeft, Search, Loader2 } from "lucide-react";
import { Input } from "@/components/ui/input";
import { Button } from "@/components/ui/button";
import { cn } from "@/lib/utils";
import { Badge } from "@/components/ui/badge";
import { Alert, AlertDescription } from "@/components/ui/alert";
import { useCropCategories, useAllCrops, useCropsByCategory } from "@/hooks/useCrops";
// Fallback imports
import {
  crops as fallbackCrops,
  cropCategories as fallbackCategories,
  getCropsByCategory as getFallbackCropsByCategory,
  Crop,
} from "@/data/kenyaLocations";

interface CropsStepProps {
  selectedCrops: string[];
  onCropsChange: (crops: string[]) => void;
}

const CropsStep = ({ selectedCrops, onCropsChange }: CropsStepProps) => {
  const [activeCategory, setActiveCategory] = useState<string | null>(null);
  const [searchQuery, setSearchQuery] = useState("");

  // API Queries
  const {
    data: apiCategories,
    isLoading: categoriesLoading,
    error: categoriesError,
  } = useCropCategories();
  const { data: apiAllCrops, isLoading: allCropsLoading } = useAllCrops();
  const { data: apiCategorycrops, isLoading: categoryLoading } = useCropsByCategory(
    activeCategory || "",
  );

  // Determine if using fallback
  const useFallback = !!categoriesError;

  // Get categories (API or fallback)
  const categories = useFallback
    ? Object.values(fallbackCategories)
    : apiCategories || Object.values(fallbackCategories);

  // Get all crops (API or fallback)
  const allCrops = useFallback
    ? fallbackCrops
    : apiAllCrops?.map((c) => ({
        id: c.id,
        name: c.name,
        icon: c.icon,
        image: c.image,
        category: c.category_id,
      })) || fallbackCrops;

  // Get crops by category
  const getCropsByCategory = (categoryId: string): Crop[] => {
    if (useFallback) {
      return getFallbackCropsByCategory(categoryId);
    }
    if (activeCategory === categoryId && apiCategorycrops) {
      return apiCategorycrops.map((c) => ({
        id: c.id,
        name: c.name,
        icon: c.icon,
        image: c.image,
        category: c.category_id,
      }));
    }
    return allCrops.filter((crop) => crop.category === categoryId);
  };

  const toggleCrop = (cropId: string) => {
    if (selectedCrops.includes(cropId)) {
      onCropsChange(selectedCrops.filter((id) => id !== cropId));
    } else {
      onCropsChange([...selectedCrops, cropId]);
    }
  };

  const selectAllInCategory = (categoryId: string) => {
    const categoryCrops = getCropsByCategory(categoryId);
    const categoryIds = categoryCrops.map((c) => c.id);
    const newSelected = [...new Set([...selectedCrops, ...categoryIds])];
    onCropsChange(newSelected);
  };

  const clearAll = () => {
    onCropsChange([]);
  };

  // Get filtered crops based on search or category
  const getDisplayedCrops = (): Crop[] => {
    if (searchQuery) {
      return allCrops.filter((crop) =>
        crop.name.toLowerCase().includes(searchQuery.toLowerCase()),
      );
    }
    if (activeCategory) {
      return getCropsByCategory(activeCategory);
    }
    return [];
  };

  const displayedCrops = getDisplayedCrops();
  const showCropList = activeCategory !== null || searchQuery !== "";
  const isLoadingAny = categoriesLoading || allCropsLoading || categoryLoading;

  // Helper to get category data
  const getCategoryData = (categoryId: string) => {
    if (useFallback) {
      return fallbackCategories[categoryId as keyof typeof fallbackCategories];
    }
    const apiCat = categories.find((c: { id: string }) => c.id === categoryId);
    if (apiCat) {
      return {
        id: apiCat.id,
        label:
          (apiCat as { name?: string; label?: string }).name ||
          (apiCat as { label?: string }).label,
        description: (apiCat as { description?: string }).description || "",
        icon: (apiCat as { icon?: string }).icon || "🌱",
        color: (apiCat as { color?: string }).color || "from-green-500 to-emerald-500",
      };
    }
    return fallbackCategories[categoryId as keyof typeof fallbackCategories];
  };

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header Card */}
      <div className="bg-green-700 rounded-xl p-6 text-primary-foreground">
        <div className="flex items-start justify-between">
          <div>
            <h2 className="text-xl font-bold flex items-center gap-2">
              <Sprout className="w-5 h-5" />
              Select Your Crops
            </h2>
            <p className="text-primary-foreground/80 mt-1">
              {showCropList
                ? "Choose crops from this category"
                : "Choose a category to browse crops"}
            </p>
          </div>
          <div className="flex items-center gap-3">
            {isLoadingAny && <Loader2 className="w-5 h-5 animate-spin" />}
            <div className="text-right">
              <p className="text-3xl font-bold">{selectedCrops.length}</p>
              <p className="text-sm text-primary-foreground/80">Selected</p>
            </div>
          </div>
        </div>
      </div>

      {/* Search Bar */}
      <div className="relative">
        <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-muted-foreground" />
        <Input
          type="text"
          placeholder="Search crops by name..."
          value={searchQuery}
          onChange={(e) => {
            setSearchQuery(e.target.value);
            if (e.target.value) {
              setActiveCategory(null);
            }
          }}
          className="pl-10"
        />
      </div>

      {/* Back to Categories Button */}
      {showCropList && !searchQuery && (
        <Button
          variant="default"
          onClick={() => setActiveCategory(null)}
          className="flex items-center gap-2"
        >
          <ArrowLeft className="w-4 h-4" />
          Back to Categories
        </Button>
      )}

      {/* Category Grid - Show when no active category and no search */}
      {!showCropList && (
        <div className="grid grid-cols-2 sm:grid-cols-3 gap-3 sm:gap-4">
          {categories.map(
            (category: {
              id: string;
              label?: string;
              name?: string;
              icon?: string;
              color?: string;
            }) => {
              const categoryCrops = getCropsByCategory(category.id);
              const selectedInCategory = categoryCrops.filter((c) =>
                selectedCrops.includes(c.id),
              ).length;
              const hasSelection = selectedInCategory > 0;
              const catData = getCategoryData(category.id);

              return (
                <button
                  key={category.id}
                  onClick={() => setActiveCategory(category.id)}
                  className={cn(
                    "group relative flex flex-col items-center text-center p-4 sm:p-6 rounded-2xl transition-all duration-200",
                    "bg-card border-2 hover:shadow-lg active:scale-[0.98]",
                    hasSelection
                      ? "border-primary shadow-md"
                      : "border-border hover:border-primary/50",
                  )}
                >
                  {/* Selection indicator */}
                  {hasSelection && (
                    <div className="absolute -top-2 -right-2 w-6 h-6 rounded-full bg-green-700 text-primary-foreground text-xs font-bold flex items-center justify-center shadow-md">
                      {selectedInCategory}
                    </div>
                  )}

                  {/* Large Icon */}
                  <div
                    className={cn(
                      "w-16 h-16 sm:w-20 sm:h-20 rounded-2xl flex items-center justify-center mb-3 transition-transform group-hover:scale-110",
                      "bg-gradient-to-br shadow-inner",
                      catData?.color || "from-green-500 to-emerald-500",
                    )}
                  >
                    <span className="text-3xl sm:text-4xl filter drop-shadow-sm">
                      {catData?.icon || "🌱"}
                    </span>
                  </div>

                  {/* Category Name */}
                  <h3 className="font-bold text-sm sm:text-base text-foreground mb-1 leading-tight">
                    {catData?.label || category.name || category.id}
                  </h3>

                  {/* Crop Count */}
                  <p className="text-xs text-muted-foreground">
                    {categoryCrops.length} crops
                  </p>

                  {/* Tap indicator */}
                  <div className="mt-2 px-3 py-1 rounded-full bg-green-700/10 text-green-700 text-xs font-medium opacity-0 group-hover:opacity-100 transition-opacity">
                    Tap to view
                  </div>
                </button>
              );
            },
          )}
        </div>
      )}

      {/* Crop List - Show when category is active or searching */}
      {showCropList && (
        <div className="space-y-4">
          {/* Category Header */}
          {activeCategory && !searchQuery && (
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <span className="text-3xl">{getCategoryData(activeCategory)?.icon}</span>
                <div>
                  <h3 className="font-bold text-lg text-foreground">
                    {getCategoryData(activeCategory)?.label}
                  </h3>
                  <p className="text-sm text-muted-foreground">
                    {displayedCrops.length} crops in this category
                  </p>
                </div>
              </div>
              <Button
                variant="secondary"
                size="sm"
                onClick={() => selectAllInCategory(activeCategory)}
                className="text-green-700"
              >
                Select All
              </Button>
            </div>
          )}

          {/* Search Results Header */}
          {searchQuery && (
            <div className="flex items-center justify-between">
              <p className="text-muted-foreground">
                Found{" "}
                <span className="font-medium text-foreground">
                  {displayedCrops.length}
                </span>{" "}
                crops matching "{searchQuery}"
              </p>
              {searchQuery && (
                <Button variant="ghost" size="sm" onClick={() => setSearchQuery("")}>
                  Clear Search
                </Button>
              )}
            </div>
          )}

          {/* Loading State */}
          {categoryLoading && (
            <div className="flex items-center justify-center py-12">
              <Loader2 className="w-8 h-8 animate-spin text-green-700" />
            </div>
          )}

          {/* Crop Cards Grid */}
          {!categoryLoading && displayedCrops.length > 0 ? (
            <div className="grid grid-cols-2 sm:grid-cols-3 md:grid-cols-3 gap-4">
              {displayedCrops.map((crop) => {
                const isSelected = selectedCrops.includes(crop.id);
                return (
                  <button
                    key={crop.id}
                    onClick={() => toggleCrop(crop.id)}
                    className={cn(
                      "group relative overflow-hidden rounded-xl border-2 transition-all duration-200",
                      isSelected
                        ? "border-primary shadow-lg ring-2 ring-primary/20"
                        : "border-border hover:border-primary/50 hover:shadow-md",
                    )}
                  >
                    {/* Crop Image */}
                    <div className="aspect-[4/3] overflow-hidden bg-muted">
                      <img
                        src={crop.image}
                        alt={crop.name}
                        className={cn(
                          "w-full h-full object-cover transition-transform duration-300",
                          "group-hover:scale-110",
                          isSelected && "brightness-90",
                        )}
                        onError={(e) => {
                          e.currentTarget.style.display = "none";
                          e.currentTarget.nextElementSibling?.classList.remove("hidden");
                        }}
                      />
                      <div className="hidden w-full h-full flex items-center justify-center text-5xl bg-muted">
                        {crop.icon}
                      </div>
                    </div>

                    {/* Selected Indicator */}
                    {isSelected && (
                      <div className="absolute top-2 right-2 w-7 h-7 rounded-full bg-green-700 flex items-center justify-center shadow-md">
                        <Check className="w-4 h-4 text-primary-foreground" />
                      </div>
                    )}

                    {/* Crop Info */}
                    <div className={cn("p-3 bg-card", isSelected && "bg-green-700/5")}>
                      <div className="flex items-center gap-2">
                        <span className="text-lg">{crop.icon}</span>
                        <span
                          className={cn(
                            "font-medium text-sm",
                            isSelected ? "text-green-700" : "text-foreground",
                          )}
                        >
                          {crop.name}
                        </span>
                      </div>
                    </div>
                  </button>
                );
              })}
            </div>
          ) : (
            !categoryLoading && (
              <div className="text-center py-12 bg-muted/30 rounded-xl">
                <p className="text-muted-foreground">
                  No crops found matching "{searchQuery}"
                </p>
              </div>
            )
          )}
        </div>
      )}

      {/* Selected Crops Summary */}
      {selectedCrops.length > 0 && (
        <div className="bg-green-700/5 border border-primary/20 rounded-xl p-4">
          <div className="flex items-center justify-between mb-3">
            <div className="flex items-center gap-2">
              <Check className="w-5 h-5 text-green-700" />
              <span className="font-medium text-green-700">
                Selected Crops ({selectedCrops.length})
              </span>
            </div>
            <Button
              variant="ghost"
              size="sm"
              onClick={clearAll}
              className="text-muted-foreground hover:text-destructive"
            >
              Clear All
            </Button>
          </div>
          <div className="flex flex-wrap gap-2">
            {selectedCrops.map((cropId) => {
              const crop = allCrops.find((c) => c.id === cropId);
              return (
                <Badge
                  key={cropId}
                  variant="secondary"
                  className="bg-green-700/10 text-green-700 hover:bg-green-700/20 cursor-pointer px-3 py-1.5"
                  onClick={() => toggleCrop(cropId)}
                >
                  <span className="mr-1">{crop?.icon || "🌱"}</span>
                  {crop?.name || cropId}
                  <span className="ml-1.5 text-primary/60 hover:text-destructive">×</span>
                </Badge>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

export default CropsStep;
