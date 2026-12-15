from metadatax.data.admin import DetectionFileAdmin

from .campaign import CampaignAdmin
from .deployment_mobile_position import DeploymentMobilePositionAdmin
from .project_type import ProjectTypeAdmin
from .site import SiteAdmin

__all__ = [
    "CampaignAdmin",
    "DeploymentMobilePositionAdmin",
    "DetectionFileAdmin",
    "ProjectTypeAdmin",
    "SiteAdmin",
]
