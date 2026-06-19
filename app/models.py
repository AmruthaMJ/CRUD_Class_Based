from django.db import models
from django.urls import reverse
# Create your models here


class School(models.Model):
    sname=models.CharField(max_length=100)
    sprincipal=models.CharField(max_length=100)
    slocation=models.CharField(max_length=100)

    def __str__(self):
        return self.sname
    

    def get_absolute_url(self):
        return reverse('SchoolDetail',kwargs={'pk':self.pk})
    

class Student(models.Model):
    sname=models.ForeignKey(School,on_delete=models.CASCADE,related_name='students')
    stuname=models.CharField(max_length=100)
    stuage=models.IntegerField()


    def __str__(self):
        return self.stuname
