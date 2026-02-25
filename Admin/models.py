from django.db import models


# Create your models here.
class  Student(models.Model):
       name = models.CharField(max_length=20)
       course = models.CharField(max_length=50)
       age = models.IntegerField()
       email = models.EmailField(max_length=100, null=True, blank=True)
       date = models.DateField(null=True, blank=True)

       def __str__(self):
           return self.name


