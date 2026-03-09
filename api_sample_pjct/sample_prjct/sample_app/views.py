from sample_app.serializers import *
from sample_app.models import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import  get_object_or_404


class TaskViewAdd(APIView):

    def get(self,request):

        result = Taskmodel.objects.all()
        serializer = Taskserializer(result, many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)
    

    def post(self,request):

        serializer = Taskserializer(data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status=status.HTTP_200_OK)
        
        return Response({"message":"not found"},status=status.HTTP_400_BAD_REQUEST)
    
class TaskCrud(APIView):

    def get(self,request,id):

        result = get_object_or_404(Taskmodel,pk=id)
        serializer = Taskserializer(result)

        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request,id):

        result = get_object_or_404(Taskmodel,pk=id)

        serializer =Taskserializer(result,request.data) 

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status.HTTP_200_OK)
        
        return Response({"message":"not valid"},status=status.HTTP_400_BAD_REQUEST)

    def patch(self,request,id):

        result = get_object_or_404(Taskmodel,pk=id)
        
        serializer = Taskserializer(result,request.data,partial=True)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status.HTTP_200_OK)
        
        return Response({"message":"not Valid"},status.HTTP_400_BAD_REQUEST)
    
    def delete(self,request,id):

        result = get_object_or_404(Taskmodel,pk=id)

        result.delete()

        return Response({"message":"Deleted"},status.HTTP_200_OK)


    
  





