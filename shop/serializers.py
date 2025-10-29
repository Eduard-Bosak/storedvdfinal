"""
Serializers для REST API
"""
from rest_framework import serializers
from .models import Section, Product, Order, OrderLine, Discount


class SectionSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Section"""
    
    class Meta:
        model = Section
        fields = ['id', 'title']


class ProductSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Product"""
    section_name = serializers.CharField(source='section.title', read_only=True)
    
    class Meta:
        model = Product
        fields = [
            'id', 'title', 'section', 'section_name', 'image', 
            'price', 'year', 'country', 'director', 'play', 
            'cast', 'description', 'data'
        ]
        read_only_fields = ['data']


class ProductListSerializer(serializers.ModelSerializer):
    """Упрощенный сериализатор для списка товаров"""
    section_name = serializers.CharField(source='section.title', read_only=True)
    
    class Meta:
        model = Product
        fields = ['id', 'title', 'section_name', 'image', 'price', 'year']


class DiscountSerializer(serializers.ModelSerializer):
    """Сериализатор для модели Discount"""
    
    class Meta:
        model = Discount
        fields = ['id', 'code', 'value']


class OrderLineSerializer(serializers.ModelSerializer):
    """Сериализатор для строки заказа"""
    product_title = serializers.CharField(source='product.title', read_only=True)
    
    class Meta:
        model = OrderLine
        fields = ['id', 'product', 'product_title', 'price', 'count']


class OrderSerializer(serializers.ModelSerializer):
    """Сериализатор для заказа"""
    orderline_set = OrderLineSerializer(many=True, read_only=True)
    discount_code = serializers.CharField(source='discount.code', read_only=True)
    
    class Meta:
        model = Order
        fields = [
            'id', 'need_delivery', 'discount', 'discount_code',
            'name', 'phone', 'email', 'address', 'notice',
            'date_order', 'data_send', 'status', 'orderline_set'
        ]
        read_only_fields = ['date_order']
