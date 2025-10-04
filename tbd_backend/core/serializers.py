"""
Serializers for authentication endpoints.
"""
import re
from rest_framework import serializers
from django.contrib.auth import get_user_model
from django.contrib.auth.models import BaseUserManager

User = get_user_model()


class LoginSerializer(serializers.Serializer):
    """Serializer for login endpoint."""
    email = serializers.EmailField(required=True, allow_blank=False)
    password = serializers.CharField(
        required=True,
        allow_blank=False,
        style={'input_type': 'password'},
        write_only=True
    )


class RegistrationSerializer(serializers.Serializer):
    """Serializer for user registration endpoint."""
    email = serializers.EmailField(required=True, allow_blank=False)
    password = serializers.CharField(
        required=True,
        allow_blank=False,
        style={'input_type': 'password'},
        write_only=True,
        min_length=8
    )
    password_confirm = serializers.CharField(
        required=True,
        allow_blank=False,
        style={'input_type': 'password'},
        write_only=True
    )
    first_name = serializers.CharField(
        required=False,
        allow_blank=True,
        max_length=150
    )
    last_name = serializers.CharField(
        required=False,
        allow_blank=True,
        max_length=150
    )

    def validate_email(self, value):
        """
        Validate email is unique (case-insensitive check).
        """
        # Normalize email domain to lowercase
        email_normalized = BaseUserManager.normalize_email(value)

        # Check if email already exists (case-insensitive)
        if User.objects.filter(email__iexact=email_normalized).exists():
            raise serializers.ValidationError("This email is already registered")

        return email_normalized

    def validate_password(self, value):
        """
        Validate password meets strength requirements:
        - Minimum 8 characters (enforced by field min_length)
        - At least one letter
        - At least one number
        """
        # Check for at least one letter
        if not re.search(r'[a-zA-Z]', value):
            raise serializers.ValidationError(
                "Password must contain at least one letter"
            )

        # Check for at least one number
        if not re.search(r'\d', value):
            raise serializers.ValidationError(
                "Password must contain at least one number"
            )

        return value

    def validate(self, attrs):
        """
        Validate that password and password_confirm match.
        """
        password = attrs.get('password')
        password_confirm = attrs.get('password_confirm')

        if password != password_confirm:
            raise serializers.ValidationError({
                'password_confirm': 'Passwords do not match'
            })

        return attrs


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    class Meta:
        model = User
        fields = ('id', 'email', 'is_staff', 'is_active')
        read_only_fields = ('id', 'email', 'is_staff', 'is_active')
