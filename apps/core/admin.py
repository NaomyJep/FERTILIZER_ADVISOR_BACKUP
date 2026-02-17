# Django Admin Configuration for Kenya Fertilizer Recommender System
# Copy this file to your Django app's admin.py

from django.contrib import admin
from .models import (
    County, Feedback, SubCounty, Ward,
    CropCategory, Crop,
    SeasonalPattern, ClimateData,
    SoilTest, Fertilizer,
    FertilizerRecommendation, CropSuitability,
    Market, FertilizerPrice,
    DistributionCentre, CentreProduceMarket, CentreFertilizerStock,
    SoilTestingCentre
)


# ============ Location Admin ============

@admin.register(County)
class CountyAdmin(admin.ModelAdmin):
    list_display = ['name', 'code', 'sub_county_count']
    search_fields = ['name', 'code']
    ordering = ['name']
    
    def sub_county_count(self, obj):
        return obj.sub_counties.count()
    sub_county_count.short_description = 'Sub-Counties'


@admin.register(SubCounty)
class SubCountyAdmin(admin.ModelAdmin):
    list_display = ['name', 'county', 'ward_count']
    list_filter = ['county']
    search_fields = ['name', 'county__name']
    ordering = ['county__name', 'name']
    
    def ward_count(self, obj):
        return obj.wards.count()
    ward_count.short_description = 'Wards'


@admin.register(Ward)
class WardAdmin(admin.ModelAdmin):
    list_display = ['name', 'sub_county', 'county_name', 'latitude', 'longitude']
    list_filter = ['sub_county__county', 'sub_county']
    search_fields = ['name', 'sub_county__name', 'sub_county__county__name']
    ordering = ['sub_county__county__name', 'sub_county__name', 'name']
    
    def county_name(self, obj):
        return obj.sub_county.county.name
    county_name.short_description = 'County'


# ============ Crop Admin ============

@admin.register(CropCategory)
class CropCategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'crop_count', 'icon', 'color']
    search_fields = ['name', 'description']
    ordering = ['name']
    
    def crop_count(self, obj):
        return obj.crops.count()
    crop_count.short_description = 'Crops'


@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'category', 'suitable_long_rains', 'suitable_short_rains']
    list_filter = ['category', 'suitable_long_rains', 'suitable_short_rains']
    search_fields = ['name', 'id']
    ordering = ['category__name', 'name']
    filter_horizontal = []  # For M2M fields if added


# ============ Climate Admin ============

@admin.register(SeasonalPattern)
class SeasonalPatternAdmin(admin.ModelAdmin):
    list_display = [
        'ward', 'climate_zone', 'annual_rainfall_mm', 
        'temp_avg', 'elevation_m', 'soil_ph_avg'
    ]
    list_filter = ['climate_zone', 'ward__sub_county__county']
    search_fields = ['ward__name', 'ward__sub_county__name']
    ordering = ['ward__name']
    
    fieldsets = (
        ('Location', {
            'fields': ('ward',)
        }),
        ('Long Rains Season', {
            'fields': ('long_rains_start_month', 'long_rains_end_month', 'long_rains_avg_rainfall_mm')
        }),
        ('Short Rains Season', {
            'fields': ('short_rains_start_month', 'short_rains_end_month', 'short_rains_avg_rainfall_mm')
        }),
        ('Climate', {
            'fields': ('annual_rainfall_mm', 'temp_min', 'temp_max', 'temp_avg', 'climate_zone')
        }),
        ('Soil & Elevation', {
            'fields': ('elevation_m', 'soil_ph_avg')
        }),
    )


@admin.register(ClimateData)
class ClimateDataAdmin(admin.ModelAdmin):
    list_display = [
        'ward', 
        'average_rainfall', 'average_temperature',
        # added this, not part of previous config
        'average_ph', 'average_elevation',
        'climate_zone', 'climate_type',
    ]
    list_filter = ['climate_zone', 'climate_type']
    search_fields = ['ward__name']


# ============ Soil Test Admin ============

@admin.register(SoilTest)
class SoilTestAdmin(admin.ModelAdmin):
    list_display = [
        'field_name', 'ward', 'test_date', 'source',
        'ph', 'nitrogen', 'phosphorus', 'potassium'
    ]
    list_filter = ['source', 'texture', 'ward__sub_county__county', 'test_date']
    search_fields = ['field_name', 'laboratory_name', 'ward__name']
    ordering = ['-test_date', '-created_at']
    date_hierarchy = 'test_date'
    
    fieldsets = (
        ('Location & Identification', {
            'fields': ('ward', 'field_name', 'sampling_location', 'laboratory_name', 'test_date', 'source')
        }),
        ('Basic Soil Properties', {
            'fields': ('ph', 'organic_matter', 'electrical_conductivity', 'texture')
        }),
        ('Macronutrients (mg/kg)', {
            'fields': ('nitrogen', 'phosphorus', 'potassium')
        }),
        ('Micronutrients (mg/kg)', {
            'fields': ('iron', 'zinc', 'manganese', 'copper', 'boron'),
            'classes': ('collapse',)
        }),
    )
    
    readonly_fields = ['created_at', 'updated_at']


# ============ Fertilizer Admin ============

@admin.register(Fertilizer)
class FertilizerAdmin(admin.ModelAdmin):
    list_display = [
        'name', 'type', 'npk_display',
        'application_rate', 'price_per_kg_kes'
    ]
    list_filter = ['type']
    search_fields = ['name']
    ordering = ['name']
    filter_horizontal = ['recommended_crops']
    
    def npk_display(self, obj):
        return f"{obj.nitrogen_percent}-{obj.phosphorus_percent}-{obj.potassium_percent}"
    npk_display.short_description = 'N-P-K (%)'


# ============ Recommendation Admin ============

@admin.register(FertilizerRecommendation)
class FertilizerRecommendationAdmin(admin.ModelAdmin):
    list_display = [
        'crop', 'ward', 'recommended_fertilizer',
        'suitability_score', 'estimated_cost_kes', 'saved', 'created_at'
    ]
    list_filter = ['saved', 'crop__category', 'ward__sub_county__county', 'created_at']
    search_fields = ['crop__name', 'ward__name', 'recommended_fertilizer__name']
    ordering = ['-created_at']
    date_hierarchy = 'created_at'
    readonly_fields = ['id', 'created_at']
    
    fieldsets = (
        ('Recommendation For', {
            'fields': ('id', 'crop', 'ward', )
        }),
        ('Recommendation', {
            'fields': ('recommended_fertilizer', 'application_rate', 'application_timing')
        }),
        ('Economics', {
            'fields': ('estimated_cost_kes', 'expected_yield_increase', 'roi')
        }),
        ('Suitability Scores', {
            'fields': ('suitability_score', 'climate_match', 'soil_compatibility', 'seasonal_fit')
        }),
        ('Details', {
            'fields': ('reasoning', 'environmental_notes')
        }),
        ('Status', {
            'fields': ('saved', 'created_at')
        }),
    )


@admin.register(CropSuitability)
class CropSuitabilityAdmin(admin.ModelAdmin):
    list_display = [
        'crop', 'ward', 'suitability_score',
        'climate_match', 'soil_compatibility', 'seasonal_fit'
    ]
    list_filter = ['crop__category', 'ward__sub_county__county']
    search_fields = ['crop__name', 'ward__name']
    ordering = ['-suitability_score']
    
    fieldsets = (
        ('Crop & Location', {
            'fields': ('crop', 'ward')
        }),
        ('Suitability Scores', {
            'fields': ('suitability_score', 'climate_match', 'soil_compatibility', 'seasonal_fit')
        }),
        ('Planting Windows', {
            'fields': ('long_rains_planting', 'short_rains_planting')
        }),
        ('Recommendation', {
            'fields': ('recommendation',)
        }),
    )


# ============ Market Admin ============

@admin.register(Market)
class MarketAdmin(admin.ModelAdmin):
    list_display = ['name', 'market_type', 'county', 'sub_county', 'contact_phone']
    list_filter = ['market_type', 'county']
    search_fields = ['name', 'address']
    ordering = ['name']


@admin.register(FertilizerPrice)
class FertilizerPriceAdmin(admin.ModelAdmin):
    list_display = ['fertilizer', 'market', 'price_per_kg_kes', 'price_per_50kg_kes', 'availability_status', 'last_updated']
    list_filter = ['availability_status', 'market__county', 'fertilizer']
    search_fields = ['fertilizer__name', 'market__name']
    ordering = ['-last_updated']


# ============ Distribution Centre Admin ============

@admin.register(DistributionCentre)
class DistributionCentreAdmin(admin.ModelAdmin):
    list_display = ['name', 'centre_type', 'county', 'sub_county', 'contact_phone']
    list_filter = ['centre_type', 'county']
    search_fields = ['name', 'address']
    ordering = ['name']


@admin.register(CentreProduceMarket)
class CentreProduceMarketAdmin(admin.ModelAdmin):
    list_display = ['crop', 'centre', 'buying_price_per_kg_kes', 'demand_level', 'last_updated']
    list_filter = ['demand_level', 'centre__county', 'crop']
    search_fields = ['crop__name', 'centre__name']
    ordering = ['-last_updated']


@admin.register(CentreFertilizerStock)
class CentreFertilizerStockAdmin(admin.ModelAdmin):
    list_display = ['fertilizer', 'centre', 'availability_status', 'price_per_kg_kes', 'last_updated']
    list_filter = ['availability_status', 'centre__county', 'fertilizer']
    search_fields = ['fertilizer__name', 'centre__name']
    ordering = ['-last_updated']


# ============ Soil Testing Centre Admin ============

@admin.register(SoilTestingCentre)
class SoilTestingCentreAdmin(admin.ModelAdmin):
    list_display = ['name', 'centre_type', 'county', 'contact_phone', 'turnaround_days', 'basic_test_price_kes']
    list_filter = ['centre_type', 'county']
    search_fields = ['name', 'address', 'accreditation']
    ordering = ['name']
    
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'centre_type', 'county', 'sub_county')
        }),
        ('Location', {
            'fields': ('address', 'latitude', 'longitude')
        }),
        ('Contact', {
            'fields': ('contact_phone', 'contact_email', 'website', 'operating_hours')
        }),
        ('Services', {
            'fields': ('services_offered', 'turnaround_days', 'accreditation')
        }),
        ('Pricing', {
            'fields': ('basic_test_price_kes', 'full_test_price_kes')
        }),
    )

# FEEDBACK
@admin.register(Feedback)
class FeedbackAdmin(admin.ModelAdmin):
    list_display = ['rating', 'email', 'feedback', 'created_at']
    list_filter = ['rating', 'email', 'created_at']
    search_fields = ['feedback']
    ordering = ['-created_at']