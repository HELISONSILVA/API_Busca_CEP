# [FUNÇÃO] Cliente HTTP do ViaCEP: busca CEP e retorna dict validado.
import httpx

async def via_cep_lookup(cep: str) -> dict:
    url = f"https://viacep.com.br/ws/{cep}/json/"
    async with httpx.AsyncClient(timeout=10) as client:
        r = await client.get(url)
    r.raise_for_status()
    data = r.json()
    if data.get("erro"):
        raise ValueError("CEP não encontrado")
    return data
