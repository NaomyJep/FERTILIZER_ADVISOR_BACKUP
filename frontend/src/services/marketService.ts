// Market Service for fertilizer pricing and market data
import { api } from './api';
import type { 
  ApiMarket, 
  ApiFertilizerPrice, 
  ApiMarketPriceComparison,
  ApiPaginatedResponse 
} from '@/types/api';

// ============ Market Endpoints ============

export const marketService = {
  // Get all markets, optionally filtered by county/sub-county
  getMarkets: async (params?: {
    county_id?: number;
    sub_county_id?: number;
    ward_id?: number;
    market_type?: string;
    latitude?: number;
    longitude?: number;
  }): Promise<ApiMarket[]> => {
    const queryParams = new URLSearchParams();
    if (params?.county_id) queryParams.append('county_id', params.county_id.toString());
    if (params?.sub_county_id) queryParams.append('sub_county_id', params.sub_county_id.toString());
    if (params?.ward_id) queryParams.append('ward_id', params.ward_id.toString());
    if (params?.market_type) queryParams.append('market_type', params.market_type);
    if (params?.latitude) queryParams.append('latitude', params.latitude.toString());
    if (params?.longitude) queryParams.append('longitude', params.longitude.toString());
    
    const query = queryParams.toString();
    return api.get<ApiMarket[]>(`/markets/${query ? `?${query}` : ''}`);
  },

  // Get market by ID
  getMarket: async (id: number): Promise<ApiMarket> => {
    return api.get<ApiMarket>(`/markets/${id}/`);
  },

  // Get fertilizer prices at markets near a location
  getFertilizerPrices: async (params: {
    county_id?: number;
    sub_county_id?: number;
    ward_id?: number;
    fertilizer_id?: number;
    latitude?: number;
    longitude?: number;
  }): Promise<ApiFertilizerPrice[]> => {
    const queryParams = new URLSearchParams();
    if (params.county_id) queryParams.append('county_id', params.county_id.toString());
    if (params.sub_county_id) queryParams.append('sub_county_id', params.sub_county_id.toString());
    if (params.ward_id) queryParams.append('ward_id', params.ward_id.toString());
    if (params.fertilizer_id) queryParams.append('fertilizer_id', params.fertilizer_id.toString());
    if (params.latitude) queryParams.append('latitude', params.latitude.toString());
    if (params.longitude) queryParams.append('longitude', params.longitude.toString());
    
    return api.get<ApiFertilizerPrice[]>(`/markets/prices/?${queryParams.toString()}`);
  },

  // Compare prices for a fertilizer across markets
  comparePrices: async (params: {
    fertilizer_id: number;
    county_id?: number;
    sub_county_id?: number;
  }): Promise<ApiMarketPriceComparison> => {
    const queryParams = new URLSearchParams();
    queryParams.append('fertilizer_id', params.fertilizer_id.toString());
    if (params.county_id) queryParams.append('county_id', params.county_id.toString());
    if (params.sub_county_id) queryParams.append('sub_county_id', params.sub_county_id.toString());
    
    return api.get<ApiMarketPriceComparison>(`/markets/compare-prices/?${queryParams.toString()}`);
  },

  // Get nearest markets with fertilizer availability
  getNearestMarkets: async (params: {
    latitude: number;
    longitude: number;
    limit?: number;
    fertilizer_id?: number;
  }): Promise<ApiMarket[]> => {
    const queryParams = new URLSearchParams();
    queryParams.append('latitude', params.latitude.toString());
    queryParams.append('longitude', params.longitude.toString());
    if (params.limit) queryParams.append('limit', params.limit.toString());
    if (params.fertilizer_id) queryParams.append('fertilizer_id', params.fertilizer_id.toString());
    
    return api.get<ApiMarket[]>(`/markets/nearest/?${queryParams.toString()}`);
  },
};
