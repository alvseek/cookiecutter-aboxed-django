"""Global JSON error handler middleware."""

import logging

from django.http import JsonResponse

logger = logging.getLogger(__name__)


class JsonErrorHandlerMiddleware:
    """
    Catches unhandled exceptions and returns JSON error responses.

    Ensures API consumers always receive JSON (not HTML error pages)
    for server errors. DRF handles its own exceptions; this catches
    errors outside DRF views (admin, static files, etc.) and any
    unhandled exceptions that escape DRF's exception handling.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)

        # Convert Django's HTML 404/403 to JSON for API paths
        if request.path.startswith("/api/") and response.status_code in (403, 404, 405):
            if "text/html" in response.get("Content-Type", ""):
                return JsonResponse(
                    {"detail": self._get_status_message(response.status_code)},
                    status=response.status_code,
                )

        return response

    def process_exception(self, request, exception):
        """Handle unhandled exceptions with JSON response."""
        logger.exception("Unhandled exception: %s", exception)
        return JsonResponse(
            {"detail": "Internal server error."},
            status=500,
        )

    @staticmethod
    def _get_status_message(status_code: int) -> str:
        messages = {
            403: "Forbidden.",
            404: "Not found.",
            405: "Method not allowed.",
        }
        return messages.get(status_code, "Error.")
