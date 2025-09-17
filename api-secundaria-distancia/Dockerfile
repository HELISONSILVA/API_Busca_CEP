# [FUNÇÃO] Empacota a API Secundária (FastAPI + SQLite + Haversine).
FROM python:3.12-slim

# [FUNÇÃO] Diretório/flags
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# [FUNÇÃO] Instala dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# [FUNÇÃO] Copia o código (inclui seed_coords.json)
COPY app ./app

# [FUNÇÃO] Garante a pasta de dados do SQLite
RUN mkdir -p /app/data

# [FUNÇÃO] Expõe e inicia o servidor
EXPOSE 8001
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
