from rest_framework.views import APIView
from .models import *
from .serializers import Student_details_serializer
from rest_framework.response import Response
from rest_framework import status 
from django.shortcuts import get_object_or_404


class Student_details(APIView):

    def get(self,request):

        result = Student.objects.all()

        serializer = Student_details_serializer(result, many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def post(self,request):
        
        serializer = Student_details_serializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class View_update_delete_std(APIView):

    def get(self,request,id):

        re = get_object_or_404(Student, pk=id)

        serializer = Student_details_serializer(re)

        return Response(serializer.data,status.HTTP_200_OK)
    
    def put(self,request,id):

        item = get_object_or_404(Student,pk = id)

        serializer = Student_details_serializer(item,data = request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status.HTTP_200_OK)
        
        return Response({"message not accepted"},status = status.HTTP_400_BAD_REQUEST)
    

    


