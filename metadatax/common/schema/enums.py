import graphene
from django_sidekit.schema.types import ExtendedEnumType

from metadatax.common.models import Accessibility, Role

__all__ = [
    "AccessibilityEnum",
    "ContactTypeEnum",
    "RoleEnum",
]


class RoleEnum(ExtendedEnumType):
    class Meta:
        enum = Role

    MainContact = "MC"
    Funder = "F"
    ProjectOwner = "PO"
    ProjectManager = "PM"
    DatasetSupplier = "DS"
    DatasetProducer = "DP"
    ProductionDatabase = "PD"
    ContactPoint = "CP"


class AccessibilityEnum(ExtendedEnumType):
    class Meta:
        enum = Accessibility

    Confidential = "C"
    UponRequest = "R"
    OpenAccess = "O"


class ContactTypeEnum(graphene.Enum):
    person = "person"
    team = "team"
    institution = "institution"

    @staticmethod
    def choices() -> list[tuple[str, str]]:
        return [
            (ContactTypeEnum.person, "person"),
            (ContactTypeEnum.team, "team"),
            (ContactTypeEnum.institution, "institution"),
        ]
