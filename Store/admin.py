from django.contrib import admin
from .models import Product, ProductVariation



class ProductVariationInline(admin.TabularInline):
    model = ProductVariation
    extra = 1
    fields = ('variation_category', 'variation_value', 'price', 'stock', 'is_available')

class ProductAdmin(admin.ModelAdmin):
    list_display = ('Product_name', 'price', 'stock', 'category', 'is_available', 'modified_date')
    list_filter = ('category', 'is_available', 'created_date')
    search_fields = ('Product_name', 'description')
    prepopulated_fields = {'slug': ('Product_name',)}
    inlines = [ProductVariationInline]    

admin.site.register(Product, ProductAdmin)
admin.site.register(ProductVariation)


