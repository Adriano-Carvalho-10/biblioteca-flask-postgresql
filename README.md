# 📚 Sistema de Gerenciamento de Biblioteca
 
Projeto final da disciplina de Banco de Dados — CRUD completo com Flask, SQLAlchemy
e PostgreSQL (Neon), front-end em HTML/CSS/JS e deploy no Render.
 
🔗 **Aplicação em produção:** https://biblioteca-flask-postgresql.onrender.com
🔗 **Repositório:** https://github.com/Adriano-Carvalho-10/biblioteca-flask-postgresql
 
> ⚠️ O plano gratuito do Render "dorme" após inatividade — o primeiro acesso pode
> demorar até 50 segundos para carregar.
 
## Tema
 
Cadastro de **Livros** organizados por **Categorias**, com relacionamento 1:N
(uma categoria possui vários livros).
 
## Tecnologias
 
- Python 3 / Flask
- Flask-SQLAlchemy (ORM)
- PostgreSQL (Neon)
- HTML + CSS + JavaScript
- Deploy: Render
## Estrutura do projeto
 
```
biblioteca_flask/
├── app.py                  # Rotas e controlador principal (CRUD)
├── config.py               # Configuração de conexão com o banco
├── models.py                # Tabelas Categoria e Livro (SQLAlchemy)
├── requirements.txt         # Dependências
├── Procfile                 # Comando de start para o Render
├── .env.example              # Modelo de variáveis de ambiente
├── .gitignore
├── static/
│   ├── css/style.css
│   └── js/script.js
└── templates/
    ├── base.html
    ├── index.html           # Lista de livros
    ├── novo_livro.html      # Criar livro
    ├── editar_livro.html    # Editar livro
    ├── categorias.html      # Lista de categorias
    └── nova_categoria.html  # Criar categoria
```
 
## Passo a passo — rodando localmente
 
### 1. Clonar e entrar na pasta
```bash
git clone https://github.com/SEU_USUARIO/biblioteca_flask.git
cd biblioteca_flask
```
 
### 2. Criar e ativar o ambiente virtual
```bash
python -m venv venv
 
# Windows (PowerShell)
.\venv\Scripts\activate
 
# Caso dê erro de permissão no PowerShell, execute uma vez como administrador:
# Set-ExecutionPolicy Unrestricted -Scope CurrentUser
 
# Linux/Mac
source venv/bin/activate
```
 
### 3. Instalar as dependências
```bash
pip install -r requirements.txt
```
 
### 4. Configurar o banco Neon
1. Crie uma conta gratuita em https://neon.tech
2. Crie um novo projeto/banco de dados
3. Copie a "Connection string" (formato `postgresql://...`)
4. Crie um arquivo `.env` na raiz do projeto (baseado em `.env.example`):
```
DATABASE_URL=postgresql://usuario:senha@host-neon/banco?sslmode=require
SECRET_KEY=alguma-chave-aleatoria
```
> ⚠️ O `.env` nunca deve ser enviado ao GitHub (já está no `.gitignore`).
 
### 5. Executar a aplicação
```bash
python app.py
```
Acesse: http://127.0.0.1:5000
 
As tabelas são criadas automaticamente no primeiro acesso (`db.create_all()`).
Cadastre primeiro uma **categoria**, depois os **livros**.
 
## Subindo no GitHub
 
```bash
git init
git add .
git commit -m "Projeto Biblioteca - Flask + Neon"
git branch -M main
git remote add origin https://github.com/SEU_USUARIO/biblioteca_flask.git
git push -u origin main
```
 
Confirme que **`venv/`** e **`.env`** NÃO aparecem no repositório (eles estão no `.gitignore`).
 
## Deploy no Render
 
1. Acesse https://render.com e crie uma conta
2. Clique em **New + → Web Service**
3. Conecte seu repositório do GitHub
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
5. Em **Environment Variables**, adicione:
   - `DATABASE_URL` → a connection string do Neon
   - `SECRET_KEY` → uma chave qualquer
6. Clique em **Create Web Service** e aguarde o deploy
7. Acesse a URL gerada pelo Render (ex: `https://biblioteca-flask.onrender.com`)
## Funcionalidades (CRUD)
 
| Ação | Rota | Método |
|---|---|---|
| Listar livros | `/` | GET |
| Criar livro | `/novo-livro` | GET/POST |
| Editar livro | `/editar-livro/<id>` | GET/POST |
| Excluir livro | `/excluir-livro/<id>` | GET |
| Listar categorias | `/categorias` | GET |
| Criar categoria | `/nova-categoria` | GET/POST |
| Excluir categoria | `/excluir-categoria/<id>` | GET |
 
## Autores
 
-Adriano Carvalho
-Eduardo Alves 
-José Carlos
 - PIT (Piauí Instituto de Tecnologia)
