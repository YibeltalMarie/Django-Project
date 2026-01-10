from django.contrib import admin, messages
from django.contrib.contenttypes.admin import GenericTabularInline
from .models import Product, Order, OrderItem, Collection, Customer, Promotion
from django.db.models import Case, When, Value, Count
from django.db.models.fields import IntegerField
from django.utils.html import format_html
from django.utils.http import urlencode
from django.urls import reverse
from .filters.customer_filter import InventoryFilter, export_selected_customers_to_csv, display_selected_customers
from tags.models import TaggedItem
# Register your models here.

admin.site.site_header = 'Storefront Admin Panel'
admin.site.site_title = 'Storefront Admin'
admin.site.index_title = 'Welcome Admin'
    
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



class HasOrderFilter(admin.SimpleListFilter):
    title = 'Has Orders'
    parameter_name = 'has_orders'

    def lookups(self, request, model_admin):
        return [
            ('yes', 'has orders'),
            ('no', 'No orders')
        ]
    
    def queryset(self, request, queryset):
        if self.value() == 'yes':
            return queryset.annotate(total_orders=Count('orders')).filter(total_orders__gt=0)
        return queryset.annotate(total_orders=Count('orders')).filter(total_orders__lte=0)


@admin.register(Promotion)
class PromotionAdmin(admin.ModelAdmin):
    search_fields = ['description']
    list_display = ['description']


@admin.register(Collection)
class CollectionAdmin(admin.ModelAdmin):
    list_display = ('title', 'products_count')
    search_fields = ['title__istartswith']
    list_per_page = 10
    
    @admin.display(description='View Products')
    def products_count(self, collection):
        url = (reverse('admin:store_product_changelist') 
               + '?'
               + urlencode({
                   'collection__id': str(collection.id)
               }))  

        return format_html('<a href=" {}"> {} </a>', url, collection.products_count)
    


    def get_queryset(self, request):
        return super().get_queryset(request).annotate(products_count=Count('products'))



class OrderItemInline(admin.StackedInline):
    model = OrderItem
    autocomplete_fields = ['product']
    extra = 0
    min_num = 1
    max_num = 8




@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ['placed_at', 'payment_status', 'customer_title']
    autocomplete_fields = ['customer']
    inlines = [OrderItemInline]
    list_editable = ['payment_status']
    list_per_page = 10
    list_select_related = ['customer']

    def customer_title(self, order):
        return f"{order.customer.first_name} {order.customer.last_name}"



@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    actions = ['clear_inventory']
    # exclude = ['promotions', 'collection'] #  all forms except for 'promotions' and 'collection'
    # fields = ['title', 'slug'] # only the 'title' and 'slug' forms, don't show other forms

    prepopulated_fields  = {
        'slug': ('title', )
    }
    autocomplete_fields = ['collection', 'promotions']
    list_display = ('title', 'slug', 'unit_price','inventory', 'inventory_status','create_at','collection_title')
    list_filter = ('collection', 'last_update', InventoryFilter)
    search_fields = ('title', 'slug')
    list_editable = ('unit_price',)
    list_per_page = 25
    readonly_fields = ('create_at', 'last_update')
    ordering = ('-create_at',)
    list_select_related = ('collection',)

    @admin.action(description='Clear Inventory')
    def clear_inventory(modeladmin, request, selected_queryset):
        updated_count = selected_queryset.update(inventory=0)
        modeladmin.message_user(
            request,
            f'{updated_count} products are successfully updated.', 
            messages.ERROR
        )


    @admin.display(ordering='-create_at', description='Related_Collection_Title')
    def collection_title(self, product):
        return format_html( "<span style='color: green;'> {} </span>", product.collection.title )

    # def get_queryset(self, request):k
    #     qs = super().get_queryset(request)
    #     qs = qs.annotate(stock_level = Case(
    #         When(inventory__gt=10, then=Value(1)),
    #         default=Value(0),
    #         output_field=IntegerField()
    #     ))

    @admin.display(ordering='create_at', description='Stock_Level_Inventory')
    def inventory_status(self, product):
        if product.inventory < 10: 
            return format_html("<span style='color: red; font-weight: 40;'>Low</span>")
        return format_html("<span style='color: blue; font-weight: 40'>High</span>")

    # def has_change_permission(self, request, obj = None):
    #     return False
    
    # def has_add_permission(self, request, obj=None):
    #     return False



@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    actions=[export_selected_customers_to_csv, display_selected_customers]
    list_display = ("first_name", "last_name", "membership", "total_orders")
    list_filter = ['membership', HasOrderFilter]
    list_editable = ("membership",)
    search_fields = ['first_name__istartswith', 'last_name__istartswith']
    ordering = ("first_name", "last_name",)
    list_per_page = 10

    def get_queryset(self, request):
        return super().get_queryset(request).annotate(total_orders=Count('orders'))
    
    @admin.display(description='Customer Orders')
    def total_orders(self, customer):

        url = (reverse('admin:store_order_changelist') 
               + '?' 
               + urlencode({
                   'customer__id': str(customer.id)
               }))

        return format_html('<a href=" {} "> {} </a>', url, customer.total_orders)

    

