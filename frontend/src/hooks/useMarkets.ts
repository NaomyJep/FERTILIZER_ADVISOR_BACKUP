// Market hooks for fertilizer pricing
import { useQuery } from '@tanstack/react-query';
import { marketService } from '@/services/marketService';

// Get markets by location
export function useMarkets(params?: {
  county_id?: number;
  sub_county_id?: number;
  ward_id?: number;
  market_type?: string;
  latitude?: number;
  longitude?: number;
}) {
  return useQuery({
    queryKey: ['markets', params],
    queryFn: () => marketService.getMarkets(params),
    enabled: !!(params?.county_id || params?.sub_county_id || (params?.latitude && params?.longitude)),
    staleTime: 5 * 60 * 1000, // 5 minutes
  });
}

// Get fertilizer prices
export function useFertilizerPrices(params: {
  county_id?: number;
  sub_county_id?: number;
  ward_id?: number;
  fertilizer_id?: number;
  latitude?: number;
  longitude?: number;
}) {
  return useQuery({
    queryKey: ['fertilizer-prices', params],
    queryFn: () => marketService.getFertilizerPrices(params),
    enabled: !!(params.county_id || params.sub_county_id || (params.latitude && params.longitude)),
    staleTime: 5 * 60 * 1000,
  });
}

// Compare prices across markets
export function usePriceComparison(params: {
  fertilizer_id: number;
  county_id?: number;
  sub_county_id?: number;
}) {
  return useQuery({
    queryKey: ['price-comparison', params],
    queryFn: () => marketService.comparePrices(params),
    enabled: !!params.fertilizer_id,
    staleTime: 5 * 60 * 1000,
  });
}

// Get nearest markets
export function useNearestMarkets(params: {
  latitude: number;
  longitude: number;
  limit?: number;
  fertilizer_id?: number;
}) {
  return useQuery({
    queryKey: ['nearest-markets', params],
    queryFn: () => marketService.getNearestMarkets(params),
    enabled: !!(params.latitude && params.longitude),
    staleTime: 5 * 60 * 1000,
  });
}
