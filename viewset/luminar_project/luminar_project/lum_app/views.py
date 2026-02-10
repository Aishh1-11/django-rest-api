from django.shortcuts import render
from lum_app.models import *
from lum_app.serializers import *
from rest_framework import viewsets



class StudentView(viewsets.ModelViewSet):
    serializer_class = Studentserializer
    queryset = StudentDb.objects.all()
    model = StudentDb



