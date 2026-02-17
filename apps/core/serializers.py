


from rest_framework import serializers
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
from apps.core.models import Feedback


# Location Serializers

class CountySerializer(serializers.ModelSerializer):
    """Serializer for County - matches ApiCounty TypeScript interface"""
    
    class Meta:
        model = County
        fields = ['id', 'name', 'code']


class SubCountySerializer(serializers.ModelSerializer):
    """Serializer for SubCounty - matches ApiSubCounty TypeScript interface"""
    county_id = serializers.IntegerField(source='county.id', read_only=True)
    county_name = serializers.CharField(source='county.name', read_only=True)
    
    class Meta:
        model = SubCounty
        fields = ['id', 'name', 'county_id', 'county_name']


class WardSerializer(serializers.ModelSerializer):
    """Serializer for Ward - matches ApiWard TypeScript interface"""
    sub_county_id = serializers.IntegerField(source='sub_county.id', read_only=True)
    sub_county_name = serializers.CharField(source='sub_county.name', read_only=True)
    county_id = serializers.IntegerField(source='sub_county.county.id', read_only=True)
    county_name = serializers.CharField(source='sub_county.county.name', read_only=True)
    latitude = serializers.FloatField()
    longitude = serializers.FloatField()
    
    class Meta:
        model = Ward
        fields = [
            'id', 
            'name', 
            'sub_county_id', 'sub_county_name',
            'county_id', 'county_name',
            'latitude', 'longitude'
        ]


# Crop Serializers

class CropCategorySerializer(serializers.ModelSerializer):
    """Serializer for CropCategory - matches ApiCropCategory TypeScript interface"""
    
    class Meta:
        model = CropCategory
        fields = ['id', 'name', 'description', 'icon', 'color']


class CropSerializer(serializers.ModelSerializer):
    """Serializer for Crop - matches ApiCrop TypeScript interface"""
    category_id = serializers.CharField(source='category.id', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    seasonal_suitability = serializers.SerializerMethodField()
    
    class Meta:
        model = Crop
        fields = [
            'id', 'name', 'icon', 'image',
            'category_id', 'category_name',
            'suitable_regions', 'seasonal_suitability'
        ]
    
    def get_seasonal_suitability(self, obj):
        return {
            'long_rains': obj.suitable_long_rains,
            'short_rains': obj.suitable_short_rains,
        }


class CropListSerializer(serializers.ModelSerializer):
    """Lightweight serializer for crop listings"""
    category_name = serializers.CharField(source='category.name', read_only=True)
    
    class Meta:
        model = Crop
        fields = ['id', 'name', 'icon', 'category_name']


# Climate Serializers

class SeasonalPatternSerializer(serializers.ModelSerializer):
    """Serializer for SeasonalPattern - matches ApiSeasonalPattern TypeScript interface"""
    ward_id = serializers.IntegerField(source='ward.id', read_only=True)
    long_rains = serializers.SerializerMethodField()
    short_rains = serializers.SerializerMethodField()
    temperature_range = serializers.SerializerMethodField()
    
    class Meta:
        model = SeasonalPattern
        fields = [
            'id', 'ward_id',
            'long_rains', 'short_rains',
            'annual_rainfall_mm',
            'temperature_range',
            'elevation_m', 'climate_zone', 'soil_ph_avg'
        ]
    
    def get_long_rains(self, obj):
        return {
            'start_month': obj.long_rains_start_month,
            'end_month': obj.long_rains_end_month,
            'avg_rainfall_mm': float(obj.long_rains_avg_rainfall_mm),
        }
    
    def get_short_rains(self, obj):
        return {
            'start_month': obj.short_rains_start_month,
            'end_month': obj.short_rains_end_month,
            'avg_rainfall_mm': float(obj.short_rains_avg_rainfall_mm),
        }
    
    def get_temperature_range(self, obj):
        return {
            'min': float(obj.temp_min),
            'max': float(obj.temp_max),
            'avg': float(obj.temp_avg),
        }


class ClimateDataSerializer(serializers.ModelSerializer):
    """Serializer for ClimateData - matches ApiClimateData TypeScript interface"""
    ward_id = serializers.IntegerField(source='ward.id', read_only=True)
    ward_name = serializers.CharField(source='ward.name', read_only=True)
    county_name = serializers.CharField(source='ward.county_name', read_only=True)
    
    class Meta:
        model = ClimateData
        fields = [
            'ward_id', 'ward_name', 'county_name',
            'average_rainfall', 'average_temperature',
            'max_temperature', 'min_temperature',
            'average_elevation', 'average_ph',
            'climate_zone', 'climate_type', 'growing_conditions'
        ]


# Soil Test Serializers

class SoilTestInputSerializer(serializers.ModelSerializer):
    """Serializer for creating/updating soil tests - matches ApiSoilTestInput"""
    
    class Meta:
        model = SoilTest
        fields = [
            'ward_id', 'test_date', 'laboratory_name', 'field_name',
            'sampling_location', 'source',
            'ph', 'organic_matter', 'electrical_conductivity', 'texture',
            'nitrogen', 'phosphorus', 'potassium',
            'iron', 'zinc', 'manganese', 'copper', 'boron'
        ]
        extra_kwargs = {
            'ward_id': {'source': 'ward', 'required': True},
            'sampling_location': {'required': False},
            'iron': {'required': False},
            'zinc': {'required': False},
            'manganese': {'required': False},
            'copper': {'required': False},
            'boron': {'required': False},
        }


class SoilTestSerializer(serializers.ModelSerializer):
    """Full serializer for soil tests - matches ApiSoilTest TypeScript interface"""
    ward_id = serializers.IntegerField(source='ward.id', read_only=True)
    
    class Meta:
        model = SoilTest
        fields = [
            'id', 'ward_id', 'test_date', 'laboratory_name', 'field_name',
            'sampling_location', 'source',
            'ph', 'organic_matter', 'electrical_conductivity', 'texture',
            'nitrogen', 'phosphorus', 'potassium',
            'iron', 'zinc', 'manganese', 'copper', 'boron',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']


# Fertilizer Serializers

class FertilizerSerializer(serializers.ModelSerializer):
    """Serializer for Fertilizer - matches ApiFertilizer TypeScript interface"""
    nutrient_composition = serializers.SerializerMethodField()
    recommended_crops = serializers.SlugRelatedField(
        many=True,
        read_only=True,
        slug_field='id'
    )
    
    class Meta:
        model = Fertilizer
        fields = [
            'id', 'name', 'type',
            'nutrient_composition', 'recommended_crops',
            'application_rate', 'price_per_kg_kes'
        ]
    
    def get_nutrient_composition(self, obj):
        return {
            'nitrogen': float(obj.nitrogen_percent),
            'phosphorus': float(obj.phosphorus_percent),
            'potassium': float(obj.potassium_percent),
        }


# Recommendation Serializers

class FertilizerRecommendationInputSerializer(serializers.Serializer):
    """Input serializer for generating recommendations - matches ApiFertilizerRecommendationInput"""
    ward_id = serializers.IntegerField(required=True)
    crop_id = serializers.CharField(required=True)
    # soil_test_id = serializers.IntegerField(required=False, allow_null=True)
    
    # Optional soil parameters if no soil test provided
    soil_ph = serializers.FloatField(required=False, allow_null=True)
    soil_nitrogen = serializers.FloatField(required=False, allow_null=True)
    soil_phosphorus = serializers.FloatField(required=False, allow_null=True)
    soil_potassium = serializers.FloatField(required=False, allow_null=True)
    
    def validate(self, data):
        # Either soil_test_id or all soil parameters must be provided
        # has_soil_test = data.get('soil_test_id') is not None
        has_soil_params = all([
            data.get('soil_ph') is not None,
            data.get('soil_nitrogen') is not None,
            data.get('soil_phosphorus') is not None,
            data.get('soil_potassium') is not None,
        ])
        
        # if not has_soil_test and not has_soil_params:
        #     # Allow recommendations without soil data (use defaults)
        #     pass
        
        return data

class FertilizerRecommendationSerializer(serializers.ModelSerializer):
    crop = serializers.SerializerMethodField()
    recommended_fertilizer = serializers.SerializerMethodField()

    class Meta:
        model = FertilizerRecommendation
        fields = [
            'id',
            'crop',
            'recommended_fertilizer',
            'application_rate',
            'application_timing',
            'estimated_cost_kes',
            'expected_yield_increase',
            'roi',
            'environmental_notes',
            'reasoning',
            'suitability_score',
            'climate_match',
            'soil_compatibility',
            'seasonal_fit',
        ]

    def get_crop(self, obj):
        return {
            "id": obj.crop.id,
            "name": obj.crop.name,
        }

    def get_recommended_fertilizer(self, obj):
        fert = obj.recommended_fertilizer
        if not fert:
            return None

        return {
            "id": fert.id,
            "name": fert.name,
            "type": fert.type,
            "nitrogen": fert.nitrogen_percent or 0,
            "phosphorus": fert.phosphorus_percent or 0,
            "potassium": fert.potassium_percent or 0,
        }


# class FertilizerRecommendationSerializer(serializers.ModelSerializer):
#     """Full serializer for recommendations - matches ApiFertilizerRecommendation"""
#     crop_id = serializers.CharField(source='crop.id')
#     crop_name = serializers.CharField(source='crop.name')
#     # location = serializers.SerializerMethodField() # called in get_location hence methodfield
#     # recommended_fertilizer = serializers.SerializerMethodField() # called in get_recommended_fertilizer hence methodfield
#     alternatives = FertilizerSerializer(many=True, read_only=True, source='get_alternatives')
#     suitability_factors = serializers.SerializerMethodField()
    
#     class Meta:
#         model = FertilizerRecommendation
#         fields = [
#             'id', 'crop_id', 'crop_name',
#             # 'location', 'recommended_fertilizer',
#             'application_rate', 'application_timing',
#             'alternatives',
#             'estimated_cost_kes', 'expected_yield_increase', 'roi',
#             'environmental_notes', 'reasoning',
#             'suitability_score', 'suitability_factors'
#         ]
    
#     # def get_location(self, obj):
#     #     print("Serializing location for recommendation:", obj.ward)
#     #     return {
#     #         'ward_id': obj.ward.id,
#     #         'ward_name': obj.ward.name,
#     #         'county_name': obj.ward.county_name,
#     #     }
    
#     # def get_recommended_fertilizer(self, obj):
#     #     return {
#     #         'id': obj.recommended_fertilizer.id,
#     #         'name': obj.recommended_fertilizer.name,
#     #         'type': obj.recommended_fertilizer.type,
#     #     }
    
#     def get_suitability_factors(self, obj):
#         return {
#             'climate_match': obj.climate_match,
#             'soil_compatibility': obj.soil_compatibility,
#             'seasonal_fit': obj.seasonal_fit,
#         }


class BulkRecommendationInputSerializer(serializers.Serializer):
    """Input serializer for bulk recommendations"""
    ward_id = serializers.IntegerField(required=True)
    crop_ids = serializers.ListField(
        child=serializers.CharField(),
        required=True,
        min_length=1
    )
    # soil_test_id = serializers.IntegerField(required=False, allow_null=True)


# Crop Suitability Serializers

class CropSuitabilitySerializer(serializers.ModelSerializer):
    """Serializer for CropSuitability - matches ApiCropSuitability TypeScript interface"""
    crop_id = serializers.CharField(source='crop.id')
    crop_name = serializers.CharField(source='crop.name')
    optimal_planting_window = serializers.SerializerMethodField()
    
    class Meta:
        model = CropSuitability
        fields = [
            'crop_id', 'crop_name',
            'suitability_score', 'climate_match',
            'soil_compatibility', 'seasonal_fit',
            'recommendation', 'optimal_planting_window'
        ]
    
    def get_optimal_planting_window(self, obj):
        return {
            'long_rains': obj.long_rains_planting,
            'short_rains': obj.short_rains_planting,
        }


# Generic Response Serializers

class PaginatedResponseSerializer(serializers.Serializer):
    """Generic paginated response - matches ApiPaginatedResponse"""
    count = serializers.IntegerField()
    next = serializers.URLField(allow_null=True)
    previous = serializers.URLField(allow_null=True)
    results = serializers.ListField()


class ErrorResponseSerializer(serializers.Serializer):
    """Error response - matches ApiErrorResponse"""
    error = serializers.CharField()
    detail = serializers.CharField(required=False)
    field_errors = serializers.DictField(
        child=serializers.ListField(child=serializers.CharField()),
        required=False
    )


# Market Serializers

class MarketSerializer(serializers.ModelSerializer):
    """Serializer for Market - matches ApiMarket TypeScript interface"""
    county_id = serializers.IntegerField(source='county.id', read_only=True)
    county_name = serializers.CharField(source='county.name', read_only=True)
    sub_county_id = serializers.IntegerField(source='sub_county.id', read_only=True)
    sub_county_name = serializers.CharField(source='sub_county.name', read_only=True)
    ward_id = serializers.IntegerField(source='ward.id', read_only=True, allow_null=True)
    ward_name = serializers.CharField(source='ward.name', read_only=True, allow_null=True)
    distance_km = serializers.FloatField(read_only=True, required=False)
    
    class Meta:
        model = Market
        fields = [
            'id', 'name', 'market_type',
            'county_id', 'county_name',
            'sub_county_id', 'sub_county_name',
            'ward_id', 'ward_name',
            'address', 'latitude', 'longitude',
            'contact_phone', 'contact_email',
            'operating_hours', 'distance_km'
        ]


class FertilizerPriceSerializer(serializers.ModelSerializer):
    """Serializer for FertilizerPrice - matches ApiFertilizerPrice TypeScript interface"""
    market_id = serializers.IntegerField(source='market.id', read_only=True)
    market_name = serializers.CharField(source='market.name', read_only=True)
    fertilizer_id = serializers.IntegerField(source='fertilizer.id', read_only=True)
    fertilizer_name = serializers.CharField(source='fertilizer.name', read_only=True)
    fertilizer_type = serializers.CharField(source='fertilizer.type', read_only=True)
    distance_km = serializers.FloatField(read_only=True, required=False)
    
    class Meta:
        model = FertilizerPrice
        fields = [
            'id', 'market_id', 'market_name',
            'fertilizer_id', 'fertilizer_name', 'fertilizer_type',
            'price_per_kg_kes', 'price_per_50kg_kes',
            'last_updated', 'availability_status', 'distance_km'
        ]


# Distribution Centre Serializers

class DistributionCentreSerializer(serializers.ModelSerializer):
    """Serializer for DistributionCentre - matches ApiDistributionCentre TypeScript interface"""
    county_id = serializers.IntegerField(source='county.id', read_only=True)
    county_name = serializers.CharField(source='county.name', read_only=True)
    sub_county_id = serializers.IntegerField(source='sub_county.id', read_only=True)
    sub_county_name = serializers.CharField(source='sub_county.name', read_only=True)
    ward_id = serializers.IntegerField(source='ward.id', read_only=True, allow_null=True)
    ward_name = serializers.CharField(source='ward.name', read_only=True, allow_null=True)
    distance_km = serializers.FloatField(read_only=True, required=False)
    
    class Meta:
        model = DistributionCentre
        fields = [
            'id', 'name', 'centre_type',
            'county_id', 'county_name',
            'sub_county_id', 'sub_county_name',
            'ward_id', 'ward_name',
            'address', 'latitude', 'longitude',
            'contact_phone', 'contact_email',
            'operating_hours', 'services', 'distance_km'
        ]


class CentreProduceMarketSerializer(serializers.ModelSerializer):
    """Serializer for CentreProduceMarket - matches ApiCentreProduceMarket TypeScript interface"""
    centre_id = serializers.IntegerField(source='centre.id', read_only=True)
    centre_name = serializers.CharField(source='centre.name', read_only=True)
    crop_id = serializers.CharField(source='crop.id', read_only=True)
    crop_name = serializers.CharField(source='crop.name', read_only=True)
    distance_km = serializers.FloatField(read_only=True, required=False)
    
    class Meta:
        model = CentreProduceMarket
        fields = [
            'id', 'centre_id', 'centre_name',
            'crop_id', 'crop_name',
            'buying_price_per_kg_kes', 'last_updated',
            'demand_level', 'distance_km'
        ]


class CentreFertilizerStockSerializer(serializers.ModelSerializer):
    """Serializer for CentreFertilizerStock - matches ApiCentreFertilizerStock TypeScript interface"""
    centre_id = serializers.IntegerField(source='centre.id', read_only=True)
    centre_name = serializers.CharField(source='centre.name', read_only=True)
    fertilizer_id = serializers.IntegerField(source='fertilizer.id', read_only=True)
    fertilizer_name = serializers.CharField(source='fertilizer.name', read_only=True)
    
    class Meta:
        model = CentreFertilizerStock
        fields = [
            'id', 'centre_id', 'centre_name',
            'fertilizer_id', 'fertilizer_name',
            'availability_status', 'price_per_kg_kes', 'last_updated'
        ]


# Soil Testing Centre Serializers

class SoilTestingCentreSerializer(serializers.ModelSerializer):
    """Serializer for SoilTestingCentre - matches ApiSoilTestingCentre TypeScript interface"""
    county_id = serializers.IntegerField(source='county.id', read_only=True)
    county_name = serializers.CharField(source='county.name', read_only=True)
    sub_county_id = serializers.IntegerField(source='sub_county.id', read_only=True)
    sub_county_name = serializers.CharField(source='sub_county.name', read_only=True)
    price_range_kes = serializers.SerializerMethodField()
    distance_km = serializers.FloatField(read_only=True, required=False)
    
    class Meta:
        model = SoilTestingCentre
        fields = [
            'id', 'name', 'centre_type',
            'county_id', 'county_name',
            'sub_county_id', 'sub_county_name',
            'address', 'latitude', 'longitude',
            'contact_phone', 'contact_email', 'website',
            'operating_hours', 'services_offered',
            'turnaround_days', 'price_range_kes',
            'accreditation', 'distance_km'
        ]
    
    def get_price_range_kes(self, obj):
        return {
            'basic_test': float(obj.basic_test_price_kes),
            'full_test': float(obj.full_test_price_kes),
        }

# Feedback Serializers

class FeedbackSerializer(serializers.ModelSerializer):
    class Meta:
        model = Feedback
        fields = ["id", "rating", "feedback", "email", "created_at"]

    def validate_rating(self, value):
        if value < 1 or value > 5:
            raise serializers.ValidationError("Rating must be between 1 and 5")
        return value