from django import forms
from .models import Campus


class CampusForm(forms.ModelForm):
    class Meta:
        model = Campus
        fields = [
            'nome',
            'cidade',
            'endereco',
            'latitude',
            'longitude',
        ]
        widgets = {
            'nome': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: IFRN - Campus Natal-Central',
            }),
            'cidade': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Natal',
            }),
            'endereco': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex.: Av. Senador Salgado Filho, 1559 - Tirol',
            }),
            'latitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': 'any',
                'placeholder': 'Ex.: -5.8117',
            }),
            'longitude': forms.NumberInput(attrs={
                'class': 'form-control',
                'step': 'any',
                'placeholder': 'Ex.: -35.2054',
            }),
        }

    def clean_latitude(self):
        latitude = self.cleaned_data['latitude']
        if latitude < -90 or latitude > 90:
            raise forms.ValidationError('A latitude deve estar entre -90 e 90.')
        return latitude

    def clean_longitude(self):
        longitude = self.cleaned_data['longitude']
        if longitude < -180 or longitude > 180:
            raise forms.ValidationError('A longitude deve estar entre -180 e 180.')
        return longitude