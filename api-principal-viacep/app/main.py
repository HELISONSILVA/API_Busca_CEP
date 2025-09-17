# [FUNÇÃO] App FastAPI da Principal, com startup (cria DB) e rotas (CRUD + ViaCEP + distância).
from fastapi import FastAPI, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from .db import SessionLocal, init_db
from .models import Endereco
from .schemas import EnderecoIn, EnderecoOut
from .services.viacep import via_cep_lookup
from .services.secundaria_client import calcular_distancia

app = FastAPI(title="API Principal - ViaCEP")

# [FUNÇÃO] Cria DB e tabelas no startup (idempotente)
@app.on_event("startup")
def on_startup():
    init_db()

# [FUNÇÃO] Dependência: fornece/fecha a sessão do DB por requisição
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ========================= ROTAS (4+ métodos) =========================

# [FUNÇÃO] GET: Busca CEP no ViaCEP e faz upsert no DB
@app.get("/cep/{cep}", response_model=EnderecoOut, tags=["enderecos"])
async def get_cep(cep: str, db: Session = Depends(get_db)):
    if not cep.isdigit() or len(cep) != 8:
        raise HTTPException(status_code=400, detail="CEP inválido (use 8 dígitos).")
    try:
        data = await via_cep_lookup(cep)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))

    obj = db.query(Endereco).filter(Endereco.cep == cep).first()
    if not obj:
        obj = Endereco(cep=cep)
        db.add(obj)
    # [FUNÇÃO] Atualiza campos existentes do modelo se vierem do ViaCEP
    for k, v in data.items():
        if hasattr(obj, k):
            setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

# [FUNÇÃO] GET: Lista endereços com filtro/paginação (criatividade)
@app.get("/enderecos", response_model=list[EnderecoOut], tags=["enderecos"])
def list_enderecos(q: str | None = None, skip: int = 0, limit: int = 50, db: Session = Depends(get_db)):
    query = db.query(Endereco).order_by(Endereco.created_at.desc())
    if q:
        like = f"%{q}%"
        query = query.filter(
            (Endereco.logradouro.ilike(like)) |
            (Endereco.localidade.ilike(like)) |
            (Endereco.cep.ilike(like))
        )
    return query.offset(skip).limit(min(limit, 200)).all()

# [FUNÇÃO] POST: Cria endereço manualmente
@app.post("/enderecos", response_model=EnderecoOut, status_code=201, tags=["enderecos"])
def create_endereco(payload: EnderecoIn, db: Session = Depends(get_db)):
    obj = Endereco(**payload.dict(exclude_unset=True))
    db.add(obj)
    db.commit()
    db.refresh(obj)
    return obj

# [FUNÇÃO] PUT: Atualiza endereço por ID
@app.put("/enderecos/{id}", response_model=EnderecoOut, tags=["enderecos"])
def update_endereco(id: int, payload: EnderecoIn, db: Session = Depends(get_db)):
    obj = db.get(Endereco, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Não encontrado")
    for k, v in payload.dict(exclude_unset=True).items():
        setattr(obj, k, v)
    db.commit()
    db.refresh(obj)
    return obj

# [FUNÇÃO] DELETE: Remove endereço por ID
@app.delete("/enderecos/{id}", status_code=204, tags=["enderecos"])
def delete_endereco(id: int, db: Session = Depends(get_db)):
    obj = db.get(Endereco, id)
    if not obj:
        raise HTTPException(status_code=404, detail="Não encontrado")
    db.delete(obj)
    db.commit()
    return

# [FUNÇÃO] (EXTRA) GET: Calcula distância (Principal → Secundária) usando CEPs (ViaCEP)
@app.get("/distancia", tags=["distancia"])
async def distancia(origem: str = Query(..., description="CEP origem (8 dígitos)"),
                    destino: str = Query(..., description="CEP destino (8 dígitos)")):
    if not (origem.isdigit() and len(origem) == 8 and destino.isdigit() and len(destino) == 8):
        raise HTTPException(status_code=400, detail="Use CEPs válidos (8 dígitos).")
    end1 = await via_cep_lookup(origem)
    end2 = await via_cep_lookup(destino)
    km = await calcular_distancia(end1, end2)
    return {"origem": origem, "destino": destino, "distancia_km": km}
