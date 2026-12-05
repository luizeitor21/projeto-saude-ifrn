from django.db import models


class Campus(models.Model):
    nome = models.CharField('Nome do Campus', max_length=100, unique=True)
    cidade = models.CharField('Cidade', max_length=100)
    endereco = models.CharField('Endereço', max_length=200, blank=True)
    latitude = models.FloatField(
        'Latitude',
        help_text='Exemplo: -5.8117 (utilize ponto como separador decimal)',
    )
    longitude = models.FloatField(
        'Longitude',
        help_text='Exemplo: -35.2054 (utilize ponto como separador decimal)',
    )

    class Meta:
        verbose_name = 'Campus'
        verbose_name_plural = 'Campi'
        ordering = ['nome']

    def __str__(self):
        return self.nome