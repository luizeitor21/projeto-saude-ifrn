from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import AgendamentoForm
from .models import Agendamento

@login_required
def lista_agendamentos(request):
    if request.method == 'POST':
        form = AgendamentoForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Atendimento agendado com sucesso!')
            return redirect('lista_agendamentos')
        messages.error(request, 'Não foi possível concluir o agendamento. Verifique os avisos abaixo.')
    else:
        form = AgendamentoForm()

    agendamentos = Agendamento.objects.select_related(
        'usuario',
        'funcionario',
        'funcionario__campus',
    ).all()

    contexto = {
        'form': form,
        'agendamentos': agendamentos,
    }
    return render(request, 'agendamentos/lista.html', contexto)

@login_required
@require_POST
def cancelar_agendamento(request, pk):
    agendamento = get_object_or_404(Agendamento, pk=pk)

    if agendamento.status == 'CANCELADO':
        messages.warning(request, 'Este agendamento já está cancelado.')
    else:
        agendamento.status = 'CANCELADO'
        agendamento.save()
        messages.success(
            request,
            f'Agendamento de {agendamento.usuario.nome_completo} '
            f'({agendamento.data.strftime("%d/%m/%Y")} às {agendamento.horario}) cancelado.',
        )

    return redirect('lista_agendamentos')