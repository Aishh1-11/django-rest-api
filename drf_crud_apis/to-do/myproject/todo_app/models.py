from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Todomodel(models.Model):
    todo_name = models.CharField(max_length=50)
    todo_description = models.CharField(max_length=300)
    todo_user = models.ForeignKey(User,on_delete=models.CASCADE)
    created_date = models.DateField(auto_now_add=True)
    todo_status = models.BooleanField(default=False)
