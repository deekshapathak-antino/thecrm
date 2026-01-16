"""
Django settings for hrms_lite project.
"""

from pathlib import Path
import os
from decouple import config

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent


# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/4.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = config('SECRET_KEY', default='django-insecure-dev-key-change-in-production')

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = config('DEBUG', default=True, cast=bool)

# Get ALLOWED_HOSTS from environment or use defaults
default_hosts = 'localhost,127.0.0.1'

# Vercel configuration - automatically detect and add Vercel domains
if os.environ.get('VERCEL') or os.environ.get('VERCEL_URL'):
    # Add Vercel domains when running on Vercel
    default_hosts += ',*.vercel.app'
    vercel_url = os.environ.get('VERCEL_URL')
    if vercel_url:
        # Remove https:// if present and add to allowed hosts
        clean_url = vercel_url.replace('https://', '').replace('http://', '')
        default_hosts += f',{clean_url}'
    # Also check for VERCEL_ENV
    if os.environ.get('VERCEL_ENV'):
        default_hosts += ',*.vercel.app'

# Get ALLOWED_HOSTS from config, with Vercel support
allowed_hosts_config = config('ALLOWED_HOSTS', default=default_hosts, cast=lambda v: [s.strip() for s in v.split(',') if s.strip()])
ALLOWED_HOSTS = allowed_hosts_config

# CSRF Trusted Origins for Vercel
CSRF_TRUSTED_ORIGINS = config('CSRF_TRUSTED_ORIGINS', default='', cast=lambda v: [s.strip() for s in v.split(',') if s.strip()])

# Automatically add Vercel domains to CSRF_TRUSTED_ORIGINS
if os.environ.get('VERCEL') or os.environ.get('VERCEL_URL'):
    vercel_url = os.environ.get('VERCEL_URL')
    if vercel_url:
        # Ensure URL has https://
        if not vercel_url.startswith('http'):
            CSRF_TRUSTED_ORIGINS.append(f'https://{vercel_url}')
        else:
            CSRF_TRUSTED_ORIGINS.append(vercel_url)
    # Add wildcard for all Vercel apps
    if 'https://*.vercel.app' not in CSRF_TRUSTED_ORIGINS:
        CSRF_TRUSTED_ORIGINS.append('https://*.vercel.app')

# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'employees',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'whitenoise.middleware.WhiteNoiseMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'hrms_lite.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'hrms_lite.wsgi.application'


# Database
# https://docs.djangoproject.com/en/4.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

# Use PostgreSQL in production if DATABASE_URL is set
if config('DATABASE_URL', default=None):
    try:
        import dj_database_url
        DATABASES['default'] = dj_database_url.config(default=config('DATABASE_URL'))
    except ImportError:
        # If dj_database_url is not installed, parse DATABASE_URL manually
        try:
            import psycopg2
            import urllib.parse
            db_url = config('DATABASE_URL')
            result = urllib.parse.urlparse(db_url)
            DATABASES['default'] = {
                'ENGINE': 'django.db.backends.postgresql',
                'NAME': result.path[1:],
                'USER': result.username,
                'PASSWORD': result.password,
                'HOST': result.hostname,
                'PORT': result.port,
            }
        except ImportError:
            # PostgreSQL not available, continue with SQLite
            pass


# Password validation
# https://docs.djangoproject.com/en/4.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/4.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/4.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = BASE_DIR / 'staticfiles'
STATICFILES_DIRS = [
    BASE_DIR / 'static',
]

# WhiteNoise configuration for static files
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'

# Default primary key field type
# https://docs.djangoproject.com/en/4.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'
