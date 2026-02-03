from rest_framework import serializers, viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import AlertRule, AlertEvent
from domain.sensors.models import SensorReading


class AlertRuleSerializer(serializers.ModelSerializer):
    field_name = serializers.CharField(source="field.name", read_only=True)

    class Meta:
        model = AlertRule
        fields = [
            "id",
            "field",
            "field_name",
            "metric",
            "min_value",
            "max_value",
            "is_enabled",
            "created_at",
        ]
        read_only_fields = ["id", "field_name", "created_at"]


class AlertRuleViewSet(viewsets.ModelViewSet):
    queryset = AlertRule.objects.select_related("field").order_by("-created_at")
    serializer_class = AlertRuleSerializer

    @action(detail=False, methods=["get"], url_path="evaluate")
    def evaluate(self, request):
        """
        Evaluates latest reading per field against enabled rules.
        Saves AlertEvent rows for any triggered rule.
        """
        triggered = []

        rules = AlertRule.objects.select_related("field").filter(is_enabled=True)
        for rule in rules:
            latest = (
                SensorReading.objects
                .filter(field=rule.field)
                .order_by("-captured_at")
                .first()
            )
            if not latest:
                continue

            value = getattr(latest, rule.metric)

            violated = False
            if rule.min_value is not None and value < rule.min_value:
                violated = True
            if rule.max_value is not None and value > rule.max_value:
                violated = True

            if violated:
                AlertEvent.objects.create(
                    rule=rule,
                    reading=latest,
                    metric=rule.metric,
                    value=value,
                )

                triggered.append({
                    "field_id": rule.field_id,
                    "field_name": rule.field.name,
                    "metric": rule.metric,
                    "value": str(value),
                    "min_value": str(rule.min_value) if rule.min_value is not None else None,
                    "max_value": str(rule.max_value) if rule.max_value is not None else None,
                    "captured_at": latest.captured_at.isoformat(),
                })

        return Response({"triggered": triggered})


class AlertEventSerializer(serializers.ModelSerializer):
    field_name = serializers.CharField(source="rule.field.name", read_only=True)

    class Meta:
        model = AlertEvent
        fields = ["id", "rule", "field_name", "metric", "value", "triggered_at"]
        read_only_fields = ["id", "field_name", "triggered_at"]


class AlertEventViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = AlertEvent.objects.select_related("rule", "rule__field").order_by("-triggered_at")
    serializer_class = AlertEventSerializer