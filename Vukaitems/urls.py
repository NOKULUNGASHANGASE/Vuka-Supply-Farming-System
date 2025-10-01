from django.contrib import admin
from django.urls import path, include
from . import views
from Vukaitems import emailing
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),    
    path('register_customer/', views.register_customer, name='register_customer'),
    path('', views.customer_list, name='customer_list'),
    path('<int:pk>/', views.customer_detail, name='customer_detail'),
   
    
]