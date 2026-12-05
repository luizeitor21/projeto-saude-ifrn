from django import forms
from .models import Funcionario


class FuncionarioForm(forms.ModelForm):
    class Meta:
        model = Funcionario
        fields = [
            'nome_completo',
            'matricula',
            'email',
            'telefone',
            'cargo',
            'especialidade',
            'campus',
        ]
        widgets = {
            'nome_completo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Dra. Mariana Costa Lima',
            }),
            'matricula': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: 1984521',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: mariana.lima@ifrn.edu.br',
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: (84) 99999-0000',
            }),
            'cargo': forms.Select(attrs={
                'class': 'form-select',
            }),
            'especialidade': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Clínica Geral, Enfermagem, Odontologia...',
            }),
            'campus': forms.Select(attrs={
                'class': 'form-select',
            }),
        }

    def clean_matricula(self):
        matricula = self.cleaned_data['matricula'].strip()
        if len(matricula) < 4:
            raise forms.ValidationError('A matrícula deve ter pelo menos 4 caracteres.')
        return matricula