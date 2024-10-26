from django.db import models
from django.contrib.auth.models import AbstractUser, Group


# Create your models here.

class User(AbstractUser):
    tel = models.CharField(max_length=12, verbose_name="Numéro de telephone")
