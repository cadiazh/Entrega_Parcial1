from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('vuelos/registrar/', views.create_flight, name='create_flight'),
    path('vuelos/', views.list_flights, name='list_flights'),
    path('vuelos/estadisticas/', views.stats, name='flight_stats'),
]

