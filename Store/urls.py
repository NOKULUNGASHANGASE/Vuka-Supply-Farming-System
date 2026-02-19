from django.urls import path
from . import views



urlpatterns = [
    
    path('product/<slug:slug>/', views.product_detail, name='product_detail'),
]