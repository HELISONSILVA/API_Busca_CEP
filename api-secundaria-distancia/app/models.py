# [FUNÇÃO] Modelo ORM da tabela coords (localidade/UF -> lat/lon, com unique).
from sqlalchemy import Column, Integer, String, Float, DateTime, func, UniqueConstraint
from .db import Base

class Coord(Base):
    __tablename__ = "coords"
    id = Column(Integer, primary_key=True, index=True)
    localidade = Column(String, index=True, nullable=False)
    uf = Column(String(2), index=True, nullable=False)
    lat = Column(Float, nullable=False)
    lon = Column(Float, nullable=False)
    created_at = Column(DateTime, server_default=func.now())
    __table_args__ = (UniqueConstraint("localidade", "uf", name="ux_localidade_uf"),)
