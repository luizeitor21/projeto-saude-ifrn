import os
from .base import *  # noqa: F401, F403

DEBUG = False

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv('ALLOWED_HOSTS', 'localhost,127.0.0.1').split(',')
    if host.strip()
]

# Configurações básicas de segurança para ambiente de produção
CSRF_COOKIE_SECURE = True
SESSION_COOKIE_SECURE = True