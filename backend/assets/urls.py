from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import AssetViewSet

# Automatic routing for standard CRUD operations
router = DefaultRouter()
router.register(r'assets', AssetViewSet)

urlpatterns = [
    path('', include(router.urls)),
]