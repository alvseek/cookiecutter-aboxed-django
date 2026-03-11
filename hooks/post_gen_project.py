"""Post-generation hook -- runs after cookiecutter creates the project."""

import subprocess
import sys


def run(cmd, description):
    """Run a command and print status."""
    print(f"\n> {description}...")
    result = subprocess.run(cmd, shell=True)
    if result.returncode != 0:
        print(f"  FAILED: {description}")
        sys.exit(result.returncode)
    print(f"  OK: {description} complete")


def main():
    print("\n" + "=" * 60)
    print("  Setting up {{ cookiecutter.project_name }}")
    print("=" * 60)

    run("uv sync", "Installing dependencies")
    run("uv run python manage.py makemigrations", "Creating database migrations")
    run("uv run python manage.py migrate", "Applying database migrations")

    print("\n" + "=" * 60)
    print("  Project ready!")
    print("=" * 60)
    print()
    print("  Next steps:")
    print("    cd {{ cookiecutter.project_slug }}")
    print("    uv run python manage.py createsuperuser")
    print("    uv run python manage.py runserver")
    print()
    print("  API docs:  http://localhost:8000/api/docs/")
    print("  Admin:     http://localhost:8000/admin/")
    print()


if __name__ == "__main__":
    main()
else:
    main()
