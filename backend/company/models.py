from django.db import models

from common.models import BaseModel


class Company(BaseModel):
    code = models.CharField(max_length=20, unique=True)

    name = models.CharField(max_length=255)

    email = models.EmailField(blank=True)

    phone = models.CharField(max_length=20, blank=True)

    website = models.URLField(blank=True)

    gst_number = models.CharField(max_length=30, blank=True)

    address1 = models.CharField(max_length=255)

    address2 = models.CharField(max_length=255, blank=True)

    city = models.CharField(max_length=100)

    state = models.CharField(max_length=100)

    country = models.CharField(max_length=100)

    postal_code = models.CharField(max_length=20)

    logo = models.ImageField(
        upload_to="company/",
        blank=True,
        null=True
    )

    class Meta:
        db_table = "company"
        ordering = ["name"]

    def __str__(self):
        return f"{self.code} - {self.name}"