from pydantic import BaseModel, Field

class ProdutoC(BaseModel):
    nome:str = Field(min_length=1, max_length=50)
    preço:int = Field(gt=1)
    descrição:str | None = None
    em_estoque:bool = True | False

