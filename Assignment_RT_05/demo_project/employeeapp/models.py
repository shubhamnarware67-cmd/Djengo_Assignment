from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    bp = models.IntegerField()

    def __str__(self):
        return self.name