"""
Data entities (Django models) — re-exported here for Django ORM discovery.

Django expects models to be importable from the app's models module.
Since our models live in data_entities/*.py (A-Boxed pattern), we
re-export them here so Django can discover them.
"""

from application.data_entities.user_entity import User  # noqa: F401

__all__ = ["User"]
