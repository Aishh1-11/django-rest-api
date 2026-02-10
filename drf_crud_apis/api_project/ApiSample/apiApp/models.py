from django.db import models

# Create your models here.

class TaskModel(models.Model):

    task_name = models.CharField(max_length=100,blank=True,null=True)
    created_date = models.DateField(auto_now_add=True)
    description = models.CharField(max_length=200,blank=True,null=True)
