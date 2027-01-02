from django.db import models
from django.core.validators import MinValueValidator
from django.db.models import Q

from catalog.models import Product
from warehouses.models import Warehouse

class Inventory(models.Model):
    inventory_id = models.BigAutoField(primary_key=True)
    product = models.ForeignKey(Product,on_delete=models.PROTECT,related_name="product_inventory")
    warehouse = models.ForeignKey(Warehouse,on_delete=models.PROTECT,related_name="warehouse_inventory")
    quantity = models.IntegerField(default=0,validators=[MinValueValidator(0)])
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.product.sku} - {self.warehouse.warehouse_code}:{self.quantity}"

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(quantity__gte=0),name="quantity_non_negative_constraint"),
            models.UniqueConstraint(fields=["product","warehouse"],name="non_duplicate_product_quantity")
        ]
        ordering = ["inventory_id"]

