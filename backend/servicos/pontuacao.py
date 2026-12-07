from collections.abc import Mapping


def calcular_pontuacao(
    criterios: Mapping[str, bool],
    pesos: Mapping[str, float],
) -> float:
    """Calcula uma pontuacao de 0 a 100 usando pesos definidos pelo produto."""
    
    if not pesos:
        raise ValueError("Informe ao menos um criterio com seu peso.")
    if criterios.keys() != pesos.keys():
        raise ValueError("Os criterios e os pesos devem ter as mesmas chaves.")
    if any(peso < 0 for peso in pesos.values()):
        raise ValueError("Os pesos nao podem ser negativos.")

    peso_total = sum(pesos.values())
    if peso_total <= 0:
        raise ValueError("A soma dos pesos deve ser maior que zero.")

    pontos = sum(pesos[nome] for nome, atendido in criterios.items() if atendido)
    return round((pontos / peso_total) * 100, 2)
