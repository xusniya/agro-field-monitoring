from django.db import models


class AlertRule(models.Model):
    METRIC_CHOICES = [
        ("soil_moisture", "Soil moisture (%)"),
        ("temperature_c", "Temperature (C)"),
    ]

    field = models.ForeignKey(
        "fields.Field",
        on_delete=models.CASCADE,
        related_name="alert_rules",
    )

    metric = models.CharField(max_length=20, choices=METRIC_CHOICES)
    min_value = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)
    max_value = models.DecimalField(max_digits=6, decimal_places=2, null=True, blank=True)

    is_enabled = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.field.name}: {self.metric}"
class AlertEvent(models.Model):
    rule = models.ForeignKey("alerts.AlertRule", on_delete=models.CASCADE, related_name="events")
    reading = models.ForeignKey("sensors.SensorReading", on_delete=models.CASCADE, related_name="alert_events")

    metric = models.CharField(max_length=20)
    value = models.DecimalField(max_digits=6, decimal_places=2)
    triggered_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"ALERT {self.rule.field.name} {self.metric}={self.value}"