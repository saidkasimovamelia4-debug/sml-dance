import os
from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sml_dance_backend.settings')

application = get_asgi_application()
