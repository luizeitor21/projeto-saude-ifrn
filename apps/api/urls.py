from django.urls import path
from . import views

urlpatterns = [
    path('dias-disponiveis/', views.dias_disponiveis, name='api_dias_disponiveis'),
    path('dias-agendados/', views.dias_agendados, name='api_dias_agendados'),
    path('resumo/', views.resumo_sistema, name='api_resumo'),
]