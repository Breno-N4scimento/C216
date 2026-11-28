from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.peca import Peca


def listar(db: Session):
    return db.scalars(select(Peca)).all()


def buscar_por_id(db: Session, peca_id: int):
    return db.get(Peca, peca_id)


def criar(db: Session, dados: dict):
    peca = Peca(**dados)
    db.add(peca)
    db.commit()
    db.refresh(peca)
    return peca


def atualizar(db: Session, peca: Peca, dados: dict):
    for campo, valor in dados.items():
        setattr(peca, campo, valor)

    db.commit()
    db.refresh(peca)
    return peca


def excluir(db: Session, peca: Peca):
    db.delete(peca)
    db.commit()