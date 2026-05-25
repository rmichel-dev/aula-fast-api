# Importa a funcao que cria a conexao com o banco de dados.
from sqlalchemy import create_engine

# Importa ferramentas do SQLAlchemy para criar sessoes e modelos.
from sqlalchemy.orm import sessionmaker, declarative_base

# Define o caminho do banco SQLite.
# O arquivo database.db sera criado na raiz do projeto.
DATABASE_URL = "sqlite:///./database.db"

# Cria a engine, que e a conexao principal com o banco.
# O check_same_thread=False e necessario para usar SQLite com FastAPI.
engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

# Cria uma fabrica de sessoes.
# Cada sessao sera usada para conversar com o banco de dados.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base sera usada como classe mae dos modelos do banco.
Base = declarative_base()
