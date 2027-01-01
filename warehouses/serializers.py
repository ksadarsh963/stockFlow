from rest_framework import serializers

from .models import Warehouse

class WarehouseSerializer(serializers.ModelSerializer):
    class Meta:
        model = Warehouse
        fields = ["warehouse_id","warehouse_code","name","address","city","state","country","postal_code","is_active","created_at","updated_at"]
        read_only_fields = ["warehouse_id","created_at","updated_at"]
        