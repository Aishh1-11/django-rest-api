from rest_framework import serializers
from sample_app.models import *


class Taskserializer(serializers.ModelSerializer):
    class Meta:
        model = Taskmodel
        fields = "__all__"
        