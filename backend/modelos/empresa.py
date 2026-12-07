from pydantic import BaseModel, ConfigDict, Field


class Empresa(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    nome: str = Field(min_length=1, description="Nome da empresa")
    cnpj: str | None = None
    telefone: str | None = None
    email: str | None = None
    site: str | None = None
    endereco: str | None = None
    segmento: str | None = None
