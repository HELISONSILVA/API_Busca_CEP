# [FUNÇÃO] Empacota a API Principal (FastAPI + SQLite + ViaCEP + cliente Secundária).
FROM python:3.12-slim

# [FUNÇÃO] Diretório de trabalho e flags Python úteis
WORKDIR /app
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# [FUNÇÃO] Certificados para HTTPS (ViaCEP)
RUN apt-get update && apt-get install -y --no-install-recommends ca-certificates && rm -rf /var/lib/apt/lists/*

# [FUNÇÃO] Instala dependências Python
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# [FUNÇÃO] Copia o código da aplicação
COPY app ./app

# [FUNÇÃO] Garante a pasta de dados do SQLite
RUN mkdir -p /app/data

# [FUNÇÃO] Expõe e inicia o servidor
EXPOSE 8000
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
