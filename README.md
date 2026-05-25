# Aula FastAPI com SQLite

Projeto simples usando FastAPI, SQLAlchemy e banco de dados SQLite.

## 1. Criar o ambiente virtual

No terminal, dentro da pasta do projeto, execute:

```powershell
python -m venv venv
```

Esse comando cria a pasta `venv`, que guarda as bibliotecas do projeto.

## 2. Ativar o ambiente virtual

No PowerShell, execute:

```powershell
.\venv\Scripts\Activate.ps1
```

Se funcionar, o terminal vai mostrar algo parecido com:

```powershell
(venv) PS C:\Users\rodri\projetos\Senac2026_2\aula-fast-api>
```

## 3. Instalar as bibliotecas

Com o ambiente virtual ativado, instale as dependencias:

```powershell
pip install fastapi uvicorn sqlalchemy
```

Bibliotecas usadas:

- `fastapi`: cria a API.
- `uvicorn`: roda o servidor.
- `sqlalchemy`: conversa com o banco de dados.

## 4. Estrutura do projeto

```text
aula-fast-api/
  app/
    database.py
    main.py
    models.py
  database.db
  README.md
  venv/
```

Arquivos principais:

- `app/database.py`: configura a conexao com o banco SQLite.
- `app/models.py`: define as tabelas do banco.
- `app/main.py`: cria a API e as rotas.
- `database.db`: arquivo do banco SQLite.

## 5. Modelos criados

O projeto possui os modelos:

```text
Autor
- id
- nome
- biografia
```

```text
Livro
- id
- titulo
- ano
- autor_id
```

O campo `autor_id` e uma chave estrangeira que liga um livro a um autor.

## 6. Rodar o servidor

Com o ambiente virtual ativado, execute:

```powershell
uvicorn app.main:app --reload
```

O servidor ficara disponivel em:

```text
http://127.0.0.1:8000
```

## 7. Abrir a documentacao da API

Depois de rodar o servidor, acesse no navegador:

```text
http://127.0.0.1:8000/docs
```

Essa pagina abre o Swagger, onde e possivel testar as rotas.

## 8. Testar as rotas

Rota inicial:

```text
GET /
```

Retorno esperado:

```json
{
  "message": "Hello World"
}
```

Criar um autor:

```text
POST /autores?nome=Machado de Assis&biografia=Escritor brasileiro
```

Retorno esperado:

```json
{
  "id": 1,
  "nome": "Machado de Assis"
}
```

Criar usuario de exemplo:

```text
POST /users
```

Listar usuarios:

```text
GET /users
```

## 9. Parar o servidor

No terminal onde o servidor esta rodando, aperte:

```text
Ctrl + C
```
