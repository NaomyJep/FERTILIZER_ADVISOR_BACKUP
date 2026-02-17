# from .dev import *

from .prod import *

# anytime you want to clear collected static files, you can run the following command:
# python manage.py collectstatic --noinput --clear
# remember to switch to dev as some staticfiles wont be copied if DEBUG=False (ie, in production) 
# and you may want to test the collectstatic command in development first 
# before running it in production.