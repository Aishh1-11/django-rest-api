from django.db import models
from django.contrib.auth.models import AbstractUser


# Create your models here.

class EmployeeDb(models.Model):

    name = models.CharField(max_length=100)
    employee_id = models.IntegerField()
    department = models.CharField(max_length=100)
    salary = models.IntegerField()


    def __str__(self):
        return self.name
    

class User(AbstractUser):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100,unique=True)
    username= None

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []


