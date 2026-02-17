// Distribution Centre hooks
import { useQuery } from "@tanstack/react-query";
import { distributionCentreService } from "@/services/distributionCentreService";

// Get distribution centres by location
export function useDistributionCentres(params?: {
  county_id?: number;
  sub_county_id?: number;
  ward_id?: number;
  centre_type?: string;
  latitude?: number;
  longitude?: number;
}) {
  return useQuery({
    queryKey: ["distribution-centres", params],
    queryFn: () => distributionCentreService.getCentres(params),
    enabled: !!(
      params?.county_id ||
      params?.sub_county_id ||
      (params?.latitude && params?.longitude)
    ),
    staleTime: 5 * 60 * 1000,
  });
}

// Get produce markets (where to sell crops)
export function useProduceMarkets(params: {
  crop_id?: string;
  county_id?: number;
  sub_county_id?: number;
  latitude?: number;
  longitude?: number;
}) {
  return useQuery({
    queryKey: ["produce-markets", params],
    queryFn: () => distributionCentreService.getProduceMarkets(params),
    enabled: !!(
      params.county_id ||
      params.sub_county_id ||
      (params.latitude && params.longitude)
    ),
    staleTime: 5 * 60 * 1000,
  });
}

// Get fertilizer stock at centres
export function useFertilizerStock(params: {
  fertilizer_id?: number;
  county_id?: number;
  sub_county_id?: number;
  availability_status?: "available" | "limited_stock" | "out_of_stock";
}) {
  return useQuery({
    queryKey: ["fertilizer-stock", params],
    queryFn: () => distributionCentreService.getFertilizerStock(params),
    enabled: !!(params.county_id || params.sub_county_id),
    staleTime: 5 * 60 * 1000,
  });
}

// Get nearest produce markets for a crop
export function useNearestProduceMarkets(params: {
  crop_id: string;
  latitude: number;
  longitude: number;
  limit?: number;
}) {
  return useQuery({
    queryKey: ["nearest-produce-markets", params],
    queryFn: () => distributionCentreService.getNearestProduceMarkets(params),
    enabled: !!(params.crop_id && params.latitude && params.longitude),
    staleTime: 5 * 60 * 1000,
  });
}

// Get centres with specific fertilizer
export function useCentresWithFertilizer(params: {
  fertilizer_id: number;
  latitude?: number;
  longitude?: number;
  limit?: number;
}) {
  return useQuery({
    queryKey: ["centres-with-fertilizer", params],
    queryFn: () => distributionCentreService.getCentresWithFertilizer(params),
    enabled: !!params.fertilizer_id,
    staleTime: 5 * 60 * 1000,
  });
}
