from django.db import models

# Create your models here.
class Trains(models.Model):
    name=models.CharField(max_length=50)
    start=models.CharField(max_length=30)
    destination=models.CharField(max_length=30)
    availability=models.BooleanField()
