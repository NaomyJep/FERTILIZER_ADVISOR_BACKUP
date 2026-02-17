// React Query Hooks for Fertilizer Recommendations API
import { useQuery, useMutation } from "@tanstack/react-query";
import { recommendationService } from "@/services/recommendationService";
import type { ApiFertilizerRecommendationInput } from "@/types/api";

// Query keys for cache management
export const recommendationKeys = {
  all: ["recommendations"] as const,
  fertilizers: () => [...recommendationKeys.all, "fertilizers"] as const,
  fertilizersForCrop: (cropId: string) =>
    [...recommendationKeys.all, "fertilizers", cropId] as const,
  saved: (wardId?: number) => [...recommendationKeys.all, "saved", wardId] as const,
  bulk: (wardId: number, cropIds: string[]) =>
    [...recommendationKeys.all, "bulk", wardId, ...cropIds] as const,
};

// Fetch all fertilizers
export const useFertilizers = () => {
  return useQuery({
    queryKey: recommendationKeys.fertilizers(),
    queryFn: recommendationService.getAllFertilizers,
    staleTime: 1000 * 60 * 60, // 1 hour
  });
};

// Fetch fertilizers for a specific crop
export const useFertilizersForCrop = (cropId: string) => {
  return useQuery({
    queryKey: recommendationKeys.fertilizersForCrop(cropId),
    queryFn: () => recommendationService.getFertilizersForCrop(cropId),
    enabled: !!cropId,
    staleTime: 1000 * 60 * 30, // 30 minutes
  });
};

// Get saved recommendations
export const useSavedRecommendations = (wardId?: number) => {
  return useQuery({
    queryKey: recommendationKeys.saved(wardId),
    queryFn: () => recommendationService.getSavedRecommendations(wardId),
    staleTime: 1000 * 60 * 5, // 5 minutes
  });
};

// Generate recommendation mutation
export const useGenerateRecommendation = () => {
  return useMutation({
    mutationFn: (data: ApiFertilizerRecommendationInput) =>
      recommendationService.getRecommendation(data),
  });
};

// Generate bulk recommendations
export const useBulkRecommendations = (
  wardId: number | undefined,
  cropIds: string[],
  // soilTestId?: number
) => {
  return useQuery({
    queryKey: recommendationKeys.bulk(wardId!, cropIds),
    // queryFn: () => recommendationService.getBulkRecommendations(wardId!, cropIds, soilTestId),
    queryFn: () => recommendationService.getBulkRecommendations(wardId!, cropIds),
    enabled: !!wardId && cropIds.length > 0,
    staleTime: 1000 * 60 * 10, // 10 minutes
  });
};

// export const useBulkRecommendations = (
//   wardId?: number,
//   cropIds: string[] = [],
//   soilTestId?: number,
// ) => {
//   return useQuery({
//     queryKey: ["bulk-recommendations", wardId, cropIds, soilTestId],
//     queryFn: () =>
//       api
//         .post("/recommendations/bulk/", {
//           ward_id: wardId,
//           crop_ids: cropIds,
//           soil_test_id: soilTestId,
//         })
//         .then((res) => res.data),
//     enabled: !!wardId && cropIds.length > 0,
//   });
// };

// Save recommendation mutation
export const useSaveRecommendation = () => {
  return useMutation({
    mutationFn: (recommendationId: string) =>
      recommendationService.saveRecommendation(recommendationId),
  });
};
