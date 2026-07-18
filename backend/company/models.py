from django.db import models

# Create your models here.
from django.db import models

from common.models import BaseModel


class Company(BaseModel):

    code = models.CharField(
        max_length=20,
        unique=True
    )

    name = models.CharField(
        max_length=200
    )

    address = models.TextField(
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    gst_number = models.CharField(
        max_length=50,
        blank=True
    )

    class Meta:
        db_table = "company"
        ordering = ["name"]

    def __str__(self):
        return self.name