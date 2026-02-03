from django.db import models


class Field(models.Model):
    name = models.CharField(max_length=100)
    location = models.CharField(max_length=255)
    size_hectare = models.DecimalField(max_digits=6, decimal_places=2)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.location})"