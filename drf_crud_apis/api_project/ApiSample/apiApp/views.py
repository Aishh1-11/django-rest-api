from rest_framework.views import APIView
from apiApp.models import *
from apiApp.serializers import Taskserializer
from rest_framework.response import Response   # send response as data back to where the requuest came
from rest_framework import status
from django.shortcuts import get_object_or_404
#CRUD

# method used to list all the Tasks
# http method required : get
# set route lh:8000/list/

class Tasklistcreate(APIView):   #APIView : lowlevel class for handling  api methods (get,post,put,patch,delete)

    def get(self,request):

        result = TaskModel.objects.all()   # orm  # result is an object of the model class (we recieve as a queryset)

        # we need to convert queryset to json for that we need serializer

        serializer = Taskserializer(result, many = True) # convert the elements in to json format (serialization)


        # we send response with status and data

        return Response(serializer.data, status=status.HTTP_200_OK)
    



    # view : create ( add new task )
    # method required : POST
    # post url data ( while getting request from postman this should be included)


    def post(self,request):  #json data 
            serializer = Taskserializer(data = request.data)

            if serializer.is_valid():
                serializer.save()
                return Response(serializer.data, status=status.HTTP_200_OK)
         
            return Response({"message":"get out"}, status=status.HTTP_400_BAD_REQUEST)
    


    # define a method to get a detailed view about a specific task
    # method required : get
    # url(id)
    #get put delete

class View_update_delete_task(APIView):
     
     def get(self,request,id):
          
        #   task = TaskModel.objects.get(id=id)

          task = get_object_or_404(TaskModel, pk = id)

          serializer = Taskserializer(task)

          return Response(data=serializer.data,status=status.HTTP_200_OK)
     


     # define a method to update a specific task
     # get the object that have to be updated
     # method required : put    

     def put(self,request,id):
          
          item = get_object_or_404(TaskModel, pk = id)

          serializer = Taskserializer(item,request.data)

          if serializer.is_valid():
               serializer.save()

               return Response(serializer.data,status=status.HTTP_200_OK)
          return Response({"message":"not accepted"},status=status.HTTP_400_BAD_REQUEST)
          
          
    # patch : partiial updation ----> 

     def patch(self,request,id):
          
          item = get_object_or_404(TaskModel, pk = id)

          serializer = Taskserializer(item,request.data,partial=True)

          if serializer.is_valid():
               serializer.save()

               return Response(serializer.data,status=status.HTTP_200_OK)
          return Response({"message":"not accepted"},status=status.HTTP_400_BAD_REQUEST)
     

     def delete(self,request,id):
          
          item = get_object_or_404(TaskModel, pk =id)

          item.delete()

          return Response({"message":"success"},status=status.HTTP_200_OK)
     


