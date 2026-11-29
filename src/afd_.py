"""Definição formal e simulador do AFD de datas."""

from .dias import TRANSICOES_DIAS
from .meses import TRANSICOES_MESES
from .anos import TRANSICOES_ANOS

# A = (Q, SIGMA, DELTA, Q0, F)
Q = {
    "q0", "qD0", "qD12", "qD3", "qD29", "qD30", "qD31",
    "qM29", "qM30", "qM31", "qM29_0", "qM30_0", "qM31_0",
    "qM1", "qM31_1", "qMesOK", "qAno", "qAno1", "qAno2",
    "qAnoPrefixo", "qAno3", "qFinal", "qMorto",
}
SIGMA = set("0123456789/")
Q0 = "q0"
F = {"qFinal"}
MORTO = "qMorto"

# Inicialmente toda transição leva ao poço, inclusive as de qFinal
# e qMorto. Depois são preenchidas apenas as transições válidas.
DELTA = {estado: {simbolo: MORTO for simbolo in SIGMA} for estado in Q}
for tabela in (TRANSICOES_DIAS, TRANSICOES_MESES, TRANSICOES_ANOS):
    for estado, transicoes in tabela.items():
        DELTA[estado].update(transicoes)


def validar_data(palavra: str) -> tuple[bool, list[str]]:
    """Retorna (aceita, caminho), sem converter ou separar a data."""
    estado = Q0
    caminho = [estado]

    for simbolo in palavra:
        # Símbolos fora de SIGMA também conduzem ao estado morto.
        estado = DELTA[estado].get(simbolo, MORTO)
        caminho.append(estado)

    return estado in F, caminho

