from django.contrib import admin
from .models import Field


@admin.register(Field)
class FieldAdmin(admin.ModelAdmin):
    list_display = ("name", "location", "size_hectare", "is_active")
    list_filter = ("is_active",)
    search_fields = ("name", "location")
