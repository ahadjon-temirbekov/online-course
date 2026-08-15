from .views import send_telegram_message,success
from django.urls import path

urlpatterns = [
    path("", send_telegram_message,name="send_telegram_message"),
    path("success/", success,name="success"),
]