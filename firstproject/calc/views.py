from django.shortcuts import render
from .models import *
def home(request):
 return render(request,'home.html')
def insertData(request):
 n=request.POST['nameVar']
 a=request.POST['ageVar']
 Customer.objects.create(name=n, age=a)
 customers=Customer.objects.all()
 return render(request,'home.html',{'customers':customers})