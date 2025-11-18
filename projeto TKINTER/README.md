# Loja - Projeto Django Master-Detail

Aplicação web desenvolvida em Django implementando o padrão Master-Detail para gerenciamento de produtos.

## 🚀 Tecnologias

- Python
- Django 5.2.8
- Bootstrap 5
- SQLite

## 📋 Funcionalidades

- Listagem de produtos por categoria (Tecnologia e Vestuário)
- Página de detalhes de cada produto
- Painel administrativo para gerenciar produtos
- Upload de imagens
- Layout responsivo

## 🔧 Instalação

1. Clone o repositório
```bash
git clone <seu-repositorio>
cd loja
```

2. Instale as dependências
```bash
pip install django pillow
```

3. Execute as migrações
```bash
python manage.py makemigrations
python manage.py migrate
```

4. Crie um superusuário
```bash
python manage.py createsuperuser
```

5. Inicie o servidor
```bash
python manage.py runserver
```

6. Acesse no navegador
- Admin: http://127.0.0.1:8000/admin/
- Tecnologia: http://127.0.0.1:8000/tecnologia/
- Vestuário: http://127.0.0.1:8000/vestuario/

## 📁 Estrutura

```
loja/
├── app/                    # Aplicação principal
│   ├── migrations/
│   ├── templates/
│   │   └── app/
│   ├── models.py          # Modelo Produto
│   ├── views.py           # Views da aplicação
│   ├── urls.py            # URLs da aplicação
│   └── admin.py           # Configuração do admin
├── loja/                  # Configurações do projeto
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── manage.py

```

## 👤 Autor

Desenvolvido como projeto acadêmico.
