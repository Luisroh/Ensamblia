from .base import *
import os
from django.core.exceptions import ImproperlyConfigured


# ============================================================
# VALIDACIONES DE ENTORNO
# ============================================================
def _require_env(name):
    """Devuelve la variable de entorno o falla si no existe."""
    value = os.getenv(name)
    if not value:
        raise ImproperlyConfigured(
            f'La variable de entorno {name} es obligatoria en producción.'
        )
    return value


# ============================================================
# SEGURIDAD (estricta)
# ============================================================
DEBUG = False

SECRET_KEY = _require_env('SECRET_KEY')

ALLOWED_HOSTS = os.getenv('ALLOWED_HOSTS', '').split(',')
if not ALLOWED_HOSTS or not ALLOWED_HOSTS[0]:
    raise ImproperlyConfigured(
        'ALLOWED_HOSTS debe estar definida en producción.'
    )
# Render inyecta automáticamente el hostname externo
RENDER_EXTERNAL_HOSTNAME = os.environ.get('RENDER_EXTERNAL_HOSTNAME')
if RENDER_EXTERNAL_HOSTNAME:
    ALLOWED_HOSTS.append(RENDER_EXTERNAL_HOSTNAME)

# ============================================================
# CORS (restringido a los dominios permitidos)
# ============================================================
CORS_ALLOW_ALL_ORIGINS = False
CORS_ALLOWED_ORIGINS = [
    origin.strip()
    for origin in os.getenv('CORS_ALLOWED_ORIGINS', '').split(',')
    if origin.strip()
]
CORS_ALLOW_CREDENTIALS = True

# ============================================================
# HTTPS / SEGURIDAD
# ============================================================
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_HSTS_SECONDS = 31536000  # 1 año
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

# ============================================================
# MINIO EN PRODUCCIÓN — bucket privado obligatorio
# ============================================================
# Fuerza URLs firmadas con expiración corta en producción.
# (En base ya está en 300s, pero lo reafirmamos por si alguien
#  cambia base sin mirar producción.)
STORAGES['default']['OPTIONS']['querystring_auth'] = True
STORAGES['default']['OPTIONS']['querystring_expire'] = 300
STORAGES['default']['OPTIONS']['default_acl'] = None
# ============================================================
# FORZAR URLs FIRMADAS TAMBIÉN EN public_media (sin dominio propio)
# ============================================================
STORAGES['public_media']['OPTIONS']['querystring_auth'] = True
STORAGES['public_media']['OPTIONS']['querystring_expire'] = 300
STORAGES['public_media']['OPTIONS']['default_acl'] = None
# Endpoint público de MinIO (dominio con HTTPS, NUNCA la IP interna).
# Ej: https://media.ensamblia.com
MINIO_PUBLIC_URL = _require_env('MINIO_PUBLIC_URL')

# Advertencia: si MINIO_ENDPOINT apunta a una IP interna, perfecto.
# Pero MINIO_PUBLIC_URL debe ser un dominio con HTTPS delante de un proxy.

# ============================================================
# LOGGING
# ============================================================
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
        },
    },
    'root': {
        'handlers': ['console'],
        'level': 'WARNING',
    },
}

# ============================================================
# NEON (base de datos)
# ============================================================
import dj_database_url

DATABASES = {
    'default': dj_database_url.config(
        default=os.getenv('DATABASE_URL'),
        conn_max_age=600,
        ssl_require=True,
    )
}

# ============================================================
# WHITENOISE (static files en producción)
# ============================================================
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# ============================================================
# REDIS (Upstash) — Channels + Caché
# ============================================================
REDIS_URL = _require_env('REDIS_URL')

CHANNEL_LAYERS = {
    'default': {
        'BACKEND': 'channels_redis.core.RedisChannelLayer',
        'CONFIG': {
            # Forzamos un timeout mayor al de por defecto (5s) para evitar cortes en reposo
            'hosts': [{'address': REDIS_URL, 'socket_timeout': 20}],
        },
    },
}

CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': REDIS_URL,
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        },
    },
}