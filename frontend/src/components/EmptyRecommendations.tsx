import { Leaf, Clock } from "lucide-react";

const EmptyRecommendations = () => {
  return (
    <div className="bg-card rounded-xl p-8 card-elevated h-full flex flex-col items-center justify-center text-center">
      <div className="w-16 h-16 rounded-full bg-muted flex items-center justify-center mb-4">
        <Leaf className="w-8 h-8 text-muted-foreground" />
      </div>
      <h3 className="text-xl font-semibold text-foreground mb-2">
        Fertilizer Recommendations
      </h3>
      <p className="text-muted-foreground max-w-sm mb-6">
        Complete the setup wizard to receive personalized fertilizer recommendations based
        on your location, crops, and soil test results.
      </p>

      <div className="bg-success-light rounded-xl p-6 w-full max-w-sm">
        <div className="flex items-center gap-2 text-green-700 font-medium mb-3">
          <Clock className="w-4 h-4" />
          Complete These Steps
        </div>
        <ol className="text-sm text-green-700 space-y-2 text-left">
          <li className="flex items-center gap-2">
            <span className="w-5 h-5 rounded-full bg-green-700/20 flex items-center justify-center text-xs">
              1
            </span>
            Select your location
          </li>
          <li className="flex items-center gap-2">
            <span className="w-5 h-5 rounded-full bg-green-700/20 flex items-center justify-center text-xs">
              2
            </span>
            Choose your crops
          </li>
          <li className="flex items-center gap-2">
            <span className="w-5 h-5 rounded-full bg-green-700/20 flex items-center justify-center text-xs">
              3
            </span>
            Add soil test results
          </li>
        </ol>
      </div>
    </div>
  );
};

export default EmptyRecommendations;
