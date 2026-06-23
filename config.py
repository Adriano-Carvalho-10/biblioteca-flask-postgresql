import os
from dotenv import load_dotenv

load_dotenv()  # lê o arquivo .env na sua máquina (no Render, usa as variáveis de ambiente do painel)


class Config:
    # Pega a URL do banco Neon a partir da variável de ambiente DATABASE_URL
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = os.environ.get("SECRET_KEY", "chave-de-desenvolvimento-troque-em-producao")
