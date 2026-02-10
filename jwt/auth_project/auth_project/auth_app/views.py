from django.shortcuts import render
from rest_framework.views import APIView
from auth_app.models import User
from auth_app.serializers import UserSerializer
from rest_framework.response import Response
import jwt,datetime
from rest_framework.exceptions import AuthenticationFailed





class User_registration(APIView):

    def post(self,request):
        obj = UserSerializer(data=request.data)
        obj.is_valid(raise_exception=True)
        obj.save()
        return Response("Success")
    

    

class User_login(APIView):

    def post(self,request):
        email = request.data['email']
        pswd = request.data['password']

        x = User.objects.filter(email=email).first()

        if x is None:
            raise AuthenticationFailed("Email does not match")
        
        if not x.check_password(pswd):
            raise AuthenticationFailed("Password does not exist")
        

        payload = {
            'id': x.id,
            'exp': datetime.datetime.utcnow()  + datetime.timedelta(minutes=30),

            'iat': datetime.datetime.utcnow()
        }

        token = jwt.encode(payload, 'secret', algorithm='HS256')


        response = Response()
        response.set_cookie(key='jwt', value=token, httponly=True)
        
        
        return response
    
class User_details(APIView):
    def get(self,request):
        token = request.COOKIES.get('jwt')

        if not token:
            raise AuthenticationFailed("token does not exist")
            
        try:
            payload = jwt.decode(token, 'secret', algorithms=['HS256'])

        except jwt.ExpiredSignatureError:
            raise AuthenticationFailed("Token Expired")
            
        user = User.objects.filter(id=payload['id']).first()
        serializer = UserSerializer(user)

        return Response(serializer.data)
            

        

            

class User_logout(APIView):
    def post(self,request):
        response = Response()
        response.delete_cookie('jwt')
        response.data = {
            "Logout": "succes..."
        }

        return response

    




    





