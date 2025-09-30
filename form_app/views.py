from django.shortcuts import render
from .forms import ContactForm,StudentData
import os

# Create your views here.

def submit_form(request):
    if request.method=='POST':
        name = request.POST.get('username')
        email = request.POST.get('email')
        return render(request,'./form.html',{'name' : name ,'email':email})
    else:
        return render(request,'./form.html')






def django_form(request):
    if request.method == 'POST':
        form = ContactForm(request.POST, request.FILES)
        if form.is_valid():
            file = form.cleaned_data['file']
            with open('./form_app/uploads/' + file.name, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            print(form.cleaned_data)
    else:
        form = ContactForm()
    return render(request, 'DjangoForm.html', {'form':form}) 


def Student_form(request):
    if request.method=='POST':
        form = StudentData(request.POST,request.FILES)
        if form.is_valid():
            file = form.cleaned_data['file']
            with open('./form_app/uploads/' + file.name, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)
            print(form.cleaned_data)
    else:
        form = StudentData()
    return render(request,'validForm.html',{'form' : form})