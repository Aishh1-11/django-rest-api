from django.db import models

# Create your models here.

class StudentDb(models.Model):

    name = models.CharField(max_length=100)
    place = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    mobile = models.IntegerField()

    def __str__(self):
        return self.name