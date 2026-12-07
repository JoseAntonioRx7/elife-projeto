import asyncio
from collections.abc import Sequence

from backend.fontes.fonte_de_dados import FonteDeDados
from backend.modelos.empresa import Empresa


async def pesquisar(consulta: str, fontes: Sequence[FonteDeDados]) -> list[Empresa]:
    consulta = consulta.strip()
    if not consulta:
        raise ValueError("A consulta nao pode ser vazia.")
    if not fontes:
        raise ValueError("Informe ao menos uma fonte de dados.")

    resultados = await asyncio.gather(
        *(fonte.buscar(consulta) for fonte in fontes)
    )
    empresas: dict[str, Empresa] = {}
    for resultado in resultados:
        for empresa in resultado:
            empresas.setdefault(empresa.nome.casefold(), empresa)

    return list(empresas.values())
