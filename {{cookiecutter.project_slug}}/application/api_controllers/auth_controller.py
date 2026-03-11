"""Auth API controller — handles registration, login, token refresh, and profile."""

from rest_framework import status
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework_simplejwt.views import TokenRefreshView

from application.api_controllers.auth_guard import IsAuthenticatedGuard
from application.api_dto.requests.auth_request_dto import LoginRequestDTO, RegisterRequestDTO
from application.api_dto.responses.auth_response_dto import TokenResponseDTO, UserResponseDTO
from application.business_services.auth_service import AuthService


class RegisterView(APIView):
    """POST /api/auth/register — Create a new user account."""

    permission_classes = [AllowAny]

    def post(self, request):
        dto = RegisterRequestDTO(data=request.data)
        dto.is_valid(raise_exception=True)

        service = AuthService()
        try:
            result = service.register_user(**dto.validated_data)
        except ValueError as e:
            return Response({"detail": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response(
            {
                "user": UserResponseDTO(result["user"]).data,
                "access": result["access"],
                "refresh": result["refresh"],
            },
            status=status.HTTP_201_CREATED,
        )


class LoginView(APIView):
    """POST /api/auth/login — Authenticate and receive JWT tokens."""

    permission_classes = [AllowAny]

    def post(self, request):
        dto = LoginRequestDTO(data=request.data)
        dto.is_valid(raise_exception=True)

        service = AuthService()
        result = service.login_user(**dto.validated_data)

        if result is None:
            return Response(
                {"detail": "Invalid email or password."},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        return Response(TokenResponseDTO(result).data)


class RefreshView(TokenRefreshView):
    """POST /api/auth/token/refresh — Refresh an access token."""

    pass


class MeView(APIView):
    """GET /api/auth/me — Get the authenticated user's profile."""

    permission_classes = [IsAuthenticatedGuard]

    def get(self, request):
        data = AuthService.get_user_profile(request.user)
        return Response(UserResponseDTO(data).data)
