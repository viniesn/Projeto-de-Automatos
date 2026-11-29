"""Transições para o dia (01–31) e a primeira barra."""

TRANSICOES_DIAS = {
    "q0": {"0": "qD0", "1": "qD12", "2": "qD12", "3": "qD3"},
    "qD0": {c: "qD29" for c in "123456789"},
    "qD12": {c: "qD29" for c in "0123456789"},
    "qD3": {"0": "qD30", "1": "qD31"},
    "qD29": {"/": "qM29"},
    "qD30": {"/": "qM30"},
    "qD31": {"/": "qM31"},
}
