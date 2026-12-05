from django.contrib import admin
from .models import Funcionario


@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ('nome_completo', 'matricula', 'cargo', 'especialidade', 'campus')
    list_filter = ('cargo', 'campus')
    search_fields = ('nome_completo', 'matricula', 'email')