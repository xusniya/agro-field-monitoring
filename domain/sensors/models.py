from django.db import models


class SensorReading(models.Model):
    field = models.ForeignKey(
        "fields.Field",
        on_delete=models.CASCADE,
        related_name="readings",
    )
    captured_at = models.DateTimeField()
    soil_moisture = models.DecimalField(max_digits=5, decimal_places=2)  # %
    temperature_c = models.DecimalField(max_digits=5, decimal_places=2)  # C
    note = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"{self.field.name} @ {self.captured_at:%Y-%m-%d %H:%M}"
