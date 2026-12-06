#!/usr/bin/env bash
# Interrompe o build imediatamente caso algum comando falhe
set -o errexit

# 1. Instalar dependências do projeto
pip install -r requirements.txt

# 2. Coletar arquivos estáticos (CSS, JS, Admin, Swagger) para o WhiteNoise
python manage.py collectstatic --no-input

# 3. Aplicar migrações no banco de dados
python manage.py migrate

# 4. Popular dados iniciais do IFRN (campi, equipe, usuários e agendamentos)
python manage.py popular_dados

# 5. Criar superusuário automaticamente via variáveis de ambiente (se ainda não existir)
python manage.py shell -c "
import os
from django.contrib.auth import get_user_model

User = get_user_model()
username = os.environ.get('DJANGO_SUPERUSER_USERNAME')
email = os.environ.get('DJANGO_SUPERUSER_EMAIL', '')
password = os.environ.get('DJANGO_SUPERUSER_PASSWORD')

if username and password and not User.objects.filter(username=username).exists():
    User.objects.create_superuser(username=username, email=email, password=password)
    print(f'Superusuário {username} criado com sucesso.')
"