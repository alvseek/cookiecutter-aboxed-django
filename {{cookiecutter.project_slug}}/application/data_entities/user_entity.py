"""Custom User model — extends Django's AbstractUser."""

from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User model for {{ cookiecutter.project_name }}.

    Using a custom User model from day 1 is Django best practice.
    Changing AUTH_USER_MODEL after the first migration requires a database reset.
    Add custom fields here as your project grows.
    """

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.email or self.username
