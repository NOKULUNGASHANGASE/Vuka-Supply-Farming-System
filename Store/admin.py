from django.contrib import admin
from .models import Product



class ProductAdmin(admin.ModelAdmin):
    list_display = ('Product_name', 'price', 'stock', 'category', 'modified_date')
    
    prepopulated_fields = {'slug': ('Product_name', )}
admin.site.register(Product, ProductAdmin)


