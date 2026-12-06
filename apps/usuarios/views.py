from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import UsuarioForm
from .models import Usuario

@login_required
def lista_usuarios(request):
    if request.method == 'POST':
        form = UsuarioForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Usuário cadastrado com sucesso!')
            return redirect('lista_usuarios')
        messages.error(request, 'Verifique os erros no formulário de usuário.')
    else:
        form = UsuarioForm()

    usuarios = Usuario.objects.select_related('campus').all()
    contexto = {
        'form': form,
        'usuarios': usuarios,
        'usuario_editando': None,
    }
    return render(request, 'usuarios/lista.html', contexto)

@login_required
def editar_usuario(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)

    if request.method == 'POST':
        form = UsuarioForm(request.POST, instance=usuario)
        if form.is_valid():
            form.save()
            messages.success(request, 'Dados do usuário atualizados com sucesso!')
            return redirect('lista_usuarios')
        messages.error(request, 'Verifique os erros ao atualizar o usuário.')
    else:
        form = UsuarioForm(instance=usuario)

    usuarios = Usuario.objects.select_related('campus').all()
    contexto = {
        'form': form,
        'usuarios': usuarios,
        'usuario_editando': usuario,
    }
    return render(request, 'usuarios/lista.html', contexto)

@login_required
@require_POST
def excluir_usuario(request, pk):
    usuario = get_object_or_404(Usuario, pk=pk)
    nome = usuario.nome_completo
    usuario.delete()
    messages.success(request, f'Usuário "{nome}" excluído com sucesso!')
    return redirect('lista_usuarios')