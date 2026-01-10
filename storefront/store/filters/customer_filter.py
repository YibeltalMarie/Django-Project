from django.contrib  import admin
from django.http import HttpResponse
import csv

# Admin Custom filter for customer model
class InventoryFilter(admin.SimpleListFilter):
    title = 'Inventory'
    parameter_name = 'inventory'

    def lookups(self, request, model_admin):
        return [
            ('low', 'Low Inventories'),
            ('high', 'High Inventories')
        ]
    
    def queryset(self, request, queryset):
        if self.value() == 'high':
            return queryset.filter(inventory__gte= 5)
        return queryset.filter(inventory__lt=5)

def export_selected_customers_to_csv(modeladmin, request, selected_queryset):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename=customers.csv'

    writer = csv.writer(response)
    writer.writerow(['First_Name','Last_Name', 'Email', 'Phone'])

    for customer in selected_queryset:
        writer.writerow([customer.first_name, customer.last_name, customer.email, customer.phone])
    
    return response



def display_selected_customers(modeladmin, request, selected_queryset):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'inline; filename=customers.csv'

    writer = csv.writer(response)
    writer.writerow(['First_Name', 'Last_Name', 'Email'])

    for customer in selected_queryset:
        writer.writerow([customer.first_name, customer.last_name, customer.email])
    
    return response



# class ProductSerializer(serializers.Serializer):
    class Meta:
        model = Product
        fields = ['id', 'title', 'slug', 'inventory', 'create_at', 'last_update']
        read_only_fields = ['creat_at', 'last_update']
        id = serializers.IntegerField()
        title = serializers.CharField(max_length=255)
        unit_price = serializers.DecimalField(max_digits=6, decimal_places=2)
        extra_kwargs = {
            'id': {
                'required': True
            },
            'inventory': {
                'default': 0,
                 'min_value': 0,
                'error_messages': {
                    'invalid': 'Inventory must be a positive number!'
                }
                
            }
        }


