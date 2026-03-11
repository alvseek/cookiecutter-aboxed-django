"""
Django model discovery proxy.

Django requires models to be importable from {app}.models.
Our models live in data_entities/ (A-Boxed pattern).
This file re-exports them for Django's auto-discovery.

DO NOT define models here — add them in data_entities/ and re-export below.
"""

from application.data_entities import *  # noqa: F401, F403
