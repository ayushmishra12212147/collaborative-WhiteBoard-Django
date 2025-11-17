
import os

# Configure settings BEFORE importing modules that load Django apps
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'whiteboard_project.settings')

from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from channels.auth import AuthMiddlewareStack

django_asgi_app = get_asgi_application()

# Import routing only after Django apps are loaded
import whiteboard.routing

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": AuthMiddlewareStack(
        URLRouter(
            whiteboard.routing.websocket_urlpatterns
        )
    ),
})

