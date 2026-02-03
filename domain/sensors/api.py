from rest_framework import serializers, viewsets
from .models import SensorReading


class SensorReadingSerializer(serializers.ModelSerializer):
    field_name = serializers.CharField(source="field.name", read_only=True)

    class Meta:
        model = SensorReading
        fields = [
            "id",
            "field",
            "field_name",
            "captured_at",
            "soil_moisture",
            "temperature_c",
            "note",
        ]
        read_only_fields = ["id", "field_name"]


class SensorReadingViewSet(viewsets.ModelViewSet):
    serializer_class = SensorReadingSerializer

    def get_queryset(self):
        qs = SensorReading.objects.select_related("field").order_by("-captured_at")

        field_id = self.request.query_params.get("field")
        if field_id:
            qs = qs.filter(field_id=field_id)

        date_from = self.request.query_params.get("from")
        if date_from:
            qs = qs.filter(captured_at__gte=date_from)

        date_to = self.request.query_params.get("to")
        if date_to:
            qs = qs.filter(captured_at__lte=date_to)

        return qs