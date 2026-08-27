# Projeto Aluno

Visualizando README.md
Projeto Aluno --- Django
Projeto desenvolvido com Python 3.13, Django 6.1 e SQLite.

A aplicação possui um projeto Django chamado core e um app chamado aluno. O objetivo é cadastrar e listar alunos armazenados em um banco de dados.

Tecnologias
Python 3.13
Django 6.1
SQLite
HTML
Django Templates
Estrutura do projeto
Project-Django/
├── manage.py
├── core/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── aluno/
    ├── admin.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── urls.py
    ├── migrations/
    └── templates/
        └── aluno.html

## Funcionalidades
Cadastro de alunos pelo painel administrativo do Django.
Listagem dos alunos cadastrados.
Modelo Aluno com:
nome
curso
bio (opcional)
Banco de dados SQLite.
Migrações do Django para criação e atualização das tabelas.
Como executar
### 1. Criar e ativar o ambiente virtual
No Windows PowerShell:

python -m venv venv
venv\Scripts\Activate.ps1
### 2. Instalar o Django
pip install django
Se o projeto já possuir um requirements.txt, também é possível instalar as dependências com:

pip install -r requirements.txt
### 3. Executar as migrações
python manage.py makemigrations aluno
python manage.py migrate
### 4. Criar um superusuário
Para acessar o painel administrativo:

python manage.py createsuperuser
### 5. Iniciar o servidor
python manage.py runserver
Depois, acesse:

http://127.0.0.1:8000/aluno/ --- lista os alunos cadastrados.
http://127.0.0.1:8000/admin/ --- painel administrativo do Django.
Modelo Aluno
O modelo possui três campos:

class Aluno(models.Model):
    nome = models.CharField(max_length=100)
    curso = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
A bio é opcional.

Rotas
A aplicação utiliza:

/admin/ --- administração do Django.
/aluno/ --- página que lista os alunos.
Banco de dados
O projeto utiliza SQLite. As alterações no modelo devem ser acompanhadas das migrações:

python manage.py makemigrations
python manage.py migrate
Próximos passos
Algumas evoluções possíveis para o projeto:

Criar uma interface mais completa para os alunos.
Adicionar cadastro e edição de alunos por páginas próprias.
Adicionar validações aos formulários.
Melhorar o layout do template HTML.
Adicionar autenticação e permissões.
Projeto Django core com app aluno.

## Documentação visual
<img width="1365" height="767" alt="Screenshot_3" src="https://github.com/user-attachments/assets/14caaa0a-ca4a-4f9d-9a39-d20071b7567c" />
<img width="1365" height="767" alt="Screenshot_2" src="https://github.com/user-attachments/assets/c7d14669-97d4-43cb-aaea-1546968a52b1" />
<img width="1365" height="767" alt="Screenshot_1" src="https://github.com/user-attachments/assets/6cf46345-45cb-41d8-8568-0b5399c426e2" />
<img width="1365" height="767" alt="Screenshot_4" src="https://github.com/user-attachments/assets/c3ef3594-93bc-4952-94f7-e051b80da48d" />
<img width="1365" height="727" alt="Screenshot_1" src="https://github.com/user-attachments/assets/ac6dab2b-d633-4d56-a6cc-14919263b5f0" />
<img width="1365" height="723" alt="Screenshot_2" src="https://github.com/user-attachments/assets/bc0475d1-711b-4289-8c45-9ce1dc3183c2" />
<img width="1365" height="725" alt="Screenshot_5" src="https://github.com/user-attachments/assets/53b47a59-0530-49bc-85c0-c5aeda8914df" />

