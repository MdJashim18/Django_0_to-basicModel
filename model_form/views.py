from django.shortcuts import render,redirect
from django.http import HttpResponse
from .import models,forms

# Create your views here.

def home(request):
    student = models.Student.objects.all()
    return render(request,'model.html',{'form' : student})


def delete_student(request,id):
    std = models.Student.objects.get(pk=id).delete()
    return redirect('modelForm')

def add_student(request):
    if request.method=='POST':
       form = forms.StudentForm(request.POST)
       if form.is_valid:
           form.save()
    else:
        form = forms.StudentForm()
    return render(request,'addStudent.html',{'form':form})

def edit_student(request,id):
    std = models.Student.objects.get(pk=id)
    form = forms.StudentForm(instance=std)
    if request.method=='POST':
        form = forms.StudentForm(request.POST,instance=std)
        if form.is_valid:
            form.save()
            return redirect('modelForm')
    return render(request,'addStudent.html',{'form':form})