
from django.views.generic import TemplateView

from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response


from rest_framework.views import APIView
from rest_framework.response import Response
from django.db.models import Q
from django.shortcuts import get_object_or_404
import math

from apps.core.models import (
    County, SubCounty, Ward,
    CropCategory, Crop,
    SeasonalPattern, ClimateData,
    SoilTest, Fertilizer,
    FertilizerRecommendation, CropSuitability,
    Market, FertilizerPrice,
    DistributionCentre, CentreProduceMarket, CentreFertilizerStock,
    SoilTestingCentre
)
from apps.core.serializers import (
    CountySerializer, FeedbackSerializer, SubCountySerializer, WardSerializer,
    CropCategorySerializer, CropSerializer, CropListSerializer,
    SeasonalPatternSerializer, ClimateDataSerializer,
    SoilTestSerializer, SoilTestInputSerializer,
    FertilizerSerializer,
    FertilizerRecommendationSerializer, FertilizerRecommendationInputSerializer,
    BulkRecommendationInputSerializer, CropSuitabilitySerializer,
    MarketSerializer, FertilizerPriceSerializer,
    DistributionCentreSerializer, CentreProduceMarketSerializer, CentreFertilizerStockSerializer,
    SoilTestingCentreSerializer, FeedbackSerializer
)

class FrontendView(TemplateView):
    """Serve the React frontend - used as catch-all for SPA routing"""
    template_name = 'frontend/index.html' # calls from config/templates/frontend/index.html 
                                            # (NB: copy content from frontend/dist/index.html and place in this index)


# ============ Location ViewSets ============

class CountyViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for County operations"""
    queryset = County.objects.all()
    serializer_class = CountySerializer
    
    @action(detail=True, methods=['get'])
    def sub_counties(self, request, pk=None):
        """Get all sub-counties for a county"""
        county = self.get_object()
        sub_counties = county.sub_counties.all()
        serializer = SubCountySerializer(sub_counties, many=True)
        return Response(serializer.data)


class SubCountyViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for SubCounty operations"""
    queryset = SubCounty.objects.select_related('county').all()
    serializer_class = SubCountySerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        county = self.request.query_params.get('county')
        if county:
            queryset = queryset.filter(county__name__iexact=county)
        return queryset
    
    @action(detail=True, methods=['get'])
    def wards(self, request, pk=None):
        """Get all wards for a sub-county"""
        sub_county = self.get_object()
        wards = sub_county.wards.all()
        serializer = WardSerializer(wards, many=True)
        return Response(serializer.data)


class WardViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Ward operations"""
    print("Ward viewset reached")
    queryset = Ward.objects.select_related('sub_county', 'sub_county__county').all()
    serializer_class = WardSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        sub_county = self.request.query_params.get('sub_county')
        if sub_county:
            queryset = queryset.filter(sub_county__name__iexact=sub_county)
        return queryset
    
    @action(detail=True, methods=['get'])
    def climate(self, request, pk=None):
        """Get climate data for a ward"""
        ward = self.get_object()
        try:
            climate = ward.climate_data
            serializer = ClimateDataSerializer(climate)
            return Response(serializer.data)
        except ClimateData.DoesNotExist:
            # Try to build from seasonal pattern
            try:
                pattern = ward.seasonal_pattern
                data = {
                    'ward_id': ward.id,
                    'ward_name': ward.name,
                    'county_name': ward.county_name,
                    'average_rainfall': float(pattern.annual_rainfall_mm),
                    'average_temperature': float(pattern.temp_avg),
                    'max_temperature': float(pattern.temp_max),
                    'min_temperature': float(pattern.temp_min),
                    'average_elevation': pattern.elevation_m,
                    'average_ph': float(pattern.soil_ph_avg),
                    'climate_zone': pattern.climate_zone,
                    'climate_type': pattern.climate_zone,
                    'growing_conditions': 'Based on seasonal patterns'
                }
                return Response(data)
            except SeasonalPattern.DoesNotExist:
                return Response(
                    {'error': 'No climate data available for this ward'},
                    status=status.HTTP_404_NOT_FOUND
                )
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search wards by name"""
        query = request.query_params.get('q', '')
        if len(query) < 2:
            return Response([])
        
        wards = self.get_queryset().filter(
            Q(name__icontains=query) |
            Q(sub_county__name__icontains=query) |
            Q(sub_county__county__name__icontains=query)
        )[:20]
        serializer = self.get_serializer(wards, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def nearest(self, request):
        """Find nearest ward to given coordinates"""
        lat = request.query_params.get('lat')
        lng = request.query_params.get('lng')
        
        if not lat or not lng:
            return Response(
                {'error': 'lat and lng parameters required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            lat = float(lat)
            lng = float(lng)
        except ValueError:
            return Response(
                {'error': 'Invalid coordinates'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Simple distance calculation (for more accuracy, use PostGIS)
        wards = self.get_queryset()
        nearest = None
        min_distance = float('inf')
        
        for ward in wards:
            distance = math.sqrt(
                (float(ward.latitude) - lat) ** 2 +
                (float(ward.longitude) - lng) ** 2
            )
            if distance < min_distance:
                min_distance = distance
                nearest = ward
        
        if nearest:
            serializer = self.get_serializer(nearest)
            return Response(serializer.data)
        
        return Response(
            {'error': 'No wards found'},
            status=status.HTTP_404_NOT_FOUND
        )


# ============ Crop ViewSets ============

class CropCategoryViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for CropCategory operations"""
    queryset = CropCategory.objects.all()
    serializer_class = CropCategorySerializer


class CropViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Crop operations"""
    queryset = Crop.objects.select_related('category').all()
    serializer_class = CropSerializer
    lookup_field = 'pk'
    
    def get_queryset(self):
        queryset = super().get_queryset()
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category_id=category)
        return queryset
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search crops by name"""
        query = request.query_params.get('q', '')
        if len(query) < 2:
            return Response([])
        
        crops = self.get_queryset().filter(name__icontains=query)[:20]
        serializer = CropListSerializer(crops, many=True)
        return Response(serializer.data)
    
    @action(detail=True, methods=['get'])
    def suitability(self, request, pk=None):
        """Get crop suitability for a specific ward"""
        crop = self.get_object()
        ward_id = request.query_params.get('ward_id')
        
        if not ward_id:
            return Response(
                {'error': 'ward_id parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            suitability = CropSuitability.objects.get(crop=crop, ward_id=ward_id)
            serializer = CropSuitabilitySerializer(suitability)
            return Response(serializer.data)
        except CropSuitability.DoesNotExist:
            # Return computed suitability
            return Response({
                'crop_id': crop.id,
                'crop_name': crop.name,
                'suitability_score': 70,  # Default
                'climate_match': 70,
                'soil_compatibility': 70,
                'seasonal_fit': 70,
                'recommendation': 'Suitability data not yet computed for this location.',
                'optimal_planting_window': {
                    'long_rains': 'March-April',
                    'short_rains': 'October-November'
                }
            })
    
    @action(detail=False, methods=['get'])
    def suitable_for_ward(self, request):
        """Get all suitable crops for a ward"""
        ward_id = request.query_params.get('ward_id')
        
        if not ward_id:
            return Response(
                {'error': 'ward_id parameter required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        suitabilities = CropSuitability.objects.filter(
            ward_id=ward_id
        ).select_related('crop').order_by('-suitability_score')
        
        serializer = CropSuitabilitySerializer(suitabilities, many=True)
        return Response(serializer.data)


# ============ Fertilizer ViewSet ============

class FertilizerViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Fertilizer operations"""
    queryset = Fertilizer.objects.prefetch_related('recommended_crops').all()
    serializer_class = FertilizerSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        crop = self.request.query_params.get('crop')
        if crop:
            queryset = queryset.filter(recommended_crops__id=crop)
        return queryset


# ============ Soil Test ViewSet ============

class SoilTestViewSet(viewsets.ModelViewSet):
    """ViewSet for SoilTest CRUD operations"""
    queryset = SoilTest.objects.select_related('ward').all()
    
    def get_serializer_class(self):
        if self.action in ['create', 'update', 'partial_update']:
            return SoilTestInputSerializer
        return SoilTestSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        ward_id = self.request.query_params.get('ward_id')
        if ward_id:
            queryset = queryset.filter(ward_id=ward_id)
        return queryset
    
    @action(detail=False, methods=['get'])
    def latest(self, request):
        """Get latest soil test for a field"""
        ward_id = request.query_params.get('ward_id')
        field_name = request.query_params.get('field_name')
        
        if not ward_id or not field_name:
            return Response(
                {'error': 'ward_id and field_name parameters required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        soil_test = self.get_queryset().filter(
            ward_id=ward_id,
            field_name__iexact=field_name
        ).order_by('-test_date', '-created_at').first()
        
        if soil_test:
            serializer = SoilTestSerializer(soil_test)
            return Response(serializer.data)
        
        return Response(
            {'error': 'No soil test found'},
            status=status.HTTP_404_NOT_FOUND
        )


# ============ Recommendation ViewSet ============

class RecommendationViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Fertilizer Recommendation operations"""
    queryset = FertilizerRecommendation.objects.select_related(
        'crop', 'ward'
    ).all()
    serializer_class = FertilizerRecommendationSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        ward_id = self.request.query_params.get('ward_id')
        if ward_id:
            queryset = queryset.filter(ward_id=ward_id)
        return queryset.filter(saved=True)
    
    @action(detail=False, methods=['post'])
    def generate(self, request):
        """Generate a fertilizer recommendation"""
        serializer = FertilizerRecommendationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        
        # Get crop and ward
        crop = get_object_or_404(Crop, pk=data['crop_id'])
        ward = get_object_or_404(Ward, pk=data['ward_id'])
        
        # Get soil test if provided
        soil_test = None
        if data.get('soil_test_id'):
            soil_test = get_object_or_404(SoilTest, pk=data['soil_test_id'])
        
        # Get soil parameters
        soil_ph = data.get('soil_ph') or (float(soil_test.ph) if soil_test else 6.5)
        soil_n = data.get('soil_nitrogen') or (float(soil_test.nitrogen) if soil_test else 20)
        soil_p = data.get('soil_phosphorus') or (float(soil_test.phosphorus) if soil_test else 15)
        soil_k = data.get('soil_potassium') or (float(soil_test.potassium) if soil_test else 150)
        
        # Find best fertilizer
        fertilizer = self._find_best_fertilizer(crop, soil_n, soil_p, soil_k)
        
        # Calculate suitability
        suitability = self._calculate_suitability(crop, ward, soil_ph, soil_n, soil_p, soil_k)
        
        # Create recommendation
        recommendation = FertilizerRecommendation.objects.create(
            crop=crop,
            ward=ward,
            soil_test=soil_test,
            recommended_fertilizer=fertilizer,
            application_rate=fertilizer.application_rate,
            application_timing=self._get_application_timing(crop),
            estimated_cost_kes=self._calculate_cost(fertilizer),
            expected_yield_increase="15-25%",
            roi="150-200%",
            environmental_notes=self._get_environmental_notes(fertilizer, ward),
            reasoning=self._generate_reasoning(crop, ward, fertilizer, soil_ph, soil_n, soil_p, soil_k),
            suitability_score=suitability['overall'],
            climate_match=suitability['climate'],
            soil_compatibility=suitability['soil'],
            seasonal_fit=suitability['seasonal'],
        )
        
        result_serializer = FertilizerRecommendationSerializer(recommendation)
        return Response(result_serializer.data, status=status.HTTP_201_CREATED)
    
    @action(detail=False, methods=['post'], url_path='bulk')
    def bulk_generate(self, request):
        """
        Generate recommendations for multiple crops
        Endpoint: POST /recommendations/bulk/
        json payload: 
        {
            "ward_id": 1,
            "crop_ids": ["maize", "beans", "sorghum"],
        }
        """
        #################### OLD VERSION ######################
        # serializer = BulkRecommendationInputSerializer(data=request.data)
        # serializer.is_valid(raise_exception=True)
        # data = serializer.validated_data
        # print(f"request.data: {request.data}")

        # ward_id = serializer.validated_data['ward_id']
        # crop_ids = serializer.validated_data['crop_ids']

        # ward = get_object_or_404(Ward, pk=ward_id)
        # print(f"Found ward: {ward.name}")

        # recommendations = []

        # for crop_id in data['crop_ids']:
        #     input_data = {
        #         'ward_id': data['ward_id'],
        #         'crop_id': crop_id,
        #         # 'soil_test_id': data.get('soil_test_id'),
        #     }
        #     input_serializer = FertilizerRecommendationInputSerializer(data=input_data)
        #     if input_serializer.is_valid():
        #         # Reuse generate logic
        #         request._request.data = input_data
        #         response = self.generate(request)
        #         if response.status_code == 201:
        #             recommendations.append(response.data)

        # print(f"BULK RESPONSE: {recommendations}")
        # return Response(recommendations)
        #################### OLD VERSION ######################
        
        serializer = BulkRecommendationInputSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data
        print(f"request.data: {request.data}")

        ward_id = request.data.get("ward_id")
        crop_ids = request.data.get("crop_ids", [])
        # mode = request.data.get("mode", "fetch")

        ward = get_object_or_404(Ward, pk=ward_id)
        print(f"Found ward: {ward.name}")

        if not ward_id or not crop_ids:
            return Response(
                {"detail": "ward_id and crop_ids are required"},
                status=400
            )

        ward = get_object_or_404(Ward, pk=ward_id)

        # FETCH EXISTING
        existing = FertilizerRecommendation.objects.all().filter(
            # ward_id=ward_id,
            crop__id__in=crop_ids,
        #     # saved=True
        )
        # existing = FertilizerRecommendation.objects.filter(
        #     ward_id=ward_id,
        #     crop__id__in=crop_ids,
        #     # saved=True
        # )
        print("existing: ", existing)

        existing_map = {rec.crop.id: rec for rec in existing}
        results = []

        # FETCH MODE (default)
        # if mode == "fetch":
        serializer = FertilizerRecommendationSerializer(existing, many=True)
        return Response(serializer.data)

        # GENERATE MODE (explicit only) - i dont need this!!
        # for crop_id in crop_ids:
        #     if crop_id in existing_map:
        #         results.append(existing_map[crop_id])
        #         continue

        #     crop = get_object_or_404(Crop, pk=crop_id)

        #     rec = self._generate_recommendation(
        #         crop=crop,
        #         ward=ward
        #     )
        #     results.append(rec)

        # serializer = FertilizerRecommendationSerializer(results, many=True)
        # return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def save_recommendation(self, request, pk=None):
        """Mark a recommendation as saved"""
        recommendation = self.get_object()
        recommendation.saved = True
        recommendation.save()
        return Response({'status': 'saved'})
    
    # Helper methods for recommendation generation
    def _find_best_fertilizer(self, crop, n, p, k):
        """Find the best fertilizer based on crop and soil nutrients"""
        # Try to find crop-specific fertilizer
        fertilizer = Fertilizer.objects.filter(
            recommended_crops=crop
        ).first()
        
        if not fertilizer:
            # Find based on nutrient needs
            if n < 20:
                fertilizer = Fertilizer.objects.filter(
                    nitrogen_percent__gte=20
                ).first()
            elif p < 15:
                fertilizer = Fertilizer.objects.filter(
                    phosphorus_percent__gte=15
                ).first()
            else:
                fertilizer = Fertilizer.objects.first()
        
        return fertilizer or Fertilizer.objects.first()
    
    def _calculate_suitability(self, crop, ward, ph, n, p, k):
        """Calculate suitability scores"""
        # Simplified scoring logic
        climate_score = 75
        soil_score = 70
        seasonal_score = 80
        
        # Adjust based on pH
        if 6.0 <= ph <= 7.5:
            soil_score += 10
        elif ph < 5.5 or ph > 8.0:
            soil_score -= 15
        
        # Adjust based on nutrients
        if n >= 20 and p >= 15 and k >= 100:
            soil_score += 10
        
        overall = int((climate_score + soil_score + seasonal_score) / 3)
        
        return {
            'overall': overall,
            'climate': climate_score,
            'soil': soil_score,
            'seasonal': seasonal_score,
        }
    
    def _get_application_timing(self, crop):
        """Get application timing based on crop"""
        return "Apply at planting and as top-dressing 4-6 weeks after emergence"
    
    def _calculate_cost(self, fertilizer):
        """Calculate estimated cost for standard application"""
        # Assume 100 kg for half hectare
        return float(fertilizer.price_per_kg_kes) * 100
    
    def _get_environmental_notes(self, fertilizer, ward):
        """Generate environmental notes"""
        if fertilizer.type == 'organic':
            return "Organic fertilizer - environmentally friendly choice. Apply away from water sources."
        return "Apply during dry conditions to prevent runoff. Avoid over-application near water bodies."
    
    def _generate_reasoning(self, crop, ward, fertilizer, ph, n, p, k):
        """Generate explanation for the recommendation"""
        reasons = []
        
        reasons.append(f"{fertilizer.name} is recommended for {crop.name} in {ward.name}.")
        
        if n < 20:
            reasons.append(f"Soil nitrogen is low ({n} mg/kg), requiring nitrogen supplementation.")
        if p < 15:
            reasons.append(f"Phosphorus levels ({p} mg/kg) indicate need for P fertilization.")
        if k < 100:
            reasons.append(f"Potassium is below optimal ({k} mg/kg).")
        
        if ph < 6.0:
            reasons.append("Consider liming to raise soil pH for better nutrient availability.")
        elif ph > 7.5:
            reasons.append("High pH may limit micronutrient availability - monitor for deficiencies.")
        
        return " ".join(reasons)


# ============ Market ViewSets ============

class MarketViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Market operations"""
    queryset = Market.objects.select_related('county', 'sub_county', 'ward').all()
    serializer_class = MarketSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Filter by county
        county_id = self.request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(county_id=county_id)
        
        # Filter by sub-county
        sub_county_id = self.request.query_params.get('sub_county_id')
        if sub_county_id:
            queryset = queryset.filter(sub_county_id=sub_county_id)
        
        # Filter by market type
        market_type = self.request.query_params.get('market_type')
        if market_type:
            queryset = queryset.filter(market_type=market_type)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def prices(self, request):
        """Get fertilizer prices at markets"""
        queryset = FertilizerPrice.objects.select_related(
            'market', 'market__county', 'fertilizer'
        ).all()
        
        # Filter by county
        county_id = request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(market__county_id=county_id)
        
        # Filter by fertilizer
        fertilizer_id = request.query_params.get('fertilizer_id')
        if fertilizer_id:
            queryset = queryset.filter(fertilizer_id=fertilizer_id)
        
        serializer = FertilizerPriceSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def compare_prices(self, request):
        """Compare prices for a fertilizer across markets"""
        fertilizer_id = request.query_params.get('fertilizer_id')
        if not fertilizer_id:
            return Response(
                {'error': 'fertilizer_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        prices = FertilizerPrice.objects.filter(
            fertilizer_id=fertilizer_id
        ).select_related('market', 'fertilizer')
        
        county_id = request.query_params.get('county_id')
        if county_id:
            prices = prices.filter(market__county_id=county_id)
        
        serializer = FertilizerPriceSerializer(prices, many=True)
        
        if prices.exists():
            price_values = [p.price_per_50kg_kes for p in prices]
            return Response({
                'fertilizer_id': int(fertilizer_id),
                'fertilizer_name': prices.first().fertilizer.name,
                'prices': serializer.data,
                'lowest_price': min(price_values),
                'highest_price': max(price_values),
                'average_price': sum(price_values) / len(price_values),
            })
        
        return Response({
            'fertilizer_id': int(fertilizer_id),
            'prices': [],
            'lowest_price': 0,
            'highest_price': 0,
            'average_price': 0,
        })
    
    @action(detail=False, methods=['get'])
    def nearest(self, request):
        """Get nearest markets based on coordinates"""
        lat = request.query_params.get('latitude')
        lng = request.query_params.get('longitude')
        limit = int(request.query_params.get('limit', 10))
        
        if not lat or not lng:
            return Response(
                {'error': 'latitude and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lat, lng = float(lat), float(lng)
        markets = Market.objects.all()
        
        # Calculate distances and sort
        markets_with_distance = []
        for market in markets:
            distance = self._calculate_distance(
                lat, lng,
                float(market.latitude), float(market.longitude)
            )
            markets_with_distance.append((market, distance))
        
        markets_with_distance.sort(key=lambda x: x[1])
        nearest = markets_with_distance[:limit]
        
        # Add distance to serialized data
        result = []
        for market, distance in nearest:
            data = MarketSerializer(market).data
            data['distance_km'] = round(distance, 2)
            result.append(data)
        
        return Response(result)
    
    def _calculate_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance between two coordinates using Haversine formula"""
        R = 6371  # Earth's radius in km
        
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = math.sin(delta_lat/2)**2 + \
            math.cos(lat1_rad) * math.cos(lat2_rad) * \
            math.sin(delta_lon/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        return R * c


# ============ Distribution Centre ViewSets ============

class DistributionCentreViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Distribution Centre operations"""
    queryset = DistributionCentre.objects.select_related('county', 'sub_county', 'ward').all()
    serializer_class = DistributionCentreSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        county_id = self.request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(county_id=county_id)
        
        sub_county_id = self.request.query_params.get('sub_county_id')
        if sub_county_id:
            queryset = queryset.filter(sub_county_id=sub_county_id)
        
        centre_type = self.request.query_params.get('centre_type')
        if centre_type:
            queryset = queryset.filter(centre_type=centre_type)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def produce_markets(self, request):
        """Get produce buying markets"""
        queryset = CentreProduceMarket.objects.select_related(
            'centre', 'crop'
        ).all()
        
        crop_id = request.query_params.get('crop_id')
        if crop_id:
            queryset = queryset.filter(crop_id=crop_id)
        
        county_id = request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(centre__county_id=county_id)
        
        serializer = CentreProduceMarketSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def fertilizer_stock(self, request):
        """Get fertilizer stock at centres"""
        queryset = CentreFertilizerStock.objects.select_related(
            'centre', 'fertilizer'
        ).all()
        
        fertilizer_id = request.query_params.get('fertilizer_id')
        if fertilizer_id:
            queryset = queryset.filter(fertilizer_id=fertilizer_id)
        
        availability = request.query_params.get('availability_status')
        if availability:
            queryset = queryset.filter(availability_status=availability)
        
        county_id = request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(centre__county_id=county_id)
        
        serializer = CentreFertilizerStockSerializer(queryset, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def nearest_produce_markets(self, request):
        """Get nearest produce markets for a crop"""
        crop_id = request.query_params.get('crop_id')
        lat = request.query_params.get('latitude')
        lng = request.query_params.get('longitude')
        limit = int(request.query_params.get('limit', 10))
        
        if not crop_id or not lat or not lng:
            return Response(
                {'error': 'crop_id, latitude, and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lat, lng = float(lat), float(lng)
        markets = CentreProduceMarket.objects.filter(
            crop_id=crop_id
        ).select_related('centre')
        
        markets_with_distance = []
        for market in markets:
            distance = self._calculate_distance(
                lat, lng,
                float(market.centre.latitude), float(market.centre.longitude)
            )
            markets_with_distance.append((market, distance))
        
        markets_with_distance.sort(key=lambda x: x[1])
        nearest = markets_with_distance[:limit]
        
        result = []
        for market, distance in nearest:
            data = CentreProduceMarketSerializer(market).data
            data['distance_km'] = round(distance, 2)
            result.append(data)
        
        return Response(result)
    
    @action(detail=False, methods=['get'])
    def fertilizer_availability(self, request):
        """Get centres with specific fertilizer in stock"""
        fertilizer_id = request.query_params.get('fertilizer_id')
        if not fertilizer_id:
            return Response(
                {'error': 'fertilizer_id is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        stocks = CentreFertilizerStock.objects.filter(
            fertilizer_id=fertilizer_id,
            availability_status__in=['available', 'limited_stock']
        ).select_related('centre', 'fertilizer')
        
        serializer = CentreFertilizerStockSerializer(stocks, many=True)
        return Response(serializer.data)
    
    def _calculate_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance using Haversine formula"""
        R = 6371
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = math.sin(delta_lat/2)**2 + \
            math.cos(lat1_rad) * math.cos(lat2_rad) * \
            math.sin(delta_lon/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        return R * c


# ============ Soil Testing Centre ViewSets ============

class SoilTestingCentreViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for Soil Testing Centre operations"""
    queryset = SoilTestingCentre.objects.select_related('county', 'sub_county').all()
    serializer_class = SoilTestingCentreSerializer
    
    def get_queryset(self):
        queryset = super().get_queryset()
        
        county_id = self.request.query_params.get('county_id')
        if county_id:
            queryset = queryset.filter(county_id=county_id)
        
        sub_county_id = self.request.query_params.get('sub_county_id')
        if sub_county_id:
            queryset = queryset.filter(sub_county_id=sub_county_id)
        
        centre_type = self.request.query_params.get('centre_type')
        if centre_type:
            queryset = queryset.filter(centre_type=centre_type)
        
        return queryset
    
    @action(detail=False, methods=['get'])
    def nearest(self, request):
        """Get nearest soil testing centres"""
        lat = request.query_params.get('latitude')
        lng = request.query_params.get('longitude')
        limit = int(request.query_params.get('limit', 10))
        
        if not lat or not lng:
            return Response(
                {'error': 'latitude and longitude are required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        lat, lng = float(lat), float(lng)
        centres = SoilTestingCentre.objects.all()
        
        centres_with_distance = []
        for centre in centres:
            distance = self._calculate_distance(
                lat, lng,
                float(centre.latitude), float(centre.longitude)
            )
            centres_with_distance.append((centre, distance))
        
        centres_with_distance.sort(key=lambda x: x[1])
        nearest = centres_with_distance[:limit]
        
        result = []
        for centre, distance in nearest:
            data = SoilTestingCentreSerializer(centre).data
            data['distance_km'] = round(distance, 2)
            result.append(data)
        
        return Response(result)
    
    @action(detail=False, methods=['get'])
    def search(self, request):
        """Search soil testing centres by name or service"""
        query = request.query_params.get('q', '')
        
        if len(query) < 2:
            return Response([])
        
        centres = SoilTestingCentre.objects.filter(
            Q(name__icontains=query) |
            Q(services_offered__icontains=query) |
            Q(accreditation__icontains=query)
        )
        
        serializer = SoilTestingCentreSerializer(centres, many=True)
        return Response(serializer.data)
    
    def _calculate_distance(self, lat1, lon1, lat2, lon2):
        """Calculate distance using Haversine formula"""
        R = 6371
        lat1_rad = math.radians(lat1)
        lat2_rad = math.radians(lat2)
        delta_lat = math.radians(lat2 - lat1)
        delta_lon = math.radians(lon2 - lon1)
        
        a = math.sin(delta_lat/2)**2 + \
            math.cos(lat1_rad) * math.cos(lat2_rad) * \
            math.sin(delta_lon/2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1-a))
        
        return R * c


class FeedbackCreateView(APIView):
    permission_classes = []  # no permission classes, its a public endpoint 

    def post(self, request):
        serializer = FeedbackSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        return Response(
            {"message": "Feedback submitted successfully"},
            status=status.HTTP_201_CREATED
        )