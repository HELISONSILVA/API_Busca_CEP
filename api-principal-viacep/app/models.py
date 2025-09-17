# [FUNÇÃO] Define a tabela Endereco para CRUD e upsert vindo do ViaCEP.
from sqlalchemy import Column, Integer, String, DateTime, func
from .db import Base

class Endereco(Base):
    __tablename__ = "enderecos"
    id = Column(Integer, primary_key=True, index=True)
    cep = Column(String, index=True, nullable=False)
    logradouro = Column(String)
    bairro = Column(String)
    localidade = Column(String)
    uf = Column(String(2))
    complemento = Column(String)
    ibge = Column(String)
    gia = Column(String)
    ddd = Column(String)
    siafi = Column(String)
    created_at = Column(DateTime, server_default=func.now())
