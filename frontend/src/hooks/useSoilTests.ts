// React Query Hooks for Soil Test API
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { soilTestService } from '@/services/soilTestService';
import type { ApiSoilTestInput } from '@/types/api';

// Query keys for cache management
export const soilTestKeys = {
  all: ['soilTests'] as const,
  byWard: (wardId: number) => [...soilTestKeys.all, 'ward', wardId] as const,
  detail: (testId: number) => [...soilTestKeys.all, 'detail', testId] as const,
  latestForField: (wardId: number, fieldName: string) => 
    [...soilTestKeys.all, 'latest', wardId, fieldName] as const,
};

// Fetch soil tests by ward
export const useSoilTestsByWard = (wardId: number | undefined) => {
  return useQuery({
    queryKey: soilTestKeys.byWard(wardId!),
    queryFn: () => soilTestService.getSoilTestsByWard(wardId!),
    enabled: !!wardId,
    staleTime: 1000 * 60 * 5, // 5 minutes
  });
};

// Fetch single soil test
export const useSoilTest = (testId: number | undefined) => {
  return useQuery({
    queryKey: soilTestKeys.detail(testId!),
    queryFn: () => soilTestService.getSoilTest(testId!),
    enabled: !!testId,
  });
};

// Fetch latest soil test for a field
export const useLatestSoilTest = (wardId: number | undefined, fieldName: string) => {
  return useQuery({
    queryKey: soilTestKeys.latestForField(wardId!, fieldName),
    queryFn: () => soilTestService.getLatestForField(wardId!, fieldName),
    enabled: !!wardId && !!fieldName,
  });
};

// Create soil test mutation
export const useCreateSoilTest = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (data: ApiSoilTestInput) => soilTestService.createSoilTest(data),
    onSuccess: (_, variables) => {
      // Invalidate related queries
      queryClient.invalidateQueries({ 
        queryKey: soilTestKeys.byWard(variables.ward_id) 
      });
    },
  });
};

// Update soil test mutation
export const useUpdateSoilTest = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: ({ testId, data }: { testId: number; data: Partial<ApiSoilTestInput> }) => 
      soilTestService.updateSoilTest(testId, data),
    onSuccess: (result) => {
      // Update cache
      queryClient.setQueryData(soilTestKeys.detail(result.id), result);
      queryClient.invalidateQueries({ 
        queryKey: soilTestKeys.byWard(result.ward_id) 
      });
    },
  });
};

// Delete soil test mutation
export const useDeleteSoilTest = () => {
  const queryClient = useQueryClient();
  
  return useMutation({
    mutationFn: (testId: number) => soilTestService.deleteSoilTest(testId),
    onSuccess: () => {
      // Invalidate all soil test queries
      queryClient.invalidateQueries({ queryKey: soilTestKeys.all });
    },
  });
};
