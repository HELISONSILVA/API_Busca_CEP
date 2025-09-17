
---

# API Secundária — Distância entre Cidades (passo a passo)

Este serviço recebe **dois endereços** (da API Principal) e devolve a **distância em quilômetros**.  
Ele usa um **banco SQLite** com coordenadas (lat/lon) de cidades e calcula a distância com a fórmula **Haversine**.

> A base é “semeada” automaticamente na primeira execução com algumas capitais.
> Se precisar de outras cidades, você pode inserir depois (explico abaixo).

---

## 1) O que você precisa saber (bem rápido)
- **FastAPI**: framework para API.
- **SQLite**: banco em arquivo (fica em `./data/coords.db`).
- **Seed**: arquivo `seed_coords.json` com algumas cidades iniciais.
- **Haversine**: fórmula para calcular distância “em linha reta” entre coordenadas.

A API já cria o banco e **carrega o seed** na primeira vez que roda.

---

## 2) Como rodar com Docker (recomendado)

> Se você já subiu pelo `docker-compose.yml` da raiz, ela deve estar no ar.

1. Na **raiz do projeto**:
   ```bash
   docker compose up --build

Acesse:
http://localhost:8001/docs
 (Swagger)