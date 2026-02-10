from rest_framework import serializers
from .models import User, Todomodel



class Userserializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ["username","password","email"]


    def create_user(self,validated_data):
         
         user = User.objects.create_user(username=validated_data["username"],email= validated_data["email"],password=["password"])
         return user


class Todoserializer(serializers.ModelSerializer):

    class Meta:
        model = Todomodel
        fields = "__all__"
        


