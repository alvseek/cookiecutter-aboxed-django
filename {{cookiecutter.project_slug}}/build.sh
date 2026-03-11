#!/usr/bin/env bash
# Render build script for {{ cookiecutter.project_name }}
set -o errexit

# Install dependencies
pip install uv
uv sync --no-dev

# Collect static files
uv run python manage.py collectstatic --no-input

# Run database migrations
uv run python manage.py migrate
