from django.conf import settings
from django.shortcuts import render
from django.views.generic import TemplateView
from rest_framework.decorators import api_view
from rest_framework.response import Response


@api_view(['GET'])
def health_check(request):
    """API health check endpoint"""
    return Response({"message": "it runs", "status": "healthy"})


class VueFrontendView(TemplateView):
    """
    Serves the Vue.js SPA for all non-API routes.

    In development: redirects to Vue dev server (localhost:5173)
    In production: serves the built Vue app from dist/
    """
    template_name = 'index.html'

    def get(self, request, *args, **kwargs):
        if not settings.SERVE_FRONTEND:
            # In development with Vue dev server
            from django.http import HttpResponse
            return HttpResponse(
                "Frontend served by Vue dev server at http://localhost:5173",
                content_type="text/plain"
            )
        return super().get(request, *args, **kwargs)
