from django.shortcuts import render,redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate,login,logout
from django.http import HttpResponse

# Create your views here.
def register(request):
    form = UserCreationForm()
    if(request.method == 'POST'):
        form = UserCreationForm(request.POST)
        if(form.is_valid()):
            form.save()
            return redirect('Sign_In')
        return HttpResponse("Error occur while registering user!")
    template_name = 'Auth_App/sign_up.html'
    context = {'form':form}
    return render(request,template_name,context)

def sign_in(request):
    if(request.method == 'POST'):
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(username=username,password=password)
        if(user is not None):
            login(request,user)
            return redirect('Display_Employee')
        return redirect('Sign_Up')
    template_name = 'Auth_App/sign_in.html'
    context = {}
    return render(request,template_name,context)

def sign_out(request):
    logout(request)
    return redirect('Sign_In')