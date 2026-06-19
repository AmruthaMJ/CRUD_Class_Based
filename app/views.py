from django.shortcuts import render
from app.models import *
from django.views.generic import ListView,DetailView,CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
# Create your views here.

class SchoolList(ListView):
    model=School
    context_object_name='allschools'
    #queryset=School.objects.filter(sname='New Horizon College of Engineering')
    #template_name
    ordering=['sname']


class SchoolDetail(DetailView):
    model=School
    context_object_name='selectedschoolobject'
   # Queryset=School.objects.get(pk=1)
   #template_name='School_detail.html'
   #order= No Order because only 1 object is selected



class SchoolCreate(CreateView):
    model=School
    fields='__all__'
    

class SchoolUpdate(UpdateView):
    model=School
    fields='__all__'


class SchoolDelete(DeleteView):
    model=School
    context_object_name='deletedobject'
    success_url=reverse_lazy('SchoolList')
