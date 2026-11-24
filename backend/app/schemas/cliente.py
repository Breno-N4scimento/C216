from pydantic import BaseModel, ConfigDict, EmailStr, Field


class ClienteCreate(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    telefone: str = Field(min_length=8, max_length=20)
    email: EmailStr | None = None
    cpf: str = Field(min_length=11, max_length=14)


class ClienteUpdate(BaseModel):
    nome: str | None = Field(default=None, min_length=2, max_length=100)
    telefone: str | None = Field(default=None, min_length=8, max_length=20)
    email: EmailStr | None = None
    cpf: str | None = Field(default=None, min_length=11, max_length=14)


class ClienteResponse(BaseModel):
    id: int
    nome: str
    telefone: str
    email: str | None
    cpf: str

    model_config = ConfigDict(from_attributes=True)