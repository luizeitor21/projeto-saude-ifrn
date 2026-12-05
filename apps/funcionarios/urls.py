from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_funcionarios, name='lista_funcionarios'),
    path('editar/<int:pk>/', views.editar_funcionario, name='editar_funcionario'),
    path('excluir/<int:pk>/', views.excluir_funcionario, name='excluir_funcionario'),
]