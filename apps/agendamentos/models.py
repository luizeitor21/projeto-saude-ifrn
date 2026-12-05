from django.core.exceptions import ValidationError
from django.db import models
from django.utils import timezone

from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario


class Agendamento(models.Model):
    HORARIOS_ATENDIMENTO = [
        ('08:00', '08:00'),
        ('09:00', '09:00'),
        ('10:00', '10:00'),
        ('11:00', '11:00'),
        ('14:00', '14:00'),
        ('15:00', '15:00'),
        ('16:00', '16:00'),
        ('17:00', '17:00'),
    ]

    STATUS_CHOICES = [
        ('AGENDADO', 'Agendado'),
        ('CONFIRMADO', 'Confirmado'),
        ('CANCELADO', 'Cancelado'),
    ]

    usuario = models.ForeignKey(
        Usuario,
        on_delete=models.CASCADE,
        related_name='agendamentos',
        verbose_name='Usuário',
    )
    funcionario = models.ForeignKey(
        Funcionario,
        on_delete=models.CASCADE,
        related_name='agendamentos',
        verbose_name='Funcionário responsável',
    )
    data = models.DateField('Data do atendimento')
    horario = models.CharField(
        'Horário',
        max_length=5,
        choices=HORARIOS_ATENDIMENTO,
    )
    descricao = models.TextField('Descrição simples do atendimento')
    status = models.CharField(
        'Status',
        max_length=15,
        choices=STATUS_CHOICES,
        default='CONFIRMADO',
    )
    criado_em = models.DateTimeField('Criado em', auto_now_add=True)

    class Meta:
        verbose_name = 'Agendamento'
        verbose_name_plural = 'Agendamentos'
        ordering = ['data', 'horario']

    def clean(self):
        super().clean()

        # Regra 1: Não permitir agendamento em datas passadas (exceto ao cancelar um antigo)
        if self.data and self.status != 'CANCELADO':
            if self.data < timezone.localdate():
                raise ValidationError({
                    'data': 'Não é permitido realizar agendamentos em datas passadas.'
                })

        # Regra 2: Não permitir dois agendamentos ativos para o mesmo funcionário no mesmo dia/horário
        if self.funcionario_id and self.data and self.horario and self.status != 'CANCELADO':
            conflito = (
                Agendamento.objects.filter(
                    funcionario=self.funcionario,
                    data=self.data,
                    horario=self.horario,
                )
                .exclude(status='CANCELADO')
                .exclude(pk=self.pk)
                .exists()
            )
            if conflito:
                raise ValidationError({
                    'horario': 'Este funcionário já possui um agendamento ativo nesta data e horário.'
                })

    def __str__(self):
        return f'{self.data.strftime("%d/%m/%Y")} às {self.horario} - {self.usuario.nome_completo}'