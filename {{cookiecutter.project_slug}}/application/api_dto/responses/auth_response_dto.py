"""Auth response DTOs (output serializers)."""

from rest_framework import serializers


class TokenResponseDTO(serializers.Serializer):
    """Output for token responses (login, refresh)."""

    access = serializers.CharField()
    refresh = serializers.CharField(required=False)


class UserResponseDTO(serializers.Serializer):
    """Output for user profile responses."""

    id = serializers.IntegerField()
    email = serializers.EmailField()
    username = serializers.CharField()
    first_name = serializers.CharField()
    last_name = serializers.CharField()
