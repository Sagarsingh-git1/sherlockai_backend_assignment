from django.urls import path
from .views import WeatherAPIView


urlpatterns=[
    path('weather_details/',WeatherAPIView.as_view(),name='weather-details'),
]