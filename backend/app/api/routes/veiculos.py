from fastapi import APIRouter, Depends, Response
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.schemas.veiculo import VeiculoCreate, VeiculoResponse, VeiculoUpdate
from app.services import veiculo as service

router = APIRouter(prefix="/veiculos", tags=["Veículos"])


@router.get("/", response_model=list[VeiculoResponse])
def listar(db: Session = Depends(get_db)):
    return service.listar(db)


@router.get("/{veiculo_id}", response_model=VeiculoResponse)
def buscar(veiculo_id: int, db: Session = Depends(get_db)):
    return service.buscar_por_id(db, veiculo_id)


@router.post("/", response_model=VeiculoResponse, status_code=201)
def criar(dados: VeiculoCreate, db: Session = Depends(get_db)):
    return service.criar(db, dados.model_dump())


@router.put("/{veiculo_id}", response_model=VeiculoResponse)
def atualizar(
    veiculo_id: int,
    dados: VeiculoUpdate,
    db: Session = Depends(get_db),
):
    return service.atualizar(
        db,
        veiculo_id,
        dados.model_dump(exclude_unset=True, exclude_none=True),
    )


@router.delete("/{veiculo_id}", status_code=204)
def excluir(veiculo_id: int, db: Session = Depends(get_db)):
    service.excluir(db, veiculo_id)
    return Response(status_code=204)