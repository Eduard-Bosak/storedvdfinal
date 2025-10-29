"""
API Views для REST API
"""
from rest_framework import viewsets, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django_filters.rest_framework import DjangoFilterBackend
from .models import Section, Product
from .serializers import (
    SectionSerializer, 
    ProductSerializer, 
    ProductListSerializer
)


class SectionViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint для работы с разделами каталога.
    
    list: Получить список всех разделов
    retrieve: Получить детальную информацию о разделе
    products: Получить товары конкретного раздела
    """
    queryset = Section.objects.all().order_by('title')
    serializer_class = SectionSerializer
    
    @action(detail=True, methods=['get'])
    def products(self, request, pk=None):
        """Получить все товары в разделе"""
        section = self.get_object()
        products = Product.objects.filter(section=section).order_by('-data')
        serializer = ProductListSerializer(products, many=True)
        return Response(serializer.data)


class ProductViewSet(viewsets.ReadOnlyModelViewSet):
    """
    API endpoint для работы с товарами.
    
    list: Получить список всех товаров
    retrieve: Получить детальную информацию о товаре
    
    Поддерживает:
    - Фильтрацию по разделу: ?section=1
    - Поиск: ?search=matrix
    - Сортировку: ?ordering=-price
    """
    queryset = Product.objects.all().order_by('-data')
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['section', 'year', 'country']
    search_fields = ['title', 'director', 'cast', 'description', 'country']
    ordering_fields = ['price', 'year', 'title', 'data']
    
    def get_serializer_class(self):
        """Использовать разные сериализаторы для списка и деталей"""
        if self.action == 'list':
            return ProductListSerializer
        return ProductSerializer
