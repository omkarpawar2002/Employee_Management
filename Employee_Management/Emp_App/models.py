from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id = models.IntegerField(primary_key=True)
    first_name = models.CharField(max_length=100,null=False)
    last_name = models.CharField(max_length=100,null=False)
    gender = models.CharField(max_length=10)
    mobile = models.CharField(max_length=15)
    city = models.CharField(max_length=100)
    address = models.TextField(max_length=255)
    dob = models.DateField()
    dept = models.CharField(max_length=100,null=False)
    sal = models.FloatField()
    email = models.EmailField(max_length=100,unique=True)
    password = models.CharField(max_length=100)
    eligible = models.BooleanField()