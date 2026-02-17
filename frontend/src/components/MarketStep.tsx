import { useState } from "react";
import {
  Store,
  TrendingUp,
  MapPin,
  Phone,
  Clock,
  ChevronRight,
  Package,
  AlertCircle,
  CheckCircle,
  Info,
} from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { cn } from "@/lib/utils";
import { Location } from "@/types";
import { useMarkets, useFertilizerPrices } from "@/hooks/useMarkets";

interface MarketStepProps {
  location: Location | null;
}

// Mock data for fallback when API is unavailable
const mockMarkets = [
  {
    id: 1,
    name: "Nairobi Farmers Hub",
    market_type: "agro_dealer" as const,
    county_name: "Nairobi",
    sub_county_name: "Westlands",
    address: "Waiyaki Way, Westlands",
    contact_phone: "+254 700 123 456",
    operating_hours: "Mon-Sat: 8AM-6PM",
    distance_km: 5.2,
  },
  {
    id: 2,
    name: "Kenya Farmers Cooperative",
    market_type: "cooperative" as const,
    county_name: "Nairobi",
    sub_county_name: "Kasarani",
    address: "Thika Road, Kasarani",
    contact_phone: "+254 711 234 567",
    operating_hours: "Mon-Fri: 7AM-5PM",
    distance_km: 8.7,
  },
  {
    id: 3,
    name: "AgroVet Supplies Ltd",
    market_type: "stockist" as const,
    county_name: "Nairobi",
    sub_county_name: "Lang'ata",
    address: "Langata Road",
    contact_phone: "+254 722 345 678",
    operating_hours: "Mon-Sat: 7:30AM-6:30PM",
    distance_km: 12.3,
  },
];

const mockPrices = [
  {
    id: 1,
    market_id: 1,
    market_name: "Nairobi Farmers Hub",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    fertilizer_type: "compound",
    price_per_kg_kes: 85,
    price_per_50kg_kes: 4250,
    last_updated: "2026-01-28",
    availability_status: "available" as const,
    distance_km: 5.2,
  },
  {
    id: 2,
    market_id: 2,
    market_name: "Kenya Farmers Cooperative",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    fertilizer_type: "compound",
    price_per_kg_kes: 82,
    price_per_50kg_kes: 4100,
    last_updated: "2026-01-27",
    availability_status: "available" as const,
    distance_km: 8.7,
  },
  {
    id: 3,
    market_id: 3,
    market_name: "AgroVet Supplies Ltd",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    fertilizer_type: "compound",
    price_per_kg_kes: 88,
    price_per_50kg_kes: 4400,
    last_updated: "2026-01-26",
    availability_status: "limited_stock" as const,
    distance_km: 12.3,
  },
  {
    id: 4,
    market_id: 1,
    market_name: "Nairobi Farmers Hub",
    fertilizer_id: 2,
    fertilizer_name: "CAN (26-0-0)",
    fertilizer_type: "straight",
    price_per_kg_kes: 55,
    price_per_50kg_kes: 2750,
    last_updated: "2026-01-28",
    availability_status: "available" as const,
    distance_km: 5.2,
  },
  {
    id: 5,
    market_id: 2,
    market_name: "Kenya Farmers Cooperative",
    fertilizer_id: 2,
    fertilizer_name: "CAN (26-0-0)",
    fertilizer_type: "straight",
    price_per_kg_kes: 52,
    price_per_50kg_kes: 2600,
    last_updated: "2026-01-27",
    availability_status: "available" as const,
    distance_km: 8.7,
  },
  {
    id: 6,
    market_id: 1,
    market_name: "Nairobi Farmers Hub",
    fertilizer_id: 3,
    fertilizer_name: "NPK (17-17-17)",
    fertilizer_type: "compound",
    price_per_kg_kes: 78,
    price_per_50kg_kes: 3900,
    last_updated: "2026-01-28",
    availability_status: "available" as const,
    distance_km: 5.2,
  },
];

const getMarketTypeLabel = (type: string) => {
  const labels: Record<string, string> = {
    agro_dealer: "Agro Dealer",
    stockist: "Stockist",
    cooperative: "Cooperative",
    wholesale: "Wholesale",
    retail: "Retail",
  };
  return labels[type] || type;
};

const getAvailabilityBadge = (status: string) => {
  switch (status) {
    case "available":
      return (
        <Badge className="bg-green-700/10 text-green-700 border-primary/20">
          <CheckCircle className="w-3 h-3 mr-1" />
          In Stock
        </Badge>
      );
    case "limited_stock":
      return (
        <Badge className="bg-amber-100 text-amber-700 border-amber-200">
          <AlertCircle className="w-3 h-3 mr-1" />
          Limited
        </Badge>
      );
    case "out_of_stock":
      return (
        <Badge variant="destructive">
          <AlertCircle className="w-3 h-3 mr-1" />
          Out of Stock
        </Badge>
      );
    default:
      return null;
  }
};

const MarketStep = ({ location }: MarketStepProps) => {
  const [selectedMarket, setSelectedMarket] = useState<number | null>(null);

  // Fetch markets from API
  const { data: apiMarkets, isLoading: marketsLoading } = useMarkets(
    location
      ? {
          latitude: location.latitude,
          longitude: location.longitude,
        }
      : undefined,
  );

  // Fetch prices from API
  const { data: apiPrices, isLoading: pricesLoading } = useFertilizerPrices(
    location
      ? {
          latitude: location.latitude,
          longitude: location.longitude,
        }
      : {},
  );

  // Use API data or fallback to mock
  const markets = apiMarkets?.length ? apiMarkets : mockMarkets;
  const prices = apiPrices?.length ? apiPrices : mockPrices;

  // Group prices by fertilizer for comparison
  const pricesByFertilizer = prices.reduce(
    (acc, price) => {
      if (!acc[price.fertilizer_name]) {
        acc[price.fertilizer_name] = [];
      }
      acc[price.fertilizer_name].push(price);
      return acc;
    },
    {} as Record<string, typeof prices>,
  );

  const isLoading = marketsLoading || pricesLoading;

  if (!location) {
    return (
      <div className="space-y-6">
        <div className="bg-green-700 rounded-xl p-6 text-primary-foreground">
          <div className="flex items-start gap-3">
            <Store className="w-6 h-6 flex-shrink-0" />
            <div>
              <h2 className="text-xl font-bold">Market Intelligence</h2>
              <p className="text-primary-foreground/80 mt-1">
                Compare fertilizer prices and find nearby suppliers
              </p>
            </div>
          </div>
        </div>

        <div className="bg-muted/50 rounded-xl p-8 text-center">
          <MapPin className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
          <h3 className="font-semibold text-lg mb-2">Select Location First</h3>
          <p className="text-muted-foreground">
            Please select your farm location to see nearby markets and fertilizer prices
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="bg-green-700nded-xl p-6 text-primary-foreground">
        <div className="flex items-start justify-between flex-wrap gap-4">
          <div className="flex items-start gap-3">
            <Store className="w-6 h-6 flex-shrink-0" />
            <div>
              <h2 className="text-xl font-bold">Market Intelligence</h2>
              <p className="text-primary-foreground/80 mt-1">
                Compare fertilizer prices near {location.ward}, {location.county}
              </p>
            </div>
          </div>
          <Badge className="bg-green-700-foreground/20 text-primary-foreground border-0">
            <MapPin className="w-3 h-3 mr-1" />
            {markets.length} Markets Found
          </Badge>
        </div>
      </div>

      <Tabs defaultValue="prices" className="w-full">
        <TabsList className="grid w-full grid-cols-2 mb-6">
          <TabsTrigger value="prices" className="flex items-center gap-2">
            <TrendingUp className="w-4 h-4" />
            Price Comparison
          </TabsTrigger>
          <TabsTrigger value="markets" className="flex items-center gap-2">
            <Store className="w-4 h-4" />
            Nearby Markets
          </TabsTrigger>
        </TabsList>

        {/* Price Comparison Tab */}
        <TabsContent value="prices" className="space-y-4">
          {isLoading ? (
            <div className="space-y-4">
              {[1, 2, 3].map((i) => (
                <Skeleton key={i} className="h-32 w-full" />
              ))}
            </div>
          ) : (
            Object.entries(pricesByFertilizer).map(
              ([fertilizerName, fertilizerPrices]) => {
                const sortedPrices = [...fertilizerPrices].sort(
                  (a, b) => a.price_per_50kg_kes - b.price_per_50kg_kes,
                );
                const lowestPrice = sortedPrices[0];
                const highestPrice = sortedPrices[sortedPrices.length - 1];
                const savings =
                  highestPrice.price_per_50kg_kes - lowestPrice.price_per_50kg_kes;

                return (
                  <Card key={fertilizerName} className="card-elevated">
                    <CardHeader className="pb-3">
                      <div className="flex items-center justify-between">
                        <div>
                          <CardTitle className="text-lg flex items-center gap-2">
                            <Package className="w-5 h-5 text-green-700" />
                            {fertilizerName}
                          </CardTitle>
                          <p className="text-sm text-muted-foreground mt-1">
                            {fertilizerPrices[0].fertilizer_type} fertilizer
                          </p>
                        </div>
                        {savings > 0 && (
                          <Badge className="bg-green-700/10 text-green-700">
                            Save up to KES {savings.toLocaleString()}
                          </Badge>
                        )}
                      </div>
                    </CardHeader>
                    <CardContent className="space-y-3">
                      {sortedPrices.map((price, index) => (
                        <div
                          key={price.id}
                          className={cn(
                            "flex items-center justify-between p-3 rounded-lg",
                            index === 0
                              ? "bg-green-700/5 border border-primary/20"
                              : "bg-muted/50",
                          )}
                        >
                          <div className="flex items-center gap-3">
                            {index === 0 && (
                              <Badge className="bg-green-700 text-primary-foreground">
                                Best Price
                              </Badge>
                            )}
                            <div>
                              <p className="font-medium">{price.market_name}</p>
                              <p className="text-sm text-muted-foreground">
                                {price.distance_km?.toFixed(1)} km away
                              </p>
                            </div>
                          </div>
                          <div className="text-right">
                            <p className="font-bold text-lg">
                              KES {price.price_per_50kg_kes.toLocaleString()}
                              <span className="text-sm font-normal text-muted-foreground">
                                /50kg
                              </span>
                            </p>
                            <div className="flex items-center gap-2 justify-end mt-1">
                              {getAvailabilityBadge(price.availability_status)}
                            </div>
                          </div>
                        </div>
                      ))}
                    </CardContent>
                  </Card>
                );
              },
            )
          )}
        </TabsContent>

        {/* Markets Tab */}
        <TabsContent value="markets" className="space-y-4">
          {isLoading ? (
            <div className="space-y-4">
              {[1, 2, 3].map((i) => (
                <Skeleton key={i} className="h-40 w-full" />
              ))}
            </div>
          ) : (
            markets.map((market) => (
              <Card
                key={market.id}
                className={cn(
                  "card-elevated cursor-pointer transition-all",
                  selectedMarket === market.id && "ring-2 ring-primary",
                )}
                onClick={() =>
                  setSelectedMarket(selectedMarket === market.id ? null : market.id)
                }
              >
                <CardContent className="p-5">
                  <div className="flex items-start justify-between">
                    <div className="space-y-3 flex-1">
                      <div className="flex items-center gap-2">
                        <h3 className="font-semibold text-lg">{market.name}</h3>
                        <Badge variant="secondary">
                          {getMarketTypeLabel(market.market_type)}
                        </Badge>
                      </div>

                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-2 text-sm text-muted-foreground">
                        <div className="flex items-center gap-2">
                          <MapPin className="w-4 h-4" />
                          {market.address}
                        </div>
                        {market.contact_phone && (
                          <div className="flex items-center gap-2">
                            <Phone className="w-4 h-4" />
                            {market.contact_phone}
                          </div>
                        )}
                        {market.operating_hours && (
                          <div className="flex items-center gap-2">
                            <Clock className="w-4 h-4" />
                            {market.operating_hours}
                          </div>
                        )}
                      </div>
                    </div>

                    <div className="text-right ml-4">
                      {market.distance_km && (
                        <Badge className="bg-muted text-foreground">
                          {market.distance_km.toFixed(1)} km
                        </Badge>
                      )}
                      <ChevronRight
                        className={cn(
                          "w-5 h-5 text-muted-foreground mt-2 transition-transform",
                          selectedMarket === market.id && "rotate-90",
                        )}
                      />
                    </div>
                  </div>

                  {/* Expanded details */}
                  {selectedMarket === market.id && (
                    <div className="mt-4 pt-4 border-t border-border">
                      <h4 className="font-medium mb-3 flex items-center gap-2">
                        <Package className="w-4 h-4 text-green-700" />
                        Available Fertilizers
                      </h4>
                      <div className="space-y-2">
                        {prices
                          .filter((p) => p.market_id === market.id)
                          .map((price) => (
                            <div
                              key={price.id}
                              className="flex items-center justify-between p-2 bg-muted/50 rounded-lg"
                            >
                              <span>{price.fertilizer_name}</span>
                              <div className="flex items-center gap-3">
                                <span className="font-medium">
                                  KES {price.price_per_50kg_kes.toLocaleString()}/50kg
                                </span>
                                {getAvailabilityBadge(price.availability_status)}
                              </div>
                            </div>
                          ))}
                      </div>
                      <Button className="w-full mt-4" variant="default">
                        <Phone className="w-4 h-4 mr-2" />
                        Contact Market
                      </Button>
                    </div>
                  )}
                </CardContent>
              </Card>
            ))
          )}
        </TabsContent>
      </Tabs>

      {/* Info banner */}
      <div className="bg-muted/50 rounded-xl p-4 flex items-start gap-3">
        <Info className="w-5 h-5 text-muted-foreground flex-shrink-0 mt-0.5" />
        <div className="text-sm text-muted-foreground">
          <p className="font-medium text-foreground">Price Information</p>
          <p>
            Prices are updated regularly but may vary. Contact markets directly for
            current prices and availability.
          </p>
        </div>
      </div>
    </div>
  );
};

export default MarketStep;
