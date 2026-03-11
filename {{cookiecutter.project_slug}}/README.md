# {{ cookiecutter.project_name }}

{{ cookiecutter.description }}

Built with [A-Boxed Level 1](https://github.com/yourusername/cookiecutter-aboxed-django) architecture pattern + Django REST Framework.

## Quick Start

```bash
# Install dependencies
uv sync

# Run database migrations
uv run python manage.py makemigrations
uv run python manage.py migrate

# Create admin user
uv run python manage.py createsuperuser

# Start development server
uv run python manage.py runserver
```

## API Endpoints

| Method | URL | Auth | Description |
|--------|-----|------|-------------|
| POST | `/api/auth/register/` | No | Register new user |
| POST | `/api/auth/login/` | No | Login, get JWT tokens |
| POST | `/api/auth/token/refresh/` | No | Refresh access token |
| GET | `/api/auth/me/` | Yes | Get current user profile |
| GET | `/api/docs/` | No | Swagger UI (OpenAPI docs) |
| GET | `/api/schema/` | No | OpenAPI JSON schema |
| GET | `/admin/` | Staff | Django admin panel |

## Architecture: A-Boxed Level 1

This project uses the **A-Boxed Level 1** folder structure — a language-agnostic architecture pattern with semantic folder naming.

### Folder → Layer Mapping

```
application/                    # Single Django app (A-Boxed module)
├── api_controllers/            # Presentation layer (DRF views/viewsets)
│   ├── auth_controller.py      #   ViewSets handle HTTP, call services
│   ├── auth_guard.py           #   Permission classes (JWT guards)
│   └── urls.py                 #   API URL routing
├── api_dto/                    # Data Transfer Objects (DRF serializers)
│   ├── requests/               #   Input validation serializers
│   └── responses/              #   Output shaping serializers
├── api_integrations/           # External service clients (empty starter)
├── business_services/          # Business logic layer
│   └── auth_service.py         #   Orchestrates repos + domain logic
├── business_domain/            # Domain models / pure logic (optional)
├── data_repositories/          # Data access layer
│   └── user_repository.py      #   Encapsulates DB queries
├── data_entities/              # Database models (Django ORM)
│   ├── user_entity.py          #   Custom User model
│   └── migrations/             #   Django migrations
├── middleware/                  # HTTP middleware
│   └── error_handler.py        #   Global JSON error responses
├── common/                     # Shared helpers / validators
└── configuration/              # App configuration
    └── admin.py                # Django admin registrations
```

### Request Flow

```
HTTP Request
  → config/urls.py (routing)
  → middleware/ (cross-cutting concerns)
  → api_controllers/ (presentation)
    → api_dto/requests/ (input validation)
    → business_services/ (business logic)
      → data_repositories/ (data access)
        → data_entities/ (ORM query)
    → api_dto/responses/ (output shaping)
  → HTTP Response (JSON)
```

### Django ↔ A-Boxed Compatibility

Django auto-discovers `models.py` and `admin.py` at the app root. This template handles the A-Boxed folder mapping:

- **Models**: `data_entities/__init__.py` re-exports models → `models.py` proxies the import
- **Migrations**: `MIGRATION_MODULES` in settings points to `application.data_entities.migrations`
- **Admin**: `apps.py` `ready()` imports `configuration.admin`

## Adding New Resources

When adding a new resource (e.g., "Product"), create these files:

1. `data_entities/product_entity.py` — Django model
2. `data_repositories/product_repository.py` — Database queries
3. `business_services/product_service.py` — Business logic
4. `api_dto/requests/product_request_dto.py` — Input serializer
5. `api_dto/responses/product_response_dto.py` — Output serializer
6. `api_controllers/product_controller.py` — ViewSet/views
7. Update `data_entities/__init__.py` — Add model re-export
8. Update `models.py` — Re-export stays generic (`from data_entities import *`)
9. Update `api_controllers/urls.py` — Add URL patterns
10. Update `configuration/admin.py` — Register model in admin
11. Run `uv run python manage.py makemigrations` — Generate migration

## Testing

```bash
# Run all tests
uv run pytest

# Run with verbose output
uv run pytest -v

# Run specific test class
uv run pytest tests/api_controllers/test_auth_controller.py::TestRegister
```

## Deployment (Render)

### Prerequisites
1. Create a [Render](https://render.com) account
2. Create a [Neon](https://neon.tech) PostgreSQL database (free tier, never expires)

### Deploy
1. Push to GitHub
2. Connect repo to Render (Blueprint → `render.yaml`)
3. Set environment variables:
   - `DATABASE_URL` — Neon PostgreSQL connection string
   - `CORS_ALLOWED_ORIGINS` — Your frontend URL(s)
4. Deploy

### Local Production Test
```bash
DJANGO_SETTINGS_MODULE=config.settings.production uv run gunicorn config.wsgi:application
```

## Development Tools

- **Swagger UI**: `http://localhost:8000/api/docs/`
- **Django Admin**: `http://localhost:8000/admin/`
- **Debug Toolbar**: Enabled in local development (bottom of page)
- **Linting**: `uv run ruff check .`
- **Formatting**: `uv run ruff format .`
