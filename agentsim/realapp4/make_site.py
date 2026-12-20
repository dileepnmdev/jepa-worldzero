"""Run 89: build the fourth real test app, the Wagtail CMS admin (wagtail 7.4, from PyPI), in runs/realapp4/site
(not committed). A small website as a page tree: Home -> 4 sections (Cities, Products, Projects, News) -> 10 pages each
(title, intro, rich-text body), edited, published and searched through the stock Wagtail admin (page explorer, page
editor with a rich-text field, publish menu, search). 300 admin logins agent0..agent299 (password "agentpass", local
only) so every recorded session is a fresh user. Rebuilds the database from scratch every time.

Setup (once): python3 -m venv runs/realapp4/venv && runs/realapp4/venv/bin/pip install "wagtail==7.*"
Usage: runs/realapp4/venv/bin/python agentsim/realapp4/make_site.py runs/realapp4/site
Serve: runs/realapp4/venv/bin/python runs/realapp4/site/manage.py runserver 127.0.0.1:8980 --noreload
"""
import shutil
import subprocess
import sys
from pathlib import Path

SECTIONS = {
    "Cities": ["Oslo", "Pune", "Lima", "Porto", "Kyoto", "Accra", "Quito", "Perth", "Turin", "Hanoi"],
    "Products": ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock", "Vase", "Stool"],
    "Projects": ["Apollo", "Birch", "Cobalt", "Delta", "Ember", "Fjord", "Garnet", "Harbor", "Iris", "Juniper"],
    "News": ["Spring fair", "New office", "Price update", "Summer hours", "Opening day", "Award", "Team trip",
             "Road works", "Holiday notice", "Year review"],
}

FILES = {
    "manage.py": """import os, sys
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "site_cfg.settings")
from django.core.management import execute_from_command_line
execute_from_command_line(sys.argv)
""",
    "site_cfg/__init__.py": "",
    "site_cfg/settings.py": """from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = "local-test-only"
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
INSTALLED_APPS = ["pages", "wagtail.contrib.forms", "wagtail.contrib.redirects", "wagtail.embeds", "wagtail.sites",
                  "wagtail.users", "wagtail.snippets", "wagtail.documents", "wagtail.images", "wagtail.search",
                  "wagtail.admin", "wagtail", "modelcluster", "taggit",
                  "django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
                  "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles"]
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "django.contrib.sessions.middleware.SessionMiddleware",
              "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware",
              "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware",
              "wagtail.contrib.redirects.middleware.RedirectMiddleware"]
ROOT_URLCONF = "site_cfg.urls"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [], "APP_DIRS": True,
              "OPTIONS": {"context_processors": ["django.template.context_processors.request",
                          "django.contrib.auth.context_processors.auth", "django.contrib.messages.context_processors.messages"]}}]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3",
                         "OPTIONS": {"timeout": 20, "transaction_mode": "IMMEDIATE"}}}   # run 73 lesson: no "database is locked"
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]   # local test logins only: fast
USE_TZ = True
STATIC_URL = "static/"
MEDIA_ROOT = BASE_DIR / "media"
MEDIA_URL = "/media/"
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
WAGTAIL_SITE_NAME = "Test site"
WAGTAILADMIN_BASE_URL = "http://127.0.0.1:8980"
WAGTAIL_ENABLE_UPDATE_CHECK = False
WAGTAIL_ENABLE_WHATS_NEW_BANNER = False
WAGTAILSEARCH_BACKENDS = {"default": {"BACKEND": "wagtail.search.backends.database"}}
""",
    "site_cfg/urls.py": """from django.urls import include, path
from django.views.generic import RedirectView
from wagtail import urls as wagtail_urls
from wagtail.admin import urls as wagtailadmin_urls
urlpatterns = [path("admin/", include(wagtailadmin_urls)), path("", RedirectView.as_view(url="/admin/")),
               path("site/", include(wagtail_urls))]
""",
    "pages/__init__.py": "",
    "pages/models.py": """from django.db import models
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.models import Page
class InfoPage(Page):
    intro = models.CharField(max_length=200, blank=True)
    body = RichTextField(blank=True)
    content_panels = Page.content_panels + [FieldPanel("intro"), FieldPanel("body")]
""",
    "pages/seed.py": """from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from wagtail.models import Page, Site
from .models import InfoPage
def run(sections):
    root = Page.objects.get(depth=1)
    for p in Page.objects.filter(depth=2):
        p.delete()
    root = Page.objects.get(depth=1)
    home = root.add_child(instance=InfoPage(title="Home", slug="home", intro="Start page"))
    Site.objects.all().delete()
    Site.objects.create(hostname="127.0.0.1", port=8980, root_page=home, is_default_site=True, site_name="Test site")
    for sec, names in sections.items():
        s = home.add_child(instance=InfoPage(title=sec, slug=sec.lower(), intro=f"All {sec.lower()}"))
        for n in names:
            s.add_child(instance=InfoPage(title=n, slug=n.lower().replace(" ", "-"), intro=f"About {n}",
                                          body=f"<p>{n} is one of our {sec.lower()}. Notes go here.</p>"))
    pw = make_password("agentpass")
    User.objects.bulk_create([User(username=f"agent{i}", password=pw, is_staff=True, is_superuser=True) for i in range(300)])
""",
}


def main(site):
    d = Path(site)
    if d.exists():
        shutil.rmtree(d)
    for name, text in FILES.items():
        (d / name).parent.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text)
    py = str(Path(sys.executable))
    for cmd in (["makemigrations", "pages", "-v", "0"], ["migrate", "-v", "0"]):
        subprocess.run([py, "manage.py", *cmd], cwd=d, check=True)
    subprocess.run([py, "manage.py", "shell", "-c", f"from pages.seed import run; run({SECTIONS!r})"], cwd=d, check=True)
    print(f"built {d}: 1 home + {len(SECTIONS)} sections x 10 pages, 300 logins")


if __name__ == "__main__":
    main(sys.argv[1])
