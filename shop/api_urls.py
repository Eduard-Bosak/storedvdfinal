"""
API URLs для приложения shop
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import SectionViewSet, ProductViewSet

router = DefaultRouter()
router.register(r'sections', SectionViewSet, basename='section')
router.register(r'products', ProductViewSet, basename='product')

urlpatterns = [
    path('', include(router.urls)),
]
