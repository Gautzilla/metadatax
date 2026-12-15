from django.db import models

from . import Bibliography
from .__enums__ import BibliographyType
from .conference import Conference


class PosterManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=BibliographyType.POSTER)


class Poster(Conference, Bibliography):
    objects = PosterManager()

    class Meta:
        proxy = True

    def __str__(self):
        if self.poster_url:
            return f"{super().__str__()}, {self.poster_url}"
        return super().__str__()
