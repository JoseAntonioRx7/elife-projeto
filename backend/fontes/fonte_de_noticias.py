from backend.fontes.fonte_de_dados import FonteDeDados
from backend.modelos.empresa import Empresa


class FonteDeNoticias(FonteDeDados):
    async def buscar(self, consulta: str) -> list[Empresa]:
        raise NotImplementedError(
            "A integracao com o provedor de noticias ainda nao foi configurada."
        )
