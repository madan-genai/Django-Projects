from django.urls import path
from .views import home, get_hotel

urlpatterns = [
    path("", home, name="home"),
    path("get_hotel/", get_hotel, name="get_hotel"),
]