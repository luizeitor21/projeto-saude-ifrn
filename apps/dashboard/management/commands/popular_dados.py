from datetime import timedelta

from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.agendamentos.models import Agendamento
from apps.dashboard.models import Campus
from apps.funcionarios.models import Funcionario
from apps.usuarios.models import Usuario


class Command(BaseCommand):
    help = 'Popula o banco de dados com campi do IFRN, funcionários, usuários e agendamentos de exemplo.'

    def handle(self, *args, **options):
        self.stdout.write('Iniciando o cadastro de dados de demonstração do IFRN...')

        # 1. Campi do IFRN com coordenadas geográficas reais (RN)
        dados_campi = [
            {
                'nome': 'IFRN - Campus Natal-Central',
                'cidade': 'Natal',
                'endereco': 'Av. Senador Salgado Filho, 1559 - Tirol',
                'latitude': -5.8117,
                'longitude': -35.2054,
            },
            {
                'nome': 'IFRN - Campus Parnamirim',
                'cidade': 'Parnamirim',
                'endereco': 'Rua Antônia de Lima Paiva, 155 - Nova Esperança',
                'latitude': -5.9255,
                'longitude': -35.2719,
            },
            {
                'nome': 'IFRN - Campus Canguaretama',
                'cidade': 'Canguaretama',
                'endereco': 'BR-101, Km 160 - Areia Branca',
                'latitude': -6.3578,
                'longitude': -35.1469,
            },
            {
                'nome': 'IFRN - Campus Mossoró',
                'cidade': 'Mossoró',
                'endereco': 'Rua Raimundo Firmino de Oliveira, 400 - Conj. Ulrick Graff',
                'latitude': -5.2147,
                'longitude': -37.3194,
            },
        ]

        campi = {}
        for item in dados_campi:
            campus, _ = Campus.objects.get_or_create(
                nome=item['nome'],
                defaults=item,
            )
            campi[item['nome']] = campus

        # 2. Funcionários do Setor de Saúde
        dados_funcionarios = [
            {
                'nome_completo': 'Dra. Mariana Costa Lima',
                'matricula': '1984521',
                'email': 'mariana.lima@ifrn.edu.br',
                'telefone': '(84) 99911-2233',
                'cargo': 'MEDICO',
                'especialidade': 'Clínica Geral',
                'campus': campi['IFRN - Campus Natal-Central'],
            },
            {
                'nome_completo': 'Enf. Carlos Eduardo Medeiros',
                'matricula': '2045890',
                'email': 'carlos.medeiros@ifrn.edu.br',
                'telefone': '(84) 99922-3344',
                'cargo': 'ENFERMEIRO',
                'especialidade': 'Atenção Primária e Triagem',
                'campus': campi['IFRN - Campus Natal-Central'],
            },
            {
                'nome_completo': 'Dra. Fernanda Alves Nobre',
                'matricula': '2156743',
                'email': 'fernanda.nobre@ifrn.edu.br',
                'telefone': '(84) 99933-4455',
                'cargo': 'DENTISTA',
                'especialidade': 'Odontologia Preventiva',
                'campus': campi['IFRN - Campus Parnamirim'],
            },
            {
                'nome_completo': 'Psi. Rodrigo Tavares Dantas',
                'matricula': '2298410',
                'email': 'rodrigo.dantas@ifrn.edu.br',
                'telefone': '(84) 99944-5566',
                'cargo': 'PSICOLOGO',
                'especialidade': 'Psicologia Escolar e Acolhimento',
                'campus': campi['IFRN - Campus Canguaretama'],
            },
        ]

        funcionarios = []
        for item in dados_funcionarios:
            func, _ = Funcionario.objects.get_or_create(
                matricula=item['matricula'],
                defaults=item,
            )
            funcionarios.append(func)

        # 3. Usuários (Discentes e Servidores)
        dados_usuarios = [
            {
                'nome_completo': 'Lucas Gabriel Ferreira',
                'matricula': '20241014040012',
                'email': 'lucas.ferreira@escolar.ifrn.edu.br',
                'telefone': '(84) 98811-1001',
                'campus': campi['IFRN - Campus Natal-Central'],
            },
            {
                'nome_completo': 'Ana Beatriz Oliveira Santos',
                'matricula': '20241014040025',
                'email': 'ana.santos@escolar.ifrn.edu.br',
                'telefone': '(84) 98822-2002',
                'campus': campi['IFRN - Campus Natal-Central'],
            },
            {
                'nome_completo': 'Pedro Henrique Souza',
                'matricula': '20241024040038',
                'email': 'pedro.souza@escolar.ifrn.edu.br',
                'telefone': '(84) 98833-3003',
                'campus': campi['IFRN - Campus Parnamirim'],
            },
            {
                'nome_completo': 'Camila Vitória Nascimento',
                'matricula': '20241034040041',
                'email': 'camila.nascimento@escolar.ifrn.edu.br',
                'telefone': '(84) 98844-4004',
                'campus': campi['IFRN - Campus Canguaretama'],
            },
            {
                'nome_completo': 'João Victor Azevedo',
                'matricula': '20241044040059',
                'email': 'joao.azevedo@escolar.ifrn.edu.br',
                'telefone': '(84) 98855-5005',
                'campus': campi['IFRN - Campus Mossoró'],
            },
        ]

        usuarios = []
        for item in dados_usuarios:
            usu, _ = Usuario.objects.get_or_create(
                matricula=item['matricula'],
                defaults=item,
            )
            usuarios.append(usu)

        # 4. Agendamentos a partir da data atual (garantindo datas válidas)
        hoje = timezone.localdate()
        dados_agendamentos = [
            (usuarios[0], funcionarios[0], hoje + timedelta(days=1), '08:00', 'Consulta médica de rotina e avaliação clínica.', 'CONFIRMADO'),
            (usuarios[1], funcionarios[0], hoje + timedelta(days=1), '09:00', 'Acompanhamento de exames laboratoriais.', 'CONFIRMADO'),
            (usuarios[2], funcionarios[1], hoje + timedelta(days=1), '10:00', 'Aferição de pressão arterial e triagem de enfermagem.', 'AGENDADO'),
            (usuarios[3], funcionarios[2], hoje + timedelta(days=2), '14:00', 'Avaliação odontológica preventiva.', 'CONFIRMADO'),
            (usuarios[4], funcionarios[3], hoje + timedelta(days=2), '15:00', 'Sessão de acolhimento psicológico estudantil.', 'CONFIRMADO'),
            (usuarios[0], funcionarios[1], hoje + timedelta(days=3), '11:00', 'Atualização do cartão vacinal institucional.', 'AGENDADO'),
        ]

        criados = 0
        for usuario, funcionario, data_atend, horario, descricao, status in dados_agendamentos:
            _, criado = Agendamento.objects.get_or_create(
                funcionario=funcionario,
                data=data_atend,
                horario=horario,
                defaults={
                    'usuario': usuario,
                    'descricao': descricao,
                    'status': status,
                },
            )
            if criado:
                criados += 1

        self.stdout.write(
            self.style.SUCCESS(
                f'Dados populados com sucesso! '
                f'({Campus.objects.count()} campi, '
                f'{Funcionario.objects.count()} funcionários, '
                f'{Usuario.objects.count()} usuários, '
                f'{Agendamento.objects.count()} agendamentos — {criados} novos).'
            )
        )