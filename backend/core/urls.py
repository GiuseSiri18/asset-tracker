from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # The default Django administration interface
    path('admin/', admin.site.urls),
    
    # API endpoints for the Assets application
    # All routes defined in assets.urls will be prefixed with /api/
    path('api/', include('assets.urls')),
]