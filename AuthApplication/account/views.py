from django. shortcuts import render, redirect 
from django.views import View 
from account. forms import *
from django.contrib import messages
from django.contrib.auth import authenticate,login,logout,authenticate
from django.core.mail import send_mail

def send_otp(user_instance):
    user_instance.generate_otp()

    send_mail(
        subject="Django App Authentication - OTP",
        message=f"Your generated OTP is:{user_instance.otp}",
        from_email="nihalshareeef@gmail.com",
        recipient_list=[user_instance.email],
        fail_silently=True
    )

class SignUpView(View):
    def get(self, request):
        form=UserForm ()
        return render (request,"signup.html",{"form": form})
    def post (self, request) :
        form_data=UserForm(data=request.POST)
        if form_data.is_valid():
            user=form_data.save(commit=False)
            user.is_active=False
            user.save()
            send_otp(user)
            return redirect('otpverify')
        return render(request,"signup.html",{"form": form_data})
    
class OtpVerifyView(View):
    def get(self,request):
        return render(request,"otp_verification.html")
    def post(self,request):
        otpval=request.POST.get('otpnum')
        try:
            user_instance=User.objects.get(otp=otpval)
            user_instance.is_verified=True
            user_instance.is_active=True
            user_instance.otp=None
            user_instance.save()
            return redirect('login')
        except:
            return redirect('otp')
        
class LoginView(View):
    def get(self,request):
        form=LoginForm()
        return render(request,"login.html",{"form":form})
    def post(self,request):
        form_data=LoginForm(data=request.POST)
        if form_data.is_valid():
            uname=form_data.cleaned_data.get('username')
            pswd=form_data.cleaned_data.get('password')
            user=authenticate(request,username=uname,password=pswd)
            if user:
                login(request,user)
                return redirect('home')
            else:
                return redirect('login')
        return render(request,"login.html",{"form":form_data})


class HomeView(View):
    def get(self,request):
        return render(request,"home.html")


class ProfileView(View):
    def get(self,request,*args,**kwargs):
        form=ProfileForm(instance=request.user.userprofile)
        return render(request,"profile.html",{"form":form})
    def post(self,request,*args,**kwargs):
        form_data=ProfileForm(data=request.POST,files=request.FILES,instance=request.user.userprofile)
        if form_data.is_valid():
            form_data.save()
            messages.success(request,"profile updated!!")
            return redirect('home')
        return render(request,"profile.html",{"form":form_data})
    


