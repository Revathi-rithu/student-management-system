from django.db import models

# Create your models here.
class Student(models.Model):
    stdno=models.IntegerField(primary_key=True)
    stdname=models.CharField(max_length=20)
    stdmarks=models.IntegerField()

