
from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.repositories import cliente as cliente_repository
from app.repositories import veiculo as repository


def listar(db: Session):
    return repository.listar(db)


def buscar_por_id(db: Session, veiculo_id: int):
    veiculo = repository.buscar_por_id(db, veiculo_id)

    if not veiculo:
        raise HTTPException(
            status_code=404,
            detail="Veículo não encontrado.",
        )

    return veiculo


def criar(db: Session, dados: dict):
    cliente = cliente_repository.buscar_por_id(db, dados["cliente_id"])

    if not cliente:
        raise HTTPException(
            status_code=404,
            detail="Cliente não encontrado.",
        )

    try:
        return repository.criar(db, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Placa já cadastrada.",
        )


def atualizar(db: Session, veiculo_id: int, dados: dict):
    veiculo = buscar_por_id(db, veiculo_id)

    if "cliente_id" in dados:
        cliente = cliente_repository.buscar_por_id(db, dados["cliente_id"])

        if not cliente:
            raise HTTPException(
                status_code=404,
                detail="Cliente não encontrado.",
            )

    try:
        return repository.atualizar(db, veiculo, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Placa já cadastrada.",
        )


def excluir(db: Session, veiculo_id: int):
    veiculo = buscar_por_id(db, veiculo_id)
    repository.excluir(db, veiculo)
