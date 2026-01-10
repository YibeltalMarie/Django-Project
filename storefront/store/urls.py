from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.product_list, name='product_list'),
    path('products/<int:pk>/', views.product_details, name='product_details'),
    path('collections/<int:pk>/', views.collection_details, name='collection-details')
]