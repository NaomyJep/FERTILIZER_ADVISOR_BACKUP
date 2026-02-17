import { useState } from "react";
import {
  Warehouse,
  MapPin,
  Phone,
  Clock,
  ChevronRight,
  Package,
  Sprout,
  CheckCircle,
  AlertCircle,
  TrendingUp,
  Info,
} from "lucide-react";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Skeleton } from "@/components/ui/skeleton";
import { Tabs, TabsContent, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { cn } from "@/lib/utils";
import { Location } from "@/types";
import {
  useDistributionCentres,
  useProduceMarkets,
  useFertilizerStock,
} from "@/hooks/useDistributionCentres";

import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";

interface DistributionCentresStepProps {
  location: Location | null;
  selectedCrops: string[];
}

// Mock data for fallback
const mockCentres = [
  {
    id: 1,
    name: "NCPB Nairobi Depot",
    centre_type: "ncpb" as const,
    county_name: "Nairobi",
    sub_county_name: "Industrial Area",
    address: "Enterprise Road, Industrial Area",
    contact_phone: "+254 20 555 1234",
    operating_hours: "Mon-Fri: 8AM-5PM",
    services: ["Fertilizer Distribution", "Grain Storage", "Farmer Training"],
    distance_km: 6.5,
  },
  {
    id: 2,
    name: "Kiambu Farmers Cooperative",
    centre_type: "cooperative" as const,
    county_name: "Kiambu",
    sub_county_name: "Kiambu Town",
    address: "Kiambu Town Centre",
    contact_phone: "+254 722 111 222",
    operating_hours: "Mon-Sat: 7AM-6PM",
    services: ["Produce Buying", "Fertilizer Sales", "Farm Inputs"],
    distance_km: 15.2,
  },
  {
    id: 3,
    name: "AgroHub Distribution Centre",
    centre_type: "private" as const,
    county_name: "Nairobi",
    sub_county_name: "Ruaraka",
    address: "Outer Ring Road, Ruaraka",
    contact_phone: "+254 733 444 555",
    operating_hours: "Mon-Sat: 7:30AM-6:30PM",
    services: ["Fertilizer Distribution", "Pesticides", "Seeds"],
    distance_km: 8.9,
  },
];

const mockProduceMarkets = [
  {
    id: 1,
    centre_id: 2,
    centre_name: "Kiambu Farmers Cooperative",
    crop_id: "maize",
    crop_name: "Maize",
    buying_price_per_kg_kes: 45,
    last_updated: "2026-01-28",
    demand_level: "high" as const,
    distance_km: 15.2,
  },
  {
    id: 2,
    centre_id: 2,
    centre_name: "Kiambu Farmers Cooperative",
    crop_id: "beans",
    crop_name: "Beans",
    buying_price_per_kg_kes: 120,
    last_updated: "2026-01-27",
    demand_level: "medium" as const,
    distance_km: 15.2,
  },
  {
    id: 3,
    centre_id: 1,
    centre_name: "NCPB Nairobi Depot",
    crop_id: "maize",
    crop_name: "Maize",
    buying_price_per_kg_kes: 42,
    last_updated: "2026-01-28",
    demand_level: "high" as const,
    distance_km: 6.5,
  },
];

const mockFertilizerStock = [
  {
    id: 1,
    centre_id: 1,
    centre_name: "NCPB Nairobi Depot",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    availability_status: "available" as const,
    price_per_kg_kes: 80,
    last_updated: "2026-01-28",
  },
  {
    id: 2,
    centre_id: 1,
    centre_name: "NCPB Nairobi Depot",
    fertilizer_id: 2,
    fertilizer_name: "CAN (26-0-0)",
    availability_status: "available" as const,
    price_per_kg_kes: 50,
    last_updated: "2026-01-28",
  },
  {
    id: 3,
    centre_id: 2,
    centre_name: "Kiambu Farmers Cooperative",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    availability_status: "limited_stock" as const,
    price_per_kg_kes: 82,
    last_updated: "2026-01-27",
  },
  {
    id: 4,
    centre_id: 3,
    centre_name: "AgroHub Distribution Centre",
    fertilizer_id: 1,
    fertilizer_name: "DAP (18-46-0)",
    availability_status: "available" as const,
    price_per_kg_kes: 85,
    last_updated: "2026-01-28",
  },
];

const getCentreTypeLabel = (type: string) => {
  const labels: Record<string, string> = {
    ncpb: "NCPB Depot",
    agrovet: "Agrovet",
    cooperative: "Cooperative",
    private: "Private",
  };
  return labels[type] || type;
};

const getAvailabilityBadge = (status: string) => {
  switch (status) {
    case "available":
      return (
        <Badge className="bg-green-700/10 text-green-700 border-primary/20">
          <CheckCircle className="w-3 h-3 mr-1" />
          Available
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

const getDemandBadge = (level: string) => {
  switch (level) {
    case "high":
      return (
        <Badge className="bg-green-700/10 text-green-700">
          <TrendingUp className="w-3 h-3 mr-1" />
          High Demand
        </Badge>
      );
    case "medium":
      return <Badge className="bg-amber-100 text-amber-700">Medium Demand</Badge>;
    case "low":
      return <Badge variant="secondary">Low Demand</Badge>;
    default:
      return null;
  }
};

const DistributionCentresStep = ({
  location,
  selectedCrops,
}: DistributionCentresStepProps) => {
  const [selectedCentreId, setSelectedCentreId] = useState<string>("");
  const [expandedCentre, setExpandedCentre] = useState<number | null>(null);

  // Fetch data from API
  const { data: apiCentres, isLoading: centresLoading } = useDistributionCentres(
    location ? { latitude: location.latitude, longitude: location.longitude } : undefined,
  );

  const { data: apiProduceMarkets, isLoading: produceLoading } = useDistributionCentres(
    location ? { latitude: location.latitude, longitude: location.longitude } : undefined,
  );

  // const { data: apiProduceMarkets, isLoading: produceLoading } = useProduceMarkets(
  //   location ? { latitude: location.latitude, longitude: location.longitude } : {},
  // );

  const { data: apiFertilizerStock, isLoading: stockLoading } = useFertilizerStock(
    location ? {} : {},
  );

  // Use API data or fallback to mock
  // const centres = apiCentres?.length ? apiCentres : [mockCentres];
  // const produceMarkets = apiProduceMarkets?.length
  //   ? apiProduceMarkets
  //   : mockProduceMarkets;
  // const fertilizerStock = apiFertilizerStock?.length
  //   ? apiFertilizerStock
  //   : mockFertilizerStock;

  // removed mock data dependence
  const centres = apiCentres?.length ? apiCentres : [];
  const produceMarkets = apiProduceMarkets?.length ? apiProduceMarkets : [];
  const fertilizerStock = apiFertilizerStock?.length ? apiFertilizerStock : [];

  console.log("Distribution Centres:", centres);
  console.log("Produce Markets:", produceMarkets);
  console.log("Fertilizer Stock:", fertilizerStock);

  const isLoading = centresLoading || produceLoading || stockLoading;

  // Get selected centre details
  const selectedCentre = selectedCentreId
    ? centres.find((c) => c.id.toString() === selectedCentreId)
    : null;

  if (!location) {
    return (
      <div className="space-y-6">
        <div className="gradient-secondary rounded-xl p-6 text-secondary-foreground">
          <div className="flex items-start gap-3">
            <Warehouse className="w-6 h-6 flex-shrink-0" />
            <div>
              <h2 className="text-xl font-bold">Distributors</h2>
              <p className="text-secondary-foreground/80 mt-1">
                Find fertilizer suppliers near you
              </p>
            </div>
          </div>
        </div>

        <div className="bg-muted/50 rounded-xl p-8 text-center">
          <MapPin className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
          <h3 className="font-semibold text-lg mb-2">Select Location First</h3>
          <p className="text-muted-foreground">
            Please select your farm location to see nearby distributors
          </p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-6 animate-fade-in">
      {/* Header */}
      <div className="gradient-secondary rounded-xl p-6 text-secondary-foreground">
        <div className="flex items-start justify-between flex-wrap gap-4">
          <div className="flex items-start gap-3">
            <Warehouse className="w-6 h-6 flex-shrink-0" />
            <div>
              <h2 className="text-xl font-bold">Distributors</h2>
              <p className="text-secondary-foreground/80 mt-1">
                Fertilizer suppliers near {location.ward}, {location.county}
              </p>
            </div>
          </div>
          <Badge className="bg-secondary-foreground/20 text-secondary-foreground border-0">
            <Warehouse className="w-3 h-3 mr-1" />
            {centres.length} Distributors Found
          </Badge>
        </div>
      </div>

      {/* Distributor Selector Dropdown */}
      {/* <div className="bg-card rounded-xl p-4 card-elevated">
        <label className="text-sm font-medium text-foreground mb-2 block">
          Select a Distributor
        </label>
        <Select value={selectedCentreId} onValueChange={setSelectedCentreId}>
          <SelectTrigger className="w-full h-12">
            <SelectValue placeholder="Choose a distributor to view details..." />
          </SelectTrigger>
          <SelectContent className="bg-background border border-border z-50">
            {centres.map((centre) => {
              const typeInfo = getCentreTypeLabel(centre.centre_type);
              return (
                <SelectItem key={centre.id} value={centre.id.toString()}>
                  <div className="flex items-center gap-2">
                    <span>{centre.name}</span>
                    <Badge className={cn("text-xs", typeInfo.className)}>
                      {typeInfo.label}
                    </Badge>
                    {centre.distance_km && (
                      <span className="text-muted-foreground text-xs">
                        ({centre.distance_km.toFixed(1)} km)
                      </span>
                    )}
                  </div>
                </SelectItem>
              );
            })}
          </SelectContent>
        </Select>
      </div> */}

      {/* Selected Distributor Details */}
      {selectedCentre && (
        <Card className="card-elevated border-2 border-primary/20">
          <CardContent className="p-6">
            <div className="space-y-4">
              {/* Header */}
              <div className="flex items-start justify-between">
                <div>
                  <div className="flex items-center gap-2 mb-1">
                    <h3 className="font-bold text-xl">{selectedCentre.name}</h3>
                    <Badge
                      className={getCentreTypeLabel(selectedCentre.centre_type).className}
                    >
                      {getCentreTypeLabel(selectedCentre.centre_type).label}
                    </Badge>
                  </div>
                  <p className="text-muted-foreground">
                    {selectedCentre.county_name}, {selectedCentre.sub_county_name}
                  </p>
                </div>
                {selectedCentre.distance_km && (
                  <Badge className="bg-green-700/10 text-green-700 text-lg px-3 py-1">
                    {selectedCentre.distance_km.toFixed(1)} km
                  </Badge>
                )}
              </div>

              {/* Contact Info */}
              <div className="grid grid-cols-1 sm:grid-cols-2 gap-4 p-4 bg-muted/50 rounded-xl">
                <div className="flex items-center gap-2">
                  <MapPin className="w-4 h-4 text-muted-foreground" />
                  <span className="text-sm">{selectedCentre.address}</span>
                </div>
                {selectedCentre.contact_phone && (
                  <div className="flex items-center gap-2">
                    <Phone className="w-4 h-4 text-muted-foreground" />
                    <a
                      href={`tel:${selectedCentre.contact_phone}`}
                      className="text-sm text-green-700 hover:underline"
                    >
                      {selectedCentre.contact_phone}
                    </a>
                  </div>
                )}
                {selectedCentre.operating_hours && (
                  <div className="flex items-center gap-2">
                    <Clock className="w-4 h-4 text-muted-foreground" />
                    <span className="text-sm">{selectedCentre.operating_hours}</span>
                  </div>
                )}
              </div>

              {/* Services */}
              {selectedCentre.services && selectedCentre.services.length > 0 && (
                <div>
                  <h4 className="font-medium mb-2">Services Offered</h4>
                  <div className="flex flex-wrap gap-2">
                    {selectedCentre.services.map((service, idx) => (
                      <Badge key={idx} variant="outline">
                        {service}
                      </Badge>
                    ))}
                  </div>
                </div>
              )}

              {/* Fertilizer Availability */}
              <div>
                <h4 className="font-medium mb-3 flex items-center gap-2">
                  <Package className="w-4 h-4 text-green-700" />
                  Fertilizer Availability
                </h4>
                <div className="space-y-2">
                  {fertilizerStock
                    .filter((s) => s.centre_id === selectedCentre.id)
                    .map((stock) => (
                      <div
                        key={stock.id}
                        className="flex items-center justify-between p-3 bg-background border border-border rounded-lg"
                      >
                        <span className="font-medium">{stock.fertilizer_name}</span>
                        <div className="flex items-center gap-3">
                          <span className="font-bold text-green-700">
                            KES {stock.price_per_kg_kes}/kg
                          </span>
                          {getAvailabilityBadge(stock.availability_status)}
                        </div>
                      </div>
                    ))}
                  {fertilizerStock.filter((s) => s.centre_id === selectedCentre.id)
                    .length === 0 && (
                    <p className="text-muted-foreground text-sm">
                      No stock information available
                    </p>
                  )}
                </div>
              </div>

              {/* Contact Button */}
              <Button className="w-full" size="lg">
                <Phone className="w-4 h-4 mr-2" />
                Contact Distributor
              </Button>
            </div>
          </CardContent>
        </Card>
      )}

      {/* All Distributors List */}
      <div className="space-y-3">
        <h3 className="font-semibold text-lg flex items-center gap-2">
          <Warehouse className="w-5 h-5 text-green-700" />
          All Distributors
        </h3>

        {isLoading ? (
          <div className="space-y-4">
            {[1, 2, 3].map((i) => (
              <Skeleton key={i} className="h-32 w-full" />
            ))}
          </div>
        ) : (
          centres.map((centre) => {
            const typeInfo = getCentreTypeLabel(centre.centre_type);
            const isExpanded = expandedCentre === centre.id;

            return (
              <Card
                key={centre.id}
                className={cn(
                  "cursor-pointer transition-all hover:shadow-md",
                  isExpanded && "ring-2 ring-primary",
                  selectedCentreId === centre.id.toString() && "border-primary/50",
                )}
                onClick={() => setExpandedCentre(isExpanded ? null : centre.id)}
              >
                <CardContent className="p-4">
                  <div className="flex items-start justify-between">
                    <div className="space-y-2 flex-1">
                      <div className="flex items-center gap-2 flex-wrap">
                        <h4 className="font-semibold">{centre.name}</h4>
                        <Badge className={typeInfo.className}>{typeInfo.label}</Badge>
                      </div>

                      <div className="flex items-center gap-4 text-sm text-muted-foreground">
                        <span className="flex items-center gap-1">
                          <MapPin className="w-3 h-3" />
                          {centre.county_name}
                        </span>
                        {centre.distance_km && (
                          <span className="font-medium text-green-700">
                            {centre.distance_km.toFixed(1)} km away
                          </span>
                        )}
                      </div>
                    </div>

                    <ChevronRight
                      className={cn(
                        "w-5 h-5 text-muted-foreground transition-transform flex-shrink-0",
                        isExpanded && "rotate-90",
                      )}
                    />
                  </div>

                  {/* Expanded Details */}
                  {isExpanded && (
                    <div className="mt-4 pt-4 border-t border-border space-y-4">
                      {/* Contact Info */}
                      <div className="grid grid-cols-1 sm:grid-cols-2 gap-3 text-sm">
                        <div className="flex items-center gap-2">
                          <MapPin className="w-4 h-4 text-muted-foreground" />
                          <span>{centre.address}</span>
                        </div>
                        {centre.contact_phone && (
                          <div className="flex items-center gap-2">
                            <Phone className="w-4 h-4 text-muted-foreground" />
                            <a
                              href={`tel:${centre.contact_phone}`}
                              className="text-green-700 hover:underline"
                            >
                              {centre.contact_phone}
                            </a>
                          </div>
                        )}
                        {centre.operating_hours && (
                          <div className="flex items-center gap-2">
                            <Clock className="w-4 h-4 text-muted-foreground" />
                            <span>{centre.operating_hours}</span>
                          </div>
                        )}
                      </div>

                      {/* Fertilizer Stock */}
                      <div>
                        <h5 className="font-medium mb-2 flex items-center gap-2">
                          <Package className="w-4 h-4 text-green-700" />
                          Fertilizer Availability
                        </h5>
                        <div className="space-y-2">
                          {fertilizerStock
                            .filter((s) => s.centre_id === centre.id)
                            .map((stock) => (
                              <div
                                key={stock.id}
                                className="flex items-center justify-between p-2 bg-muted/50 rounded-lg"
                              >
                                <span>{stock.fertilizer_name}</span>
                                <div className="flex items-center gap-3">
                                  <span className="font-medium">
                                    KES {stock.price_per_kg_kes}/kg
                                  </span>
                                  {getAvailabilityBadge(stock.availability_status)}
                                </div>
                              </div>
                            ))}
                        </div>
                      </div>

                      <Button
                        className="w-full"
                        variant="default"
                        onClick={(e) => {
                          e.stopPropagation();
                          setSelectedCentreId(centre.id.toString());
                        }}
                      >
                        View Full Details
                      </Button>
                    </div>
                  )}
                </CardContent>
              </Card>
            );
          })
        )}
      </div>

      {/* Info banner */}
      <div className="bg-muted/50 rounded-xl p-4 flex items-start gap-3">
        <Info className="w-5 h-5 text-muted-foreground flex-shrink-0 mt-0.5" />
        <div className="text-sm text-muted-foreground">
          <p className="font-medium text-foreground">Distributor Information</p>
          <p>
            Stock levels and prices are updated regularly. Contact distributors directly
            to confirm availability before visiting.
          </p>
        </div>
      </div>
    </div>
  );
};

export default DistributionCentresStep;
