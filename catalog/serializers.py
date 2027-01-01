from rest_framework import serializers

from .models import Category,Product

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["category_id","name","description","created_at","updated_at"]
        read_only_fields = ["category_id","created_at","updated_at"]


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["product_id","category","sku","name","description","price","is_active","created_at","updated_at"]
        read_only_fields = ["product_id","created_at","updated_at"]
