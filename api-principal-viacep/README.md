# API Principal — ViaCEP + CRUD de Endereços (passo a passo)

Este serviço faz duas coisas:
1) Busca **dados de um CEP** no site ViaCEP e guarda no banco (SQLite).
2) Mantém um **CRUD** (criar, listar, atualizar, deletar) de endereços.
3) (Bônus) Chama a **API Secundária** para calcular a **distância** entre dois CEPs.

> Tudo é pensado para quem está começando. Siga os passos e vai rodar :)

---

## 1) O que você precisa saber
- **FastAPI**: é um framework para criar APIs.
- **SQLite**: é um banco de dados que vira **um arquivo** no disco.
- **ViaCEP**: site grátis que devolve informações de endereço a partir de um CEP.
- **Swagger**: página automática para testar as rotas (`/docs`).

A API já está preparada para **criar o banco sozinha** na primeira execução.

---

## 2) Como rodar com Docker (recomendado)

> Use este modo se você tem **Docker** e **Docker Compose** instalados.

1. Na **raiz do projeto** (onde fica o `docker-compose.yml`), rode:
   ```bash
   docker compose up --build

Acesse o navegador em:

Principal: http://localhost:8000/docs
Secundária: http://localhost:8001/docs

Pronto! Você já consegue testar tudo pela tela do Swagger.