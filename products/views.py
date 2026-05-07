from django.views.generic import CreateView, UpdateView, ListView 
from django.urls import reverse_lazy
from .models import Manufacturer, Product

class ManufacturerCreateView(CreateView):
    model = Manufacturer
    fields = ['name', 'country']
    success_url = reverse_lazy('products:manufacturer-list')
    template_name = 'products/form.html'

class ManufacturerUpdateView(UpdateView):
    model = Manufacturer
    fields = ['name', 'country']
    success_url = reverse_lazy('products:manufacturer-list')
    template_name = 'products/form.html'

class ProductCreateView(CreateView):
    model = Product
    fields = ['name', 'price', 'manufacturer']
    success_url = reverse_lazy('products:product-list')
    template_name = 'products/form.html'

class ProductUpdateView(UpdateView):
    model = Product
    fields = ['name', 'price', 'manufacturer']
    success_url = reverse_lazy('products:product-list')
    template_name = 'products/form.html'

class ProductListView(ListView):  
    model = Product
    template_name = 'products/product_list.html'
    context_object_name = 'products'