// Distribution Centre Service for market access and fertilizer availability
import { api } from "./api";
import type {
  ApiDistributionCentre,
  ApiCentreProduceMarket,
  ApiCentreFertilizerStock,
} from "@/types/api";

// ============ Distribution Centre Endpoints ============

export const distributionCentreService = {
  // Get all distribution centres, optionally filtered by location
  getCentres: async (params?: {
    county_id?: number;
    sub_county_id?: number;
    ward_id?: number;
    centre_type?: string;
    latitude?: number;
    longitude?: number;
  }): Promise<ApiDistributionCentre[]> => {
    const queryParams = new URLSearchParams();
    if (params?.county_id) queryParams.append("county_id", params.county_id.toString());
    if (params?.sub_county_id)
      queryParams.append("sub_county_id", params.sub_county_id.toString());
    if (params?.ward_id) queryParams.append("ward_id", params.ward_id.toString());
    if (params?.centre_type) queryParams.append("centre_type", params.centre_type);
    if (params?.latitude) queryParams.append("latitude", params.latitude.toString());
    if (params?.longitude) queryParams.append("longitude", params.longitude.toString());

    const query = queryParams.toString();
    return api.get<ApiDistributionCentre[]>(
      `/distribution-centres/${query ? `?${query}` : ""}`,
    );
  },

  // Get centre by ID
  getCentre: async (id: number): Promise<ApiDistributionCentre> => {
    return api.get<ApiDistributionCentre>(`/distribution-centres/${id}/`);
  },

  // Get produce markets (where farmers can sell crops)
  getProduceMarkets: async (params: {
    crop_id?: string;
    county_id?: number;
    sub_county_id?: number;
    latitude?: number;
    longitude?: number;
  }): Promise<ApiCentreProduceMarket[]> => {
    const queryParams = new URLSearchParams();
    if (params.crop_id) queryParams.append("crop_id", params.crop_id);
    if (params.county_id) queryParams.append("county_id", params.county_id.toString());
    if (params.sub_county_id)
      queryParams.append("sub_county_id", params.sub_county_id.toString());
    if (params.latitude) queryParams.append("latitude", params.latitude.toString());
    if (params.longitude) queryParams.append("longitude", params.longitude.toString());

    return api.get<ApiCentreProduceMarket[]>(
      `/distribution-centres/produce-markets/?${queryParams.toString()}`,
    );
  },

  // Get fertilizer stock at centres
  getFertilizerStock: async (params: {
    fertilizer_id?: number;
    county_id?: number;
    sub_county_id?: number;
    availability_status?: "available" | "limited_stock" | "out_of_stock";
  }): Promise<ApiCentreFertilizerStock[]> => {
    const queryParams = new URLSearchParams();
    if (params.fertilizer_id)
      queryParams.append("fertilizer_id", params.fertilizer_id.toString());
    if (params.county_id) queryParams.append("county_id", params.county_id.toString());
    if (params.sub_county_id)
      queryParams.append("sub_county_id", params.sub_county_id.toString());
    if (params.availability_status)
      queryParams.append("availability_status", params.availability_status);

    return api.get<ApiCentreFertilizerStock[]>(
      `/distribution-centres/fertilizer-stock/?${queryParams.toString()}`,
    );
  },

  // Get nearest centres that buy a specific crop
  getNearestProduceMarkets: async (params: {
    crop_id: string;
    latitude: number;
    longitude: number;
    limit?: number;
  }): Promise<ApiCentreProduceMarket[]> => {
    const queryParams = new URLSearchParams();
    queryParams.append("crop_id", params.crop_id);
    queryParams.append("latitude", params.latitude.toString());
    queryParams.append("longitude", params.longitude.toString());
    if (params.limit) queryParams.append("limit", params.limit.toString());

    return api.get<ApiCentreProduceMarket[]>(
      `/distribution-centres/nearest-produce-markets/?${queryParams.toString()}`,
    );
  },

  // Get centres with specific fertilizer in stock
  getCentresWithFertilizer: async (params: {
    fertilizer_id: number;
    latitude?: number;
    longitude?: number;
    limit?: number;
  }): Promise<ApiCentreFertilizerStock[]> => {
    const queryParams = new URLSearchParams();
    queryParams.append("fertilizer_id", params.fertilizer_id.toString());
    if (params.latitude) queryParams.append("latitude", params.latitude.toString());
    if (params.longitude) queryParams.append("longitude", params.longitude.toString());
    if (params.limit) queryParams.append("limit", params.limit.toString());

    return api.get<ApiCentreFertilizerStock[]>(
      `/distribution-centres/fertilizer-availability/?${queryParams.toString()}`,
    );
  },
};
