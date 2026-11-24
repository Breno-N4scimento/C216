from pydantic import BaseModel, ConfigDict, Field


class VeiculoCreate(BaseModel):
    cliente_id: int
    marca: str = Field(min_length=2, max_length=50)
    modelo: str = Field(min_length=1, max_length=100)
    ano: int = Field(ge=1900, le=2100)
    placa: str = Field(min_length=7, max_length=7)


class VeiculoUpdate(BaseModel):
    cliente_id: int | None = None
    marca: str | None = Field(default=None, min_length=2, max_length=50)
    modelo: str | None = Field(default=None, min_length=1, max_length=100)
    ano: int | None = Field(default=None, ge=1900, le=2100)
    placa: str | None = Field(default=None, min_length=7, max_length=7)


class VeiculoResponse(BaseModel):
    id: int
    cliente_id: int
    marca: str
    modelo: str
    ano: int
    placa: str

    model_config = ConfigDict(from_attributes=True)