from .base import *

DEBUG = False

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = os.environ.get('DJANGO_SECRET_KEY', 'kcnidjc7^*(^CTYDJCHGFRD%Y(*&^&UICYDT')

# SECURITY WARNING: define the correct hosts in production!
ALLOWED_HOSTS = [
    '127.0.0.1',
    'localhost',
    'my_new_django_project.herokuapp.com',
    'c4a76c76a254.ngrok-free.app',
    '.ngrok-free.app', # allows subdomains
    'fertilizeradvisor.pythonanywhere.com',
    '10.101.100.240',
    'optimizer.kalro.org',
    'www.optimizer.kalro.org',
]