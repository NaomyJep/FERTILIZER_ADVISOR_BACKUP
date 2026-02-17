import { MapPin, Sprout, FlaskConical, Check } from "lucide-react";
import { cn } from "@/lib/utils";

interface Step {
  id: number;
  title: string;
  subtitle: string;
  icon: React.ReactNode;
}

interface StepIndicatorProps {
  currentStep: number;
  completedSteps: number[];
  onStepClick: (step: number) => void;
}

const steps: Step[] = [
  {
    id: 1,
    title: "Location",
    subtitle: "Select your location",
    icon: <MapPin className="w-5 h-5" />,
  },
  {
    id: 2,
    title: "Crops",
    subtitle: "Choose your crops",
    icon: <Sprout className="w-5 h-5" />,
  },
  {
    id: 3,
    title: "Soil Test",
    subtitle: "Add soil test results",
    icon: <FlaskConical className="w-5 h-5" />,
  },
];

const StepIndicator = ({
  currentStep,
  completedSteps,
  onStepClick,
}: StepIndicatorProps) => {
  return (
    <div className="w-full bg-card rounded-xl p-6 card-elevated">
      <div className="flex items-center justify-between">
        {steps.map((step, index) => {
          const isActive = currentStep === step.id;
          const isCompleted = completedSteps.includes(step.id);
          const isClickable = isCompleted || step.id <= currentStep;

          return (
            <div key={step.id} className="flex items-center flex-1">
              {/* Step Circle */}
              <button
                onClick={() => isClickable && onStepClick(step.id)}
                disabled={!isClickable}
                className={cn(
                  "flex items-center gap-3 transition-all duration-300",
                  isClickable && "cursor-pointer hover:opacity-80",
                  !isClickable && "cursor-not-allowed opacity-50",
                )}
              >
                <div
                  className={cn(
                    "w-12 h-12 rounded-full flex items-center justify-center transition-all duration-300",
                    isActive && "bg-green-700 text-primary-foreground shadow-lg",
                    isCompleted && !isActive && "bg-success text-primary-foreground",
                    !isActive && !isCompleted && "bg-muted text-muted-foreground",
                  )}
                >
                  {isCompleted && !isActive ? <Check className="w-5 h-5" /> : step.icon}
                </div>
                <div className="text-left">
                  <p
                    className={cn(
                      "font-semibold transition-colors",
                      isActive ? "text-green-700" : "text-foreground",
                    )}
                  >
                    {step.title}
                  </p>
                  <p className="text-sm text-muted-foreground">{step.subtitle}</p>
                </div>
              </button>

              {/* Connector Line */}
              {index < steps.length - 1 && (
                <div className="flex-1 mx-4">
                  <div
                    className={cn(
                      "step-connector",
                      completedSteps.includes(step.id) && "step-connector-active",
                    )}
                  />
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};

export default StepIndicator;
