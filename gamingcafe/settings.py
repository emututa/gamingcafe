



# from pathlib import Path
# from datetime import timedelta
# from decouple import config

# BASE_DIR = Path(__file__).resolve().parent.parent

# # ==========================
# # Secret Keys and Debug
# # ==========================
# SECRET_KEY = config("SECRET_KEY", default="unsafe-secret-key")
# DEBUG = config("DEBUG", default=False, cast=bool)
# ALLOWED_HOSTS = config("ALLOWED_HOSTS", default="", cast=lambda v: v.split(","))

# # ==========================
# # MailerSend / Email Config
# # ==========================
# MAILERSEND_API_KEY = config("MAILERSEND_API_KEY")
# MAILERSEND_DEFAULT_FROM_EMAIL = config(
#     "MAILERSEND_DEFAULT_FROM_EMAIL", default="your_verified_email@example.com"
# )
# MAILERSEND_DEFAULT_FROM_NAME = config(
#     "MAILERSEND_DEFAULT_FROM_NAME", default="GamingCafe Notifications"
# )

# EMAIL_BACKEND = "anymail.backends.mailersend.EmailBackend"
# DEFAULT_FROM_EMAIL = MAILERSEND_DEFAULT_FROM_EMAIL

# ANYMAIL = {
#     "MAILERSEND_API_TOKEN": MAILERSEND_API_KEY,
# }

# # ==========================
# # Installed Apps
# # ==========================
# INSTALLED_APPS = [
#     # Core Django apps
#     "django.contrib.admin",
#     "django.contrib.auth",
#     "django.contrib.contenttypes",
#     "django.contrib.sessions",
#     "django.contrib.messages",
#     "django.contrib.staticfiles",

#     # Third-party
#     "rest_framework",
#     "anymail",
#     "rest_framework_simplejwt",

#     # Local apps
#     "users",
#     "core",
# ]

# # ==========================
# # Middleware
# # ==========================
# MIDDLEWARE = [
#     "django.middleware.security.SecurityMiddleware",
#     "django.contrib.sessions.middleware.SessionMiddleware",
#     "django.middleware.common.CommonMiddleware",
#     "django.middleware.csrf.CsrfViewMiddleware",
#     "django.contrib.auth.middleware.AuthenticationMiddleware",
#     "django.contrib.messages.middleware.MessageMiddleware",
#     "django.middleware.clickjacking.XFrameOptionsMiddleware",
# ]

# ROOT_URLCONF = "gamingcafe.urls"

# TEMPLATES = [
#     {
#         "BACKEND": "django.template.backends.django.DjangoTemplates",
#         "DIRS": [],
#         "APP_DIRS": True,
#         "OPTIONS": {
#             "context_processors": [
#                 "django.template.context_processors.request",
#                 "django.contrib.auth.context_processors.auth",
#                 "django.contrib.messages.context_processors.messages",
#             ],
#         },
#     },
# ]

# WSGI_APPLICATION = "gamingcafe.wsgi.application"

# # ==========================
# # Database
# # ==========================
# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.postgresql",
#         "NAME": config("DB_NAME"),
#         "USER": config("DB_USER"),
#         "PASSWORD": config("DB_PASSWORD"),
#         "HOST": config("DB_HOST"),
#         "PORT": config("DB_PORT", cast=int),
#     }
# }

# # ==========================
# # Custom User Model
# # ==========================
# AUTH_USER_MODEL = "users.CustomUser"  # <--- Only this one!

# # ==========================
# # Password Validators
# # ==========================
# AUTH_PASSWORD_VALIDATORS = [
#     {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
#     {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
#     {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
#     {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
# ]

# # ==========================
# # Localization
# # ==========================
# LANGUAGE_CODE = "en-us"
# TIME_ZONE = "UTC"
# USE_I18N = True
# USE_TZ = True

# # ==========================
# # Static Files
# # ==========================
# STATIC_URL = "static/"
# STATIC_ROOT = BASE_DIR / "staticfiles"
# DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# # ==========================
# # REST Framework + JWT
# # ==========================
# REST_FRAMEWORK = {
#     "DEFAULT_AUTHENTICATION_CLASSES": (
#         "users.authentication.ApprovedJWTAuthentication",  # custom auth
#         "rest_framework_simplejwt.authentication.JWTAuthentication",
#     ),
#     "DEFAULT_PERMISSION_CLASSES": (
#         "rest_framework.permissions.IsAuthenticated",
#     ),
# }

# SIMPLE_JWT = {
#     "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
#     "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
#     "AUTH_HEADER_TYPES": ("Bearer",),
# }

# # ==========================
# # Smart Plug Integration
# # ==========================
# SMART_PLUG_API_BASE = "http://smart-plug.local/api"
# SMART_PLUG_API_TIMEOUT = 5  # seconds





from pathlib import Path
from datetime import timedelta
from decouple import config

BASE_DIR = Path(__file__).resolve().parent.parent

# ==========================
# Secret Keys and Debug
# ==========================
SECRET_KEY = config("SECRET_KEY", default="unsafe-secret-key")
DEBUG = config("DEBUG", default=False, cast=bool)
ALLOWED_HOSTS = config("ALLOWED_HOSTS", default="", cast=lambda v: v.split(","))

# ==========================
# Telegram Bot Config
# ==========================
TELEGRAM_BOT_TOKEN = config("TELEGRAM_BOT_TOKEN", default="")
TELEGRAM_CHAT_ID = config("TELEGRAM_CHAT_ID", default="")  # default fallback chat ID

# ==========================
# Installed Apps
# ==========================
INSTALLED_APPS = [
    # Core Django apps
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    # Third-party
    "rest_framework",
    "rest_framework_simplejwt",

    # Local apps
    "users",
    "core",
]

# ==========================
# Middleware
# ==========================
MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "gamingcafe.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "gamingcafe.wsgi.application"

# ==========================
# Database
# ==========================
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": config("DB_NAME"),
        "USER": config("DB_USER"),
        "PASSWORD": config("DB_PASSWORD"),
        "HOST": config("DB_HOST"),
        "PORT": config("DB_PORT", cast=int),
    }
}

# ==========================
# Custom User Model
# ==========================
AUTH_USER_MODEL = "users.CustomUser"

# ==========================
# Password Validators
# ==========================
AUTH_PASSWORD_VALIDATORS = [
    {"NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator"},
    {"NAME": "django.contrib.auth.password_validation.MinimumLengthValidator"},
    {"NAME": "django.contrib.auth.password_validation.CommonPasswordValidator"},
    {"NAME": "django.contrib.auth.password_validation.NumericPasswordValidator"},
]

# ==========================
# Localization
# ==========================
LANGUAGE_CODE = "en-us"
TIME_ZONE = "UTC"
USE_I18N = True
USE_TZ = True

# ==========================
# Static Files
# ==========================
STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ==========================
# REST Framework + JWT
# ==========================
REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "users.authentication.ApprovedJWTAuthentication",  # custom auth
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    ),
    "DEFAULT_PERMISSION_CLASSES": (
        "rest_framework.permissions.IsAuthenticated",
    ),
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "AUTH_HEADER_TYPES": ("Bearer",),
}

# ==========================
# Smart Plug Integration
# ==========================
SMART_PLUG_API_BASE = "http://smart-plug.local/api"
SMART_PLUG_API_TIMEOUT = 5  # seconds
