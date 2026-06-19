from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import Product
from .serializers import ProductSerializer, OrderSerializer


@api_view(['GET'])
def product_list_api(request):
    products = Product.objects.all()
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET'])
def product_detail_api(request, pk):
    try:
        product = Product.objects.get(pk=pk)
    except Product.DoesNotExist:
        return Response({"error": "Mahsulot topilmadi"}, status=status.HTTP_404_NOT_FOUND)
    serializer = ProductSerializer(product)
    return Response(serializer.data)


@api_view(['GET'])
def available_products_api(request):
    products = Product.objects.filter(stock__gt=0)
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_product_api(request):
    serializer = ProductSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['POST'])
def create_order_api(request):
    serializer = OrderSerializer(data=request.data)
    if serializer.is_valid():
        product = serializer.validated_data['product']
        quantity = serializer.validated_data['quantity']
        
        if product.stock < quantity:
            return Response({"error": "Omborda yetarli mahsulot yo'q!"}, status=status.HTTP_400_BAD_REQUEST)
        
        product.stock -= quantity
        product.save()
        
        total_price = product.price * quantity
        serializer.save(total_price=total_price)
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def search_products_api(request):
    search_query = request.data.get('query', '')
    max_price = request.data.get('max_price', None)
    
    products = Product.objects.filter(name__icontains=search_query)
    if max_price:
        products = products.filter(price__lte=max_price)
        
    serializer = ProductSerializer(products, many=True)
    return Response(serializer.data)