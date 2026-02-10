
from rest_framework.views import APIView
from .models import EmployeeDb
from .serializers import EmployeeSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from django.contrib.auth.models import AbstractUser

# Create your views here.

class Employee(APIView):

    def post(self,request):
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response({"message":"Not created"}, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self,request):

        result = EmployeeDb.objects.all()
        serializer = EmployeeSerializer(result,many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)

class EmployeeDetail(APIView):
    
    def get(self,request,id):

        emp = get_object_or_404(EmployeeDb,pk=id)
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def patch(self,request,id):
        emp = get_object_or_404(EmployeeDb,pk=id)

        serializer = EmployeeSerializer(emp,data=request.data,partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status=status.HTTP_200_OK)
        
        return Response({"message":"not accepeted"},status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self,request,id):

        emp = get_object_or_404(EmployeeDb,pk=id)

        emp.delete()

        return Response({"message":"Success"},status=status.HTTP_200_OK)

class User(AbstractUser):

    name = models.charfield(max_length= 100)
    
   

