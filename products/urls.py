from django.urls import path
from .views import ManufacturerCreateView, ManufacturerUpdateView, ProductCreateView, ProductUpdateView, ProductListView

app_name = 'products'

urlpatterns = [
    path('', ProductListView.as_view(), name='product-list'),  
    path('manufacturer/create/', ManufacturerCreateView.as_view(), name='manufacturer-create'),
    path('manufacturer/<int:pk>/edit/', ManufacturerUpdateView.as_view(), name='manufacturer-update'),
    path('product/create/', ProductCreateView.as_view(), name='product-create'),
    path('product/<int:pk>/edit/', ProductUpdateView.as_view(), name='product-update'),
]