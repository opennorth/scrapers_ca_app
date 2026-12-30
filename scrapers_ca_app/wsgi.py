"""
WSGI config for scrapers_ca_app project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/stable/howto/deployment/wsgi/
"""

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "scrapers_ca_app.settings")

# @see https://devcenter.heroku.com/articles/getting-started-with-django#wsgi-py
from dj_static import Cling
from django.core.wsgi import get_wsgi_application

application = Cling(get_wsgi_application())
