"""URL configuration for Pyra project."""

from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import include, path
from django.views.generic import TemplateView

from main.sitemaps import sitemaps

urlpatterns = [
    path("admin/", admin.site.urls),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="sitemap",
    ),
    path(
        "robots.txt",
        TemplateView.as_view(template_name="robots.txt", content_type="text/plain"),
        name="robots_txt",
    ),
    path("BingSiteAuth.xml", TemplateView.as_view(template_name="BingSiteAuth.xml", content_type="text/xml")),
    path("", include("main.urls")),
]

handler404 = "main.views.page_not_found"
handler500 = "main.views.server_error"
