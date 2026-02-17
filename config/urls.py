"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from pprint import pprint
from django.conf import settings
from django.contrib import admin
from django.urls import include, path, re_path

from apps.core.views import FrontendView

urlpatterns = [
    path('admin/', admin.site.urls),
    # # path('accounts/', include('django.contrib.auth.urls')), 
    path('api/', include('apps.urls')), # this is our entrypoint to the other project app urls

    
    # Should be last/Catch-all for React frontend SPA routing (after all other routes, before static files)
    # This allows the React router to handle all non-API, non-admin routes
    # urlpatterns.append(
    re_path(r'^(?!admin/)(?!api/)(?!static/)(?!media/).*$', FrontendView.as_view(), name='frontend'),
    # )
]

# ie, if in development, Django will utilise the below settings
if settings.DEBUG:
    from django.conf.urls.static import static
    from django.contrib.staticfiles.urls import staticfiles_urlpatterns
    import debug_toolbar

    # Serve static and media files from development server
    urlpatterns += staticfiles_urlpatterns()
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


    # import debug_toolbar urls (preferrably at beginning of the urlpatterns Array)
    # urlpatterns = path('__debug__/', include(debug_toolbar.urls)) + urlpatterns    OR
    urlpatterns.insert(
        0, path('__debug__/', include(debug_toolbar.urls))
    )  # NB, debug_toolbar.urls should NOT have quotes around it
    # print(urlpatterns)    # confirms if debug_toolbar urls have been added to the beginning of the array

urlpatterns.append(
    # re_path(r'^(?!admin/)(?!api/)(?!static/)(?!media/).*$', FrontendView.as_view(), name='frontend'),
    path('', FrontendView.as_view(), name='frontend'),
)

# pprint(urlpatterns)  # for debugging purposes -> frontend should be last
