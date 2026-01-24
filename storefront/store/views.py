from django.shortcuts import get_object_or_404, get_list_or_404
from django.http import HttpResponse
from django.db.models import Count
from rest_framework.generics import (
    GenericAPIView,
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView)
from rest_framework.decorators import api_view
from rest_framework.mixins import (
    ListModelMixin, 
    CreateModelMixin,
    RetrieveModelMixin,
    UpdateModelMixin,
    DestroyModelMixin)

from rest_framework.viewsets import ModelViewSet
from rest_framework.views import APIView
from rest_framework.response import  Response
from rest_framework import status
from .models import Product, Collection, OrderItem, Review
from .serializers import ProductSerializer, CollectionSerializer, ReviewSerializer

# Create your views here.

# Naming convention for viewsets :   {ModelNameViewSet} E.g ProductViewSet  
class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def destroy(self, request, *args, **kwargs):
        if OrderItem.filter(product = kwargs['pk']).count() > 0:
            return Response({'Error:': 'Product cannot be deleted'}, status=400)
        return super().destroy(request, *args, **kwargs)
    
    
# class ProductList(ListCreateAPIView):

    # def get_queryset(self):
    #     return Product.objects.select_related('collection').all()
    
    # def get_serializer_class(self):
    #     return ProductSerializer


    # def get(self, request):
    #     # queryset = self.get_queryset()
    #     # serializers = self.get_serializer(queryset, many=True, context={'request': request})
    #     # return Response(serializers.data)
    #     return self.list(request)

    
    # def post(self, request):
    #     # serializers = self.get_serializer(data=request.data)
    #     # serializers.is_valid(raise_exception=True)
    #     # serializers.save()
    #     # return Response('Ok')
    #     return self.create(request)


# class ProductDetails(RetrieveUpdateDestroyAPIView):
    
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer 

    # def get(self, request, pk):
    #     # queryset = self.get_queryset()
    #     # serializer_class = self.get_serializer(queryset, context={'request': request})  
    #     # return Response(serializers.data) retrieve
    #     return self.retrieve(request, pk=pk)



    # def put(self, request, pk):
    #     # queryset = self.get_queryset()
    #     # serializer_class = self.get_serializer(queryset, data=request.data)
    #     # serializers.is_valid(raise_exception=True)
    #     # serializers.save()  
    #     # return Response(serializers.data)
    #     return self.update(request, pk=pk)



    


    # def patch(self, request, pk):
    #     # serializers.is_valid(raise_exception=True)
    #     # serializers.save()
    #     # return Response(serializers.data)
    #     return self.partial_update(request, pk=pk)



class CollectionViewSet(ModelViewSet):
    queryset  = Collection.objects.annotate(products_count = Count('products')).all()
    serializer_class = CollectionSerializer

    def destroy(self, request, *args, **kwargs):
        if Product.filter(collection = kwargs['pk']).count() > 0 :
            return Response({'Error: ': 'Collection cannot be deleted!!!'})
        return super().destroy(request, *args, **kwargs)


# class CollectionList(ListCreateAPIView):
#     queryset  = Collection.objects.annotate(products_count = Count('products')).all()
#     serializer_class = CollectionSerializer

    # def get(self, request):
    #     # collection  = Collection.objects.annotate(products_count = Count('products')).all()
    #     # serializers = CollectionSerializer(collection, many=True, context={'request': request})
    #     # return Response(serializers.data)
    #     return self.list(request)

    # def post(self, request):
    #     # serializers = CollectionSerializer(data=request.data)
    #     # serializers.is_valid(raise_exceptions=True)
    #     # serializers.save()
    #     # return Response(serializers.data, status=status.HTTP_201_CREATED)
    #     return self.create(request)




# class CollectionDetail(RetrieveUpdateDestroyAPIView):
#     queryset = Collection.objects.annotate(products_count=Count('products')).all()
#     serializer_class = CollectionSerializer

    # def get(self, request, pk):
    #     # collection = get_object_or_404(Collection.objects.annotate(products_count = Count('products')), pk=pk)
    #     # serializers = CollectionSerializer(collection)
    #     # return Response(serializers.data)
    #     return self.retrieve(request, pk)

    # def put(self, request, pk):
    #     # collection = get_object_or_404(Collection.objects.annotate(products_count = Count('products')), pk=pk)
    #     # serializers = CollectionSerializer(data = request.data)
    #     # serializers.is_valid(raise_exception=True)
    #     # serializers.save()
    #     # return Response(serializers.data, status=status.HTTP_201_CREATED)
    #     return self.update(request, pk)
    

# @api_view(['GET', 'PUT', 'DELETE'])
# def collection_details(request, pk):
#     collection = get_object_or_404(Collection.objects.annotate(products_count = Count('products')), pk)
#     if request.method == "GET":
#         serializers = CollectionSerializer(collection)
#         return Response(serializers.data)
#     elif request.method == "PUT":
#         serializers = CollectionSerializer(data = request.data)
#         serializers.is_valid(raise_exception=True)
#         serializers.save()
#         return Response(serializers.data, status=status.HTTP_201_CREATED)
#     elif request.method == "DELETE":
#         collection.delete()
#         return Response(status=status.HTTP_204_NO_CONTENT)

class ReviewViewSet(ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer