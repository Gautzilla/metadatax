from graphene import ObjectType

from .behavior import BehaviorMutation
from .sound import DeleteSoundMutation, PostSoundMutation
from .source import DeleteSourceMutation, PostSourceMutation

__all__ = ["OntologyMutation"]


class OntologyMutation(ObjectType):
    # Source
    post_source = PostSourceMutation.Field()
    delete_source = DeleteSourceMutation.Field()
    # Sound
    post_sound = PostSoundMutation.Field()
    delete_sound = DeleteSoundMutation.Field()

    # Behavior
    behavior = BehaviorMutation.Field()
