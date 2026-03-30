from django.db import models

# Create your models here.
class todo_tasks(models.Model):
    title=models.CharField(max_length=100)
    mytask=models.CharField(max_length=200)
    