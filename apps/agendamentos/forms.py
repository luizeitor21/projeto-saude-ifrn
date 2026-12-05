from django import forms
from django.utils import timezone
from .models import Agendamento


class AgendamentoForm(forms.ModelForm):
    class Meta:
        model = Agendamento
        fields = [
            'usuario',
            'funcionario',
            'data',
            'horario',
            'descricao',
            'status',
        ]
        widgets = {
            'usuario': forms.Select(attrs={
                'class': 'form-select',
            }),
            'funcionario': forms.Select(attrs={
                'class': 'form-select',
            }),
            'data': forms.DateInput(
                format='%Y-%m-%d',
                attrs={
                    'type': 'date',
                    'class': 'form-control',
                },
            ),
            'horario': forms.Select(attrs={
                'class': 'form-select',
            }),
            'descricao': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Descreva brevemente o motivo do atendimento (ex.: consulta de rotina, aferição de pressão)...',
            }),
            'status': forms.Select(attrs={
                'class': 'form-select',
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Bloqueia datas anteriores a hoje no seletor de calendário do navegador
        hoje = timezone.localdate().isoformat()
        self.fields['data'].widget.attrs['min'] = hoje
        self.fields['usuario'].empty_label = 'Selecione o usuário cadastrado...'
        self.fields['funcionario'].empty_label = 'Selecione o profissional de saúde...'