from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import clientes, pecas, veiculos

app = FastAPI(
    title="Oficina Fácil API",
    description="API de gerenciamento de clientes, veículos e peças de uma oficina.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://localhost:8080",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(clientes.router)
app.include_router(veiculos.router)
app.include_router(pecas.router)


@app.get("/")
def inicio():
    return {"mensagem": "Oficina Fácil API funcionando!"}