from django.urls import path
from django.views.generic import RedirectView

from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
    path("services/", views.services, name="services"),
    path("services/<slug:service_slug>/", views.service_detail, name="service_detail"),
    path("products/<slug:product_slug>/", views.product_detail, name="product_detail"),
    path("privacy/", views.privacy, name="privacy"),
    path("terms/", views.terms, name="terms"),
    path(
        "favicon.ico",
        RedirectView.as_view(
            url="/static/main/images/favicon.ico",
            permanent=True,
        ),
        name="favicon",
    ),
]
