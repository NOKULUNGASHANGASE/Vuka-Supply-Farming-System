from django.db import models
from django.urls import reverse
from Store_Category.models import Category


class Product(models.Model):
    Product_name = models.CharField(max_length=200, unique=True)
    slug = models.SlugField(max_length=200, unique=True)
    description = models.TextField(max_length=500, blank=True)
    price = models.IntegerField()
    images = models.ImageField(upload_to='photos/products')
    stock = models.IntegerField(default=True)
    is_available = models.BooleanField(default=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    created_date = models.DateTimeField(auto_now_add=True)
    modified_date = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.Product_name
    
    def get_price_range(self):
        """Returns the min and max price from variations"""
        variations = self.variations.filter(is_available=True)
        if variations.exists():
            prices = variations.values_list('price', flat=True)
            return {'min': min(prices), 'max': max(prices)}
        return {'min': self.price, 'max': self.price}
    
    def get_url(self):
        
        return reverse('store:product_detail', args=[self.slug])
    

class ProductVariation(models.Model):
    VARIATION_CATEGORY_CHOICES = (
        ('weight', 'Weight'),
        ('volume', 'Volume'),
        ('quantity', 'Quantity'),
    )
    
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='variations')
    variation_category = models.CharField(max_length=100, choices=VARIATION_CATEGORY_CHOICES)
    variation_value = models.CharField(max_length=100)  # e.g., "10kg", "25kg", "5L", "1 dozen"
    price = models.IntegerField()
    stock = models.IntegerField(default=0)
    is_available = models.BooleanField(default=True)
    created_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('product', 'variation_category', 'variation_value')

    def __str__(self):
        return f"{self.product.Product_name} - {self.variation_value}"