from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.cliente import Cliente


def listar(db: Session):
    return db.scalars(select(Cliente)).all()


def buscar_por_id(db: Session, cliente_id: int):
    return db.get(Cliente, cliente_id)


def criar(db: Session, dados: dict):
    cliente = Cliente(**dados)
    db.add(cliente)
    db.commit()
    db.refresh(cliente)
    return cliente


def atualizar(db: Session, cliente: Cliente, dados: dict):
    for campo, valor in dados.items():
        setattr(cliente, campo, valor)

    db.commit()
    db.refresh(cliente)
    return cliente


def excluir(db: Session, cliente: Cliente):
    db.delete(cliente)
    db.commit()