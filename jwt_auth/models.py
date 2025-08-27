from django.db import models
from django.contrib.auth.models import AbstractUser

# Create your models here.

class Users(AbstractUser):
    id=models.AutoField(primary_key=True)
    name=models.CharField(max_length=100)
    password=models.CharField(max_length=100)
    email=models.EmailField(max_length=150)
    mob=models.CharField(max_length=10)



    USERNAME_FIELD='id'
    
    