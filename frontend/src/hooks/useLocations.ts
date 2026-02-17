// React Query Hooks for Location API
import { useQuery } from '@tanstack/react-query';
import { locationService } from '@/services/locationService';

// Query keys for cache management
export const locationKeys = {
  all: ['locations'] as const,
  counties: () => [...locationKeys.all, 'counties'] as const,
  subCounties: (countyName: string) => [...locationKeys.all, 'subCounties', countyName] as const,
  wards: (subCountyName: string) => [...locationKeys.all, 'wards', subCountyName] as const,
  ward: (wardId: number) => [...locationKeys.all, 'ward', wardId] as const,
  climate: (wardId: number) => [...locationKeys.all, 'climate', wardId] as const,
  search: (query: string) => [...locationKeys.all, 'search', query] as const,
  nearest: (lat: number, lng: number) => [...locationKeys.all, 'nearest', lat, lng] as const,
};

// Fetch all counties
export const useCounties = () => {
  return useQuery({
    queryKey: locationKeys.counties(),
    queryFn: locationService.getCounties,
    staleTime: 1000 * 60 * 60, // 1 hour - counties don't change often
  });
};

// Fetch sub-counties by county name
export const useSubCounties = (countyName: string) => {
  return useQuery({
    queryKey: locationKeys.subCounties(countyName),
    queryFn: () => locationService.getSubCountiesByCountyName(countyName),
    enabled: !!countyName,
    staleTime: 1000 * 60 * 60, // 1 hour
  });
};

// Fetch wards by sub-county name
export const useWards = (subCountyName: string) => {
  return useQuery({
    queryKey: locationKeys.wards(subCountyName),
    queryFn: () => locationService.getWardsBySubCountyName(subCountyName),
    enabled: !!subCountyName,
    staleTime: 1000 * 60 * 60, // 1 hour
  });
};

// Fetch ward details
export const useWard = (wardId: number | undefined) => {
  return useQuery({
    queryKey: locationKeys.ward(wardId!),
    queryFn: () => locationService.getWard(wardId!),
    enabled: !!wardId,
  });
};

// Fetch climate data for a ward
export const useClimateData = (wardId: number | undefined) => {
  return useQuery({
    queryKey: locationKeys.climate(wardId!),
    queryFn: () => locationService.getClimateData(wardId!),
    enabled: !!wardId,
    staleTime: 1000 * 60 * 30, // 30 minutes
  });
};

// Search wards
export const useWardSearch = (query: string) => {
  return useQuery({
    queryKey: locationKeys.search(query),
    queryFn: () => locationService.searchWards(query),
    enabled: query.length >= 2,
    staleTime: 1000 * 60 * 5, // 5 minutes
  });
};

// Get nearest ward
export const useNearestWard = (latitude: number | null, longitude: number | null) => {
  return useQuery({
    queryKey: locationKeys.nearest(latitude!, longitude!),
    queryFn: () => locationService.getNearestWard(latitude!, longitude!),
    enabled: latitude !== null && longitude !== null,
  });
};
