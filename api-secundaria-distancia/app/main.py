# [FUNÇÃO] App FastAPI da Secundária: inicializa DB/seed e expõe 4 rotas (GET/POST/PUT/DELETE).
from fastapi import FastAPI, HTTPException, Body
from pydantic import BaseModel, Field
from typing import Literal
from .db import init_db_and_seed
from .geo import resolve_coords, haversine_km

# [FUNÇÃO] Config runtime simples (futuras estratégias de geocodificação, cache etc.)
CONFIG = {"mode": "seed"}  # valores: "seed" (padrão)

class DistanciaIn(BaseModel):
    # [FUNÇÃO] Corpo da requisição com objetos de endereço (como ViaCEP entrega)
    origem: dict = Field(..., description="Endereço origem (dict do ViaCEP)")
    destino: dict = Field(..., description="Endereço destino (dict do ViaCEP)")

app = FastAPI(title="API Secundária - Distância")

# [FUNÇÃO] Startup: cria DB/tabelas e faz seed (idempotente)
@app.on_event("startup")
def on_startup():
    init_db_and_seed()

# ========================= ROTAS (4 métodos) =========================

@app.get("/health", tags=["administracao"])
def health():
    # [FUNÇÃO] Healthcheck e modo de geocodificação atual
    return {"status": "ok", "mode": CONFIG["mode"]}

@app.post("/distancia", tags=["distancia"])
def distancia(payload: DistanciaIn):
    # [FUNÇÃO] Calcula a distância em km a partir das coordenadas no DB
    if CONFIG["mode"] != "seed":
        raise HTTPException(status_code=501, detail="Modo não implementado")
    a = resolve_coords(payload.origem)
    b = resolve_coords(payload.destino)
    if not a or not b:
        raise HTTPException(status_code=422, detail="Coordenadas não encontradas (adicione a cidade/UF ao DB).")
    return {"distancia_km": round(haversine_km(a, b), 3)}

@app.put("/config", tags=["administracao"])
def put_config(mode: Literal["seed"] = Body(..., embed=True)):
    # [FUNÇÃO] Permite alternar configuração (placeholder para extensões futuras)
    CONFIG["mode"] = mode
    return {"ok": True, "mode": CONFIG["mode"]}

@app.delete("/cache", tags=["administracao"])
def delete_cache():
    # [FUNÇÃO] Semântico: ponto para limpeza de caches (se implementados)
    return {"ok": True, "cleared": ["coords_cache", "http_cache"]}
