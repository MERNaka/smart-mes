from django.db import models

from .querysets import BaseQuerySet


class BaseManager(models.Manager):

    def get_queryset(self):
        return BaseQuerySet(
            self.model,
            using=self._db
        )

    def active(self):
        return self.get_queryset().active()

    def deleted(self):
        return self.get_queryset().deleted()

    def inactive(self):
        return self.get_queryset().inactive()