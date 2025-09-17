
### `api-principal-viacep/app/db.py`
# [FUNÇÃO] Configura SQLite (cria pasta/arquivo) e expõe init_db() para criar tabelas.
import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# [FUNÇÃO] Diretório/arquivo do DB via env (com defaults seguros)
DB_DIR = os.getenv("DB_DIR", "/app/data")
DB_FILE = os.getenv("DB_FILE", "data.db")
os.makedirs(DB_DIR, exist_ok=True)
DB_PATH = os.path.join(DB_DIR, DB_FILE)

# [FUNÇÃO] URL do SQLite (ex.: sqlite:////app/data/data.db)
SQLALCHEMY_DATABASE_URL = f"sqlite:///{DB_PATH}"

# [FUNÇÃO] Engine e Session para SQLAlchemy (thread check desativado para SQLite)
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False)

# [FUNÇÃO] Base declarativa para modelos ORM
Base = declarative_base()

# [FUNÇÃO] Cria as tabelas se não existirem (chamado no startup)
def init_db():
    from . import models  # garante que os modelos estão importados
    Base.metadata.create_all(bind=engine)
