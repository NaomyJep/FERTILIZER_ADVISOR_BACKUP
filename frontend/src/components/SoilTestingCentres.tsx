import { useState } from "react";
import {
  Building2,
  MapPin,
  Phone,
  Mail,
  Globe,
  Clock,
  Award,
  ChevronRight,
  Search,
  X,
} from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Skeleton } from "@/components/ui/skeleton";
import { cn } from "@/lib/utils";
import { Location } from "@/types";
import {
  useSoilTestingCentres,
  useSearchSoilTestingCentres,
} from "@/hooks/useSoilTestingCentres";
import type { ApiSoilTestingCentre } from "@/types/api";

interface SoilTestingCentresProps {
  location: Location | null;
}

// Mock data for fallback
const mockCentres: ApiSoilTestingCentre[] = [
  {
    id: 1,
    name: "Kenya Agricultural & Livestock Research Organization (KALRO)",
    centre_type: "government",
    county_id: 1,
    county_name: "Nairobi",
    sub_county_id: 1,
    sub_county_name: "Westlands",
    address: "Kaptagat Road, Loresho",
    latitude: -1.2347,
    longitude: 36.7503,
    contact_phone: "+254 20 418 3720",
    contact_email: "director@kalro.org",
    website: "https://www.kalro.org",
    operating_hours: "Mon-Fri: 8AM-5PM",
    services_offered: [
      "Basic Soil Analysis",
      "Full Nutrient Analysis",
      "Soil Fertility Assessment",
      "Crop-Specific Recommendations",
    ],
    turnaround_days: 7,
    price_range_kes: { basic_test: 1500, full_test: 4500 },
    accreditation: "ISO 17025 Certified",
    distance_km: 8.5,
  },
  {
    id: 2,
    name: "University of Nairobi Soil Science Lab",
    centre_type: "university",
    county_id: 1,
    county_name: "Nairobi",
    sub_county_id: 2,
    sub_county_name: "Kibera",
    address: "Upper Kabete Campus, University of Nairobi",
    latitude: -1.2454,
    longitude: 36.7336,
    contact_phone: "+254 20 631 8262",
    contact_email: "soillab@uonbi.ac.ke",
    operating_hours: "Mon-Fri: 8:30AM-4:30PM",
    services_offered: [
      "Soil pH Analysis",
      "NPK Testing",
      "Micronutrient Analysis",
      "Organic Matter Assessment",
    ],
    turnaround_days: 10,
    price_range_kes: { basic_test: 1200, full_test: 3500 },
    accreditation: "KEBS Certified",
    distance_km: 12.3,
  },
  {
    id: 3,
    name: "CropNuts Laboratory",
    centre_type: "private",
    county_id: 1,
    county_name: "Nairobi",
    sub_county_id: 3,
    sub_county_name: "Karen",
    address: "Karen Hardy, Langata Road",
    latitude: -1.3197,
    longitude: 36.7217,
    contact_phone: "+254 733 445 566",
    contact_email: "info@cropnuts.com",
    website: "https://www.cropnuts.com",
    operating_hours: "Mon-Sat: 7:30AM-6PM",
    services_offered: [
      "Express Soil Testing",
      "Complete Soil Analysis",
      "Leaf Tissue Analysis",
      "Water Quality Testing",
      "Custom Fertilizer Blending",
    ],
    turnaround_days: 3,
    price_range_kes: { basic_test: 2500, full_test: 6000 },
    accreditation: "ISO 17025 & KENAS Accredited",
    distance_km: 15.7,
  },
];

const getCentreTypeLabel = (type: string) => {
  const labels: Record<string, { label: string; className: string }> = {
    government: { label: "Government Lab", className: "bg-blue-100 text-blue-700" },
    private: { label: "Private Lab", className: "bg-purple-100 text-purple-700" },
    university: { label: "University Lab", className: "bg-amber-100 text-amber-700" },
    ngo: { label: "NGO/Research", className: "bg-green-100 text-green-700" },
  };
  return labels[type] || { label: type, className: "" };
};

const SoilTestingCentres = ({ location }: SoilTestingCentresProps) => {
  const [selectedCentre, setSelectedCentre] = useState<number | null>(null);
  const [searchQuery, setSearchQuery] = useState("");

  // Fetch centres from API
  const { data: apiCentres, isLoading } = useSoilTestingCentres(
    location ? { latitude: location.latitude, longitude: location.longitude } : undefined,
  );

  // Search centres
  const { data: searchResults } = useSearchSoilTestingCentres(searchQuery);

  // Use API data, search results, or fallback to mock
  const centres =
    searchQuery.length >= 2
      ? searchResults?.length
        ? searchResults
        : mockCentres.filter(
            (c) =>
              c.name.toLowerCase().includes(searchQuery.toLowerCase()) ||
              c.services_offered.some((s) =>
                s.toLowerCase().includes(searchQuery.toLowerCase()),
              ),
          )
      : apiCentres?.length
        ? apiCentres
        : mockCentres;

  const selectedCentreData = centres.find((c) => c.id === selectedCentre);

  return (
    <div className="space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div className="flex items-center gap-2">
          <Building2 className="w-5 h-5 text-green-700" />
          <h3 className="font-semibold text-lg">Soil Testing Centres</h3>
        </div>
        <Badge variant="secondary">{centres.length} Centres</Badge>
      </div>

      {/* Search */}
      <div className="relative">
        <Search className="absolute left-3 top-1/2 -translate-y-1/2 w-4 h-4 text-muted-foreground" />
        <Input
          placeholder="Search centres or services..."
          value={searchQuery}
          onChange={(e) => setSearchQuery(e.target.value)}
          className="pl-9 pr-9"
        />
        {searchQuery && (
          <button
            onClick={() => setSearchQuery("")}
            className="absolute right-3 top-1/2 -translate-y-1/2 text-muted-foreground hover:text-foreground"
          >
            <X className="w-4 h-4" />
          </button>
        )}
      </div>

      {!location && (
        <div className="bg-amber-50 border border-amber-200 rounded-lg p-4 text-sm">
          <p className="text-amber-700">
            Select your location to see centres sorted by distance
          </p>
        </div>
      )}

      {/* Centres List */}
      <div className="space-y-3">
        {isLoading
          ? [1, 2, 3].map((i) => <Skeleton key={i} className="h-32 w-full" />)
          : centres.map((centre) => {
              const typeInfo = getCentreTypeLabel(centre.centre_type);
              const isExpanded = selectedCentre === centre.id;

              return (
                <Card
                  key={centre.id}
                  className={cn(
                    "cursor-pointer transition-all hover:shadow-md",
                    isExpanded && "ring-2 ring-primary",
                  )}
                  onClick={() => setSelectedCentre(isExpanded ? null : centre.id)}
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
                            <span>{centre.distance_km.toFixed(1)} km away</span>
                          )}
                          <span className="flex items-center gap-1">
                            <Clock className="w-3 h-3" />
                            {centre.turnaround_days} days
                          </span>
                        </div>

                        <div className="flex items-center gap-2">
                          <span className="text-sm font-medium">
                            From KES {centre.price_range_kes.basic_test.toLocaleString()}
                          </span>
                          <span className="text-sm text-muted-foreground">
                            (Full: KES {centre.price_range_kes.full_test.toLocaleString()}
                            )
                          </span>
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
                          <div className="flex items-center gap-2">
                            <Phone className="w-4 h-4 text-muted-foreground" />
                            <a
                              href={`tel:${centre.contact_phone}`}
                              className="text-green-700 hover:underline"
                            >
                              {centre.contact_phone}
                            </a>
                          </div>
                          {centre.contact_email && (
                            <div className="flex items-center gap-2">
                              <Mail className="w-4 h-4 text-muted-foreground" />
                              <a
                                href={`mailto:${centre.contact_email}`}
                                className="text-green-700 hover:underline"
                              >
                                {centre.contact_email}
                              </a>
                            </div>
                          )}
                          {centre.website && (
                            <div className="flex items-center gap-2">
                              <Globe className="w-4 h-4 text-muted-foreground" />
                              <a
                                href={centre.website}
                                target="_blank"
                                rel="noopener noreferrer"
                                className="text-green-700 hover:underline"
                              >
                                Visit Website
                              </a>
                            </div>
                          )}
                          <div className="flex items-center gap-2">
                            <Clock className="w-4 h-4 text-muted-foreground" />
                            <span>{centre.operating_hours}</span>
                          </div>
                          {centre.accreditation && (
                            <div className="flex items-center gap-2">
                              <Award className="w-4 h-4 text-amber-500" />
                              <span className="text-amber-700">
                                {centre.accreditation}
                              </span>
                            </div>
                          )}
                        </div>

                        {/* Services */}
                        <div>
                          <h5 className="font-medium mb-2">Services Offered</h5>
                          <div className="flex flex-wrap gap-2">
                            {centre.services_offered.map((service, idx) => (
                              <Badge key={idx} variant="outline">
                                {service}
                              </Badge>
                            ))}
                          </div>
                        </div>

                        {/* Pricing */}
                        <div className="bg-muted/50 rounded-lg p-4">
                          <h5 className="font-medium mb-2">Pricing</h5>
                          <div className="grid grid-cols-2 gap-4">
                            <div>
                              <p className="text-sm text-muted-foreground">
                                Basic Soil Test (NPK, pH)
                              </p>
                              <p className="text-lg font-bold text-green-700">
                                KES {centre.price_range_kes.basic_test.toLocaleString()}
                              </p>
                            </div>
                            <div>
                              <p className="text-sm text-muted-foreground">
                                Full Analysis
                              </p>
                              <p className="text-lg font-bold text-green-700">
                                KES {centre.price_range_kes.full_test.toLocaleString()}
                              </p>
                            </div>
                          </div>
                        </div>

                        {/* Actions */}
                        <div className="flex gap-3">
                          <Button className="flex-1">
                            <Phone className="w-4 h-4 mr-2" />
                            Call Centre
                          </Button>
                          {centre.website && (
                            <Button variant="outline" asChild>
                              <a
                                href={centre.website}
                                target="_blank"
                                rel="noopener noreferrer"
                              >
                                <Globe className="w-4 h-4 mr-2" />
                                Website
                              </a>
                            </Button>
                          )}
                        </div>
                      </div>
                    )}
                  </CardContent>
                </Card>
              );
            })}
      </div>
    </div>
  );
};

export default SoilTestingCentres;
