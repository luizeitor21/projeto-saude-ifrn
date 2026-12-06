from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import FuncionarioForm
from .models import Funcionario

@login_required
def lista_funcionarios(request):
    if request.method == 'POST':
        form = FuncionarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Funcionário cadastrado com sucesso!')
            return redirect('lista_funcionarios')
        messages.error(request, 'Verifique os erros no formulário de funcionário.')
    else:
        form = FuncionarioForm()

    funcionarios = Funcionario.objects.select_related('campus').all()
    contexto = {
        'form': form,
        'funcionarios': funcionarios,
        'funcionario_editando': None,
    }
    return render(request, 'funcionarios/lista.html', contexto)

@login_required
def editar_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)

    if request.method == 'POST':
        form = FuncionarioForm(request.POST, instance=funcionario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dados do funcionário atualizados com sucesso!')
            return redirect('lista_funcionarios')
        messages.error(request, 'Verifique os erros ao atualizar o funcionário.')
    else:
        form = FuncionarioForm(instance=funcionario)

    funcionarios = Funcionario.objects.select_related('campus').all()
    contexto = {
        'form': form,
        'funcionarios': funcionarios,
        'funcionario_editando': funcionario,
    }
    return render(request, 'funcionarios/lista.html', contexto)


@require_POST
@login_required
def excluir_funcionario(request, pk):
    funcionario = get_object_or_404(Funcionario, pk=pk)
    nome = funcionario.nome_completo
    funcionario.delete()
    messages.success(request, f'Funcionário "{nome}" excluído com sucesso!')
    return redirect('lista_funcionarios')