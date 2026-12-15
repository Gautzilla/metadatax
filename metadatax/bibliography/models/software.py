from django.db import models

from .__enums__ import BibliographyType
from .bibliography import Bibliography


class SoftwareManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(type=BibliographyType.SOFTWARE)


class Software(Bibliography):
    objects = SoftwareManager()

    class Meta:
        proxy = True

    def __str__(self):
        info = []
        if self.publication_place:
            info.append(self.publication_place)
        if self.repository_url:
            info.append(self.repository_url)
        return f"{super().__str__()}, {', '.join(info)}"
