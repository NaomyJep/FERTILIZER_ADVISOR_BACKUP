import { useState } from "react";
import Header from "@/components/Header";
import Footer from "@/components/Footer";
import LocationStep from "@/components/LocationStep";
import CropsStep from "@/components/CropsStep";
import SoilTestStep from "@/components/SoilTestStep";
import ClimateAnalysis from "@/components/ClimateAnalysis";
import CropRecommendationCard from "@/components/CropRecommendationCard";
import DistributionCentresStep from "@/components/DistributionCentresStep";
import SoilTestingCentres from "@/components/SoilTestingCentres";
import EconomicCalculator from "@/components/EconomicCalculator";
import FeedbackButton from "@/components/FeedbackButton";
import AIChatbot from "@/components/AIChatbot";
import { Button } from "@/components/ui/button";
import { MapPin, Sprout, FlaskConical, Warehouse, Building2 } from "lucide-react";
import { cn } from "@/lib/utils";
import { Location, SoilTest } from "@/types";

type TabType = "location" | "crops" | "soiltest" | "distributors" | "centres";

const Index = () => {
  const [activeTab, setActiveTab] = useState<TabType>("location");
  const [location, setLocation] = useState<Location | null>(null);
  const [selectedCrops, setSelectedCrops] = useState<string[]>([]);
  const [soilTest, setSoilTest] = useState<SoilTest | null>(null);

  const tabs = [
    {
      id: "location" as TabType,
      label: "Location",
      icon: MapPin,
      description: "Select your farm location",
    },
    {
      id: "crops" as TabType,
      label: "Crops",
      icon: Sprout,
      description: "Choose crops to grow",
    },
    {
      id: "soiltest" as TabType,
      label: "Soil Test",
      icon: FlaskConical,
      description: "Enter soil data",
    },
    {
      id: "distributors" as TabType,
      label: "Distributors",
      icon: Warehouse,
      description: "Fertilizer suppliers",
    },
    {
      id: "centres" as TabType,
      label: "Centres",
      icon: Building2,
      description: "Soil testing labs",
    },
  ];

  const handleLocationSelect = (loc: Location) => {
    setLocation(loc);
  };

  const handleCropsChange = (crops: string[]) => {
    setSelectedCrops(crops);
  };

  const handleSoilTestChange = (test: SoilTest) => {
    setSoilTest(test);
  };

  const navigateToCrops = () => {
    setActiveTab("crops");
  };

  const navigateToCentres = () => {
    setActiveTab("centres");
  };

  const renderTabContent = () => {
    switch (activeTab) {
      case "location":
        return (
          <div className="max-w-7xl mx-auto ">
            <div className="bg-card rounded-xl p-6 card-elevated">
              <LocationStep
                selectedLocation={location}
                onLocationSelect={handleLocationSelect}
                onNavigateToCrops={navigateToCrops}
              />
            </div>
          </div>
        );
      case "crops":
        return (
          <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
            <div className="lg:col-span-1 space-y-6">
              <div className="bg-card rounded-xl p-6 card-elevated">
                <CropsStep
                  selectedCrops={selectedCrops}
                  onCropsChange={handleCropsChange}
                />
              </div>
            </div>
            <div className="lg:col-span-2 space-y-6">
              {/* Recommendation Card First */}
              <CropRecommendationCard location={location} selectedCrops={selectedCrops} />
              {/* Economic Calculator */}
              <EconomicCalculator />
              {/* Climate Analysis */}
              <ClimateAnalysis location={location} />
            </div>
          </div>
        );
      case "soiltest":
        return (
          <div className="max-w-4xl mx-auto">
            <div className="bg-card rounded-xl p-6 card-elevated">
              <SoilTestStep
                soilTest={soilTest}
                onSoilTestChange={handleSoilTestChange}
                onNavigateToCentres={navigateToCentres}
              />
            </div>
          </div>
        );
      case "distributors":
        return (
          <div className="max-w-4xl mx-auto">
            <div className="bg-card rounded-xl p-6 card-elevated">
              <DistributionCentresStep
                location={location}
                selectedCrops={selectedCrops}
              />
            </div>
          </div>
        );
      case "centres":
        return (
          <div className="max-w-4xl mx-auto">
            <div className="bg-card rounded-xl p-6 card-elevated">
              <SoilTestingCentres location={location} />
            </div>
          </div>
        );
      default:
        return null;
    }
  };

  return (
    <div className="min-h-screen bg-background">
      <Header />

      <main className="container mx-auto px-4 py-6">
        {/* Navigation Tabs */}
        <div className="bg-card rounded-xl p-2 card-elevated mb-6">
          <div className="flex flex-wrap gap-2">
            {tabs.map((tab) => (
              <Button
                key={tab.id}
                variant={activeTab === tab.id ? "default" : "ghost"}
                className={cn(
                  "flex-1 min-w-[120px] h-auto py-3 flex flex-col items-center gap-1 transition-all",
                  activeTab === tab.id
                    ? "bg-green-700 text-primary-foreground shadow-md"
                    : "hover:bg-muted",
                )}
                onClick={() => setActiveTab(tab.id)}
              >
                <tab.icon className="w-5 h-5" />
                <span className="font-medium">{tab.label}</span>
                <span
                  className={cn(
                    "text-xs hidden sm:block",
                    activeTab === tab.id
                      ? "text-primary-foreground/80"
                      : "text-muted-foreground",
                  )}
                >
                  {tab.description}
                </span>
              </Button>
            ))}
          </div>
        </div>

        {/* Status Indicators - Only show when not on location tab */}
        {activeTab !== "location" && (
          <div className="flex flex-wrap gap-3 mb-6">
            <div
              className={cn(
                "px-4 py-2 rounded-full text-sm font-medium flex items-center gap-2",
                location
                  ? "bg-green-700/10 text-primary"
                  : "bg-muted text-muted-foreground",
              )}
            >
              <MapPin className="w-4 h-4" />
              {location ? `${location.ward}, ${location.county}` : "No location selected"}
            </div>
            <div
              className={cn(
                "px-4 py-2 rounded-full text-sm font-medium flex items-center gap-2",
                selectedCrops.length > 0
                  ? "bg-green-700/10 text-primary"
                  : "bg-muted text-muted-foreground",
              )}
            >
              <Sprout className="w-4 h-4" />
              {selectedCrops.length > 0
                ? `${selectedCrops.length} crops selected`
                : "No crops selected"}
            </div>
            <div
              className={cn(
                "px-4 py-2 rounded-full text-sm font-medium flex items-center gap-2",
                soilTest?.basicProperties?.ph
                  ? "bg-green-700/10 text-primary"
                  : "bg-muted text-muted-foreground",
              )}
            >
              <FlaskConical className="w-4 h-4" />
              {soilTest?.basicProperties?.ph ? "Soil test added" : "No soil test"}
            </div>
          </div>
        )}

        {/* Main Content */}
        {renderTabContent()}
      </main>

      <Footer />

      {/* Feedback Button - Bottom Left */}
      <FeedbackButton />

      {/* AI Chatbot - Bottom Right */}
      <AIChatbot />
    </div>
  );
};

export default Index;
