from django.shortcuts import get_object_or_404, get_list_or_404
from django.http import HttpResponse
from rest_framework.decorators import api_view
from rest_framework.response import  Response
from rest_framework import status
from .models import Product, Collection 
from .serializers import ProductSerializer, CollectionSerializer

# Create your views here.

@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'GET':
        queryset = get_list_or_404(Product.objects.select_related('collection'))
        serializers = ProductSerializer(queryset, many=True, context={'request': request})
        return Response(serializers.data)
    
    elif request.method == 'POST':
        serializers = ProductSerializer(data=request.data)
        serializers.is_valid(raise_exception=True)
        print(serializers.validated_data)
        return Response('Ok')



@api_view()
def product_details(request, pk):
    product = get_object_or_404(Product.objects.select_related('collection'), pk=pk)
    serializers = ProductSerializer(product, context={'request': request})  
    return Response(serializers.data)

@api_view()
def collection_details(request, pk):
    collection  = get_object_or_404(Collection, pk=pk)
    serializers = CollectionSerializer(collection, context={'request': request})
    return Response(serializers.data)

