from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.veiculo import Veiculo


def listar(db: Session):
    return db.scalars(select(Veiculo)).all()


def buscar_por_id(db: Session, veiculo_id: int):
    return db.get(Veiculo, veiculo_id)


def criar(db: Session, dados: dict):
    veiculo = Veiculo(**dados)
    db.add(veiculo)
    db.commit()
    db.refresh(veiculo)
    return veiculo


def atualizar(db: Session, veiculo: Veiculo, dados: dict):
    for campo, valor in dados.items():
        setattr(veiculo, campo, valor)

    db.commit()
    db.refresh(veiculo)
    return veiculo


def excluir(db: Session, veiculo: Veiculo):
    db.delete(veiculo)
    db.commit()