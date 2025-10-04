"""
Configuration tests for static file serving.

These tests verify that Django is properly configured to serve
the Vue frontend's static assets in production.
"""
import pytest
from django.conf import settings
from pathlib import Path


@pytest.mark.unit
class TestStaticConfiguration:
    """Verify Django static file configuration for Vue frontend"""

    def test_static_url_configured(self):
        """STATIC_URL should be properly configured"""
        assert hasattr(settings, 'STATIC_URL')
        assert settings.STATIC_URL == '/static/'

    def test_static_root_configured(self):
        """STATIC_ROOT should point to staticfiles directory"""
        assert hasattr(settings, 'STATIC_ROOT')
        static_root = Path(settings.STATIC_ROOT)
        assert static_root.name == 'staticfiles'

    def test_vue_dist_dir_configured(self):
        """VUE_DIST_DIR should point to frontend build directory"""
        assert hasattr(settings, 'VUE_DIST_DIR')
        vue_dist = Path(settings.VUE_DIST_DIR)
        assert vue_dist.name == 'dist'
        assert 'tbd_frontend' in str(vue_dist)

    def test_vue_dist_dir_exists_after_build(self):
        """Vue dist directory should exist after running build"""
        vue_dist = Path(settings.VUE_DIST_DIR)
        assert vue_dist.exists(), (
            "Vue dist directory doesn't exist. "
            "Run 'npm run build' in tbd_frontend first."
        )

    def test_vue_index_html_exists(self):
        """Vue's index.html should exist in dist directory"""
        index_path = Path(settings.VUE_DIST_DIR) / 'index.html'
        assert index_path.exists(), (
            "index.html not found in Vue dist. "
            "Run 'npm run build' in tbd_frontend first."
        )

    def test_vue_assets_directory_exists(self):
        """Vue's assets directory should exist after build"""
        assets_path = Path(settings.VUE_DIST_DIR) / 'assets'
        assert assets_path.exists(), (
            "assets directory not found in Vue dist. "
            "Run 'npm run build' in tbd_frontend first."
        )

    def test_template_dirs_includes_vue_dist(self):
        """Template DIRS should include Vue dist directory"""
        template_dirs = settings.TEMPLATES[0]['DIRS']
        vue_dist = Path(settings.VUE_DIST_DIR)
        
        # Convert to Path objects for comparison
        template_paths = [Path(d) for d in template_dirs]
        assert vue_dist in template_paths

    def test_staticfiles_dirs_configuration(self):
        """STATICFILES_DIRS should be properly configured"""
        assert hasattr(settings, 'STATICFILES_DIRS')
        
        # If Vue is built, assets should be in STATICFILES_DIRS
        assets_path = Path(settings.VUE_DIST_DIR) / 'assets'
        if assets_path.exists():
            static_dirs = [Path(d) for d in settings.STATICFILES_DIRS]
            assert assets_path in static_dirs

    def test_serve_frontend_flag_logic(self):
        """SERVE_FRONTEND flag should have correct default behavior"""
        assert hasattr(settings, 'SERVE_FRONTEND')
        
        # In DEBUG mode, SERVE_FRONTEND should be False unless flag file exists
        if settings.DEBUG:
            flag_file = settings.BASE_DIR / '.serve_frontend'
            expected = flag_file.exists()
            assert settings.SERVE_FRONTEND == expected


@pytest.mark.unit
class TestCORSConfiguration:
    """Verify CORS is configured for development"""

    def test_cors_allowed_origins_configured(self):
        """CORS should allow Vue dev server origins"""
        assert hasattr(settings, 'CORS_ALLOWED_ORIGINS')
        origins = settings.CORS_ALLOWED_ORIGINS
        
        # Should include Vue dev server
        assert "http://localhost:5173" in origins
        assert "http://127.0.0.1:5173" in origins

    def test_corsheaders_middleware_installed(self):
        """corsheaders middleware should be in MIDDLEWARE"""
        assert 'corsheaders.middleware.CorsMiddleware' in settings.MIDDLEWARE

    def test_corsheaders_app_installed(self):
        """corsheaders should be in INSTALLED_APPS"""
        assert 'corsheaders' in settings.INSTALLED_APPS


@pytest.mark.integration
class TestBuildIntegration:
    """Test that built files are valid and complete"""

    def test_built_index_contains_vue_app(self):
        """Built index.html should contain Vue app structure"""
        index_path = Path(settings.VUE_DIST_DIR) / 'index.html'
        
        if not index_path.exists():
            pytest.skip("Vue not built yet. Run 'npm run build' first.")
        
        content = index_path.read_text()
        assert 'id="app"' in content
        assert '<script' in content
        assert 'assets/' in content or '/assets/' in content

    def test_built_assets_contain_js_files(self):
        """Built assets should contain JavaScript bundles"""
        assets_path = Path(settings.VUE_DIST_DIR) / 'assets'
        
        if not assets_path.exists():
            pytest.skip("Vue not built yet. Run 'npm run build' first.")
        
        js_files = list(assets_path.glob('*.js'))
        assert len(js_files) > 0, "No JavaScript files found in assets"

    def test_built_assets_contain_css_files(self):
        """Built assets should contain CSS bundles"""
        assets_path = Path(settings.VUE_DIST_DIR) / 'assets'
        
        if not assets_path.exists():
            pytest.skip("Vue not built yet. Run 'npm run build' first.")
        
        css_files = list(assets_path.glob('*.css'))
        assert len(css_files) > 0, "No CSS files found in assets"
