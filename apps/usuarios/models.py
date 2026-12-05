from django.db import models
from apps.dashboard.models import Campus


class Usuario(models.Model):
    nome_completo = models.CharField('Nome completo', max_length=150)
    matricula = models.CharField('Matrícula', max_length=30, unique=True)
    email = models.EmailField('E-mail', unique=True)
    telefone = models.CharField('Telefone', max_length=20)
    campus = models.ForeignKey(
        Campus,
        on_delete=models.PROTECT,
        related_name='usuarios',
        verbose_name='Campus',
    )

    class Meta:
        verbose_name = 'Usuário'
        verbose_name_plural = 'Usuários'
        ordering = ['nome_completo']

    def __str__(self):
        return f'{self.nome_completo} ({self.matricula})'