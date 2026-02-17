// Soil Testing Centre Service
import { api } from './api';
import type { ApiSoilTestingCentre } from '@/types/api';

// ============ Soil Testing Centre Endpoints ============

export const soilTestingCentreService = {
  // Get all soil testing centres, optionally filtered by location
  getCentres: async (params?: {
    county_id?: number;
    sub_county_id?: number;
    centre_type?: string;
    latitude?: number;
    longitude?: number;
  }): Promise<ApiSoilTestingCentre[]> => {
    const queryParams = new URLSearchParams();
    if (params?.county_id) queryParams.append('county_id', params.county_id.toString());
    if (params?.sub_county_id) queryParams.append('sub_county_id', params.sub_county_id.toString());
    if (params?.centre_type) queryParams.append('centre_type', params.centre_type);
    if (params?.latitude) queryParams.append('latitude', params.latitude.toString());
    if (params?.longitude) queryParams.append('longitude', params.longitude.toString());
    
    const query = queryParams.toString();
    return api.get<ApiSoilTestingCentre[]>(`/soil-testing-centres/${query ? `?${query}` : ''}`);
  },

  // Get centre by ID
  getCentre: async (id: number): Promise<ApiSoilTestingCentre> => {
    return api.get<ApiSoilTestingCentre>(`/soil-testing-centres/${id}/`);
  },

  // Get nearest soil testing centres
  getNearestCentres: async (params: {
    latitude: number;
    longitude: number;
    limit?: number;
  }): Promise<ApiSoilTestingCentre[]> => {
    const queryParams = new URLSearchParams();
    queryParams.append('latitude', params.latitude.toString());
    queryParams.append('longitude', params.longitude.toString());
    if (params.limit) queryParams.append('limit', params.limit.toString());
    
    return api.get<ApiSoilTestingCentre[]>(`/soil-testing-centres/nearest/?${queryParams.toString()}`);
  },

  // Search centres by name or service
  searchCentres: async (query: string): Promise<ApiSoilTestingCentre[]> => {
    return api.get<ApiSoilTestingCentre[]>(`/soil-testing-centres/search/?q=${encodeURIComponent(query)}`);
  },
};
