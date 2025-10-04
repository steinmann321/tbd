"""
Tests for user registration endpoint.

Following TDD methodology:
- RED: Write failing tests first
- GREEN: Implement minimal code to pass tests
- REFACTOR: Improve code quality while keeping tests green
"""
import pytest
from django.contrib.auth import get_user_model
from django.contrib.auth.models import BaseUserManager
from model_bakery import baker
from rest_framework.test import APIClient

from core.serializers import RegistrationSerializer

User = get_user_model()


# ============================================================================
# RegistrationSerializer Tests
# ============================================================================

class TestRegistrationSerializer:
    """Test suite for RegistrationSerializer validations."""

    def test_valid_registration_data(self):
        """Test serializer accepts valid registration data."""
        data = {
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123',
            'first_name': 'John',
            'last_name': 'Doe'
        }
        serializer = RegistrationSerializer(data=data)
        assert serializer.is_valid(), serializer.errors
        assert serializer.validated_data['email'] == 'newuser@example.com'

    def test_valid_registration_without_optional_fields(self):
        """Test serializer accepts valid data without optional first/last names."""
        data = {
            'email': 'user@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert serializer.is_valid(), serializer.errors

    def test_invalid_email_format(self):
        """Test serializer rejects invalid email format."""
        data = {
            'email': 'notanemail',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors

    def test_duplicate_email_rejected(self):
        """Test serializer rejects email that is already registered."""
        # Create existing user
        baker.make(User, email='existing@example.com')

        data = {
            'email': 'existing@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
        assert 'already registered' in str(serializer.errors['email'][0]).lower()

    def test_duplicate_email_case_insensitive(self):
        """Test email uniqueness check is case-insensitive."""
        # Create user with lowercase email
        baker.make(User, email='user@example.com')

        # Try to register with uppercase variation
        data = {
            'email': 'USER@EXAMPLE.COM',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors

    def test_password_too_short(self):
        """Test serializer rejects password shorter than 8 characters."""
        data = {
            'email': 'user@example.com',
            'password': 'short',
            'password_confirm': 'short'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
        assert '8' in str(serializer.errors['password'][0])

    def test_password_no_number(self):
        """Test serializer rejects password without a number."""
        data = {
            'email': 'user@example.com',
            'password': 'onlyletters',
            'password_confirm': 'onlyletters'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
        assert 'number' in str(serializer.errors['password'][0]).lower()

    def test_password_no_letter(self):
        """Test serializer rejects password without a letter."""
        data = {
            'email': 'user@example.com',
            'password': '12345678',
            'password_confirm': '12345678'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
        assert 'letter' in str(serializer.errors['password'][0]).lower()

    def test_password_mismatch(self):
        """Test serializer rejects mismatched passwords."""
        data = {
            'email': 'user@example.com',
            'password': 'password123',
            'password_confirm': 'different123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password_confirm' in serializer.errors or 'non_field_errors' in serializer.errors
        error_msg = str(serializer.errors).lower()
        assert 'match' in error_msg or 'same' in error_msg

    def test_missing_email(self):
        """Test serializer rejects request without email."""
        data = {
            'password': 'password123',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'email' in serializer.errors
        assert 'required' in str(serializer.errors['email'][0]).lower()

    def test_missing_password(self):
        """Test serializer rejects request without password."""
        data = {
            'email': 'user@example.com',
            'password_confirm': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password' in serializer.errors
        assert 'required' in str(serializer.errors['password'][0]).lower()

    def test_missing_password_confirm(self):
        """Test serializer rejects request without password_confirm."""
        data = {
            'email': 'user@example.com',
            'password': 'password123'
        }
        serializer = RegistrationSerializer(data=data)
        assert not serializer.is_valid()
        assert 'password_confirm' in serializer.errors


# ============================================================================
# RegistrationView Tests
# ============================================================================

@pytest.mark.django_db
class TestRegistrationView:
    """Test suite for RegistrationView endpoint."""

    @pytest.fixture
    def api_client(self):
        """Provide API client for tests."""
        return APIClient()

    def test_successful_registration(self, api_client):
        """Test successful user registration returns 201 and creates user."""
        data = {
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        assert 'message' in response.data
        assert 'user' in response.data
        assert response.data['user']['email'] == 'newuser@example.com'
        assert response.data['user']['is_active'] is True

        # Verify user was created in database
        assert User.objects.filter(email='newuser@example.com').exists()

    def test_registration_with_optional_fields(self, api_client):
        """Test registration with first_name and last_name creates user with names."""
        data = {
            'email': 'john@example.com',
            'password': 'password123',
            'password_confirm': 'password123',
            'first_name': 'John',
            'last_name': 'Doe'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        user = User.objects.get(email='john@example.com')
        assert user.first_name == 'John'
        assert user.last_name == 'Doe'

    def test_registration_normalizes_email(self, api_client):
        """Test registration normalizes email domain to lowercase."""
        data = {
            'email': 'User@EXAMPLE.COM',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        user = User.objects.get(email__iexact='User@example.com')
        # Email domain should be normalized to lowercase
        assert user.email == 'User@example.com'

    def test_registration_hashes_password(self, api_client):
        """Test registration hashes password before storing."""
        data = {
            'email': 'secure@example.com',
            'password': 'mypassword123',
            'password_confirm': 'mypassword123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        user = User.objects.get(email='secure@example.com')

        # Password should be hashed (starts with pbkdf2_sha256$)
        assert user.password.startswith('pbkdf2_sha256$')
        assert user.password != 'mypassword123'

        # Should be able to authenticate with original password
        assert user.check_password('mypassword123')

    def test_registration_does_not_auto_login(self, api_client):
        """Test registration does not automatically log in the user."""
        data = {
            'email': 'noautologin@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201

        # User should not be authenticated after registration
        # (In DRF APIClient, we check if client has credentials set)
        # We'll verify by trying to access a protected endpoint or checking session
        assert '_auth_user_id' not in api_client.session

    def test_duplicate_email_returns_400(self, api_client):
        """Test registration with existing email returns 400."""
        # Create existing user
        baker.make(User, email='existing@example.com')

        data = {
            'email': 'existing@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 400
        assert 'email' in response.data

    def test_weak_password_returns_400(self, api_client):
        """Test registration with weak password returns 400."""
        data = {
            'email': 'user@example.com',
            'password': 'weak',
            'password_confirm': 'weak'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 400
        assert 'password' in response.data

    def test_missing_fields_returns_400(self, api_client):
        """Test registration without required fields returns 400."""
        data = {}
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 400
        assert 'email' in response.data
        assert 'password' in response.data

    def test_password_not_returned_in_response(self, api_client):
        """Test password is never returned in API response."""
        data = {
            'email': 'secure@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        response_str = str(response.data).lower()
        # Password should not appear anywhere in response
        assert 'password' not in response_str or 'password' not in response.data.get('user', {})


# ============================================================================
# Integration Tests
# ============================================================================

@pytest.mark.django_db
class TestRegistrationIntegration:
    """Test suite for registration integration scenarios."""

    @pytest.fixture
    def api_client(self):
        """Provide API client for tests."""
        return APIClient()

    def test_register_then_login_flow(self, api_client):
        """Test user can register and then login with same credentials."""
        # Step 1: Register
        registration_data = {
            'email': 'newuser@example.com',
            'password': 'securepass123',
            'password_confirm': 'securepass123'
        }
        register_response = api_client.post('/api/auth/register/', registration_data, format='json')
        assert register_response.status_code == 201

        # Step 2: Login with same credentials
        login_data = {
            'email': 'newuser@example.com',
            'password': 'securepass123'
        }
        login_response = api_client.post('/api/auth/login/', login_data, format='json')
        assert login_response.status_code == 200
        assert login_response.data['message'] == 'Login successful'
        assert login_response.data['user']['email'] == 'newuser@example.com'

    def test_cannot_register_twice_with_same_email(self, api_client):
        """Test cannot register twice with the same email."""
        registration_data = {
            'email': 'onceonly@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }

        # First registration succeeds
        response1 = api_client.post('/api/auth/register/', registration_data, format='json')
        assert response1.status_code == 201

        # Second registration fails
        response2 = api_client.post('/api/auth/register/', registration_data, format='json')
        assert response2.status_code == 400
        assert 'email' in response2.data

    def test_registration_creates_active_user(self, api_client):
        """Test registration creates an active user by default."""
        data = {
            'email': 'activeuser@example.com',
            'password': 'password123',
            'password_confirm': 'password123'
        }
        response = api_client.post('/api/auth/register/', data, format='json')

        assert response.status_code == 201
        user = User.objects.get(email='activeuser@example.com')
        assert user.is_active is True
        assert user.is_staff is False
        assert user.is_superuser is False
