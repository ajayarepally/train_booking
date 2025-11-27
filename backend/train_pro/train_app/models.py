from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class usermodel(models.Model):
    username=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    email=models.CharField(max_length=20)
    role=models.CharField(max_length=10,default="user")

class upimodel(models.Model):
    bank=models.CharField(max_length=20)
    upiid=models.CharField(max_length=20)
    phone=models.CharField(max_length=10)

class adminmodel(models.Model):
    username=models.CharField(max_length=30)
    password=models.CharField(max_length=30)
    email=models.CharField(max_length=20)
    role=models.CharField(max_length=10,default="user")

    