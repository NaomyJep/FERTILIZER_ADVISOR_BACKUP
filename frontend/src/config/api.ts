// API Configuration for Django Backend
// Set VITE_API_BASE_URL in your environment or update the default value below

export const API_CONFIG = {
  // Base URL for the Django REST API
  // During development: http://localhost:8000/api
  // Production: https://your-django-api.com/api
  baseUrl: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api',
  
  // Request timeout in milliseconds
  timeout: 30000,
  
  // API version prefix
  version: 'v1',
};

// Construct full API URL
export const getApiUrl = (endpoint: string): string => {
  const base = API_CONFIG.baseUrl.endsWith('/') 
    ? API_CONFIG.baseUrl.slice(0, -1) 
    : API_CONFIG.baseUrl;
  const path = endpoint.startsWith('/') ? endpoint : `/${endpoint}`;
  return `${base}${path}`;
};

// Default headers for API requests
export const getDefaultHeaders = (): HeadersInit => ({
  'Content-Type': 'application/json',
  'Accept': 'application/json',
});
