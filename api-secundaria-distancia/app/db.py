
### `api-secundaria-distancia/app/db.py`
# [FUNÇÃO] Configura SQLite (cria pasta/arquivo), cria tabelas e faz seed inicial se vazio.
import os
import json
import pathlib
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# [FUNÇÃO] Diretório/arquivo do DB via env (com defaults)
DB_DIR = os.getenv("DB_DIR", "/app/data")
DB_FILE = os.getenv("DB_FILE", "coords.db")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, DB_FILE)

# [FUNÇÃO] URL do SQLite
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

# [FUNÇÃO] Engine/Session/Base
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)
Base = declarative_base()

# [FUNÇÃO] Cria tabelas e popula seed do JSON apenas se a tabela estiver vazia
def init_db_and_seed():
    from .models import Coord
    Base.metadata.create_all(bind=engine)

    from sqlalchemy.orm import Session
    with Session(engine) as s:
        has_any = s.query(Coord).first()
        if not has_any:
            seed_path = pathlib.Path(__file__).with_name("seed_coords.json")
            if seed_path.exists():
                data = json.loads(seed_path.read_text(encoding="utf-8"))
                # data: {"LOCALIDADE-UF": [lat, lon], ...}
                for key, pair in data.items():
                    if not isinstance(pair, (list, tuple)) or len(pair) != 2:
                        continue
                    lat, lon = float(pair[0]), float(pair[1])
                    if "-" in key:
                        localidade, uf = key.rsplit("-", 1)
                        s.add(Coord(localidade=localidade.title(), uf=uf.upper(), lat=lat, lon=lon))
                s.commit()
