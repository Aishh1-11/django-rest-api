

"""
Docstring for ApiSample.apiApp.serializers

module used  to main  the API  repesentation like converting different datatypes data from json python natives(dictionaries) and vice versa


serialization : convert the queryset format to json for send as response 
deserialization :convert the json data from request to python native for execute the request 
"""

from rest_framework import serializers

from apiApp.models import TaskModel

class Taskserializer(serializers.ModelSerializer):

    class Meta :

        model = TaskModel
        fields = "__all__"


