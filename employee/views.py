from django.shortcuts import render,redirect
from django.views import View
# Create your views here.
class HomeView(View):
    def get(self,request):
        if request.user.is_authenticated:
            u=request.user
            print(u.username)
            print(u.email)
        return render(request,'home.html')
from employee.forms import EmployeeForm
class AddView(View):
    def get(self,request):
        form_instance=EmployeeForm()
        context={'form':form_instance}
        return render(request,'add.html',context)
    def post(self,request):
        form_instance=EmployeeForm(request.POST,request.FILES)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('home')
from employee.models import Employee       
class ListView(View):
    def get(self,request):
        e=Employee.objects.all()
        context={'employee':e}
        return render(request,'view.html',context)
class DetailView(View):
    def get(self,request,i):
        e=Employee.objects.get(id=i)
        context={'employee':e}
        # print(i)
        return render(request,'detail.html',context)

class EditView(View):
    def post(self,request,i):
        e=Employee.objects.get(id=i)
        form_instance=EmployeeForm(request.POST,request.FILES,instance=e)
        if form_instance.is_valid():
            form_instance.save()
            return redirect('view')
    def get(self,request,i):
        e=Employee.objects.get(id=i)
        form_instance=EmployeeForm(instance=e)
        context={'form':form_instance}
        return render(request,'edit.html',context)

class DeleteView(View):
    def get(self,request,i):
        e=Employee.objects.get(id=i)
        e.delete()
        return redirect('view')
from django.db.models import Q 
class SearchView(View):
    def post(self,request):
        query=request.POST['q']
        # print(query)
        e=Employee.objects.filter (Q(emp_id__icontains=query)|Q(emp_name__icontains=query)| Q(designation__contains=query))
        # print(e)
        context={'employee':e}
        return render(request,'search.html',context)
