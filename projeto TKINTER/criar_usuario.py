import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'loja.settings')
django.setup()

from django.contrib.auth.models import User

User.objects.filter(username='admin').delete()
User.objects.create_superuser('admin', 'admin@test.com', 'senha123')
print('Usuário criado com sucesso!')
print('Username: admin')
print('Password: senha123')
