from django.contrib import admin
from .models import SensorReading


@admin.register(SensorReading)
class SensorReadingAdmin(admin.ModelAdmin):
    list_display = ("field", "captured_at", "soil_moisture", "temperature_c")
    list_filter = ("field",)
    search_fields = ("field__name", "note")