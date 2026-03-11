"""
Django AppConfig for the application package.

Handles A-Boxed compatibility: model discovery from data_entities/
and admin registration from configuration/admin.py.
"""

import importlib

from django.apps import AppConfig


class ApplicationConfig(AppConfig):
    default_auto_field = "django.db.models.BigAutoField"
    name = "application"

    def ready(self):
        # Import admin registrations from A-Boxed configuration/ folder
        importlib.import_module("application.configuration.admin")
