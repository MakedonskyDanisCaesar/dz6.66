from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    username = models.CharField(max_length=150)
    email = models.EmailField(unique=True)
    role = models.CharField(max_length=10, choices=(('user','user'),('admin','admin')), default='user')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']
