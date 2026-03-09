from django.shortcuts import render
from sample_app.models import *
from sample_app.serializers import UserSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import AuthenticationFailed
import jwt, datetime 



class UserRegistration(APIView):

    def post(self,request):
        obj = UserSerializer(data=request.data)
        obj.is_valid(raise_exception=True)
        obj.save()

        return Response("Success")
    

class UserLogin(APIView):

    def post(self,request):

        email = request.data['email']
        pwd = request.data['password']

        x = User.objects.filter(email=email).first()

        if x is None :
            raise AuthenticationFailed("Email deos not match")
        
        if not x.check_password(pwd):
            raise AuthenticationFailed("wrong Password")

        
        payload = {
            'id' : x.id,
            'exp' : datetime.datetime.utcnow() + datetime.timedelta(minutes=30) ,
            'iat' : datetime.datetime.utcnow()
        }

        token = jwt.encode(payload,'secret', algorithm='HS256')

        response = Response(
            {
                "message": "login success",
            "token": token
            }
        )
        response.set_cookie(key='jwt',value=token, httponly=True)


        return response
    

class UserDetails(APIView):

    def get(self,request):

        token = request.COOKIES.get('jwt')

        if not token :
            raise AuthenticationFailed('token does not exist')

        try :
            payload = jwt.decode(token,'secret',algorithms=['HS256'])

        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token Expired")
        
        user = User.objects.filter(id=payload['id']).first()
        serializer = UserSerializer(user)
        return Response(serializer.data)
    

class UserLogout(APIView):

        def post(self,request):

            response=Response()

            response.delete_cookie('jwt')
            response.data = {
                "Logout success"
            }
            return response

        

    







   
        




