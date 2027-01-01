from .views import WarehouseListView,WarehouseDetailView
from django.urls import path

urlpatterns = [
    path('warehouses/',WarehouseListView.as_view(),name="warehouse-list"),
    path('warehouses/<int:pk>/',WarehouseDetailView.as_view(),name="warehouse-detail"),
]