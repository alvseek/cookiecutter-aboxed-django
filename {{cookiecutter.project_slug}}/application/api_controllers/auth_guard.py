"""Authentication guards (permission classes)."""

from rest_framework.permissions import IsAuthenticated


class IsAuthenticatedGuard(IsAuthenticated):
    """
    Guard that requires a valid JWT token.

    Wraps DRF's IsAuthenticated for A-Boxed naming consistency.
    Usage: permission_classes = [IsAuthenticatedGuard]
    """

    message = "Authentication required."
