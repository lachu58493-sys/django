from django.db import models

# Create your models here.
class Employee(models.Model):

    empname = models.CharField(max_length=200)
    email = models.CharField(max_length=200)
    phonenumber = models.IntegerField()
    designation = models.CharField(max_length=200)
    salary = models.IntegerField()
    image = models.ImageField(upload_to='images/')
