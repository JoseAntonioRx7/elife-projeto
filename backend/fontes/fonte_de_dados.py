from abc import ABC, abstractmethod

from backend.modelos.empresa import Empresa


class FonteDeDados(ABC):
    @abstractmethod
    async def buscar(self, consulta: str) -> list[Empresa]:
        """Busca empresas em uma fonte externa."""
