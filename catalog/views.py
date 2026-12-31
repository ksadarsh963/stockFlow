
from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from django.shortcuts import get_object_or_404

from .models import Category,Product
from .serializers import CategorySerializer,ProductSerializer


class CategoryListView(APIView):
    def get(self,request):
        categories = Category.objects.order_by("name","category_id")
        serializer = CategorySerializer(categories,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        serializer = CategorySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)

class CategoryDetailView(APIView):
    def get(self,request,pk):
        category = get_object_or_404(Category,category_id=pk)
        serializer = CategorySerializer(category)
        return Response(serializer.data,status=status.HTTP_200_OK)


class ProductListView(APIView):
    def get(self,request):
        products = Product.objects.filter(is_active = True)
        serializer = ProductSerializer(products,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def post(self,request):
        serializer = ProductSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
             

class ProductDetailView(APIView):
    def get(self,request,pk):
        product = get_object_or_404(Product,product_id=pk)
        serializer = ProductSerializer(product)
        return Response(serializer.data,status=status.HTTP_200_OK)

    def patch(self,request,pk):
        product = get_object_or_404(Product,product_id=pk)
        serializer = ProductSerializer(instance=product,data=request.data,partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data,status=status.HTTP_200_OK)

