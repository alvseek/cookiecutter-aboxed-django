"""E2E tests for auth API endpoints."""

import pytest
from django.urls import reverse


# ---------------------------------------------------------------------------
# POST /api/auth/register/
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestRegister:
    url = "/api/auth/register/"

    def test_register_success(self, api_client):
        response = api_client.post(
            self.url,
            {"email": "new@test.com", "password": "testpass123", "first_name": "New", "last_name": "User"},
            format="json",
        )
        assert response.status_code == 201
        data = response.json()
        assert data["user"]["email"] == "new@test.com"
        assert data["user"]["first_name"] == "New"
        assert "access" in data
        assert "refresh" in data

    def test_register_duplicate_email(self, api_client, user):
        response = api_client.post(
            self.url,
            {"email": "user@test.com", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 400
        assert "already exists" in response.json()["detail"]

    def test_register_invalid_email(self, api_client):
        response = api_client.post(
            self.url,
            {"email": "not-an-email", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 400

    def test_register_short_password(self, api_client):
        response = api_client.post(
            self.url,
            {"email": "new@test.com", "password": "short"},
            format="json",
        )
        assert response.status_code == 400


# ---------------------------------------------------------------------------
# POST /api/auth/login/
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestLogin:
    url = "/api/auth/login/"

    def test_login_success(self, api_client, user):
        response = api_client.post(
            self.url,
            {"email": "user@test.com", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 200
        data = response.json()
        assert "access" in data
        assert "refresh" in data

    def test_login_wrong_password(self, api_client, user):
        response = api_client.post(
            self.url,
            {"email": "user@test.com", "password": "wrongpassword"},
            format="json",
        )
        assert response.status_code == 401
        assert "Invalid" in response.json()["detail"]

    def test_login_nonexistent_user(self, api_client):
        response = api_client.post(
            self.url,
            {"email": "nobody@test.com", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 401


# ---------------------------------------------------------------------------
# GET /api/auth/me/
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestMe:
    url = "/api/auth/me/"

    def test_me_authenticated(self, authenticated_client, user):
        response = authenticated_client.get(self.url)
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == "user@test.com"
        assert data["id"] == user.id

    def test_me_unauthenticated(self, api_client):
        response = api_client.get(self.url)
        assert response.status_code == 401


# ---------------------------------------------------------------------------
# POST /api/auth/token/refresh/
# ---------------------------------------------------------------------------


@pytest.mark.django_db
class TestTokenRefresh:
    url = "/api/auth/token/refresh/"

    def test_refresh_success(self, api_client, user):
        from rest_framework_simplejwt.tokens import RefreshToken

        refresh = RefreshToken.for_user(user)
        response = api_client.post(
            self.url,
            {"refresh": str(refresh)},
            format="json",
        )
        assert response.status_code == 200
        assert "access" in response.json()

    def test_refresh_invalid_token(self, api_client):
        response = api_client.post(
            self.url,
            {"refresh": "invalid-token"},
            format="json",
        )
        assert response.status_code == 401
