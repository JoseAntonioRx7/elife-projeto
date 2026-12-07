from pydantic import BaseModel, Field

from backend.modelos.empresa import Empresa
from backend.modelos.evidencia import Evidencia


class Lead(BaseModel):
    empresa: Empresa
    pontuacao: float = Field(default=0, ge=0, le=100)
    evidencias: list[Evidencia] = Field(default_factory=list)
