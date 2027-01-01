

from rest_framework import generics

from .models import Warehouse
from .serializers import WarehouseSerializer

class WarehouseListView(generics.ListCreateAPIView):
    queryset = Warehouse.objects.filter(is_active=True)
    serializer_class = WarehouseSerializer

class WarehouseDetailView(generics.RetrieveUpdateAPIView):
    serializer_class = WarehouseSerializer
    http_method_names = ["get", "patch", "head", "options"]
    queryset = Warehouse.objects.all()

