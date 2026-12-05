from django.contrib import admin
from .models import Usuario


@admin.register(Usuario)
class UsuarioAdmin(admin.ModelAdmin):
    list_display = ('nome_completo', 'matricula', 'email', 'telefone', 'campus')
    list_filter = ('campus',)
    search_fields = ('nome_completo', 'matricula', 'email')