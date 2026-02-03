from django.urls import path, include
from rest_framework.routers import DefaultRouter
from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView
from domain.fields.api import FieldViewSet
from domain.sensors.api import SensorReadingViewSet
from domain.alerts.api import AlertRuleViewSet
from domain.alerts.api import AlertEventViewSet
router = DefaultRouter()
router.register(r"fields", FieldViewSet, basename="field")
router.register(r"readings", SensorReadingViewSet, basename="reading")
router.register(r"alert-rules", AlertRuleViewSet, basename="alert-rule")
router.register(r"alert-events", AlertEventViewSet, basename="alert-event")

urlpatterns = [
    path("schema/", SpectacularAPIView.as_view(), name="schema"),
    path("docs/", SpectacularSwaggerView.as_view(url_name="schema"), name="docs"),
    path("", include(router.urls)),
]