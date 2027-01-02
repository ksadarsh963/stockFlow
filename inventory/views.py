from rest_framework import generics
from rest_framework.exceptions import ValidationError

from .serializers import InventorySerializer
from .models import Inventory

def parse_to_int(value:str,val_name:str) -> int:
    try:
        parsed = int(value)
    except (ValueError,TypeError):
        raise ValidationError({val_name:"Value must be a valid integer"})
    if parsed <= 0:
        raise ValidationError({val_name:"Must be a positive non zero integer"})
    return parsed

class InventoryListView(generics.ListAPIView):
    serializer_class = InventorySerializer

    def get_queryset(self):
        queryset = Inventory.objects.select_related("product","warehouse")
        product = self.request.query_params.get("product")
        warehouse = self.request.query_params.get("warehouse")
        if product is not None:
            queryset = queryset.filter(product_id=parse_to_int(product,"product"))
        if warehouse is not None:
            queryset = queryset.filter(warehouse_id=parse_to_int(warehouse,"warehouse"))
        return queryset

class InventoryDetailView(generics.RetrieveAPIView):
    serializer_class = InventorySerializer
    queryset = Inventory.objects.select_related("product","warehouse")


