from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class Evidencia(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    fonte: str = Field(min_length=1, description="Origem da evidencia")
    descricao: str = Field(min_length=1)
    url: str | None = None
    encontrada_em: datetime | None = None
