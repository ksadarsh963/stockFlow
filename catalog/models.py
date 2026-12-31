from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal
from django.db.models import Q

class Category(models.Model):
    category_id = models.BigAutoField(primary_key=True)
    name = models.CharField(max_length=100,unique=True)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return self.name

    class Meta:
        ordering = ["name","category_id"]

class Product(models.Model):
    product_id = models.BigAutoField(primary_key=True)
    category = models.ForeignKey(Category,on_delete=models.PROTECT,related_name='products')
    sku = models.CharField(max_length=50,unique=True)
    name = models.CharField(max_length=150)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=12,decimal_places=2,validators=[MinValueValidator(Decimal("0.00"))])
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self): return f"{self.sku} : {self.name}"

    class Meta:
        constraints = [
            models.CheckConstraint(condition=Q(price__gte=0),name="product_price_non_negative")
        ]
        ordering = ["name","product_id"]