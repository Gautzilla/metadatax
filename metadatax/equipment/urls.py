from django.urls import include, path
from rest_framework import routers

from metadatax.equipment.views import (
    EquipmentViewSet,
    MaintenanceViewSet,
    PlatformViewSet,
)

router = routers.DefaultRouter()
router.register(r"equipment", EquipmentViewSet, basename="equipment")
router.register(r"maintenance", MaintenanceViewSet, basename="maintenance")
router.register(r"platform", PlatformViewSet, basename="platform")

urlpatterns = [
    path(r"", include(router.urls)),
]
