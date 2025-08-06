# models.py (mongoengine models)
from django.db import models

class CriminalImage(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='criminals/')

    def __str__(self):
        return self.name
