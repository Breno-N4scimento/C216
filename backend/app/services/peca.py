from fastapi import HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.repositories import peca as repository


def listar(db: Session):
    return repository.listar(db)


def buscar_por_id(db: Session, peca_id: int):
    peca = repository.buscar_por_id(db, peca_id)

    if not peca:
        raise HTTPException(status_code=404, detail="Peça não encontrada.")

    return peca


def criar(db: Session, dados: dict):
    try:
        return repository.criar(db, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Código de peça já cadastrado.",
        )


def atualizar(db: Session, peca_id: int, dados: dict):
    peca = buscar_por_id(db, peca_id)

    try:
        return repository.atualizar(db, peca, dados)
    except IntegrityError:
        db.rollback()
        raise HTTPException(
            status_code=409,
            detail="Código de peça já cadastrado.",
        )


def excluir(db: Session, peca_id: int):
    peca = buscar_por_id(db, peca_id)
    repository.excluir(db, peca)