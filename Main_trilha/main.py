from fastapi import FastAPI
from model import Usuario, UsuarioResponse
from database import Banco_De_Dados
app = FastAPI()

@app.get("/")
def helloworld():
    return {"Mensagem": "Olá mundo"}

@app.get("/saudação/{nome}")
def nomes(nome):
    return {"Mensagem": f"Olá {nome}"}

@app.get("/soma")
def soma(a:int, b:int):
    return {"Soma Resultado": f"{a+b}"}

@app.post("/usuario")
def Criar_Usuario(usuario:Usuario):
    return {"Usuario Criado": f"{usuario}"}

@app.post("/usuarios", response_model=UsuarioResponse)
def Criar_Usuarios(usuario:Usuario):
    novo_usuario = UsuarioResponse(
        id = len(Banco_De_Dados),
        nome = usuario.nome,
        email = usuario.email,
        idade = usuario.idade
    )
    Banco_De_Dados.append(novo_usuario)
    return {**novo_usuario.model_dump()}

@app.get("/usuarios/listar_todos")
def Listar_todos():
    return Banco_De_Dados

@app.get("/usuarios/buscar/{id}")
def Buscar(id:int):
    for usuario in Banco_De_Dados:
        if id == usuario.id:
            return usuario
    return {"mensagem": usuario}

@app.put("/usuarios/atualizar/{id}")
def Atualizar(id:int):
    
    return