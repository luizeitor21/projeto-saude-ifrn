from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import redirect, render

from apps.agendamentos.models import Agendamento
from apps.api.views import _calcular_disponibilidade_proximos_dias
from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario

from .forms import CampusForm
from .models import Campus


@login_required
def pagina_inicial(request):
    total_funcionarios = Funcionario.objects.count()
    total_usuarios = Usuario.objects.count()
    total_agendamentos = Agendamento.objects.count()
    total_confirmados = Agendamento.objects.filter(status='CONFIRMADO').count()

    # Disponibilidade nos próximos 7 dias (reutiliza o cálculo padronizado da API)
    disponibilidade_7_dias = _calcular_disponibilidade_proximos_dias(dias=7)
    total_horarios_disponiveis = sum(
        item['horarios_disponiveis'] for item in disponibilidade_7_dias
    )

    if total_funcionarios > 0 and disponibilidade_7_dias:
        melhor_dia_livre = max(
            disponibilidade_7_dias,
            key=lambda item: item['horarios_disponiveis'],
        )
        dia_mais_disponiveis = (
            f"{melhor_dia_livre['data_formatada']} "
            f"({melhor_dia_livre['horarios_disponiveis']} livres)"
        )
    else:
        dia_mais_disponiveis = 'Sem horários cadastrados'

    # Agrupamento de agendamentos ativos por data
    agrupamento_agendamentos = list(
        Agendamento.objects.exclude(status='CANCELADO')
        .values('data')
        .annotate(total=Count('id'))
        .order_by('data')
    )

    if agrupamento_agendamentos:
        dia_pico = max(agrupamento_agendamentos, key=lambda item: item['total'])
        dia_mais_agendamentos = (
            f"{dia_pico['data'].strftime('%d/%m/%Y')} "
            f"({dia_pico['total']} atend.)"
        )
    else:
        dia_mais_agendamentos = 'Sem agendamentos'

    # Dados estruturados para os gráficos Chart.js
    dados_grafico_agendamentos = {
        'labels': [item['data'].strftime('%d/%m/%Y') for item in agrupamento_agendamentos],
        'valores': [item['total'] for item in agrupamento_agendamentos],
    }

    dados_grafico_disponiveis = {
        'labels': [item['data_formatada'] for item in disponibilidade_7_dias],
        'valores': [item['horarios_disponiveis'] for item in disponibilidade_7_dias],
    }

    contexto = {
        'total_funcionarios': total_funcionarios,
        'total_usuarios': total_usuarios,
        'total_agendamentos': total_agendamentos,
        'total_confirmados': total_confirmados,
        'total_horarios_disponiveis': total_horarios_disponiveis,
        'dia_mais_agendamentos': dia_mais_agendamentos,
        'dia_mais_disponiveis': dia_mais_disponiveis,
        'dados_grafico_agendamentos': dados_grafico_agendamentos,
        'dados_grafico_disponiveis': dados_grafico_disponiveis,
    }
    return render(request, 'home.html', contexto)

@login_required
def mapa_campi(request):
    if request.method == 'POST':
        form = CampusForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Campus cadastrado com sucesso no mapa SIG!')
            return redirect('mapa_campi')
        messages.error(request, 'Verifique os dados informados no formulário do campus.')
    else:
        form = CampusForm()

    campi = Campus.objects.annotate(
        total_funcionarios=Count('funcionarios', distinct=True),
        total_usuarios=Count('usuarios', distinct=True),
    ).order_by('nome')

    campi_json = [
        {
            'id': campus.id,
            'nome': campus.nome,
            'cidade': campus.cidade,
            'endereco': campus.endereco or 'Endereço não informado',
            'latitude': campus.latitude,
            'longitude': campus.longitude,
            'total_funcionarios': campus.total_funcionarios,
            'total_usuarios': campus.total_usuarios,
        }
        for campus in campi
    ]

    contexto = {
        'form': form,
        'campi': campi,
        'campi_json': campi_json,
    }
    return render(request, 'mapa.html', contexto)