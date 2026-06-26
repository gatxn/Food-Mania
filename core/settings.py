from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
SECRET_KEY = 'django-insecure-foodmania-dodoma-2024-change-in-production'
DEBUG = True
ALLOWED_HOSTS = ['*']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'restaurant',
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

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

WSGI_APPLICATION = 'core.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Africa/Dar_es_Salaam'
USE_I18N = True
USE_TZ = True

STATIC_URL = '/static/'
STATICFILES_DIRS = [BASE_DIR / 'static']
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'

# Restaurant location (Makulu, Dodoma)
RESTAURANT_LAT = -6.1833
RESTAURANT_LNG = 35.7333
RESTAURANT_NAME = "The Food Mania"
RESTAURANT_LOCATION = "Makulu, Dodoma"

# Delivery fees per area (TSh)
DELIVERY_FEES = {
    "Makulu":      500,
    "Kikuyu":      1000,
    "Nzuguni":     1000,
    "Ipagala":     1500,
    "Chamwino":    2000,
    "Nkuhungu":    1500,
    "Miyuji":      1000,
    "Vinogelo":    2000,
    "Kikombo":     2500,
    "Ilazo":       2500,
    "Msalato":     3000,
    "Chidachi":    2000,
    "Mvumi":       3500,
    "Chinangali":  1500,
    "Haneti":      4000,
    "Matumbulu":   3000,
    "Ntyuka":      2500,
    "Mkonze":      2000,
    "Kilimani":    1000,
    "Mandela":     1500,
}
DEFAULT_DELIVERY_FEE = 2000  # fallback if area not in dict