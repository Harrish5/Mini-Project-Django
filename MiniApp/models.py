from django.db import models

# Create your models here.
class UsersData(models.Model):
    Name=models.CharField(max_length=25)
    Phone=models.IntegerField()
    Email=models.CharField(max_length=40)
    Password=models.CharField(max_length=16)
    