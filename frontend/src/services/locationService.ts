// Location API Service
import { api } from './api';
import type { 
  ApiCounty, 
  ApiSubCounty, 
  ApiWard,
  ApiClimateData 
} from '@/types/api';

export const locationService = {
  // Fetch all counties
  getCounties: () => 
    api.get<ApiCounty[]>('/locations/counties/'),
  
  // Fetch sub-counties by county ID
  getSubCountiesByCounty: (countyId: number) => 
    api.get<ApiSubCounty[]>(`/locations/counties/${countyId}/sub-counties/`),
  
  // Fetch sub-counties by county name
  getSubCountiesByCountyName: (countyName: string) => 
    api.get<ApiSubCounty[]>(`/locations/sub-counties/?county=${encodeURIComponent(countyName)}`),
  
  // Fetch wards by sub-county ID
  getWardsBySubCounty: (subCountyId: number) => 
    api.get<ApiWard[]>(`/locations/sub-counties/${subCountyId}/wards/`),
  
  // Fetch wards by sub-county name
  getWardsBySubCountyName: (subCountyName: string) => 
    api.get<ApiWard[]>(`/locations/wards/?sub_county=${encodeURIComponent(subCountyName)}`),
  
  // Get ward details by ID
  getWard: (wardId: number) => 
    api.get<ApiWard>(`/locations/wards/${wardId}/`),
  
  // Get climate data for a ward
  getClimateData: (wardId: number) => 
    api.get<ApiClimateData>(`/locations/wards/${wardId}/climate/`),
  
  // Search wards by name
  searchWards: (query: string) => 
    api.get<ApiWard[]>(`/locations/wards/search/?q=${encodeURIComponent(query)}`),
  
  // Get nearest ward by coordinates
  getNearestWard: (latitude: number, longitude: number) => 
    api.get<ApiWard>(`/locations/wards/nearest/?lat=${latitude}&lng=${longitude}`),
};
