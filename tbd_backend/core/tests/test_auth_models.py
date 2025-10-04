"""
TDD Tests for User Model with Email Authentication

Test Coverage:
- User creation with email (not username)
- Email uniqueness validation
- Email normalization (lowercase)
- Password hashing
- User authentication with email/password
- User manager custom methods
"""
import pytest
from django.contrib.auth import get_user_model
from django.db import IntegrityError

User = get_user_model()


class TestUserModel:
    """Unit tests for custom User model with email authentication."""

    def test_create_user_with_email(self):
        """Test creating a user with email instead of username."""
        email = 'test@example.com'
        password = 'testpass123'
        user = User.objects.create_user(email=email, password=password)

        assert user.email == email
        assert user.username == email  # username field should equal email
        assert user.check_password(password)
        assert user.is_active is True
        assert user.is_staff is False
        assert user.is_superuser is False

    def test_create_user_email_normalized(self):
        """Test email is normalized (lowercase) when creating user."""
        email = 'Test@EXAMPLE.COM'
        user = User.objects.create_user(email=email, password='testpass123')

        assert user.email == 'Test@example.com'  # Domain should be lowercase
        assert user.username == 'Test@example.com'

    def test_create_user_without_email_raises_error(self):
        """Test creating user without email raises ValueError."""
        with pytest.raises(ValueError, match='The Email field must be set'):
            User.objects.create_user(email='', password='testpass123')

    def test_create_user_duplicate_email_raises_error(self):
        """Test creating user with duplicate email raises IntegrityError."""
        email = 'duplicate@example.com'
        User.objects.create_user(email=email, password='testpass123')

        with pytest.raises(IntegrityError):
            User.objects.create_user(email=email, password='anotherpass456')

    def test_create_superuser(self):
        """Test creating a superuser with email."""
        email = 'admin@example.com'
        password = 'adminpass123'
        user = User.objects.create_superuser(email=email, password=password)

        assert user.email == email
        assert user.username == email
        assert user.check_password(password)
        assert user.is_active is True
        assert user.is_staff is True
        assert user.is_superuser is True

    def test_create_superuser_must_have_is_staff_true(self):
        """Test creating superuser with is_staff=False raises ValueError."""
        with pytest.raises(ValueError, match='Superuser must have is_staff=True'):
            User.objects.create_superuser(
                email='admin@example.com',
                password='adminpass123',
                is_staff=False
            )

    def test_create_superuser_must_have_is_superuser_true(self):
        """Test creating superuser with is_superuser=False raises ValueError."""
        with pytest.raises(ValueError, match='Superuser must have is_superuser=True'):
            User.objects.create_superuser(
                email='admin@example.com',
                password='adminpass123',
                is_superuser=False
            )

    def test_user_string_representation(self):
        """Test user string representation returns email."""
        email = 'test@example.com'
        user = User.objects.create_user(email=email, password='testpass123')

        assert str(user) == email

    def test_authenticate_user_with_email(self):
        """Test Django authentication backend works with email."""
        from django.contrib.auth import authenticate

        email = 'auth@example.com'
        password = 'authpass123'
        User.objects.create_user(email=email, password=password)

        # Should authenticate with email
        user = authenticate(username=email, password=password)
        assert user is not None
        assert user.email == email

    def test_authenticate_user_with_wrong_password(self):
        """Test authentication fails with wrong password."""
        from django.contrib.auth import authenticate

        email = 'auth@example.com'
        password = 'authpass123'
        User.objects.create_user(email=email, password=password)

        user = authenticate(username=email, password='wrongpassword')
        assert user is None

    def test_authenticate_user_with_nonexistent_email(self):
        """Test authentication fails with non-existent email."""
        from django.contrib.auth import authenticate

        user = authenticate(username='nonexistent@example.com', password='anypass')
        assert user is None
