// Fertilizer Recommendation API Service
import { api } from './api';
import type { 
  ApiFertilizer,
  ApiFertilizerRecommendation,
  ApiFertilizerRecommendationInput 
} from '@/types/api';

export const recommendationService = {
  // Get fertilizer recommendation for a crop at a location
  getRecommendation: (data: ApiFertilizerRecommendationInput) => 
    api.post<ApiFertilizerRecommendation>('/recommendations/generate/', data),
  
  // Get recommendations for multiple crops
  // getBulkRecommendations: (wardId: number, cropIds: string[], soilTestId?: number) => 
  getBulkRecommendations: (wardId: number, cropIds: string[]) => 
    api.post<ApiFertilizerRecommendation[]>('/recommendations/bulk/', {
      ward_id: wardId,
      crop_ids: cropIds,
      // soil_test_id: soilTestId,
    }),
  
  // Get all available fertilizers
  getAllFertilizers: () => 
    api.get<ApiFertilizer[]>('/fertilizers/'),
  
  // Get fertilizers suitable for a specific crop
  getFertilizersForCrop: (cropId: string) => 
    api.get<ApiFertilizer[]>(`/fertilizers/?crop=${encodeURIComponent(cropId)}`),
  
  // Get saved recommendations history
  getSavedRecommendations: (wardId?: number) => {
    const params = wardId ? `?ward_id=${wardId}` : '';
    return api.get<ApiFertilizerRecommendation[]>(`/recommendations/${params}`);
  },
  
  // Save a recommendation
  saveRecommendation: (recommendationId: string) => 
    api.post<void>(`/recommendations/${recommendationId}/save/`, {}),
};
