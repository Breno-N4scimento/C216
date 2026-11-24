from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class PecaCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    descricao: str | None = None
    codigo: str = Field(min_length=1, max_length=50)
    preco: Decimal = Field(gt=0, max_digits=10, decimal_places=2)
    quantidade: int = Field(ge=0)


class PecaUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=100)
    descricao: str | None = None
    codigo: str | None = Field(default=None, min_length=1, max_length=50)
    preco: Decimal | None = Field(default=None, gt=0, max_digits=10, decimal_places=2)
    quantidade: int | None = Field(default=None, ge=0)


class PecaResponse(BaseModel):
    id: int
    nome: str
    descricao: str | None
    codigo: str
    preco: Decimal
    quantidade: int

    model_config = ConfigDict(from_attributes=True)