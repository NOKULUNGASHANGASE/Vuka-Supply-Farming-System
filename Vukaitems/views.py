from django.shortcuts import render
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Customer
from .forms import CustomerForm, SignUpForm
from django.forms import ValidationError
from django.contrib import messages
from Vukaitems import emailing
from django.http import HttpResponse
from django.db import IntegrityError



def home(request):
   return render(request, 'Vukaitems/home.html')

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
        user = form.save(commit=False)  # Don't save immediately  
        user.username = form.cleaned_data['email']  # Set email as username  
        user.first_name = form.cleaned_data['first_name']  
        user.last_name = form.cleaned_data['last_name']  
        user.email = form.cleaned_data['email'] 
        user.phone.number = form.cleaned_data['phone_number'] 
        user.is_active = False  # Disable account until email verification  
        user.save()  # Now save with all fields  
        
      except IntegrityError:
        return render(request, 'Vukaitems/signupuser.html', {'form':SignUpForm(), 'error': 'Email already exists'})
        
        
      
      if sendActivationEmail(request, user):   
          messages.success(request, f"Activation email sent to {user.email} access you inbox to activate your account.")
      else:
          messages.error(request, "Somthing went wrong while sending activation email please contact support.")
          user.delete()  # Clean up if email fails
          return render(request, 'Vukaitems/signupuser.html', {'form': form,'error': 'Account creation failed - please try again'})
              
            #we send email
      return redirect('home')
    
    form= SignUpForm() 
  return render(request, 'Vukaitems/signupuser.html', {'form':SignUpForm(), 'error': 'please fix the errors and try again'})  ###this is causing the error
          



@login_required
def customer_list(request):
    customers = Customer.objects.all()
    return render(request, 'Vukaitems/customer_list.html', {'customers': customers})

@login_required
def customer_detail(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    return render(request, 'Vukaitems/customer_detail.html', {'customer': customer})



