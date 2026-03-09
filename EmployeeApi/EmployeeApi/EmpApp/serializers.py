from rest_framework import serializers
from .models import EmployeeDb, User


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDb
        fields = "__all__"


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = [
            'id', 'name', 'email', 'password'
        ]

        extra_kwargs = {
            'password' : {'write_only':True}
        }

    def create(self,validated_data):

        pwd = validated_data.pop('password',None)
        instance = self.Meta.model(**validated_data)
        if pwd is not None:
            instance.set_password(pwd)

        instance.save()
        return instance
    