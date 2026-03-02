from rest_framework import serializers
from .models import Product, ProductDetails


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'


class ProductDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductDetails
        fields = '__all__'