from django.contrib import admin
from .models import Agendamento


@admin.register(Agendamento)
class AgendamentoAdmin(admin.ModelAdmin):
    list_display = ('data', 'horario', 'usuario', 'funcionario', 'status')
    list_filter = ('status', 'data', 'funcionario__campus')
    search_fields = ('usuario__nome_completo', 'funcionario__nome_completo', 'descricao')