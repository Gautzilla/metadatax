from graphene import ObjectType

from .contact import ContactMutation
from .institution import InstitutionMutation
from .person import CreatePerson
from .team import TeamMutation


class CommonMutation(ObjectType):
    institution = InstitutionMutation.Field()
    team = TeamMutation.Field()
    create_person = CreatePerson.Field()

    contact = ContactMutation.Field()
