from django.db import models

class Taskmodel(models.Model):

    Taskname = models.CharField(max_length=100,blank=True,null=True)
    Created_date =models.DateField(auto_now_add=True)
    description = models.CharField(max_length=200,blank=True,null=True)

  