# [FUNÇÃO] Cliente da API Secundária, lendo a base URL do ambiente (com fallback).
import os
import httpx

SECUNDARIA_BASE = os.getenv("SECUNDARIA_BASE", "http://api-secundaria:8001")

async def calcular_distancia(end1: dict, end2: dict) -> float:
    # [FUNÇÃO] Envia origem/destino (dicts do ViaCEP) e recebe distância em km
    payload = {"origem": end1, "destino": end2}
    async with httpx.AsyncClient(timeout=15) as client:
        r = await client.post(f"{SECUNDARIA_BASE}/distancia", json=payload)
    r.raise_for_status()
    return float(r.json()["distancia_km"])
