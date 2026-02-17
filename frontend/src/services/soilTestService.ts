// Soil Test API Service
import { api } from './api';
import type { 
  ApiSoilTest, 
  ApiSoilTestInput 
} from '@/types/api';

export const soilTestService = {
  // Submit a new soil test
  createSoilTest: (data: ApiSoilTestInput) => 
    api.post<ApiSoilTest>('/soil-tests/', data),
  
  // Get all soil tests for a ward
  getSoilTestsByWard: (wardId: number) => 
    api.get<ApiSoilTest[]>(`/soil-tests/?ward_id=${wardId}`),
  
  // Get a specific soil test
  getSoilTest: (testId: number) => 
    api.get<ApiSoilTest>(`/soil-tests/${testId}/`),
  
  // Update a soil test
  updateSoilTest: (testId: number, data: Partial<ApiSoilTestInput>) => 
    api.patch<ApiSoilTest>(`/soil-tests/${testId}/`, data),
  
  // Delete a soil test
  deleteSoilTest: (testId: number) => 
    api.delete<void>(`/soil-tests/${testId}/`),
  
  // Get latest soil test for a field
  getLatestForField: (wardId: number, fieldName: string) => 
    api.get<ApiSoilTest>(
      `/soil-tests/latest/?ward_id=${wardId}&field_name=${encodeURIComponent(fieldName)}`
    ),
};
