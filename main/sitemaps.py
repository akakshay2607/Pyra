from datetime import date

from django.contrib.sitemaps import Sitemap

class _ApexHost:
    domain = "pyra.online"
    name = "pyra.online"


class ApexSitemap(Sitemap):
    """Force canonical host even when the sitemap is generated on localhost."""
    protocol = "https"

    def get_urls(self, site=None, **kwargs):
        return super().get_urls(site=_ApexHost(), **kwargs)

from django.urls import reverse

from .content import SERVICES_DATA
from .seo import PAGES

LASTMOD = date(2026, 12, 7)

# Named routes that take no arguments, keyed to seo.PAGES
STATIC_ITEMS = [
    ("home", 1.0, "weekly"),
    ("services", 0.9, "weekly"),
    ("about", 0.7, "monthly"),
    ("contact", 0.7, "monthly"),
    ("privacy", 0.3, "yearly"),
    ("terms", 0.3, "yearly"),
]


class StaticViewSitemap(ApexSitemap):
    protocol = "https"
    lastmod = LASTMOD

    def items(self):
        return STATIC_ITEMS

    def location(self, item):
        return reverse(item[0])

    def priority(self, item):
        return item[1]

    def changefreq(self, item):
        return item[2]


class ServiceSitemap(ApexSitemap):
    protocol = "https"
    lastmod = LASTMOD
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return list(SERVICES_DATA.keys())

    def location(self, slug):
        return reverse("service_detail", kwargs={"service_slug": slug})


class ProductSitemap(ApexSitemap):
    protocol = "https"
    lastmod = LASTMOD
    changefreq = "monthly"
    priority = 0.8

    def items(self):
        return [
            "flipkart-bulk-order-automation",
            "instagram-comment-scraper",
        ]

    def location(self, slug):
        return reverse("product_detail", kwargs={"product_slug": slug})


sitemaps = {
    "static": StaticViewSitemap,
    "services": ServiceSitemap,
    "products": ProductSitemap,
}

# Silence unused import warning if any
_ = PAGES
