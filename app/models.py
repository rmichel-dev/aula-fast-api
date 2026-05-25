# Importa os tipos de colunas e a chave estrangeira do SQLAlchemy.
from sqlalchemy import Column, ForeignKey, Integer, String, Text

# Importa a Base criada no arquivo database.py.
# Todos os modelos precisam herdar dessa Base.
from .database import Base


# Modelo que representa a tabela users no banco de dados.
class User(Base):
    # Nome da tabela no banco.
    __tablename__ = "users"

    # Coluna id: numero inteiro, chave primaria e com indice.
    id = Column(Integer, primary_key=True, index=True)

    # Coluna name: texto obrigatorio.
    name = Column(String, nullable=False)

    # Coluna email: texto obrigatorio e unico.
    email = Column(String, unique=True, nullable=False)


# Modelo que representa a tabela autores no banco de dados.
class Autor(Base):
    # Nome da tabela no banco.
    __tablename__ = "autores"

    # Coluna id: numero inteiro, chave primaria e com indice.
    id = Column(Integer, primary_key=True, index=True)

    # Coluna nome: texto obrigatorio.
    nome = Column(String, nullable=False)

    # Coluna biografia: texto longo.
    biografia = Column(Text)


# Modelo que representa a tabela livros no banco de dados.
class Livro(Base):
    # Nome da tabela no banco.
    __tablename__ = "livros"

    # Coluna id: numero inteiro, chave primaria e com indice.
    id = Column(Integer, primary_key=True, index=True)

    # Coluna titulo: texto obrigatorio.
    titulo = Column(String, nullable=False)

    # Coluna ano: numero inteiro para guardar o ano do livro.
    ano = Column(Integer)

    # Coluna autor_id: guarda o id do autor relacionado ao livro.
    # ForeignKey("autores.id") cria a chave estrangeira para a tabela autores.
    autor_id = Column(Integer, ForeignKey("autores.id"), nullable=False)
