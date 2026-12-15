from .common import *
from decouple import config
import dj_database_url


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('MY_SECRET_KEY')


# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

MIDDLEWARE += ['debug_toolbar.middleware.DebugToolbarMiddleware' ] #debug toolbar

# DATABASES = {
#     "default": {
#         "ENGINE": "django.db.backends.sqlite3",
#         "NAME": BASE_DIR / "db.sqlite3",
#     }
# }


# DATABASES = {
#     'default': {
#         'ENGINE': 'django.db.backends.postgresql_psycopg2',
#         'NAME': config('DB_NAME'),
#         'USER': config('DB_USER'),
#         'PASSWORD': config('DB_PASSWORD'),
#         'HOST': config('DB_HOST'),
#         'PORT': config('DB_PORT'),
#     }
# }

DATABASES = {
    'default': dj_database_url.config(
        default=config("DATABASE_URL"),
        engine='django.db.backends.postgresql_psycopg2',
        conn_max_age=0,
        conn_health_checks=True,
        ssl_require=not config(
            "DEBUG", "0") == "1"  # Force SSL in production,
    ),
    }


CORS_ALLOWED_ORIGINS = [
    "http://localhost:5173",
]
