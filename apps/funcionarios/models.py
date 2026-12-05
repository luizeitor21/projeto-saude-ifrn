from django.db import models
from apps.dashboard.models import Campus


class Funcionario(models.Model):
    CARGO_CHOICES = [
        ('MEDICO', 'Médico(a)'),
        ('ENFERMEIRO', 'Enfermeiro(a)'),
        ('TEC_ENFERMAGEM', 'Técnico(a) de Enfermagem'),
        ('DENTISTA', 'Cirurgião(ã)-Dentista'),
        ('PSICOLOGO', 'Psicólogo(a)'),
        ('NUTRICIONISTA', 'Nutricionista'),
        ('ASSISTENTE_SOCIAL', 'Assistente Social'),
    ]

    nome_completo = models.CharField('Nome completo', max_length=150)
    matricula = models.CharField('Matrícula', max_length=30, unique=True)
    email = models.EmailField('E-mail', unique=True)
    telefone = models.CharField('Telefone', max_length=20)
    cargo = models.CharField('Cargo', max_length=30, choices=CARGO_CHOICES)
    especialidade = models.CharField('Especialidade', max_length=100)
    campus = models.ForeignKey(
        Campus,
        on_delete=models.PROTECT,
        related_name='funcionarios',
        verbose_name='Campus',
    )

    class Meta:
        verbose_name = 'Funcionário'
        verbose_name_plural = 'Funcionários'
        ordering = ['nome_completo']

    def __str__(self):
        return f'{self.nome_completo} ({self.get_cargo_display()} - {self.campus.nome})'