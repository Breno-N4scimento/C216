from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


class Cliente(Base):
    __tablename__ = "clientes"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    nome: Mapped[str] = mapped_column(String(100), nullable=False)
    telefone: Mapped[str] = mapped_column(String(20), nullable=False)
    email: Mapped[str | None] = mapped_column(String(100), unique=True)
    cpf: Mapped[str] = mapped_column(String(14), unique=True, nullable=False)

    # Um cliente pode possuir vários veículos.
    veiculos = relationship(
        "Veiculo",
        back_populates="cliente",
        cascade="all, delete-orphan",
    )