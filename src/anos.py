"""Transições para os anos de 1900 a 2099."""

TRANSICOES_ANOS = {
    "qAno": {"1": "qAno1", "2": "qAno2"},
    "qAno1": {"9": "qAnoPrefixo"},
    "qAno2": {"0": "qAnoPrefixo"},
    "qAnoPrefixo": {c: "qAno3" for c in "0123456789"},
    "qAno3": {c: "qFinal" for c in "0123456789"},
}
