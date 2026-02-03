from rest_framework import serializers, viewsets, filters
from .models import Field


class FieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = Field
        fields = ["id", "name", "location", "size_hectare", "is_active", "created_at"]
        read_only_fields = ["id", "created_at"]


class FieldViewSet(viewsets.ModelViewSet):
    queryset = Field.objects.all().order_by("-created_at")
    serializer_class = FieldSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["name", "location"]
    ordering_fields = ["created_at", "name", "size_hectare"]