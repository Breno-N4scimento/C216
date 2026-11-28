from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.peca import PecaCreate, PecaResponse, PecaUpdate
from app.services import peca as service

router = APIRouter(prefix="/pecas", tags=["Peças"])


@router.get("/", response_model=list[PecaResponse])
def listar(db: Session = Depends(get_db)):
    return service.listar(db)


@router.get("/{peca_id}", response_model=PecaResponse)
def buscar(peca_id: int, db: Session = Depends(get_db)):
    return service.buscar_por_id(db, peca_id)


@router.post("/", response_model=PecaResponse, status_code=201)
def criar(dados: PecaCreate, db: Session = Depends(get_db)):
    return service.criar(db, dados.model_dump())


@router.put("/{peca_id}", response_model=PecaResponse)
def atualizar(
    peca_id: int,
    dados: PecaUpdate,
    db: Session = Depends(get_db),
):
    return service.atualizar(
        db,
        peca_id,
        dados.model_dump(exclude_unset=True, exclude_none=True),
    )


@router.delete("/{peca_id}", status_code=204)
def excluir(peca_id: int, db: Session = Depends(get_db)):
    service.excluir(db, peca_id)
    return Response(status_code=204)