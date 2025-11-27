from rest_framework import serializers
from .models import usermodel,upimodel,adminmodel

class userserializer(serializers.ModelSerializer):
    class Meta:
        model=usermodel
        fields="__all__"

class adminserializer(serializers.ModelSerializer):
    class Meta:
        model=adminmodel
        fields="__all__"



class upiserializer(serializers.ModelSerializer):
    class Meta:
        model=upimodel
        fields="__all__"