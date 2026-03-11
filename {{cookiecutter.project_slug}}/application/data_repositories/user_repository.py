"""User data access — encapsulates database queries for User entities."""

from application.data_entities.user_entity import User


class UserRepository:
    """Repository for User entity database operations."""

    @staticmethod
    def find_by_email(email: str) -> User | None:
        """Find a user by email address."""
        return User.objects.filter(email=email).first()

    @staticmethod
    def find_by_id(user_id: int) -> User | None:
        """Find a user by primary key."""
        return User.objects.filter(pk=user_id).first()

    @staticmethod
    def create_user(email: str, password: str, **extra_fields) -> User:
        """Create a new user with the given email and password."""
        extra_fields.setdefault("username", email)
        user = User.objects.create_user(
            username=extra_fields.pop("username"),
            email=email,
            password=password,
            **extra_fields,
        )
        return user

    @staticmethod
    def email_exists(email: str) -> bool:
        """Check if a user with the given email already exists."""
        return User.objects.filter(email=email).exists()
