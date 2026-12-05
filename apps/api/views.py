from datetime import timedelta

from django.db.models import Count
from django.http import JsonResponse
from django.utils import timezone
from django.views.decorators.http import require_GET

from apps.agendamentos.models import Agendamento
from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario


def _calcular_disponibilidade_proximos_dias(dias=7):
    """Calcula a capacidade total, horários ocupados e horários livres para os próximos N dias."""
    hoje = timezone.localdate()
    total_funcionarios = Funcionario.objects.count()
    slots_por_funcionario = len(Agendamento.HORARIOS_ATENDIMENTO)
    capacidade_diaria = total_funcionarios * slots_por_funcionario

    resultado = []
    for i in range(dias):
        data_atual = hoje + timedelta(days=i)
        ocupados = (
            Agendamento.objects.filter(data=data_atual)
            .exclude(status='CANCELADO')
            .count()
        )
        livres = max(capacidade_diaria - ocupados, 0)
        resultado.append({
            'data': data_atual.isoformat(),
            'data_formatada': data_atual.strftime('%d/%m/%Y'),
            'capacidade_total': capacidade_diaria,
            'horarios_ocupados': ocupados,
            'horarios_disponiveis': livres,
        })

    return resultado


@require_GET
def dias_disponiveis(request):
    """GET /api/dias-disponiveis/ — Retorna os dias ordenados pela maior quantidade de horários livres."""
    disponibilidade = _calcular_disponibilidade_proximos_dias(dias=7)
    ordenados = sorted(
        disponibilidade,
        key=lambda item: (-item['horarios_disponiveis'], item['data']),
    )

    dados = {
        'periodo_dias': 7,
        'dias': ordenados,
    }
    return JsonResponse(dados, json_dumps_params={'ensure_ascii': False, 'indent': 2})


@require_GET
def dias_agendados(request):
    """GET /api/dias-agendados/ — Retorna os dias com maior quantidade de agendamentos ativos."""
    agrupamento = (
        Agendamento.objects.exclude(status='CANCELADO')
        .values('data')
        .annotate(total_agendamentos=Count('id'))
        .order_by('-total_agendamentos', 'data')
    )

    lista_dias = [
        {
            'data': item['data'].isoformat(),
            'data_formatada': item['data'].strftime('%d/%m/%Y'),
            'total_agendamentos': item['total_agendamentos'],
        }
        for item in agrupamento
    ]

    dados = {
        'total_dias_com_agendamento': len(lista_dias),
        'dias': lista_dias,
    }
    return JsonResponse(dados, json_dumps_params={'ensure_ascii': False, 'indent': 2})


@require_GET
def resumo_sistema(request):
    """GET /api/resumo/ — Retorna os totais gerais do sistema."""
    disponibilidade = _calcular_disponibilidade_proximos_dias(dias=7)
    total_horarios_disponiveis = sum(
        item['horarios_disponiveis'] for item in disponibilidade
    )

    dados = {
        'total_funcionarios': Funcionario.objects.count(),
        'total_usuarios': Usuario.objects.count(),
        'total_agendamentos': Agendamento.objects.count(),
        'total_agendamentos_confirmados': Agendamento.objects.filter(status='CONFIRMADO').count(),
        'total_horarios_disponiveis': total_horarios_disponiveis,
    }
    return JsonResponse(dados, json_dumps_params={'ensure_ascii': False, 'indent': 2})