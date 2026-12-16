"""Ponto de entrada da API: cria o app e registra as rotas de cada domínio."""

from fastapi import FastAPI

from frota.vehicles.router import router as vehicles_router

app = FastAPI(title="FrotaInteligente")


app.include_router(vehicles_router)


@app.get("/health", tags=["infra"])
def health() -> dict[str, str]:
    """Usada pelo CI e pela hospedagem para saber se a API está de pé."""
    return {"status": "ok"}
