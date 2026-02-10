from lum_app.models import *
from rest_framework import serializers

class Studentserializer(serializers.ModelSerializer):
    class Meta:
        model = StudentDb
        fields = "__all__"
        read_only_fields = ["id"]