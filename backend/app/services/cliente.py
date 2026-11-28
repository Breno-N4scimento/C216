from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.repositories import cliente as repository


def listar(db: Session):
    return repository.listar(db)


def buscar_por_id(db: Session, cliente_id: int):
    cliente = repository.buscar_por_id(db, cliente_id)

    if not cliente:
        raise HTTPException(status_code=404, detail="Cliente não encontrado.")

    return cliente


def criar(db: Session, dados: dict):
    try:
        return repository.criar(db, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="CPF ou e-mail já cadastrado.",
        )


def atualizar(db: Session, cliente_id: int, dados: dict):
    cliente = buscar_por_id(db, cliente_id)

    try:
        return repository.atualizar(db, cliente, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="CPF ou e-mail já cadastrado.",
        )


def excluir(db: Session, cliente_id: int):
    cliente = buscar_por_id(db, cliente_id)
    repository.excluir(db, cliente)