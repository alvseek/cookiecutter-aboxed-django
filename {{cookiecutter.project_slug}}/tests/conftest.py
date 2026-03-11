"""Shared pytest fixtures for {{ cookiecutter.project_name }}."""

import pytest
from rest_framework.test import APIClient

from application.data_entities.user_entity import User


@pytest.fixture
def api_client():
    """Unauthenticated DRF test client."""
    return APIClient()


@pytest.fixture
def create_user(db):
    """Factory fixture to create users."""

    def _create_user(email="user@test.com", password="testpass123", **kwargs):
        kwargs.setdefault("username", email)
        return User.objects.create_user(
            username=kwargs.pop("username"),
            email=email,
            password=password,
            **kwargs,
        )

    return _create_user


@pytest.fixture
def user(create_user):
    """A default test user."""
    return create_user()


@pytest.fixture
def authenticated_client(api_client, user):
    """API client authenticated with the default test user's JWT token."""
    from rest_framework_simplejwt.tokens import RefreshToken

    token = RefreshToken.for_user(user)
    api_client.credentials(HTTP_AUTHORIZATION=f"Bearer {token.access_token}")
    return api_client
