from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required

from .forms import SignUpForm
from django.forms import ValidationError
from django.contrib import messages
from Vukaitems import emailing
from django.http import HttpResponse
from django.db import IntegrityError
from Store.models  import Product



def home(request):
   products = Product.objects.all().filter(is_available=True).prefetch_related('variations')
   
   print(f"Number of products: {products.count()}")  # Debug line
   for product in products:
        print(f"Product: {product.Product_name}")
   
   
   context = {
     'products' : products,
   }
   
   return render(request, 'Vukaitems/home.html', context)

@login_required
def register_customer(request):

  
  form=SignUpForm()  
  
  payload = {
      "form":form       
    } 
  if request.method =='GET':  
    return render(request, 'Vukaitems/signupuser.html', payload) 
  
  if request.method == 'POST':           
    form= SignUpForm(request.POST)
    if form.is_valid():              
      email=form.cleaned_data['email'].lower()
      password1= form.cleaned_data['password1']
      password2= form.cleaned_data['password2']
    
      if password1 != password2:
        return render(request, 'Vukaitems/signupuser.html', {'form': form,'error': 'Passwords did not match'})
      
      try:
       if form.is_valid():  
        user = form.save(commit=False)  
        user.username = form.cleaned_data['email']   
        user.first_name = form.cleaned_data['first_name']  
        user.last_name = form.cleaned_data['last_name']  
        user.email = form.cleaned_data['email'] 
        user.phone.number = form.cleaned_data['phone_number'] 
        user.is_active = False   
        user.save()    
        
      except IntegrityError:
        return render(request, 'Vukaitems/signupuser.html', {'form':SignUpForm(), 'error': 'Email already exists'})
        
        
      
      if emailing.sendActivationEmail(request, user):   
          messages.success(request, f"Activation email sent to {user.email} access you inbox to activate your account.")
      else:
          messages.error(request, "Somthing went wrong while sending activation email please contact support.")
          user.delete()  # Clean up if email fails
          return render(request, 'Vukaitems/signupuser.html', {'form': form,'error': 'Account creation failed - please try again'})
              
            #we send email
      return redirect('home')
    
    form= SignUpForm() 
  return render(request, 'Vukaitems/signupuser.html', {'form':SignUpForm(), 'error': 'please fix the errors and try again'})  
          






