from rest_framework import serializers
from .models import Product, Collection, Review
from decimal import Decimal 


# Serializing relationship 
#1 using 'serializers.PrimaryKeyRelatedField(querset = model.object.all(), source='field_name')
#2. using 'serializers.StringRelatedField()' but we have to use 'select_related'
#3. using 'nested serializer' e.g collection = ProductSerializer(many=True, read_only=True)
#4. using 'serializers.HyperLinkedRelatedField(queryset=model.objects.all(), view_name='url name')' 
# and also 'context={'request':  request}' when we instantiate the serializer
 # collection = CollectionSerializer()
    # collection_id = serializers.PrimaryKeyRelatedField(
    #     queryset=Collection.objects.all(),
    #     source='collection',
    #     write_only=True
    # )
    # collection = serializers.HyperlinkedRelatedField(
    #     queryset=Collection.objects.all(),
    #     view_name = 'collection-details'
    # )

class CollectionSerializer(serializers.Serializer):
    products_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Collection
        fields = ['id', 'title', 'products_count']


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ['id', 'title','unit_price', 'price_with_tax', 'collection']
  
    price_with_tax = serializers.SerializerMethodField(method_name='get_price_with_tax')
    # collection_title = serializers.CharField(max_length=255, source='collection.title')
   

    def get_price_with_tax(self, product):
        return product.unit_price * Decimal(1.1)


class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'name', 'description', 'date']
        