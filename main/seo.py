"""Per-page SEO strings for pyra.online. Paths are canonical (apex, trailing slash)."""

SITE_URL = "https://pyra.online"
SITE_NAME = "Pyra"
DEFAULT_IMAGE = "/static/main/images/pyra.webp"
OG_IMAGE = f"{SITE_URL}/static/main/images/pyra.webp"

# Titles are 50-60 characters and end with "| Pyra".
# Descriptions are 140-160 characters.
PAGES = {
    "home": {
        "title": "Python Automation & Scraping Freelancer, India | Pyra",
        "description": (
            "Hire Akshay Kumbhar at Pyra for Python web scraping, API integrations, "
            "Telegram bots, and PySide6 desktop apps. Based in Maharashtra, serving clients worldwide."
        ),
        "path": "/",
    },
    "services": {
        "title": "Python Automation, Scraping & Custom Software | Pyra",
        "description": (
            "Explore Pyra's services: Django web apps, PySide6 desktop software, "
            "web scraping, automation, AI tools, and 2-4 week MVP builds. Work with Akshay Kumbhar."
        ),
        "path": "/services/",
    },
    "about": {
        "title": "About Akshay Kumbhar, Pyra Founder in India | Pyra",
        "description": (
            "Meet Akshay Kumbhar, founder of Pyra since 2023. A Maharashtra-based specialist "
            "in Python automation, web apps, and desktop tools for clients worldwide."
        ),
        "path": "/about/",
    },
    "contact": {
        "title": "Contact Pyra for Python Automation Projects | Pyra",
        "description": (
            "Contact Akshay Kumbhar at Pyra for Python automation work. Email connect@pyra.online "
            "or call +91 9011755578. Maharashtra, India. Reply within 24 hours."
        ),
        "path": "/contact/",
    },
    "custom-web-applications": {
        "title": "Custom Django Web Apps, APIs and Dashboards | Pyra",
        "description": (
            "Pyra builds custom Django web apps with authentication, payments, admin dashboards, "
            "REST and GraphQL APIs, and AWS deployment. Talk to Akshay Kumbhar."
        ),
        "path": "/services/custom-web-applications/",
    },
    "desktop-software": {
        "title": "Cross-Platform PySide6 Desktop App Development | Pyra",
        "description": (
            "Pyra builds cross-platform desktop apps with PySide6, PyQt, and Tkinter for Windows, "
            "macOS, and Linux, with installers and offline sync. By Akshay Kumbhar."
        ),
        "path": "/services/desktop-software/",
    },
    "automation-ai": {
        "title": "Python Automation, Bots & AI for Businesses | Pyra",
        "description": (
            "Hire Pyra for Python automation, Selenium bots, OCR, and AI workflows that cut "
            "repetitive work. Includes Flipkart invoice and OTP automation by Akshay Kumbhar."
        ),
        "path": "/services/automation-ai/",
    },
    "data-scraping-mining": {
        "title": "Web Scraping Services: Scrapy & Desktop Apps | Pyra",
        "description": (
            "Pyra builds web scraping and data mining tools in Python, Scrapy and BeautifulSoup, "
            "plus desktop apps to scrape, clean, schedule, and export data with no code."
        ),
        "path": "/services/data-scraping-mining/",
    },
    "android-automation": {
        "title": "Android ADB Automation with Python & PySide6 | Pyra",
        "description": (
            "Pyra builds Android automation apps that wrap ADB and UI Automator in a clean "
            "PySide6 GUI for device automation, testing, data extraction, and bulk operations."
        ),
        "path": "/services/android-automation/",
    },
    "telegram-bots": {
        "title": "Telegram Bot Development with Python & APIs | Pyra",
        "description": (
            "Pyra builds custom Telegram bots in Python with the Telegram API, webhooks, and "
            "integrations for notifications, support, and leads. Created by Akshay Kumbhar."
        ),
        "path": "/services/telegram-bots/",
    },
    "mvp-kick-start": {
        "title": "Fast MVP Kick-Start Prototypes in 2-4 Weeks | Pyra",
        "description": (
            "Go from idea to a working prototype in 2-4 weeks with Pyra. Akshay Kumbhar helps "
            "define scope, design, build, and deploy so you can validate the market quickly."
        ),
        "path": "/services/mvp-kick-start/",
    },
    "flipkart-bulk-order-automation": {
        "title": "Flipkart Bulk-Order Automation Desktop Tool | Pyra",
        "description": (
            "Pyra's Flipkart bulk-order automation desktop app places repeat orders, "
            "with logging and retries. Built by Akshay Kumbhar. Watch the demo and get in touch."
        ),
        "path": "/products/flipkart-bulk-order-automation/",
    },
    "instagram-comment-scraper": {
        "title": "Instagram Comment Scraper Python Desktop App | Pyra",
        "description": (
            "Pyra's Instagram comment scraper is a custom Python desktop app that collects "
            "comments for research and workflows. Built by Akshay Kumbhar. Ask about a demo."
        ),
        "path": "/products/instagram-comment-scraper/",
    },
    "privacy": {
        "title": "Pyra Privacy Policy and How We Use Your Data | Pyra",
        "description": (
            "Read how Pyra collects and uses contact-form details such as your name, email, "
            "mobile number, and message. Questions: connect@pyra.online. Maharashtra, India."
        ),
        "path": "/privacy/",
    },
    "terms": {
        "title": "Pyra Client Terms of Service and Project Work | Pyra",
        "description": (
            "Terms for using pyra.online and hiring Akshay Kumbhar at Pyra for custom software, "
            "automation, and scraping work. Contact connect@pyra.online with questions."
        ),
        "path": "/terms/",
    },
}


def canonical_url(path):
    if path.startswith("http"):
        return path
    return SITE_URL + path


def breadcrumbs_for(page_key, extra_label=None):
    """Return a list of {name, path} crumbs, starting with Home."""
    page = PAGES[page_key]
    crumbs = [{"name": "Home", "path": "/"}]
    path = page["path"]
    if path.startswith("/services/") and path != "/services/":
        crumbs.append({"name": "Services", "path": "/services/"})
        crumbs.append({"name": extra_label or page["title"].split(" | ")[0], "path": path})
    elif path.startswith("/products/"):
        crumbs.append({"name": "Products", "path": "/#products"})
        crumbs.append({"name": extra_label or page["title"].split(" | ")[0], "path": path})
    elif path != "/":
        label = {
            "services": "Services",
            "about": "About",
            "contact": "Contact",
            "privacy": "Privacy Policy",
            "terms": "Terms of Service",
        }.get(page_key, extra_label or page["title"].split(" | ")[0])
        crumbs.append({"name": label, "path": path})
    return crumbs


def seo_context(page_key, extra_label=None):
    page = PAGES[page_key]
    url = canonical_url(page["path"])
    crumbs = breadcrumbs_for(page_key, extra_label=extra_label)
    return {
        "seo_title": page["title"],
        "seo_description": page["description"],
        "canonical_url": url,
        "og_image_url": OG_IMAGE,
        "breadcrumbs": crumbs,
    }
