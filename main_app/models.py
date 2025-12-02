from django.db import models
from django.contrib.auth.models import User


class Brand(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Feature(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name


class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, related_name="cars")  # One-to-Many
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name="cars")   
    name = models.CharField(max_length=100)
    year = models.PositiveIntegerField()
    features = models.ManyToManyField(Feature, related_name="cars", blank=True)      # Many-to-Many

    def __str__(self):
        return f"{self.brand.name} - {self.name}"
