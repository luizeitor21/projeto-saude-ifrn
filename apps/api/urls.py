from django.urls import include, path
from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularRedocView,
    SpectacularSwaggerView,
)
from rest_framework.routers import DefaultRouter

from . import views

router = DefaultRouter()
router.register(r'campi', views.CampusViewSet, basename='api-campi')
router.register(r'funcionarios', views.FuncionarioViewSet, basename='api-funcionarios')
router.register(r'usuarios', views.UsuarioViewSet, basename='api-usuarios')
router.register(r'agendamentos', views.AgendamentoViewSet, basename='api-agendamentos')

urlpatterns = [
    # Documentação OpenAPI 3 / Swagger UI (padrão /api/docs/)
    path('schema/', SpectacularAPIView.as_view(), name='api_schema'),
    path('docs/', SpectacularSwaggerView.as_view(url_name='api_schema'), name='api_docs'),
    path('redoc/', SpectacularRedocView.as_view(url_name='api_schema'), name='api_redoc'),

    # Autenticação e Cadastro de Contas
    path('auth/token/', views.CustomAuthTokenView.as_view(), name='api_token_auth'),
    path('auth/registrar/', views.RegistrarContaAPIView.as_view(), name='api_registrar_conta'),

    # Indicadores Analíticos SAD
    path('dias-disponiveis/', views.dias_disponiveis, name='api_dias_disponiveis'),
    path('dias-agendados/', views.dias_agendados, name='api_dias_agendados'),
    path('resumo/', views.resumo_sistema, name='api_resumo'),

    # Rotas CRUD (GET, POST, PUT, PATCH, DELETE)
    path('', include(router.urls)),
]