from datetime import timedelta

from django.db.models import Count
from django.utils import timezone
from drf_spectacular.utils import extend_schema
from rest_framework import generics, status, viewsets
from rest_framework.authtoken.models import Token
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.decorators import action, api_view, permission_classes
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response

from apps.agendamentos.models import Agendamento
from apps.dashboard.models import Campus
from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario

from .serializers import (
    AgendamentoSerializer,
    CampusSerializer,
    FuncionarioSerializer,
    RegistroContaSerializer,
    UsuarioSerializer,
)


def _calcular_disponibilidade_proximos_dias(dias=7):
    """Calcula a capacidade total, horários ocupados e horários livres para os próximos N dias."""
    hoje = timezone.localdate()
    total_funcionarios = Funcionario.objects.count()
    slots_por_funcionario = len(Agendamento.HORARIOS_ATENDIMENTO)
    capacidade_diaria = total_funcionarios * slots_por_funcionario

    resultado = []
    for i in range(dias):
        data_atual = hoje + timedelta(days=i)
        ocupados = (
            Agendamento.objects.filter(data=data_atual)
            .exclude(status='CANCELADO')
            .count()
        )
        livres = max(capacidade_diaria - ocupados, 0)
        resultado.append({
            'data': data_atual.isoformat(),
            'data_formatada': data_atual.strftime('%d/%m/%Y'),
            'capacidade_total': capacidade_diaria,
            'horarios_ocupados': ocupados,
            'horarios_disponiveis': livres,
        })

    return resultado


# ==============================================================================
# AUTENTICAÇÃO E CADASTRO DE CONTAS (MOBILE / IOT)
# ==============================================================================

class CustomAuthTokenView(ObtainAuthToken):
    """Gera ou recupera o Token de autenticação a partir de usuário e senha."""

    @extend_schema(tags=['Autenticação'], summary='Obter Token de Acesso (Login API)')
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, _ = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'user_id': user.pk,
            'username': user.username,
            'email': user.email,
        })


@extend_schema(tags=['Autenticação'], summary='Cadastrar nova conta de acesso e gerar Token')
class RegistrarContaAPIView(generics.CreateAPIView):
    """Permite cadastrar um novo usuário de sistema e retorna imediatamente seu Token."""
    serializer_class = RegistroContaSerializer
    permission_classes = [AllowAny]


# ==============================================================================
# VIEWSETS DE CRUD COMPLETO (GET, POST, PUT, PATCH, DELETE)
# ==============================================================================

@extend_schema(tags=['Campi (SIG)'])
class CampusViewSet(viewsets.ModelViewSet):
    """CRUD completo dos Campi do IFRN e suas coordenadas geográficas."""
    queryset = Campus.objects.all().order_by('nome')
    serializer_class = CampusSerializer
    permission_classes = [IsAuthenticated]


@extend_schema(tags=['Funcionários'])
class FuncionarioViewSet(viewsets.ModelViewSet):
    """CRUD completo dos profissionais do Setor de Saúde."""
    queryset = Funcionario.objects.select_related('campus').all().order_by('nome_completo')
    serializer_class = FuncionarioSerializer
    permission_classes = [IsAuthenticated]


@extend_schema(tags=['Usuários'])
class UsuarioViewSet(viewsets.ModelViewSet):
    """CRUD completo dos usuários (discentes e servidores) atendidos."""
    queryset = Usuario.objects.select_related('campus').all().order_by('nome_completo')
    serializer_class = UsuarioSerializer
    permission_classes = [IsAuthenticated]


@extend_schema(tags=['Agendamentos'])
class AgendamentoViewSet(viewsets.ModelViewSet):
    """CRUD completo de agendamentos, com validação de choque de horário e ação de cancelamento."""
    queryset = Agendamento.objects.select_related('usuario', 'funcionario').all().order_by('-data', 'horario')
    serializer_class = AgendamentoSerializer
    permission_classes = [IsAuthenticated]

    @extend_schema(
        summary='Cancelar um agendamento ativo',
        request=None,
        responses={200: AgendamentoSerializer},
    )
    @action(detail=True, methods=['post'])
    def cancelar(self, request, pk=None):
        agendamento = self.get_object()
        if agendamento.status == 'CANCELADO':
            return Response(
                {'detalhe': 'Este agendamento já está cancelado.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        agendamento.status = 'CANCELADO'
        agendamento.save(update_fields=['status'])
        serializer = self.get_serializer(agendamento)
        return Response(serializer.data)


# ==============================================================================
# ENDPOINTS ANALÍTICOS DO SAD
# ==============================================================================

@extend_schema(tags=['Indicadores SAD'], summary='Listar dias ordenados por horários livres (7 dias)')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dias_disponiveis(request):
    disponibilidade = _calcular_disponibilidade_proximos_dias(dias=7)
    ordenados = sorted(
        disponibilidade,
        key=lambda item: (-item['horarios_disponiveis'], item['data']),
    )
    return Response({
        'periodo_dias': 7,
        'dias': ordenados,
    })


@extend_schema(tags=['Indicadores SAD'], summary='Listar dias com maior demanda de agendamentos')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def dias_agendados(request):
    agrupamento = (
        Agendamento.objects.exclude(status='CANCELADO')
        .values('data')
        .annotate(total_agendamentos=Count('id'))
        .order_by('-total_agendamentos', 'data')
    )
    lista_dias = [
        {
            'data': item['data'].isoformat(),
            'data_formatada': item['data'].strftime('%d/%m/%Y'),
            'total_agendamentos': item['total_agendamentos'],
        }
        for item in agrupamento
    ]
    return Response({
        'total_dias_com_agendamento': len(lista_dias),
        'dias': lista_dias,
    })


@extend_schema(tags=['Indicadores SAD'], summary='Obter totais gerais do sistema')
@api_view(['GET'])
@permission_classes([IsAuthenticated])
def resumo_sistema(request):
    disponibilidade = _calcular_disponibilidade_proximos_dias(dias=7)
    total_horarios_disponiveis = sum(
        item['horarios_disponiveis'] for item in disponibilidade
    )
    return Response({
        'total_funcionarios': Funcionario.objects.count(),
        'total_usuarios': Usuario.objects.count(),
        'total_agendamentos': Agendamento.objects.count(),
        'total_agendamentos_confirmados': Agendamento.objects.filter(status='CONFIRMADO').count(),
        'total_horarios_disponiveis': total_horarios_disponiveis,
    })