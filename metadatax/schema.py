import graphene
from graphene_django.debug import DjangoDebug

from metadatax.acquisition.schema import AcquisitionMutation, AcquisitionQuery
from metadatax.bibliography.schema import (
    BibliographyQuery,
    BibliographyStatusEnum,
    BibliographyTypeEnum,
)
from metadatax.common.schema import CommonMutation, CommonQuery, RoleEnum
from metadatax.data.schema import DataMutation, DataQuery
from metadatax.equipment.schema import EquipmentMutation, EquipmentQuery
from metadatax.ontology.schema import OntologyMutation, OntologyQuery


class Query(
    CommonQuery,
    AcquisitionQuery,
    DataQuery,
    EquipmentQuery,
    BibliographyQuery,
    OntologyQuery,
    graphene.ObjectType,
):
    debug = graphene.Field(DjangoDebug, name="_debug")


class Mutation(
    CommonMutation,
    AcquisitionMutation,
    OntologyMutation,
    EquipmentMutation,
    DataMutation,
    graphene.ObjectType,
):
    debug = graphene.Field(DjangoDebug, name="_debug")


schema = graphene.Schema(
    query=Query,
    mutation=Mutation,
    types=[
        RoleEnum,
        BibliographyTypeEnum,
        BibliographyStatusEnum,
    ],
)
