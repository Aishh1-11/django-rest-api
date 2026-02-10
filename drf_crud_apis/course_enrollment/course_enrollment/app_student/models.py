from django.db import models

# Create your models here.
class Student(models.Model):
    name = models.CharField(max_length=70)
    email = models.EmailField()
    qualification = models.CharField(max_length=200)
    number = models.IntegerField()
    created_date = models.DateField(auto_now_add=True)
