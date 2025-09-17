# [FUNÇÃO] Resolve coordenadas consultando o SQLite e calcula Haversine (km).
import math
from sqlalchemy.orm import Session
from .db import engine
from .models import Coord

def resolve_coords(addr: dict) -> tuple[float, float] | None:
    # [FUNÇÃO] Busca por localidade/UF (case-insensitive na localidade)
    localidade = (addr.get("localidade") or "").strip()
    uf = (addr.get("uf") or "").strip().upper()
    if not localidade or not uf:
        return None
    with Session(engine) as s:
        row = s.query(Coord).filter(
            Coord.localidade.ilike(localidade),
            Coord.uf == uf
        ).first()
        return (row.lat, row.lon) if row else None

def haversine_km(a: tuple[float, float], b: tuple[float, float]) -> float:
    # [FUNÇÃO] Distância esférica padrão (raio médio da Terra = 6371 km)
    R = 6371.0
    lat1, lon1 = map(math.radians, a)
    lat2, lon2 = map(math.radians, b)
    dlat, dlon = lat2 - lat1, lon2 - lon1
    h = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return 2 * R * math.asin(math.sqrt(h))
