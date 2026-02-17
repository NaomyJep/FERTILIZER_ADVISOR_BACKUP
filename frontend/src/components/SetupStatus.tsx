import { Check, Circle } from "lucide-react";
import { cn } from "@/lib/utils";
import { Location, SoilTest } from "@/types";

interface SetupStatusProps {
  location: Location | null;
  selectedCrops: string[];
  soilTest: SoilTest | null;
}

const SetupStatus = ({ location, selectedCrops, soilTest }: SetupStatusProps) => {
  const statusItems = [
    {
      label: "Location Selected",
      completed: !!location,
      detail: location ? `${location.ward}, ${location.county}` : null,
    },
    {
      label: `Crops Selected (${selectedCrops.length})`,
      completed: selectedCrops.length > 0,
      detail: selectedCrops.length > 0 ? `${selectedCrops.length} crops chosen` : null,
    },
    {
      label: "Soil Test Added",
      completed: !!soilTest && soilTest.laboratoryName !== "",
      detail: soilTest?.laboratoryName || null,
    },
  ];

  return (
    <div className="bg-card rounded-xl p-6 card-elevated">
      <h3 className="font-semibold text-foreground mb-4">Setup Status</h3>
      <div className="space-y-3">
        {statusItems.map((item, index) => (
          <div key={index} className="flex items-center gap-3">
            <div
              className={cn(
                "w-5 h-5 rounded-full flex items-center justify-center transition-colors",
                item.completed
                  ? "bg-success text-primary-foreground"
                  : "bg-muted text-muted-foreground"
              )}
            >
              {item.completed ? (
                <Check className="w-3 h-3" />
              ) : (
                <Circle className="w-3 h-3" />
              )}
            </div>
            <div>
              <p
                className={cn(
                  "text-sm font-medium",
                  item.completed ? "text-foreground" : "text-muted-foreground"
                )}
              >
                {item.label}
              </p>
              {item.detail && (
                <p className="text-xs text-muted-foreground">{item.detail}</p>
              )}
            </div>
          </div>
        ))}
      </div>
    </div>
  );
};

export default SetupStatus;
