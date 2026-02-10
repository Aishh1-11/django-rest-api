from rest_framework import serializers
from .models import EmployeeDb

class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = EmployeeDb
        fields = "__all__"