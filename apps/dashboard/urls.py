from django.urls import path
from . import views

urlpatterns = [
    path('', views.pagina_inicial, name='home'),
    path('mapa/', views.mapa_campi, name='mapa_campi'),
]