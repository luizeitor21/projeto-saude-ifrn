from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('contas/', include('django.contrib.auth.urls')),
    path('', include('apps.dashboard.urls')),
    path('funcionarios/', include('apps.funcionarios.urls')),
    path('usuarios/', include('apps.usuarios.urls')),
    path('agendamentos/', include('apps.agendamentos.urls')),
    path('api/', include('apps.api.urls')),
]