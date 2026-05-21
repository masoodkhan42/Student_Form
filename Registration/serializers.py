from .models import Registration
from rest_framework import serializers
from django.core.exceptions import ValidationError  
class RegistrationSerializer(serializers.ModelSerializer):
    class Meta:
        model=Registration
        fields="__all__"
    def validate_phone(self, value):

        if not value.startswith("03"):
            raise ValidationError(
                "Phone number must start with 03"
            )

        if len(value) != 11:
            raise ValidationError(
                "Phone number must be exactly 11 digits"
            )

        return value


    def validate_fullname(self, value):

        if len(value) < 3:
            raise ValidationError(
                "Name is too short"
            )

        return value

    