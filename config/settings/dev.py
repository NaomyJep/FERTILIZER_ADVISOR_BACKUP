from .base import *

from pprint import pprint

# Application definition

INSTALLED_APPS = INSTALLED_APPS + [
    # 3rd party
    'debug_toolbar',
]
# pprint(INSTALLED_APPS)

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True


# Middleware definition

# debug_toolbar middleware should be added at the top of MIDDLEWARE list

# MIDDLEWARE = [
#     'debug_toolbar.middleware.DebugToolbarMiddleware',
# ] + MIDDLEWARE # This will add the debug_toolbar middle ware to the beginning of the list (As per documentation)

# Alternative way to add `debug_toolbar` to beginning of MIDDLEWARE array:
if DEBUG:
    if 'debug_toolbar' not in INSTALLED_APPS:
        INSTALLED_APPS.append('debug_toolbar')
    
    if 'debug_toolbar.middleware.DebugToolbarMiddleware' not in MIDDLEWARE:
        # Use insert(0, ...) as you did before, but inside this guard
        MIDDLEWARE.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')


INTERNAL_IPS = ("127.0.0.1",)


# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get(
    'SECRET_KEY',
    'django-insecure-l#@v!kk7c7ks$iduhcducdui7^*()&*^&*(*&^%&*(^%*(%))))^&*()CD&*JHJgfhjnmk*&^%$#$%jcdgcydu9y9ncph^kzffxduczsyf')

# SECURITY WARNING: define the correct hosts in production!
ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    '::1',
    'kalrofertilizeradvisor.onrender.com',
    'kalrofertilizeradvisor.pythonanywhere.com',
    '*.ngrok-free.app',
    '.ngrok-free.app', # allows subdomains
    'fertilizeradvisor.pythonanywhere.com',
    '10.101.100.240',
    # '8969f3bc67d0.ngrok-free.app',
    ]

EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'


try:
    from .local import *
except ImportError:
    pass




import logging.config
LOGGING_CONFIG = None

logging.config.dictConfig({
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            # exact format is not important, this is the minimum information
            'format': '%(levelname)s %(asctime)s %(module)s %(process)d %(thread)d %(message)s',
        },
        'simple': {
            'format': '%(levelname)s %(message)s',
        },
    },
    'handlers': {
        'console': {
            'class': 'logging.StreamHandler',
            'level':'DEBUG',
            'formatter': 'simple',
        },
		'file': {
		    'level': 'DEBUG',
		    'class': 'logging.FileHandler',
		    'filename': os.path.join(BASE_DIR, 'logs/lumberjack.log'),
		    'formatter': 'verbose',
		},
        
    },
    'loggers': {
    # below is the root logger - handles any logs sent from any python module
        '': {
            'level': 'INFO',
            'handlers': ['console', 'file'], # 'file'
        },
    },
})