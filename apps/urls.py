from django.urls import path, include, re_path
# from rest_framework.routers import DefaultRouter

from apps.core.views import FrontendView

# Create router for ViewSets
# router = DefaultRouter()

urlpatterns = [
    


    # FOR DJANGO REST FRAMEWORK
    # path("api/accounts/", include("apps.accounts.api.urls")),
    # path("api/counties/", include("apps.counties.api.urls")),
    # path("api/subcounties/", include("apps.subcounties.api.urls")),
    # path("api/wards/", include("apps.wards.api.urls")),

    # TODO: 
    # 1. If a County is selected, all relevant subcounties under it are presented
    # in the Subcounty dropdown. 
    # 2. if subcounty is selected, all relevant wards under it are presented in
    # the Ward dropdown.


    # these will not be served since the catch-all for the fronted comes above them
    # path('accounts/', include('apps.accounts.urls')), 
    path('', include('apps.core.urls')),	# <- newly-added here
    # path('administrators/', include('apps.administrators.urls')),	# <- newly-added here
    # path('samples/', include('apps.samples.urls')),	# <- newly-added here
    # path('laboratories/', include('apps.laboratories.urls')),	# <- newly-added here
    # path('reviewers/', include('apps.reviewers.urls')),	# <- newly-added here
    # path('recommenders/', include('apps.recommenders.urls')),	# <- newly-added here
    # path('issuers/', include('apps.issuers.urls')),	# <- newly-added here
    # path('testers/', include('apps.testers.urls')),	# <- newly-added here

    

]


