
from pprint import pprint
from django.urls import path, include, re_path
from rest_framework.routers import DefaultRouter
from apps.core.views import FeedbackCreateView, FrontendView

from apps.core import views

# Create router for ViewSets
router = DefaultRouter()
router.register(r'counties', views.CountyViewSet, basename='county')
router.register(r'sub-counties', views.SubCountyViewSet, basename='subcounty')
router.register(r'wards', views.WardViewSet, basename='ward')
router.register(r'crop-categories', views.CropCategoryViewSet, basename='cropcategory')
router.register(r'crops', views.CropViewSet, basename='crop')
router.register(r'fertilizers', views.FertilizerViewSet, basename='fertilizer')
router.register(r'soil-tests', views.SoilTestViewSet, basename='soiltest')
router.register(r'recommendations', views.RecommendationViewSet, basename='recommendation')
router.register(r'markets', views.MarketViewSet, basename='market')
router.register(r'distribution-centres', views.DistributionCentreViewSet, basename='distributioncentre')
router.register(r'soil-testing-centres', views.SoilTestingCentreViewSet, basename='soiltestingcentre')

# URL patterns
urlpatterns = [
    # Router URLs
    path('', include(router.urls)),
    
    # Location endpoints
    path('locations/counties/', views.CountyViewSet.as_view({'get': 'list'}), name='county-list'),
    path('locations/counties/<int:pk>/', views.CountyViewSet.as_view({'get': 'retrieve'}), name='county-detail'),
    path('locations/counties/<int:pk>/sub-counties/', views.CountyViewSet.as_view({'get': 'sub_counties'}), name='county-subcounties'),
    
    path('locations/sub-counties/', views.SubCountyViewSet.as_view({'get': 'list'}), name='subcounty-list'),
    path('locations/sub-counties/<int:pk>/', views.SubCountyViewSet.as_view({'get': 'retrieve'}), name='subcounty-detail'),
    path('locations/sub-counties/<int:pk>/wards/', views.SubCountyViewSet.as_view({'get': 'wards'}), name='subcounty-wards'),
    
    path('locations/wards/', views.WardViewSet.as_view({'get': 'list'}), name='ward-list'),
    path('locations/wards/<int:pk>/', views.WardViewSet.as_view({'get': 'retrieve'}), name='ward-detail'),
    path('locations/wards/<int:pk>/climate/', views.WardViewSet.as_view({'get': 'climate'}), name='ward-climate'),
    path('locations/wards/search/', views.WardViewSet.as_view({'get': 'search'}), name='ward-search'),
    path('locations/wards/nearest/', views.WardViewSet.as_view({'get': 'nearest'}), name='ward-nearest'),
    
    #### Crop endpoints
    # Crop categories
    path('crop-categories/', views.CropCategoryViewSet.as_view({'get': 'list'}), name='cropcategory-list'),
    path('crop-categories/<str:pk>/', views.CropCategoryViewSet.as_view({'get': 'retrieve'}), name='cropcategory-detail'),

    # Crops
    path('crops/', views.CropViewSet.as_view({'get': 'list'}), name='crop-list'),
    path('crops/<str:pk>/', views.CropViewSet.as_view({'get': 'retrieve'}), name='crop-detail'),
    path('crops/<str:pk>/suitability/', views.CropViewSet.as_view({'get': 'suitability'}), name='crop-suitability'),
    path('crops/search/', views.CropViewSet.as_view({'get': 'search'}), name='crop-search'),
    path('crops/suitable/', views.CropViewSet.as_view({'get': 'suitable_for_ward'}), name='crop-suitable'),
    #######

    # Fertilizer endpoints
    path('fertilizers/', views.FertilizerViewSet.as_view({'get': 'list'}), name='fertilizer-list'),
    path('fertilizers/<int:pk>/', views.FertilizerViewSet.as_view({'get': 'retrieve'}), name='fertilizer-detail'),
    
    # Soil test endpoints
    path('soil-tests/', views.SoilTestViewSet.as_view({'get': 'list', 'post': 'create'}), name='soiltest-list'),
    path('soil-tests/<int:pk>/', views.SoilTestViewSet.as_view({
        'get': 'retrieve',
        'patch': 'partial_update',
        'delete': 'destroy'
    }), name='soiltest-detail'),
    path('soil-tests/latest/', views.SoilTestViewSet.as_view({'get': 'latest'}), name='soiltest-latest'),
    
    # Recommendation endpoints
    path('recommendations/', views.RecommendationViewSet.as_view({'get': 'list'}), name='recommendation-list'),
    path('recommendations/generate/', views.RecommendationViewSet.as_view({'post': 'generate'}), name='recommendation-generate'),
    path('recommendations/bulk/', views.RecommendationViewSet.as_view({'post': 'bulk_generate'}), name='recommendation-bulk'),
    path('recommendations/<uuid:pk>/', views.RecommendationViewSet.as_view({'get': 'retrieve'}), name='recommendation-detail'),
    path('recommendations/<uuid:pk>/save/', views.RecommendationViewSet.as_view({'post': 'save_recommendation'}), name='recommendation-save'),
    
    # Market endpoints
    path('markets/', views.MarketViewSet.as_view({'get': 'list'}), name='market-list'),
    path('markets/<int:pk>/', views.MarketViewSet.as_view({'get': 'retrieve'}), name='market-detail'),
    path('markets/prices/', views.MarketViewSet.as_view({'get': 'prices'}), name='market-prices'),
    path('markets/compare-prices/', views.MarketViewSet.as_view({'get': 'compare_prices'}), name='market-compare-prices'),
    path('markets/nearest/', views.MarketViewSet.as_view({'get': 'nearest'}), name='market-nearest'),
    
    # Distribution centre endpoints
    path('distribution-centres/', views.DistributionCentreViewSet.as_view({'get': 'list'}), name='distribution-centre-list'),
    path('distribution-centres/<int:pk>/', views.DistributionCentreViewSet.as_view({'get': 'retrieve'}), name='distribution-centre-detail'),
    path('distribution-centres/produce-markets/', views.DistributionCentreViewSet.as_view({'get': 'produce_markets'}), name='distribution-centre-produce-markets'),
    path('distribution-centres/fertilizer-stock/', views.DistributionCentreViewSet.as_view({'get': 'fertilizer_stock'}), name='distribution-centre-fertilizer-stock'),
    path('distribution-centres/nearest-produce-markets/', views.DistributionCentreViewSet.as_view({'get': 'nearest_produce_markets'}), name='distribution-centre-nearest-produce'),
    path('distribution-centres/fertilizer-availability/', views.DistributionCentreViewSet.as_view({'get': 'fertilizer_availability'}), name='distribution-centre-fertilizer-availability'),
    
    # Soil testing centre endpoints
    path('soil-testing-centres/', views.SoilTestingCentreViewSet.as_view({'get': 'list'}), name='soil-testing-centre-list'),
    path('soil-testing-centres/<int:pk>/', views.SoilTestingCentreViewSet.as_view({'get': 'retrieve'}), name='soil-testing-centre-detail'),
    path('soil-testing-centres/nearest/', views.SoilTestingCentreViewSet.as_view({'get': 'nearest'}), name='soil-testing-centre-nearest'),
    path('soil-testing-centres/search/', views.SoilTestingCentreViewSet.as_view({'get': 'search'}), name='soil-testing-centre-search'),

    path("feedback/", FeedbackCreateView.as_view(), name="feedback-create"),
]

