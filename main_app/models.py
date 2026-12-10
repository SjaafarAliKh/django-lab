from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class CareTag(models.Model):
    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name


class Plant(models.Model):
    SUNLIGHT_CHOICES = [
        ("FULL", "Full Sun"),
        ("PART", "Partial Shade"),
        ("SHADE", "Low Light / Shade"),
    ]

    name = models.CharField(max_length=150)
    species = models.CharField(max_length=150)
    description = models.TextField()
    sunlight = models.CharField(max_length=10, choices=SUNLIGHT_CHOICES, default="PART")
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    care_tags = models.ManyToManyField(CareTag, blank=True)

    def __str__(self):
        return self.name

    def get_absolute_url(self):
        return reverse("plant-detail", kwargs={"plant_id": self.pk})


class Watering(models.Model):
    date = models.DateField("Watering Date")
    amount_ml = models.PositiveIntegerField("Amount (ml)")
    notes = models.CharField(max_length=200, blank=True)
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE, related_name="waterings")

    def __str__(self):
        return f"{self.plant.name} watered on {self.date}"

    class Meta:
        ordering = ["-date"]
