from rest_framework.views import APIView
from .serializers import Userserializer
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate


# Create your views here.


# user registration
# method required post
# method, url, data(json)


class Userresgisterview(APIView):
    def post(self,request):

        serializer = Userserializer(data = request.data)

        if serializer.is_valid():
            serializer.save()  # model_name.objects.create(fieldname=value)

            return Response(data = serializer.data, status=status.HTTP_200_OK)
        return Response({"message":"not accepted"},status=status.HTTP_400_BAD_REQUEST)
    
class Userloginview(APIView):
    
    def post(self,request):

        username = request.data.get('username')
        password = request.data.get("password")

        user = authenticate(username=username,password=password)
        if user:

            request.user = user
            print(request.user)
            return Response({"message":"Login Success"},status=status.HTTP_200_OK)
    
        return Response({"message":"Invalid credentials"},status=status.HTTP_400_BAD_REQUEST)
    
    
        

