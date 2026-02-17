// React Query Hooks for Crop API
import { useQuery } from '@tanstack/react-query';
import { cropService } from '@/services/cropService';

// Query keys for cache management
export const cropKeys = {
  all: ['crops'] as const,
  categories: () => [...cropKeys.all, 'categories'] as const,
  list: () => [...cropKeys.all, 'list'] as const,
  byCategory: (categoryId: string) => [...cropKeys.all, 'category', categoryId] as const,
  detail: (cropId: string) => [...cropKeys.all, 'detail', cropId] as const,
  search: (query: string) => [...cropKeys.all, 'search', query] as const,
  suitability: (cropId: string, wardId: number) => [...cropKeys.all, 'suitability', cropId, wardId] as const,
  suitableForWard: (wardId: number) => [...cropKeys.all, 'suitableForWard', wardId] as const,
};

// This Fetch all crop categories
export const useCropCategories = () => {
  return useQuery({
    queryKey: cropKeys.categories(),
    queryFn: cropService.getCategories,
    staleTime: 1000 * 60 * 60, // 1 hour
  });
};

// Fetch all crops
export const useAllCrops = () => {
  return useQuery({
    queryKey: cropKeys.list(),
    queryFn: cropService.getAllCrops,
    staleTime: 1000 * 60 * 30, // 30 minutes
  });
};

// Fetch crops by category
export const useCropsByCategory = (categoryId: string) => {
  return useQuery({
    queryKey: cropKeys.byCategory(categoryId),
    queryFn: () => cropService.getCropsByCategory(categoryId),
    enabled: !!categoryId,
    staleTime: 1000 * 60 * 30, // 30 minutes
  });
};

// Fetch single crop details
export const useCrop = (cropId: string) => {
  return useQuery({
    queryKey: cropKeys.detail(cropId),
    queryFn: () => cropService.getCrop(cropId),
    enabled: !!cropId,
  });
};

// Search crops
export const useCropSearch = (query: string) => {
  return useQuery({
    queryKey: cropKeys.search(query),
    queryFn: () => cropService.searchCrops(query),
    enabled: query.length >= 2,
    staleTime: 1000 * 60 * 5, // 5 minutes
  });
};

// Get crop suitability for a ward
export const useCropSuitability = (cropId: string, wardId: number | undefined) => {
  return useQuery({
    queryKey: cropKeys.suitability(cropId, wardId!),
    queryFn: () => cropService.getCropSuitability(cropId, wardId!),
    enabled: !!cropId && !!wardId,
    staleTime: 1000 * 60 * 15, // 15 minutes
  });
};

// Get all suitable crops for a ward
export const useSuitableCrops = (wardId: number | undefined) => {
  return useQuery({
    queryKey: cropKeys.suitableForWard(wardId!),
    queryFn: () => cropService.getSuitableCropsForWard(wardId!),
    enabled: !!wardId,
    staleTime: 1000 * 60 * 15, // 15 minutes
  });
};
