from django.conf import settings
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.shortcuts import render
from django.views.generic import TemplateView
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.views import APIView

from .serializers import LoginSerializer, RegistrationSerializer, UserSerializer

User = get_user_model()


@api_view(['GET'])
def health_check(request):
    """API health check endpoint"""
    return Response({"message": "it runs", "status": "healthy"})


class LoginView(APIView):
    """API view for user login with email and password."""

    def post(self, request):
        """Handle login POST request."""
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        email = serializer.validated_data['email']
        password = serializer.validated_data['password']

        # Normalize email (lowercase domain) for case-insensitive login
        from django.contrib.auth.models import BaseUserManager
        email = BaseUserManager.normalize_email(email)

        # Authenticate user (Django uses 'username' field internally, but our USERNAME_FIELD is email)
        user = authenticate(request, username=email, password=password)

        if user is None:
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )

        # Login the user (creates session)
        login(request, user)

        # Return success response with user data
        user_serializer = UserSerializer(user)
        return Response({
            'message': 'Login successful',
            'user': user_serializer.data
        }, status=status.HTTP_200_OK)


class LogoutView(APIView):
    """API view for user logout."""

    def post(self, request):
        """Handle logout POST request."""
        logout(request)
        return Response(
            {'message': 'Logout successful'},
            status=status.HTTP_200_OK
        )


class RegistrationView(APIView):
    """API view for user registration with email and password."""

    def post(self, request):
        """Handle registration POST request."""
        serializer = RegistrationSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

        # Create user with validated data
        user = User.objects.create_user(
            email=serializer.validated_data['email'],
            password=serializer.validated_data['password'],
            first_name=serializer.validated_data.get('first_name', ''),
            last_name=serializer.validated_data.get('last_name', '')
        )

        # Return success response with user data
        user_serializer = UserSerializer(user)
        return Response({
            'message': 'Registration successful',
            'user': user_serializer.data
        }, status=status.HTTP_201_CREATED)


class VueFrontendView(TemplateView):
    """
    Serves the Vue.js SPA for all non-API routes.
    Requires user to be logged in (except for /login/ route).

    In development: redirects to Vue dev server (localhost:5173)
    In production: serves the built Vue app from dist/
    """
    template_name = 'index.html'

    def get(self, request, *args, **kwargs):
        # Allow access to /login/ page without authentication
        if request.path != '/login/' and not request.user.is_authenticated:
            from django.shortcuts import redirect
            return redirect('/login/')

        if not settings.SERVE_FRONTEND:
            # In development with Vue dev server
            from django.http import HttpResponse
            return HttpResponse(
                "Frontend served by Vue dev server at http://localhost:5173",
                content_type="text/plain"
            )
        return super().get(request, *args, **kwargs)
