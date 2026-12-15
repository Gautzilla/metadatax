from .equipment import EquipmentSerializer
from .equipment_model import (
    EquipmentModelSerializer,
    EquipmentModelSpecificationSerializer,
)
from .maintenance import MaintenanceSerializer
from .maintenance_type import MaintenanceTypeSerializer
from .platform import PlatformSerializer
from .platform_type import PlatformTypeSerializer
from .specifications import (
    AcousticDetectorSpecificationSerializer,
    HydrophoneSpecificationSerializer,
    RecorderSpecificationSerializer,
    StorageSpecificationSerializer,
)

__all__ = [
    "AcousticDetectorSpecificationSerializer",
    "EquipmentModelSerializer",
    "EquipmentModelSpecificationSerializer",
    "EquipmentSerializer",
    "HydrophoneSpecificationSerializer",
    "MaintenanceSerializer",
    "MaintenanceTypeSerializer",
    "PlatformSerializer",
    "PlatformTypeSerializer",
    "RecorderSpecificationSerializer",
    "StorageSpecificationSerializer",
]
