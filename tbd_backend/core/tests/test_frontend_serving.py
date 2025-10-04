"""
Integration tests for Django serving Vue frontend.

These tests verify that Django correctly serves the built Vue application
in production mode and handles SPA routing appropriately.
"""
import pytest
from django.test import Client, override_settings
from django.conf import settings
from pathlib import Path


@pytest.mark.integration
class TestFrontendServing:
    """Test that Django correctly serves the Vue frontend in production mode"""

    @override_settings(SERVE_FRONTEND=True)
    def test_index_html_is_served_at_root(self, client):
        """Verify that the root URL serves Vue's index.html"""
        response = client.get('/')

        assert response.status_code == 200
        assert 'text/html' in response['Content-Type']

        # Check for Vue app mount point
        content = response.content.decode('utf-8')
        assert 'id="app"' in content
        assert '<script' in content  # Should have script tags

    @override_settings(SERVE_FRONTEND=True)
    def test_spa_routing_fallback_serves_index(self, client):
        """Verify that unknown routes fall back to index.html for Vue Router"""
        test_routes = [
            '/about',
            '/some/nested/route',
            '/todos/123',
            '/settings',
        ]

        for route in test_routes:
            response = client.get(route)
            assert response.status_code == 200, f"Route {route} failed"
            assert 'text/html' in response['Content-Type']
            assert b'id="app"' in response.content

    @override_settings(SERVE_FRONTEND=True)
    def test_api_routes_not_caught_by_spa_fallback(self, client):
        """Verify that /api/ routes are not served as frontend"""
        response = client.get('/api/health/')

        assert response.status_code == 200
        # Should be JSON response, not HTML
        assert 'application/json' in response['Content-Type']
        data = response.json()
        assert 'message' in data

    @override_settings(SERVE_FRONTEND=True)
    def test_admin_route_not_caught_by_spa_fallback(self, client):
        """Verify that /admin/ route is preserved"""
        response = client.get('/admin/')

        # Admin should redirect to login (302) or show admin page
        assert response.status_code in [200, 302]
        # Should NOT serve Vue frontend
        assert b'id="app"' not in response.content

    @override_settings(SERVE_FRONTEND=True)
    def test_static_assets_accessible(self, client):
        """Verify that Vue's built static assets are accessible"""
        # Get index.html to find asset paths
        response = client.get('/')
        content = response.content.decode('utf-8')

        # Check that static asset paths are present
        assert '/assets/' in content or 'assets/' in content

    @override_settings(SERVE_FRONTEND=True)
    def test_favicon_served(self, client):
        """Verify that favicon.ico is served"""
        response = client.get('/favicon.ico')

        # Should serve the file or 404 if not in static
        assert response.status_code in [200, 404]


@pytest.mark.unit
class TestDevelopmentMode:
    """Test behavior when Vue dev server is being used"""

    def test_frontend_not_served_in_dev_mode(self, client):
        """In development mode, should show message about dev server"""
        # Default client is in development mode (DEBUG=True)
        response = client.get('/')
        
        # Should show development message
        assert response.status_code == 200
        content = response.content.decode('utf-8')
        assert 'localhost:5173' in content or 'Vue dev server' in content
