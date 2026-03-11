"""Authentication business logic."""

from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken

from application.data_repositories.user_repository import UserRepository


class AuthService:
    """Handles authentication business logic — registration, login, profile."""

    def __init__(self):
        self.user_repo = UserRepository()

    def register_user(self, email: str, password: str, **extra_fields) -> dict:
        """
        Register a new user and return JWT tokens.

        Raises ValueError if email already exists.
        """
        if self.user_repo.email_exists(email):
            raise ValueError("A user with this email already exists.")

        user = self.user_repo.create_user(email=email, password=password, **extra_fields)
        tokens = RefreshToken.for_user(user)

        return {
            "user": user,
            "access": str(tokens.access_token),
            "refresh": str(tokens),
        }

    def login_user(self, email: str, password: str) -> dict | None:
        """
        Authenticate user and return JWT tokens.

        Returns None if credentials are invalid.
        """
        user = authenticate(username=email, password=password)
        if user is None:
            # Try with email as username lookup
            found = self.user_repo.find_by_email(email)
            if found:
                user = authenticate(username=found.username, password=password)

        if user is None:
            return None

        tokens = RefreshToken.for_user(user)
        return {
            "access": str(tokens.access_token),
            "refresh": str(tokens),
        }

    @staticmethod
    def get_user_profile(user) -> dict:
        """Return user profile data."""
        return {
            "id": user.id,
            "email": user.email,
            "username": user.username,
            "first_name": user.first_name,
            "last_name": user.last_name,
        }
