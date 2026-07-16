from django.contrib import admin

from .models import User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):

    list_display = (
        "employee_id",
        "email",
        "first_name",
        "last_name",
        "is_active",
    )

    search_fields = (
        "email",
        "employee_id",
    )