"""
WSGI config for elegant_trends project.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')

application = get_wsgi_application()
