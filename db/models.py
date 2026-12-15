from django.db import models


class Race(models.Model):
    name = model.CharField(unique=True,  max_length=255)
    description = model.TextField(blank=True)

