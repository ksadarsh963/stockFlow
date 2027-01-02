from rest_framework import serializers

from .models import Inventory

class InventorySerializer(serializers.ModelSerializer):
    product_name = serializers.CharField(source="product.name",read_only=True)
    product_sku = serializers.CharField(source = "product.sku",read_only=True)
    warehouse_name = serializers.CharField(source = "warehouse.name",read_only=True)
    warehouse_code = serializers.CharField(source = "warehouse.warehouse_code",read_only = True)
    class Meta:
        model = Inventory
        fields = ["inventory_id","product","product_name","product_sku","warehouse","warehouse_name","warehouse_code","quantity","created_at","updated_at"]
        read_only_fields = fields

