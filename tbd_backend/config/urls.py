"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, re_path
from django.conf import settings
from django.conf.urls.static import static
from django.views.static import serve
from core.views import health_check, VueFrontendView, LoginView, LogoutView, RegistrationView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/health/', health_check, name='health_check'),

    # Authentication endpoints
    path('api/auth/login/', LoginView.as_view(), name='login'),
    path('api/auth/logout/', LogoutView.as_view(), name='logout'),
    path('api/auth/register/', RegistrationView.as_view(), name='register'),

    # API routes should be added here with 'api/' prefix
    # Example: path('api/todos/', include('todos.urls')),

    # Serve Vue static assets (JS, CSS, etc.) from dist/assets
    re_path(r'^assets/(?P<path>.*)$', serve, {
        'document_root': settings.VUE_DIST_DIR / 'assets',
    }),

    # Serve favicon
    re_path(r'^favicon\.ico$', serve, {
        'document_root': settings.VUE_DIST_DIR,
        'path': 'favicon.ico',
    }),

    # Catch-all route: serves Vue SPA for all non-API routes
    # This must be last to allow Vue Router to handle client-side routing
    re_path(r'^.*$', VueFrontendView.as_view(), name='frontend'),
]
