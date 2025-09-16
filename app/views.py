from django.shortcuts import render,redirect
from .forms import RegisterForm
from .models import InstagramRegister
# Create your views here.

def register(request):
    form=RegisterForm()

    if request.method=='POST':
        form=RegisterForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return redirect('display')
    context={
        'form':form
    }
    return render(request,'register.html',context)

def display(request):
    data=InstagramRegister.objects.all()
    
    context={
        'data':data
    }
    return render(request, 'display.html',context)