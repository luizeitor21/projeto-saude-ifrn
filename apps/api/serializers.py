from django.contrib.auth.models import User
from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from apps.agendamentos.models import Agendamento
from apps.dashboard.models import Campus
from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario


class CampusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Campus
        fields = ['id', 'nome', 'cidade', 'endereco', 'latitude', 'longitude']


class FuncionarioSerializer(serializers.ModelSerializer):
    campus_nome = serializers.CharField(source='campus.nome', read_only=True)
    cargo_display = serializers.CharField(source='get_cargo_display', read_only=True)

    class Meta:
        model = Funcionario
        fields = [
            'id',
            'nome_completo',
            'matricula',
            'email',
            'telefone',
            'cargo',
            'cargo_display',
            'especialidade',
            'campus',
            'campus_nome',
        ]


class UsuarioSerializer(serializers.ModelSerializer):
    campus_nome = serializers.CharField(source='campus.nome', read_only=True)

    class Meta:
        model = Usuario
        fields = [
            'id',
            'nome_completo',
            'matricula',
            'email',
            'telefone',
            'campus',
            'campus_nome',
        ]


class AgendamentoSerializer(serializers.ModelSerializer):
    usuario_nome = serializers.CharField(source='usuario.nome_completo', read_only=True)
    funcionario_nome = serializers.CharField(source='funcionario.nome_completo', read_only=True)
    status_display = serializers.CharField(source='get_status_display', read_only=True)

    class Meta:
        model = Agendamento
        fields = [
            'id',
            'usuario',
            'usuario_nome',
            'funcionario',
            'funcionario_nome',
            'data',
            'horario',
            'descricao',
            'status',
            'status_display',
        ]

    def validate(self, attrs):
        """Aplica as mesmas regras de negócio do Model (data futura e sem choque de horário)."""
        if self.instance:
            instancia = Agendamento(
                pk=self.instance.pk,
                usuario=attrs.get('usuario', self.instance.usuario),
                funcionario=attrs.get('funcionario', self.instance.funcionario),
                data=attrs.get('data', self.instance.data),
                horario=attrs.get('horario', self.instance.horario),
                descricao=attrs.get('descricao', self.instance.descricao),
                status=attrs.get('status', self.instance.status),
            )
        else:
            instancia = Agendamento(**attrs)

        try:
            instancia.clean()
        except DjangoValidationError as exc:
            if hasattr(exc, 'message_dict'):
                raise serializers.ValidationError(exc.message_dict)
            raise serializers.ValidationError(exc.messages)

        return attrs


class RegistroContaSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)
    token = serializers.CharField(read_only=True)

    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password', 'token']

    def create(self, validated_data):
        from rest_framework.authtoken.models import Token

        senha = validated_data.pop('password')
        user = User.objects.create_user(password=senha, **validated_data)
        token_obj, _ = Token.objects.get_or_create(user=user)
        user.token = token_obj.key
        return user