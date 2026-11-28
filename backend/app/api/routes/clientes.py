from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.cliente import ClienteCreate, ClienteResponse, ClienteUpdate
from app.services import cliente as service

router = APIRouter(prefix="/clientes", tags=["Clientes"])


@router.get("/", response_model=list[ClienteResponse])
def listar(db: Session = Depends(get_db)):
    return service.listar(db)


@router.get("/{cliente_id}", response_model=ClienteResponse)
def buscar(cliente_id: int, db: Session = Depends(get_db)):
    return service.buscar_por_id(db, cliente_id)


@router.post("/", response_model=ClienteResponse, status_code=201)
def criar(dados: ClienteCreate, db: Session = Depends(get_db)):
    return service.criar(db, dados.model_dump())


@router.put("/{cliente_id}", response_model=ClienteResponse)
def atualizar(
    cliente_id: int,
    dados: ClienteUpdate,
    db: Session = Depends(get_db),
):
    return service.atualizar(
        db,
        cliente_id,
        dados.model_dump(exclude_unset=True, exclude_none=True),
    )


@router.delete("/{cliente_id}", status_code=204)
def excluir(cliente_id: int, db: Session = Depends(get_db)):
    service.excluir(db, cliente_id)
    return Response(status_code=204)