"""Auth request DTOs (input serializers)."""

from rest_framework import serializers


class RegisterRequestDTO(serializers.Serializer):
    """Input for user registration."""

    email = serializers.EmailField()
    password = serializers.CharField(min_length=8, write_only=True)
    first_name = serializers.CharField(max_length=150, required=False, default="")
    last_name = serializers.CharField(max_length=150, required=False, default="")


class LoginRequestDTO(serializers.Serializer):
    """Input for user login."""

    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)
