from django.db import models

# Create your models here.

class InstagramRegister(models.Model):
    name=models.CharField(max_length=32)
    username=models.CharField(max_length=20)
    email=models.EmailField()
    image=models.ImageField(upload_to='profile_pic')