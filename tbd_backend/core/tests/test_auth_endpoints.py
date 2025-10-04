"""
TDD Tests for Authentication Endpoints

Test Coverage:
- Login endpoint (POST /api/auth/login/)
  - Happy path: successful login with email/password
  - Error: invalid credentials
  - Error: missing email or password
  - Error: non-existent user
  - Session creation
- Logout endpoint (POST /api/auth/logout/)
  - Happy path: successful logout
  - Session destruction
  - Logout when not logged in
- Session management
  - Session cookie creation on login
  - Session cookie deletion on logout
"""
import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient

User = get_user_model()


@pytest.fixture
def test_user(db):
    """Create a test user for authentication tests."""
    return User.objects.create_user(
        email='testuser@example.com',
        password='testpass123'
    )


class TestLoginEndpoint:
    """Integration tests for login endpoint."""

    def test_login_successful_with_valid_credentials(self, api_client, test_user):
        """Test successful login with valid email and password."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 200
        assert response.data['message'] == 'Login successful'
        assert response.data['user']['email'] == test_user.email
        assert 'sessionid' in response.cookies

    def test_login_fails_with_invalid_password(self, api_client, test_user):
        """Test login fails with incorrect password."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@example.com',
            'password': 'wrongpassword'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 401
        assert 'Invalid credentials' in response.data['error']
        assert 'sessionid' not in response.cookies

    def test_login_fails_with_invalid_email(self, api_client, test_user):
        """Test login fails with incorrect email."""
        url = '/api/auth/login/'
        data = {
            'email': 'wrong@example.com',
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 401
        assert 'Invalid credentials' in response.data['error']

    def test_login_fails_with_nonexistent_user(self, api_client):
        """Test login fails with non-existent user."""
        url = '/api/auth/login/'
        data = {
            'email': 'nonexistent@example.com',
            'password': 'anypassword'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 401
        assert 'Invalid credentials' in response.data['error']

    def test_login_fails_without_email(self, api_client):
        """Test login fails when email is missing."""
        url = '/api/auth/login/'
        data = {
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 400
        assert 'email' in response.data

    def test_login_fails_without_password(self, api_client):
        """Test login fails when password is missing."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@example.com'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 400
        assert 'password' in response.data

    def test_login_fails_with_empty_email(self, api_client):
        """Test login fails with empty email."""
        url = '/api/auth/login/'
        data = {
            'email': '',
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 400
        assert 'email' in response.data

    def test_login_fails_with_empty_password(self, api_client):
        """Test login fails with empty password."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@example.com',
            'password': ''
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 400
        assert 'password' in response.data

    def test_login_creates_session(self, api_client, test_user):
        """Test login creates a valid session."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        assert response.status_code == 200
        # Verify session was created
        assert api_client.session.get('_auth_user_id') == str(test_user.id)

    def test_login_with_case_insensitive_email_domain(self, api_client, test_user):
        """Test login works with different email domain case (normalized)."""
        url = '/api/auth/login/'
        data = {
            'email': 'testuser@EXAMPLE.COM',  # Different domain case
            'password': 'testpass123'
        }

        response = api_client.post(url, data, format='json')

        # Email domain should be normalized and login should succeed
        assert response.status_code == 200


class TestLogoutEndpoint:
    """Integration tests for logout endpoint."""

    def test_logout_successful_when_logged_in(self, api_client, test_user):
        """Test successful logout when user is logged in."""
        # First login
        login_url = '/api/auth/login/'
        api_client.post(login_url, {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, format='json')

        # Then logout
        logout_url = '/api/auth/logout/'
        response = api_client.post(logout_url)

        assert response.status_code == 200
        assert response.data['message'] == 'Logout successful'
        # Verify session was destroyed
        assert '_auth_user_id' not in api_client.session

    def test_logout_when_not_logged_in(self, api_client):
        """Test logout when user is not logged in."""
        url = '/api/auth/logout/'
        response = api_client.post(url)

        # Should still return success (idempotent)
        assert response.status_code == 200
        assert response.data['message'] == 'Logout successful'

    def test_logout_destroys_session(self, api_client, test_user):
        """Test logout destroys the session."""
        # Login first
        login_url = '/api/auth/login/'
        api_client.post(login_url, {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, format='json')

        # Verify session exists
        assert '_auth_user_id' in api_client.session

        # Logout
        logout_url = '/api/auth/logout/'
        api_client.post(logout_url)

        # Verify session is destroyed
        assert '_auth_user_id' not in api_client.session


class TestSessionManagement:
    """Integration tests for session management."""

    def test_session_persists_across_requests(self, api_client, test_user):
        """Test session persists after login."""
        # Login
        login_url = '/api/auth/login/'
        api_client.post(login_url, {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, format='json')

        # Make another request
        health_url = '/api/health/'
        response = api_client.get(health_url)

        # Session should still exist
        assert '_auth_user_id' in api_client.session
        assert api_client.session['_auth_user_id'] == str(test_user.id)

    def test_unauthenticated_request_has_no_session(self, api_client):
        """Test unauthenticated requests have no user session."""
        url = '/api/health/'
        api_client.get(url)

        assert '_auth_user_id' not in api_client.session
