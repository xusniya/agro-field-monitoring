from django.contrib import admin
from .models import AlertRule


@admin.register(AlertRule)
class AlertRuleAdmin(admin.ModelAdmin):
    list_display = ("field", "metric", "min_value", "max_value", "is_enabled")
    list_filter = ("metric", "is_enabled", "field")
from .models import AlertEvent

@admin.register(AlertEvent)
class AlertEventAdmin(admin.ModelAdmin):
    list_display = ("rule", "metric", "value", "triggered_at")
    list_filter = ("metric", "triggered_at")