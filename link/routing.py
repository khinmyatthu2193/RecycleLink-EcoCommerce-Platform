from django.urls import re_path
from .consumers import SupplierNotificationConsumer

websocket_urlpatterns = [
    re_path(r'ws/supplier_notifications/$', SupplierNotificationConsumer.as_asgi()),
]
