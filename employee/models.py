from django.db import models

# Create your models here.
class Employee(models.Model):
    emp_id=models.IntegerField()
    emp_name=models.CharField(max_length=40)
    email=models.CharField(max_length=40)
    phone_number=models.IntegerField()
    designation=models.CharField(max_length=40)
    salary=models.IntegerField()
    image=models.ImageField(upload_to='images')