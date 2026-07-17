from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = (
            "id",
            "employee_id",
            "email",
            "first_name",
            "last_name",
            "phone",
            "profile_image",
        )