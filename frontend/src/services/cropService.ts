// Crop API Service
import { api } from './api';
import type { 
  ApiCrop, 
  ApiCropCategory,
  ApiCropSuitability 
} from '@/types/api';

export const cropService = {
  // Fetch all crop categories
  getCategories: () => 
    // api.get<ApiCropCategory[]>('/crops/categories/'), # TODO: doesnt load any data, should delete - check for breaking changes
    api.get<ApiCropCategory[]>('/crop-categories/'),
  
  // Fetch all crops
  getAllCrops: () => 
    api.get<ApiCrop[]>('/crops/'),
  
  // Fetch crops by category
  getCropsByCategory: (categoryId: string) => {
    console.log("categoryId: ", categoryId)
    const url = `/crops/?category=${encodeURIComponent(categoryId)}`;
    const promise = api.get<ApiCrop[]>(url);
    console.log(`getCropsByCategory called with ${categoryId}, promise:`, promise);
    return promise;
  },
  
  // Get single crop details
  getCrop: (cropId: string) => 
    api.get<ApiCrop>(`/crops/${cropId}/`),
  
  // Search crops by name
  searchCrops: (query: string) => 
    api.get<ApiCrop[]>(`/crops/search/?q=${encodeURIComponent(query)}`),
  
  // Get crop suitability for a specific ward
  getCropSuitability: (cropId: string, wardId: number) => 
    api.get<ApiCropSuitability>(`/crops/${cropId}/suitability/?ward_id=${wardId}`),
  
  // Get all suitable crops for a ward
  getSuitableCropsForWard: (wardId: number) => 
    api.get<ApiCropSuitability[]>(`/crops/suitable/?ward_id=${wardId}`),
};
