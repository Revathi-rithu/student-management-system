from django.shortcuts import render
from django.http import HttpResponse
from .models import Student


# Create your views here.
def display(request):
    return HttpResponse('hello django')
def insertstudent(request):
    if request.method=='GET':
        return render(request,'insert.html')
    if request.method=='POST':
        sno=int(request.POST['sno'])
        sname=request.POST['sname']
        smarks=int(request.POST['smarks'])
        Student.objects.create(stdno=sno,stdname=sname,stdmarks=smarks)
        return HttpResponse('data inserted successfully')
