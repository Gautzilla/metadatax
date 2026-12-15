from django.db import models

from .__enums__ import BibliographyType
from .bibliography import Bibliography


class ConferenceManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=BibliographyType.CONFERENCE)


class Conference(Bibliography):
    objects = ConferenceManager()

    class Meta:
        proxy = True

    def __str__(self):
        return (
            f"{super().__str__()}, {self.conference_name}, {self.conference_location}"
        )
