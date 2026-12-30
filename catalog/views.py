from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .models import Category,Product
from .serializers import CategorySerializer,ProductSerializer

@api_view(["GET"])
def retrieve_categories(request):
    categories = Category.objects.all()
    response_data = CategorySerializer(categories,many=True)
    return Response(response_data.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def add_category(request):
    incoming_data = CategorySerializer(data=request.data)
    incoming_data.is_valid(raise_exception=True)
    incoming_data.save()
    return Response(incoming_data.data,status=status.HTTP_201_CREATED)

@api_view(["GET"])
def retrieve_products(request):
    products = Product.objects.filter(is_active=True)
    response_data = ProductSerializer(products,many=True)
    return Response(response_data.data,status=status.HTTP_200_OK)

@api_view(["POST"])
def add_product(request):
    incoming_data = ProductSerializer(data=request.data)
    if(incoming_data.is_valid(raise_exception=True)):
        incoming_data.save()
        return Response(incoming_data.data,status=status.HTTP_201_CREATED)
    return Response(incoming_data.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def find_product(request,pro_id:int):
    product = Product.objects.filter(product_id=pro_id,is_active=True).first()
    if product is None:
        return Response({"details":"Product not found"},status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(instance=product)
    return Response(serializer.data,status=status.HTTP_200_OK)

@api_view(["PATCH"])
def update_product(request,pro_id:int):
    product = Product.objects.filter(product_id=pro_id,is_active=True).first()
    if product is None:
        return Response({"details":"Product not found"},status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(instance=product,data=request.data,partial=True)
    if serializer.is_valid(raise_exception=True):
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)

@api_view(["PATCH"])
def delete_product(request,pro_id:int):
    product = Product.objects.filter(product_id=pro_id,is_active=True).first()
    if product is None:
        return Response({"details":"Product not found"},status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(instance=product,data={"is_active":False},partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data,status=status.HTTP_200_OK)

