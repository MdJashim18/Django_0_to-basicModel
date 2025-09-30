from django.contrib import admin
from django.urls import path
from .import views

urlpatterns = [
    path('submit_form/',views.submit_form,name="submit_form"),
    path('django_form/',views.django_form,name="django_form"),
    path('Student_form/',views.Student_form,name="Student_form"),
]