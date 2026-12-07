from pydantic import BaseModel, EmailStr, Field

class Usuario(BaseModel):
    nome:str
    email:EmailStr
    idade:int = Field(gt=0)

class UsuarioResponse(BaseModel):
    id:int
    nome:str
    email:EmailStr
    idade:int