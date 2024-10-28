from django.db import models


# Create your models here.

class Activity(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(max_length=500)
    opening_date = models.DateTimeField(auto_now_add=True)
    closing_date = models.DateTimeField()
