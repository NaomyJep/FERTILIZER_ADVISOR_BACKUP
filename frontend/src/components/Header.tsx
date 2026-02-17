import { MapPin, BarChart3, Sprout } from "lucide-react";

const Header = () => {
  return (
    <header className="w-full bg-card border-b border-border">
      <div className="container mx-auto px-4 py-4">
        <div className="flex items-center justify-between">
          {/* Logo and Title */}
          <div className="flex items-center gap-3">
            <div className="w-12 h-12 rounded-full flex items-center justify-center">
              {/* <Sprout className="w-6 h-6 text-primary-foreground" /> */}
              <img
                src="https://lims.kaopdata.co.ke/img/kalro.png"
                alt="KALRO Logo"
                width={60}
                height={60}
                className="absolute"
              />
            </div>
            <div>
              <h1 className="text-xl font-bold text-green-700">
                Kenya Fertilizer Recommender
              </h1>
              <p className="text-sm text-muted-foreground">
                AI-powered fertilizer recommendations based on climate data and soil
                analysis
              </p>
            </div>
          </div>

          {/* Stats */}
          {/* <div className="hidden md:flex items-center gap-8">
            <div className="stat-card">
              <div className="flex items-center gap-1.5 text-green-700">
                <MapPin className="w-4 h-4" />
                <span className="text-xs font-medium">Counties</span>
              </div>
              <span className="text-2xl font-bold text-foreground">47</span>
            </div>
            <div className="stat-card">
              <div className="flex items-center gap-1.5 text-accent">
                <BarChart3 className="w-4 h-4" />
                <span className="text-xs font-medium">Wards</span>
              </div>
              <span className="text-2xl font-bold text-foreground">1,450</span>
            </div>
            <div className="stat-card">
              <div className="flex items-center gap-1.5 text-success">
                <Sprout className="w-4 h-4" />
                <span className="text-xs font-medium">Crops</span>
              </div>
              <span className="text-2xl font-bold text-foreground">20+</span>
            </div>
          </div> */}
        </div>
      </div>
    </header>
  );
};

export default Header;
