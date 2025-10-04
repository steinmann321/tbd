"""
Serializers for authentication endpoints.
"""
from rest_framework import serializers
from django.contrib.auth import get_user_model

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


class UserSerializer(serializers.ModelSerializer):
    """Serializer for User model."""
    class Meta:
        model = User
        fields = ('id', 'email', 'is_staff', 'is_active')
        read_only_fields = ('id', 'email', 'is_staff', 'is_active')
