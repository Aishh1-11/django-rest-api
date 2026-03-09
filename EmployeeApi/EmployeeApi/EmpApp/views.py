
from rest_framework.views import APIView
from .models import EmployeeDb, User
from .serializers import EmployeeSerializer, UserSerializer
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from rest_framework.exceptions import AuthenticationFailed
import jwt,datetime


# Create your views here.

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

        if x is None:

            raise AuthenticationFailed("Email does not match")
        
        if not x.check_password(pwd):

            raise AuthenticationFailed("Password does not match")
        
        payload = {

            'id':x.id,
            'exp':datetime.datetime.utcnow() + datetime.timedelta(minutes=30),

            'iat' : datetime.datetime.utcnow()


        }

        token = jwt.encode(payload, 'secret', algorithm='HS256')

        response = Response()
        response.set_cookie(key='jwt', value=token, httponly=True )


        return response
    


class UserDetails(APIView):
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
    
class UserLogout(APIView):
    def post(self,request):
        response = Response()
        response.delete_cookie('jwt')
        response.data = {
            "Logout": "succes..."
        }

        return response

def authenticate_user(request):
    token = request.COOKIES.get('jwt')

    if not token:
        raise AuthenticationFailed('token does not exist')
    try:
        payload =jwt.decode(token,'secret',algorithms=['HS256'])
    
    except jwt.ExpiredSignatureError:
        raise AuthenticationFailed("Token expired")

    

















class Employee(APIView):

    def post(self,request):

        authenticate_user(request)
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        
        return Response({"message":"Not created"}, status=status.HTTP_400_BAD_REQUEST)
    

    def get(self,request):

        authenticate_user(request)
        result = EmployeeDb.objects.all()
        serializer = EmployeeSerializer(result,many=True)

        return Response(serializer.data,status=status.HTTP_200_OK)

class EmployeeDetail(APIView):
    
    def get(self,request,id):

        authenticate_user(request)

        emp = get_object_or_404(EmployeeDb,pk=id)
        serializer = EmployeeSerializer(emp)
        return Response(serializer.data,status=status.HTTP_200_OK)
    
    def put(self,request,id):

        authenticate_user(request)
        emp = get_object_or_404(EmployeeDb,pk=id)

        serializer = EmployeeSerializer(emp,data=request.data)

        if serializer.is_valid():
            serializer.save()

            return Response(serializer.data,status=status.HTTP_200_OK)
        
        return Response({"message":"not accepeted"},status=status.HTTP_400_BAD_REQUEST)
    

    def delete(self,request,id):

        authenticate_user(request)

        emp = get_object_or_404(EmployeeDb,pk=id)

        emp.delete()

        return Response({"message":"Success"},status=status.HTTP_200_OK)

    
   

