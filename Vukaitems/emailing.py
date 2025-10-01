from django.contrib.auth.tokens import default_token_generator
from django.core.mail import send_mail
from django.contrib.sites.shortcuts import get_current_site
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.template.loader import render_to_string
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth.models import User
from django.shortcuts import redirect
from django.contrib import messages
from django.utils import timezone
from .models import Customer
from django.conf import settings




def sendActivationEmail(request, user):
    
    mail_subject= "Activate your account: "+user.first_name+" "+user.last_name
    
    message = render_to_string('Vukaitems/activationEmail.html',{
       "user":user,
       "domain":get_current_site(request).domain,
       "uid":urlsafe_base64_encode(force_bytes(user.pk)),
       "token":default_token_generator.make_token(user),
       "protocol": 'https' if request.is_secure() else 'http'
    })
    
    return send_mail(mail_subject,f'{message}', '',[f'{user.email}'],fail_silently=False)
    
    
    
def activate(request, uidb64, token):
  
    try:
      uid = force_str(urlsafe_base64_decode(uidb64))
      user = User.objects.get(pk = uid)
    except:
        user = None
        
    if user and default_token_generator.check_token(user, token):
        user.is_active = True
        user.save()
        messages.success(request, "Account activated successfully, welcome.")
    else:
        messages.success(request, "Something went wrong while activating account please contact support.")
        pass    
    
    return redirect('home')
        