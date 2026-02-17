from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator


# Location Models

class County(models.Model):
    """Kenya County - Top level administrative unit"""
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    
    class Meta:
        verbose_name_plural = "Counties"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class SubCounty(models.Model):
    """Sub-County - Second level administrative unit"""
    name = models.CharField(max_length=100)
    county = models.ForeignKey(
        County, 
        on_delete=models.CASCADE, 
        related_name='sub_counties'
    )
    
    class Meta:
        verbose_name_plural = "Sub-Counties"
        ordering = ['name']
        unique_together = ['name', 'county']
    
    def __str__(self):
        return f"{self.name}, {self.county.name}"


class Ward(models.Model):
    """Ward - Third level administrative unit with geographic data"""
    name = models.CharField(max_length=100)
    sub_county = models.ForeignKey(
        SubCounty, 
        on_delete=models.CASCADE, 
        related_name='wards'
    )
    latitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(-5), MaxValueValidator(5)]
    )
    longitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(33), MaxValueValidator(42)]
    )
    
    class Meta:
        ordering = ['name']
        unique_together = ['name', 'sub_county']
    
    def __str__(self):
        return f"{self.name}, {self.sub_county.name}"
    
    @property
    def county(self):
        return self.sub_county.county
    
    @property
    def county_name(self):
        return self.sub_county.county.name


# Crop Models

class CropCategory(models.Model):
    """Category for grouping crops"""
    id = models.CharField(max_length=50, primary_key=True)  # e.g., 'cereals', 'legumes'
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, blank=True)  # Icon name/class
    color = models.CharField(max_length=20, blank=True)  # CSS color
    
    class Meta:
        verbose_name_plural = "Crop Categories"
        ordering = ['name']
    
    def __str__(self):
        return self.name


class Crop(models.Model):
    """Individual crop with growing requirements"""
    id = models.CharField(max_length=50, primary_key=True)  # e.g., 'maize', 'beans'
    name = models.CharField(max_length=100)
    icon = models.CharField(max_length=50, blank=True)
    image = models.ImageField(upload_to='crop_images/', blank=True, null=True)
    category = models.ForeignKey(
        CropCategory, 
        on_delete=models.PROTECT, 
        related_name='crops'
    )
    suitable_regions = models.JSONField(
        default=list,
        help_text="List of region names where crop grows well"
    )
    # Seasonal suitability
    suitable_long_rains = models.BooleanField(default=True)
    suitable_short_rains = models.BooleanField(default=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def seasonal_suitability(self):
        return {
            'long_rains': self.suitable_long_rains,
            'short_rains': self.suitable_short_rains,
        }


# Seasonal/Climate Models

class SeasonalPattern(models.Model):
    """Seasonal rainfall and climate patterns for a ward"""
    ward = models.OneToOneField(
        Ward, 
        on_delete=models.CASCADE, 
        related_name='seasonal_pattern'
    )
    
    # Long rains season
    long_rains_start_month = models.CharField(max_length=20, default='March')
    long_rains_end_month = models.CharField(max_length=20, default='May')
    long_rains_avg_rainfall_mm = models.DecimalField(
        max_digits=6, 
        decimal_places=1,
        validators=[MinValueValidator(0)]
    )
    
    # Short rains season
    short_rains_start_month = models.CharField(max_length=20, default='October')
    short_rains_end_month = models.CharField(max_length=20, default='December')
    short_rains_avg_rainfall_mm = models.DecimalField(
        max_digits=6, 
        decimal_places=1,
        validators=[MinValueValidator(0)]
    )
    
    # Annual climate data
    annual_rainfall_mm = models.DecimalField(
        max_digits=7, 
        decimal_places=1,
        validators=[MinValueValidator(0)]
    )
    
    # Temperature range (Celsius)
    temp_min = models.DecimalField(max_digits=4, decimal_places=1)
    temp_max = models.DecimalField(max_digits=4, decimal_places=1)
    temp_avg = models.DecimalField(max_digits=4, decimal_places=1)
    
    # Elevation and soil
    elevation_m = models.IntegerField(validators=[MinValueValidator(0)])
    climate_zone = models.CharField(max_length=50)
    soil_ph_avg = models.DecimalField(
        max_digits=3, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(14)]
    )
    
    class Meta:
        verbose_name = "Seasonal Pattern"
        verbose_name_plural = "Seasonal Patterns"
    
    def __str__(self):
        return f"Climate data for {self.ward.name}"


class ClimateData(models.Model):
    """Extended climate data for a ward - can be derived from SeasonalPattern"""
    ward = models.OneToOneField(
        Ward,
        on_delete=models.CASCADE,
        related_name='climate_data'
    )
    average_rainfall = models.DecimalField(max_digits=6, decimal_places=1, null=True, blank=True)
    average_temperature = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    max_temperature = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    min_temperature = models.DecimalField(max_digits=4, decimal_places=1, null=True, blank=True)
    average_elevation = models.IntegerField(null=True, blank=True)
    average_ph = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)
    climate_zone = models.CharField(max_length=50, null=True, blank=True)
    climate_type = models.CharField(max_length=100, null=True, blank=True)
    growing_conditions = models.TextField(null=True, blank=True)
    
    class Meta:
        verbose_name = "Climate Data"
        verbose_name_plural = "Climate Data"
    
    def __str__(self):
        return f"Climate: {self.ward.name}"

# Soil Test Models

class SoilTest(models.Model):
    """Soil test results from lab or manual entry"""
    
    SOURCE_CHOICES = [
        ('manual', 'Manual Entry'),
        ('lims', 'Laboratory (LIMS)'),
    ]
    
    TEXTURE_CHOICES = [
        ('sandy', 'Sandy'),
        ('loamy', 'Loamy'),
        ('clay', 'Clay'),
        ('silt', 'Silt'),
        ('sandy_loam', 'Sandy Loam'),
        ('clay_loam', 'Clay Loam'),
    ]
    
    ward = models.ForeignKey(
        Ward, 
        on_delete=models.CASCADE, 
        related_name='soil_tests'
    )
    test_date = models.DateField()
    laboratory_name = models.CharField(max_length=200)
    field_name = models.CharField(max_length=200)
    sampling_location = models.CharField(max_length=200, blank=True)
    source = models.CharField(max_length=10, choices=SOURCE_CHOICES, default='manual')
    
    # Primary soil parameters
    ph = models.DecimalField(
        max_digits=3, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(14)]
    )
    organic_matter = models.DecimalField(
        max_digits=4, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Percentage of organic matter"
    )
    electrical_conductivity = models.DecimalField(
        max_digits=5, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="dS/m"
    )
    texture = models.CharField(max_length=20, choices=TEXTURE_CHOICES)
    
    # Macronutrients (mg/kg or ppm)
    nitrogen = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    phosphorus = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    potassium = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    
    # Micronutrients (optional, mg/kg or ppm)
    iron = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        null=True, 
        blank=True,
        validators=[MinValueValidator(0)]
    )
    zinc = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        null=True, 
        blank=True,
        validators=[MinValueValidator(0)]
    )
    manganese = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        null=True, 
        blank=True,
        validators=[MinValueValidator(0)]
    )
    copper = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        null=True, 
        blank=True,
        validators=[MinValueValidator(0)]
    )
    boron = models.DecimalField(
        max_digits=6, 
        decimal_places=2,
        null=True, 
        blank=True,
        validators=[MinValueValidator(0)]
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-test_date', '-created_at']
        verbose_name = "Soil Test"
        verbose_name_plural = "Soil Tests"
    
    def __str__(self):
        return f"{self.field_name} - {self.test_date}"


# Fertilizer Models

class Fertilizer(models.Model):
    """Fertilizer products available for recommendations"""
    
    TYPE_CHOICES = [
        ('organic', 'Organic'),
        ('inorganic', 'Inorganic'),
        ('compound', 'Compound'),
        ('straight', 'Straight'),
    ]
    
    name = models.CharField(max_length=200)
    type = models.CharField(max_length=20, 
                            choices=TYPE_CHOICES, 
                            null=True, 
                            blank=True)
    
    # NPK composition (percentages)
    nitrogen_percent = models.DecimalField(
        max_digits=4, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    phosphorus_percent = models.DecimalField(
        max_digits=4, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    potassium_percent = models.DecimalField(
        max_digits=4, 
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    
    recommended_crops = models.ManyToManyField(
        Crop, 
        related_name='suitable_fertilizers',
        blank=True
    )
    application_rate = models.CharField(
        max_length=100,
        help_text="e.g., '50-100 kg/ha'"
    )
    price_per_kg_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Price in Kenya Shillings per kg"
    )
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return self.name
    
    @property
    def nutrient_composition(self):
        return {
            'nitrogen': float(self.nitrogen_percent),
            'phosphorus': float(self.phosphorus_percent),
            'potassium': float(self.potassium_percent),
        }


# Recommendation Models

class FertilizerRecommendation(models.Model):
    """
    Generated fertilizer recommendations
    """
    
    # Using UUID for frontend 
    import uuid
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    
    crop = models.ForeignKey(Crop, on_delete=models.PROTECT, 
        null=True, 
        blank=True)
    ward = models.ForeignKey(Ward, on_delete=models.PROTECT, 
        null=True, 
        blank=True)
    # soil_test = models.ForeignKey(
    #     SoilTest, 
    #     on_delete=models.SET_NULL, 
    #     null=True, 
    #     blank=True
    # )
    
    recommended_fertilizer = models.ForeignKey(
        Fertilizer, 
        on_delete=models.PROTECT,
        related_name='recommendations', 
        null=True, 
        blank=True
    )

    # recommended_fertilizer = models.TextField(
    #     null=True, 
    #     blank=True
    # )
    
    application_rate = models.CharField(max_length=100, 
        null=True, 
        blank=True)
    application_timing = models.CharField(max_length=200, 
        null=True, 
        blank=True)
    
    # Cost and yield projections
    estimated_cost_kes = models.DecimalField(max_digits=10, decimal_places=2, 
        null=True, 
        blank=True)
    expected_yield_increase = models.CharField(max_length=50, 
        null=True, 
        blank=True)
    roi = models.CharField(max_length=50, null=True, blank=True)
    
    # Additional info
    environmental_notes = models.TextField( 
        null=True, 
        blank=True)
    reasoning = models.TextField( 
        null=True, 
        blank=True)
    
    # Suitability scores (0-100)
    suitability_score = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        null=True,
        blank=True
    )
    climate_match = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)], 
        null=True, 
        blank=True
    )
    soil_compatibility = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)], 
        null=True, 
        blank=True
    )
    seasonal_fit = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)], 
        null=True, 
        blank=True
    )
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    saved = models.BooleanField(default=False)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "Fertilizer Recommendation"
        verbose_name_plural = "Fertilizer Recommendations"
    
    def __str__(self):
        return f"{self.crop.name} "
    
    @property
    def suitability_factors(self):
        return {
            'climate_match': self.climate_match,
            'soil_compatibility': self.soil_compatibility,
            'seasonal_fit': self.seasonal_fit,
        }


class CropSuitability(models.Model):
    
    crop = models.ForeignKey(Crop, on_delete=models.CASCADE)
    ward = models.ForeignKey(Ward, on_delete=models.CASCADE)
    
    suitability_score = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    climate_match = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    soil_compatibility = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    seasonal_fit = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(100)]
    )
    
    recommendation = models.TextField()
    
    # Optimal planting windows
    long_rains_planting = models.CharField(max_length=100)
    short_rains_planting = models.CharField(max_length=100)
    
    class Meta:
        unique_together = ['crop', 'ward']
        verbose_name = "Crop Suitability"
        verbose_name_plural = "Crop Suitabilities"
    
    def __str__(self):
        return f"{self.crop.name} in {self.ward.name}: {self.suitability_score}%"
    
    @property
    def optimal_planting_window(self):
        return {
            'long_rains': self.long_rains_planting,
            'short_rains': self.short_rains_planting,
        }


# Market Models

class Market(models.Model):
    """Agro-dealer, stockist, or market where fertilizers are sold"""
    
    TYPE_CHOICES = [
        ('agro_dealer', 'Agro Dealer'),
        ('stockist', 'Stockist'),
        ('cooperative', 'Cooperative'),
        ('wholesale', 'Wholesale'),
        ('retail', 'Retail'),
    ]
    
    name = models.CharField(max_length=200)
    market_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    county = models.ForeignKey(
        County, 
        on_delete=models.CASCADE, 
        related_name='markets'
    )
    sub_county = models.ForeignKey(
        SubCounty, 
        on_delete=models.CASCADE, 
        related_name='markets'
    )
    ward = models.ForeignKey(
        Ward, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='markets'
    )
    address = models.CharField(max_length=300)
    latitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(-5), MaxValueValidator(5)]
    )
    longitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(33), MaxValueValidator(42)]
    )
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField(blank=True)
    operating_hours = models.CharField(max_length=100, blank=True)
    
    class Meta:
        ordering = ['name']
    
    def __str__(self):
        return f"{self.name} ({self.get_market_type_display()})"


class FertilizerPrice(models.Model):
    """Fertilizer prices at specific markets"""
    
    AVAILABILITY_CHOICES = [
        ('available', 'Available'),
        ('limited_stock', 'Limited Stock'),
        ('out_of_stock', 'Out of Stock'),
    ]
    
    market = models.ForeignKey(
        Market, 
        on_delete=models.CASCADE, 
        related_name='fertilizer_prices'
    )
    fertilizer = models.ForeignKey(
        Fertilizer, 
        on_delete=models.CASCADE, 
        related_name='market_prices'
    )
    price_per_kg_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    price_per_50kg_kes = models.DecimalField(
        max_digits=10, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    availability_status = models.CharField(
        max_length=20, 
        choices=AVAILABILITY_CHOICES, 
        default='available'
    )
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['market', 'fertilizer']
        ordering = ['-last_updated']
    
    def __str__(self):
        return f"{self.fertilizer.name} @ {self.market.name}: KES {self.price_per_kg_kes}/kg"


# Distribution Centre Models

class DistributionCentre(models.Model):
    """NCPB depots, agrovets, and other distribution points"""
    
    TYPE_CHOICES = [
        ('ncpb', 'NCPB Depot'),
        ('agrovet', 'Agrovet'),
        ('cooperative', 'Cooperative'),
        ('private', 'Private Distributor'),
    ]
    
    name = models.CharField(max_length=200)
    centre_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    county = models.ForeignKey(
        County, 
        on_delete=models.CASCADE, 
        related_name='distribution_centres'
    )
    sub_county = models.ForeignKey(
        SubCounty, 
        on_delete=models.CASCADE, 
        related_name='distribution_centres'
    )
    ward = models.ForeignKey(
        Ward, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True,
        related_name='distribution_centres'
    )
    address = models.CharField(max_length=300)
    latitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(-5), MaxValueValidator(5)]
    )
    longitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(33), MaxValueValidator(42)]
    )
    contact_phone = models.CharField(max_length=20, blank=True)
    contact_email = models.EmailField(blank=True)
    operating_hours = models.CharField(max_length=100, blank=True)
    services = models.JSONField(default=list, help_text="List of services offered")
    
    class Meta:
        ordering = ['name']
        verbose_name = "Distribution Centre"
        verbose_name_plural = "Distribution Centres"
    
    def __str__(self):
        return f"{self.name} ({self.get_centre_type_display()})"


class CentreProduceMarket(models.Model):
    """Crops that a distribution centre buys from farmers"""
    
    DEMAND_CHOICES = [
        ('high', 'High Demand'),
        ('medium', 'Medium Demand'),
        ('low', 'Low Demand'),
    ]
    
    centre = models.ForeignKey(
        DistributionCentre, 
        on_delete=models.CASCADE, 
        related_name='produce_markets'
    )
    crop = models.ForeignKey(
        Crop, 
        on_delete=models.CASCADE, 
        related_name='buying_centres'
    )
    buying_price_per_kg_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    demand_level = models.CharField(
        max_length=10, 
        choices=DEMAND_CHOICES, 
        default='medium'
    )
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['centre', 'crop']
        ordering = ['-last_updated']
    
    def __str__(self):
        return f"{self.crop.name} @ {self.centre.name}: KES {self.buying_price_per_kg_kes}/kg"


class CentreFertilizerStock(models.Model):
    """Fertilizer availability at distribution centres"""
    
    AVAILABILITY_CHOICES = [
        ('available', 'Available'),
        ('limited_stock', 'Limited Stock'),
        ('out_of_stock', 'Out of Stock'),
    ]
    
    centre = models.ForeignKey(
        DistributionCentre, 
        on_delete=models.CASCADE, 
        related_name='fertilizer_stocks'
    )
    fertilizer = models.ForeignKey(
        Fertilizer, 
        on_delete=models.CASCADE, 
        related_name='centre_stocks'
    )
    availability_status = models.CharField(
        max_length=20, 
        choices=AVAILABILITY_CHOICES, 
        default='available'
    )
    price_per_kg_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)]
    )
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        unique_together = ['centre', 'fertilizer']
        ordering = ['-last_updated']
    
    def __str__(self):
        return f"{self.fertilizer.name} @ {self.centre.name}: {self.get_availability_status_display()}"


# Soil Testing Centre Models

class SoilTestingCentre(models.Model):
    """Laboratories and centres offering soil testing services"""
    
    TYPE_CHOICES = [
        ('government', 'Government Lab'),
        ('private', 'Private Lab'),
        ('university', 'University Lab'),
        ('ngo', 'NGO/Research Centre'),
    ]
    
    name = models.CharField(max_length=200)
    centre_type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    county = models.ForeignKey(
        County, 
        on_delete=models.CASCADE, 
        related_name='soil_testing_centres'
    )
    sub_county = models.ForeignKey(
        SubCounty, 
        on_delete=models.CASCADE, 
        related_name='soil_testing_centres'
    )
    address = models.CharField(max_length=300)
    latitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(-5), MaxValueValidator(5)]
    )
    longitude = models.DecimalField(
        max_digits=9, 
        decimal_places=6,
        validators=[MinValueValidator(33), MaxValueValidator(42)]
    )
    contact_phone = models.CharField(max_length=20)
    contact_email = models.EmailField(blank=True)
    website = models.URLField(blank=True)
    operating_hours = models.CharField(max_length=100)
    services_offered = models.JSONField(
        default=list, 
        help_text="List of testing services"
    )
    turnaround_days = models.IntegerField(
        validators=[MinValueValidator(1)],
        help_text="Average days to get results"
    )
    basic_test_price_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Price for basic NPK test"
    )
    full_test_price_kes = models.DecimalField(
        max_digits=8, 
        decimal_places=2,
        validators=[MinValueValidator(0)],
        help_text="Price for comprehensive soil analysis"
    )
    accreditation = models.CharField(max_length=200, blank=True)
    
    class Meta:
        ordering = ['name']
        verbose_name = "Soil Testing Centre"
        verbose_name_plural = "Soil Testing Centres"
    
    def __str__(self):
        return f"{self.name} ({self.get_centre_type_display()})"
    
    @property
    def price_range_kes(self):
        return {
            'basic_test': float(self.basic_test_price_kes),
            'full_test': float(self.full_test_price_kes),
        }


class Feedback(models.Model):
    rating = models.PositiveSmallIntegerField()  # 1–5
    feedback = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Feedback"
        verbose_name_plural = "Feedback"
        
    def __str__(self):
        return f"Feedback ({self.rating}⭐)"