# Importa a classe principal do FastAPI.
from fastapi import FastAPI

# Importa o tipo Session para usar nas conexoes com o banco.
from sqlalchemy.orm import Session

# Importa a engine e a fabrica de sessoes do banco.
from .database import engine, SessionLocal

# Importa os modelos usados pela aplicacao.
from .models import Autor, Base, User

# Cria a aplicacao FastAPI.
app = FastAPI()

# Cria as tabelas no banco de dados, caso elas ainda nao existam.
Base.metadata.create_all(bind=engine)


# Rota inicial da API.
@app.get("/")
async def root():
    # Retorna uma mensagem simples para testar se a API esta funcionando.
    return {"message": "Hello World"}


# Rota POST para criar um usuario de exemplo.
@app.post("/users")
def create_user():
    # Abre uma sessao com o banco de dados.
    db: Session = SessionLocal()

    # Cria um objeto User com nome e email fixos.
    user = User(name="Rodrigo", email="rodrigo1@email.com")

    # Adiciona o usuario na sessao.
    db.add(user)

    # Salva a alteracao no banco.
    db.commit()

    # Atualiza o objeto com os dados gerados pelo banco, como o id.
    db.refresh(user)

    # Retorna os dados do usuario criado.
    return {"id": user.id, "name": user.name, "email": user.email}


# Rota GET para listar todos os usuarios.
@app.get("/users")
def list_users():
    # Abre uma sessao com o banco de dados.
    db: Session = SessionLocal()

    # Busca todos os usuarios cadastrados.
    users = db.query(User).all()

    # Retorna a lista de usuarios.
    return users


@app.get("/autores")
def list_autores():
    # Abre uma sessao com o banco de dados.
    db: Session = SessionLocal()

    # Busca todos os autores cadastrados.
    autores = db.query(Autor).all()

    # Retorna a lista de autores.
    return autores


# Rota POST para criar um novo autor.
@app.post("/autores")
def create_autor(nome: str, biografia: str = ""):
    # Abre uma sessao com o banco de dados.
    db: Session = SessionLocal()

    # Cria um objeto Autor com os dados recebidos pela rota.
    novo_autor = Autor(nome=nome, biografia=biografia)

    # Adiciona o novo autor na sessao.
    db.add(novo_autor)

    # Salva a alteracao no banco.
    db.commit()

    # Atualiza o objeto com os dados gerados pelo banco, como o id.
    db.refresh(novo_autor)

    # Monta a resposta que sera enviada para quem chamou a API.
    resposta = {"id": novo_autor.id, "nome": novo_autor.nome}

    # Fecha a sessao com o banco.
    db.close()

    # Retorna os dados do autor criado.
    return resposta
