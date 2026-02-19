from django.shortcuts import render
from django.shortcuts import render, get_object_or_404
from .models import Product, ProductVariation



def product_detail(request, slug):
    product = get_object_or_404(Product, slug=slug, is_available=True)
    variations = ProductVariation.objects.filter(product=product, is_available=True)
    
    context = {
        'product': product,
        'variations': variations,
    }
    return render(request, 'Store/product_detail.html', context)
