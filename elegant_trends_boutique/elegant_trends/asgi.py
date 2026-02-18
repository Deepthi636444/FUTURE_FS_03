"""
ASGI config for elegant_trends project.
"""

import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'elegant_trends.settings')

application = get_asgi_application()
