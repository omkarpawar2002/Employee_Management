from django.shortcuts import render,redirect
from .forms import EmployeeForm
from django.http import HttpResponse
from .models import Employee
from django.contrib.auth.decorators import login_required

@login_required(login_url='Sign_In')
def add_employee(request):
    form = EmployeeForm()
    if(request.method == 'POST'):
        form = EmployeeForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('Display_Employee')
    template_name = 'Emp_App/add_emp.html'
    context = {'form':form}
    return render(request,template_name,context)

@login_required(login_url='Sign_In')
def display_employee(request):
    objs = Employee.objects.all()
    template_name = 'Emp_App/display_emp.html'
    context = {'records':objs}
    return render(request,template_name,context)

def update_employee(request,pk):
    obj = Employee.objects.get(emp_id=pk)
    form = EmployeeForm(instance=obj)
    if(request.method == 'POST'):
        form = EmployeeForm(request.POST,instance=obj)
        if(form.is_valid()):
            form.save()
            return redirect('Display_Employee')
        return HttpResponse("Error Occurs While Displaying the data")
    template_name = 'Emp_App/update_emp.html'
    context = {'form':form}
    return render(request,template_name,context)

def delete_employee(request,pk):
    obj = Employee.objects.get(emp_id=pk)
    if(request.method == 'POST'):
        obj.delete()
        return redirect('Display_Employee')
    template_name = 'Emp_App/delete_emp.html'
    context = {'obj':obj}
    return render(request,template_name,context)
