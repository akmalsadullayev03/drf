from django.urls import path
from . import views

urlpatterns = [
    path('products/', views.product_list_api),
    path('products/<int:pk>/', views.product_detail_api),
    path('products/available/', views.available_products_api),
    path('products/create/', views.create_product_api),
    path('orders/create/', views.create_order_api),
    path('products/search/', views.search_products_api),
]