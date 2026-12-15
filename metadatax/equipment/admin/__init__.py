from .equipment import EquipmentAdmin
from .equipment_model import EquipmentModelAdmin
from .hidden import MaintenanceTypeAdmin, PlatformTypeAdmin
from .maintenance import MaintenanceAdmin
from .platform import PlatformAdmin

__all__ = [
    "EquipmentAdmin",
    "EquipmentModelAdmin",
    "MaintenanceAdmin",
    "MaintenanceTypeAdmin",
    "PlatformAdmin",
    "PlatformTypeAdmin",
]
