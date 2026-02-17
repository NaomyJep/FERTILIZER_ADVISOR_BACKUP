// Soil Testing Centre hooks
import { useQuery } from '@tanstack/react-query';
import { soilTestingCentreService } from '@/services/soilTestingCentreService';

// Get soil testing centres by location
export function useSoilTestingCentres(params?: {
  county_id?: number;
  sub_county_id?: number;
  centre_type?: string;
  latitude?: number;
  longitude?: number;
}) {
  return useQuery({
    queryKey: ['soil-testing-centres', params],
    queryFn: () => soilTestingCentreService.getCentres(params),
    enabled: !!(params?.county_id || params?.sub_county_id || (params?.latitude && params?.longitude)),
    staleTime: 10 * 60 * 1000, // 10 minutes - centres don't change often
  });
}

// Get a single soil testing centre
export function useSoilTestingCentre(id: number | null) {
  return useQuery({
    queryKey: ['soil-testing-centre', id],
    queryFn: () => soilTestingCentreService.getCentre(id!),
    enabled: !!id,
    staleTime: 10 * 60 * 1000,
  });
}

// Get nearest soil testing centres
export function useNearestSoilTestingCentres(params: {
  latitude: number;
  longitude: number;
  limit?: number;
}) {
  return useQuery({
    queryKey: ['nearest-soil-testing-centres', params],
    queryFn: () => soilTestingCentreService.getNearestCentres(params),
    enabled: !!(params.latitude && params.longitude),
    staleTime: 10 * 60 * 1000,
  });
}

// Search soil testing centres
export function useSearchSoilTestingCentres(query: string) {
  return useQuery({
    queryKey: ['search-soil-testing-centres', query],
    queryFn: () => soilTestingCentreService.searchCentres(query),
    enabled: query.length >= 2,
    staleTime: 10 * 60 * 1000,
  });
}
