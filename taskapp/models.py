from django.db import models

# Create your models here.
class tasks(models.Model):
    taskname=models.CharField(max_length=50)
    category=models.CharField(max_length=50)
    
