import os
import sys
import django

# Configurar Django
sys.path.insert(0, os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loja.settings')
django.setup()

from django.contrib.auth.models import User

# Deletar usuário admin se existir
User.objects.filter(username='admin').delete()

# Criar novo superusuário
user = User.objects.create_superuser(
    username='admin',
    email='admin@test.com',
    password='123456'
)

print('=' * 50)
print('SUPERUSUÁRIO CRIADO COM SUCESSO!')
print('=' * 50)
print('Username: admin')
print('Password: 123456')
print('=' * 50)
print('Acesse: http://127.0.0.1:8000/admin/')
print('=' * 50)
