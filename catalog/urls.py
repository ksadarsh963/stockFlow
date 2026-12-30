from django.contrib import admin
from django.urls import path

from . import views


urlpatterns = [
    path('categories/',views.retrieve_categories),
    path('add_categories/',views.add_category),
    path('products/',views.retrieve_products),
    path('add_product/',views.add_product),
    path('find_product/<int:pro_id>/',views.find_product),
    path('delete_product/<int:pro_id>/',views.delete_product),
    path('update_product/<int:pro_id>/',views.update_product),

]