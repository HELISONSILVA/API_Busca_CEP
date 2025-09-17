# [FUNÇÃO] Esquemas Pydantic para entrada/saída das rotas da Principal.
from pydantic import BaseModel, Field

class EnderecoIn(BaseModel):
    # [FUNÇÃO] Campos básicos (CEP pode ser validado por regex/cliente)
    cep: str | None = Field(default=None, description="CEP (8 dígitos, opcional no update)")
    logradouro: str | None = None
    bairro: str | None = None
    localidade: str | None = None
    uf: str | None = None
    complemento: str | None = None

class EnderecoOut(EnderecoIn):
    # [FUNÇÃO] Saída inclui ID e metadados retornados pelo ViaCEP
    id: int
    ibge: str | None = None
    gia: str | None = None
    ddd: str | None = None
    siafi: str | None = None
