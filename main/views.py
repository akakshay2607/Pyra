import json
import logging

import requests
from decouple import config
from django.http import Http404, JsonResponse
from django.shortcuts import render
from django.views.decorators.csrf import requires_csrf_token

from .content import SERVICES_DATA
from .forms import ContactForm
from .seo import seo_context

logger = logging.getLogger(__name__)

RELATED_SERVICES = [
    {
        "slug": "custom-web-applications",
        "title": "Custom Web Applications",
        "summary": "Scalable Django solutions built for your exact workflow.",
        "icon": "fas fa-laptop-code",
    },
    {
        "slug": "desktop-software",
        "title": "Desktop Software",
        "summary": "Tools (Tkinter / PyQt / PySide6) that run offline and online.",
        "icon": "fas fa-desktop",
    },
    {
        "slug": "automation-ai",
        "title": "Automation & AI",
        "summary": "Scripts, bots and ML models that save hours every day.",
        "icon": "fas fa-robot",
    },
    {
        "slug": "data-scraping-mining",
        "title": "Data Scraping & Mining",
        "summary": "Desktop apps that scrape, clean, and mine data without coding.",
        "icon": "fas fa-database",
    },
    {
        "slug": "telegram-bots",
        "title": "Custom Telegram Bots",
        "summary": "Telegram bots built with the Telegram API for your workflow.",
        "icon": "fas fa-comments",
    },
    {
        "slug": "android-automation",
        "title": "Android Automation via ADB",
        "summary": "Lightweight apps that hide ADB behind a clean GUI.",
        "icon": "fas fa-mobile-alt",
    },
]

PRODUCTS = {
    "flipkart-bulk-order-automation": {
        "title": "Flipkart Bulk-Order Automation",
        "eyebrow": "Desktop product",
        "summary": (
            "A Python desktop app that takes a list of orders and places them on Flipkart "
            "for you, so bulk buyers are not clicking the same flow by hand all day."
        ),
        "description": (
            "Bulk buyers on Flipkart were spending hours placing the same orders by hand, "
            "one after another. This tool takes a list of orders and places them on its own. "
            "It handles the repetitive clicks, form filling, and checks, with retries and logging "
            "so nothing slips through quietly."
        ),
        "highlights": [
            "Built for repeat, high-volume Flipkart orders",
            "Runs as a desktop app rather than a fragile browser macro",
            "Retries and logging so failed steps are visible",
            "Demo walkthrough on YouTube",
        ],
        "video_id": "ATj9ogKyYDc",
        "video_url": "https://youtu.be/ATj9ogKyYDc",
        "related_service": "automation-ai",
        "related_label": "Python automation services",
    },
    "instagram-comment-scraper": {
        "title": "Instagram Comment Scraper",
        "eyebrow": "Desktop product",
        "summary": (
            "A custom Python desktop app that collects Instagram comments so you can review, "
            "filter, and use them in your own workflow."
        ),
        "description": (
            "This scraper is a custom desktop app for teams that need Instagram comments "
            "in a structured form, instead of copying them by hand. It is built in Python "
            "and delivered as a client-install tool. Features and access rules are scoped "
            "to each project, so get in touch to talk through your use case."
        ),
        "highlights": [
            "Python desktop app, not a one-off script",
            "Collects comments for research and workflow use",
            "Scoped to the access and limits of your project",
            "Built and supported by Akshay Kumbhar",
        ],
        "video_id": None,
        "video_url": None,
        "related_service": "data-scraping-mining",
        "related_label": "Web scraping services",
    },
}


def send_telegram_message(message):
    """Send a contact-form notice. Tokens must come from the environment."""
    bot_token = config("TELEGRAM_BOT_TOKEN", default="")
    chat_id = config("TELEGRAM_CHAT_ID", default="")
    if not bot_token or not chat_id:
        logger.error("Telegram credentials are not configured; contact message was not sent.")
        return {"ok": False, "error": "telegram_not_configured"}
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    payload = {"chat_id": chat_id, "text": message}
    response = requests.post(url, data=payload, timeout=15)
    return response.json()


def home(request):
    context = seo_context("home")
    context["related_services"] = RELATED_SERVICES
    return render(request, "main/index.html", context)


def about(request):
    return render(request, "main/about.html", seo_context("about"))


def services(request):
    return render(request, "main/services.html", seo_context("services"))


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            if form.cleaned_data["name"].lower() == "robertdek":
                return JsonResponse({"message": "Thanks! We will get back to you shortly."})
            send_telegram_message(json.dumps(form.cleaned_data))
            return JsonResponse({"message": "Thanks! We will get back to you shortly."})
        return JsonResponse({"error": form.errors.as_text()}, status=400)
    form = ContactForm()
    context = seo_context("contact")
    context["form"] = form
    return render(request, "main/contact.html", context)


def service_detail(request, service_slug):
    service = SERVICES_DATA.get(service_slug)
    if service is None:
        raise Http404("Unknown service")
    context = seo_context(service_slug, extra_label=service.get("title"))
    context["service"] = service
    context["service_slug"] = service_slug
    context["related_services"] = [s for s in RELATED_SERVICES if s["slug"] != service_slug][:3]
    return render(request, "main/service_detail.html", context)


def product_detail(request, product_slug):
    product = PRODUCTS.get(product_slug)
    if product is None:
        raise Http404("Unknown product")
    context = seo_context(product_slug, extra_label=product.get("title"))
    context["product"] = product
    context["product_slug"] = product_slug
    return render(request, "main/product_detail.html", context)


def privacy(request):
    return render(request, "main/legal.html", {**seo_context("privacy"), "legal_kind": "privacy"})


def terms(request):
    return render(request, "main/legal.html", {**seo_context("terms"), "legal_kind": "terms"})


@requires_csrf_token
def page_not_found(request, exception):
    return render(request, "404.html", status=404)


@requires_csrf_token
def server_error(request):
    return render(request, "500.html", status=500)
