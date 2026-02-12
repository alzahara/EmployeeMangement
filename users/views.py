from django.shortcuts import render,redirect

# Create your views here.
from django.views import View
# Create your views here.
from django.contrib.auth.forms import UserCreationForm
from users.forms import SignupForm
class Register(View):
    def get(self,request):
        form_instance=SignupForm()
        context={'form':form_instance}
        return render(request,'register.html',context)
    def post(self,request):
        form_instance=SignupForm(request.POST)
        if form_instance.is_valid():
            form_instance.save()
        return redirect('home')
from users.forms import LoginForm   
from django.contrib.auth import login,authenticate,logout
from django.contrib import messages
class Userlogin(View):
    def get(self,request):
        form_instance=LoginForm()
        context={'form':form_instance}
        return render(request,'login.html',context)
    def post(self,request):
        form_instance=LoginForm(request.POST)
        if form_instance.is_valid():
            data=form_instance.cleaned_data
            name=data['username']
            pwd=data['password']
            user=authenticate(username=name,password=pwd)
            if user:
                login(request,user)
                return redirect('home')
            else:
                # print("Invalid Credentials")
                messages.error(request,'Invalid Credentials')

                context={'form':form_instance}
                return render(request,'login.html',context)
class Userlogout(View):
    def get(self,request):
        logout(request)
        return redirect('login')
