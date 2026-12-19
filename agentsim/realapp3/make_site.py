"""Run 72: build the third real test app, Django's built-in admin (django 5.2, from PyPI), in runs/realapp3/site
(not committed). A small shop: 40 customers (name, city, email) and 60 orders (customer, item, quantity, status, note),
listed, searched, filtered, added and edited through the stock Django admin pages. 300 staff logins agent0..agent299
(password "agentpass", local only) so every recorded session starts as a fresh user: the admin's "Recent actions" box
shows a user's own history only, so sessions do not see each other's work (the run-69 lesson). Rebuilds the database
from scratch every time, so each recording starts from the same data.

Setup (once): python3 -m venv runs/realapp3/venv && runs/realapp3/venv/bin/pip install "django==5.2.*"
Usage: runs/realapp3/venv/bin/python agentsim/realapp3/make_site.py runs/realapp3/site
Serve: runs/realapp3/venv/bin/python runs/realapp3/site/manage.py runserver 127.0.0.1:8970 --noreload
"""
import random
import shutil
import subprocess
import sys
from pathlib import Path

CITIES = ["Oslo", "Pune", "Lima", "Porto", "Kyoto", "Accra", "Quito", "Perth"]
FIRST = ["Ada", "Ben", "Cleo", "Dev", "Eli", "Fay", "Gus", "Hana", "Ivo", "Jun"]
LAST = ["Moss", "Park", "Rossi", "Sato"]
ITEMS = ["Lamp", "Kettle", "Desk", "Chair", "Mug", "Shelf", "Rug", "Clock"]
STATUS = ["new", "paid", "shipped", "cancelled"]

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
INSTALLED_APPS = ["django.contrib.admin", "django.contrib.auth", "django.contrib.contenttypes",
                  "django.contrib.sessions", "django.contrib.messages", "django.contrib.staticfiles", "shop"]
MIDDLEWARE = ["django.middleware.security.SecurityMiddleware", "django.contrib.sessions.middleware.SessionMiddleware",
              "django.middleware.common.CommonMiddleware", "django.middleware.csrf.CsrfViewMiddleware",
              "django.contrib.auth.middleware.AuthenticationMiddleware", "django.contrib.messages.middleware.MessageMiddleware"]
ROOT_URLCONF = "site_cfg.urls"
TEMPLATES = [{"BACKEND": "django.template.backends.django.DjangoTemplates", "DIRS": [], "APP_DIRS": True,
              "OPTIONS": {"context_processors": ["django.template.context_processors.request",
                          "django.contrib.auth.context_processors.auth", "django.contrib.messages.context_processors.messages"]}}]
DATABASES = {"default": {"ENGINE": "django.db.backends.sqlite3", "NAME": BASE_DIR / "db.sqlite3",
                         "OPTIONS": {"timeout": 20, "transaction_mode": "IMMEDIATE"}}}   # run 73: no "database is locked"
PASSWORD_HASHERS = ["django.contrib.auth.hashers.MD5PasswordHasher"]   # local test logins only: fast
USE_TZ = True
STATIC_URL = "static/"
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"
""",
    "site_cfg/urls.py": """from django.contrib import admin
from django.urls import path
from django.views.generic import RedirectView
urlpatterns = [path("admin/", admin.site.urls), path("", RedirectView.as_view(url="/admin/"))]
""",
    "shop/__init__.py": "",
    "shop/models.py": """from django.db import models
CITIES = [(c, c) for c in %r]
STATUS = [(s, s) for s in %r]
ITEMS = [(i, i) for i in %r]
class Customer(models.Model):
    name = models.CharField(max_length=60)
    city = models.CharField(max_length=20, choices=CITIES)
    email = models.EmailField()
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.name
class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    item = models.CharField(max_length=20, choices=ITEMS)
    quantity = models.PositiveIntegerField()
    status = models.CharField(max_length=20, choices=STATUS, default="new")
    note = models.CharField(max_length=60)
    class Meta:
        ordering = ["id"]
    def __str__(self):
        return self.note
""" % (CITIES, STATUS, ITEMS),
    "shop/admin.py": """from django.contrib import admin
from .models import Customer, Order
@admin.register(Customer)
class CustomerAdmin(admin.ModelAdmin):
    list_display = ["name", "city", "email"]
    search_fields = ["name"]
    list_filter = ["city"]
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ["note", "customer", "item", "quantity", "status"]
    search_fields = ["note"]
    list_filter = ["status"]
""",
    "shop/seed.py": """from django.contrib.auth.hashers import make_password
from django.contrib.auth.models import User
from .models import Customer, Order
def run(customers, orders):
    Customer.objects.bulk_create([Customer(**c) for c in customers])
    Order.objects.bulk_create([Order(**o) for o in orders])
    pw = make_password("agentpass")
    User.objects.bulk_create([User(username=f"agent{i}", password=pw, is_staff=True, is_superuser=True) for i in range(300)])
""",
}


def data():
    r = random.Random(0)
    names = [f"{f} {l}" for l in LAST for f in FIRST]          # 40 distinct names
    customers = [{"name": n, "city": r.choice(CITIES), "email": n.lower().replace(" ", ".") + "@example.com"} for n in names]
    orders = [{"customer_id": r.randint(1, 40), "item": r.choice(ITEMS), "quantity": r.randint(1, 9),
               "status": r.choice(STATUS), "note": f"Order {k + 1}"} for k in range(60)]
    return customers, orders


def main(site):
    d = Path(site)
    if d.exists():
        shutil.rmtree(d)
    for name, text in FILES.items():
        (d / name).parent.mkdir(parents=True, exist_ok=True)
        (d / name).write_text(text)
    py = str(Path(sys.executable))
    for cmd in (["makemigrations", "shop", "-v", "0"], ["migrate", "-v", "0"]):
        subprocess.run([py, "manage.py", *cmd], cwd=d, check=True)
    customers, orders = data()
    code = f"from shop.seed import run; run({customers!r}, {orders!r})"
    subprocess.run([py, "manage.py", "shell", "-c", code], cwd=d, check=True)
    print(f"built {d}: {len(customers)} customers, {len(orders)} orders, 300 logins")


if __name__ == "__main__":
    main(sys.argv[1])
