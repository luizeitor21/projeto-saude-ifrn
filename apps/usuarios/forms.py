from django import forms
from .models import Usuario


class UsuarioForm(forms.ModelForm):
    class Meta:
        model = Usuario
        fields = [
            'nome_completo',
            'matricula',
            'email',
            'telefone',
            'campus',
        ]
        widgets = {
            'nome_completo': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Lucas Gabriel Ferreira',
            }),
            'matricula': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: 20241014040012',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: lucas.ferreira@escolar.ifrn.edu.br',
            }),
            'telefone': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: (84) 98888-1111',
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