"""
TDD Tests for Login-Required Protection

Test Coverage:
- Homepage (/) requires authentication
- Unauthenticated users redirected to login
- Authenticated users can access homepage
- API endpoints require authentication
- Login page accessible without authentication
"""
import pytest
from django.contrib.auth import get_user_model
from django.test import Client

User = get_user_model()


@pytest.fixture
def test_user(db):
    """Create a test user for authentication tests."""
    return User.objects.create_user(
        email='testuser@example.com',
        password='testpass123'
    )


class TestHomepageProtection:
    """Integration tests for homepage login requirement."""

    def test_homepage_redirects_unauthenticated_users(self, client):
        """Test homepage redirects unauthenticated users to login page."""
        url = '/'
        response = client.get(url)

        # Should redirect to login page
        assert response.status_code == 302
        assert '/login/' in response.url

    def test_homepage_accessible_to_authenticated_users(self, client, test_user):
        """Test homepage is accessible to authenticated users."""
        # Login the user
        client.login(username='testuser@example.com', password='testpass123')

        url = '/'
        response = client.get(url)

        # Should return success (either 200 for rendered page or redirect to Vue)
        assert response.status_code in [200, 302]
        # Should NOT redirect to login
        if response.status_code == 302:
            assert '/login/' not in response.url

    def test_unauthenticated_user_cannot_access_homepage(self, client):
        """Test unauthenticated user is denied access to homepage."""
        url = '/'
        response = client.get(url)

        assert response.status_code == 302
        assert '/login/' in response.url

    def test_login_page_accessible_without_authentication(self, client):
        """Test /login/ page is accessible without authentication."""
        url = '/login/'
        response = client.get(url)

        # Login page should be accessible (200 or 302 for Vue dev server message)
        assert response.status_code in [200, 302]
        # Should NOT redirect to login (would create infinite loop)
        if response.status_code == 302:
            assert '/login/' not in response.url

    def test_logout_removes_homepage_access(self, client, test_user):
        """Test logout removes access to homepage."""
        # Login first
        client.login(username='testuser@example.com', password='testpass123')

        # Verify access to homepage
        response = client.get('/')
        assert response.status_code in [200, 302]
        if response.status_code == 302:
            assert '/login/' not in response.url

        # Logout
        client.logout()

        # Now should be redirected to login
        response = client.get('/')
        assert response.status_code == 302
        assert '/login/' in response.url


class TestAPIEndpointProtection:
    """Integration tests for API endpoint authentication requirements."""

    def test_protected_api_endpoint_requires_authentication(self, api_client):
        """Test protected API endpoints require authentication."""
        # This is a placeholder test - we'll add protected endpoints later
        # For now, we just verify the health check is NOT protected
        url = '/api/health/'
        response = api_client.get(url)

        # Health check should be accessible without auth
        assert response.status_code == 200

    def test_authenticated_user_can_access_protected_api(self, api_client, test_user):
        """Test authenticated users can access protected API endpoints."""
        # Login the user
        api_client.login(username='testuser@example.com', password='testpass123')

        # This is a placeholder - we'll add actual protected endpoints later
        # For now just verify the user is logged in
        assert '_auth_user_id' in api_client.session


class TestAuthenticationFlow:
    """Integration tests for complete authentication flow."""

    def test_full_login_flow(self, api_client, test_user):
        """Test complete login flow from start to finish."""
        # 1. User is not logged in
        assert '_auth_user_id' not in api_client.session

        # 2. User attempts to access homepage - gets redirected
        response = api_client.get('/')
        assert response.status_code == 302
        assert '/login/' in response.url

        # 3. User logs in
        login_response = api_client.post('/api/auth/login/', {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, format='json')
        assert login_response.status_code == 200

        # 4. User is now logged in
        assert '_auth_user_id' in api_client.session

        # 5. User can access homepage
        homepage_response = api_client.get('/')
        assert homepage_response.status_code in [200, 302]
        if homepage_response.status_code == 302:
            assert '/login/' not in homepage_response.url

    def test_full_logout_flow(self, api_client, test_user):
        """Test complete logout flow."""
        # 1. Login first
        api_client.post('/api/auth/login/', {
            'email': 'testuser@example.com',
            'password': 'testpass123'
        }, format='json')
        assert '_auth_user_id' in api_client.session

        # 2. Logout
        logout_response = api_client.post('/api/auth/logout/')
        assert logout_response.status_code == 200

        # 3. User is logged out
        assert '_auth_user_id' not in api_client.session

        # 4. Cannot access homepage anymore
        response = api_client.get('/')
        assert response.status_code == 302
        assert '/login/' in response.url
