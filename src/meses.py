"""Transições do mês, preservando a restrição imposta pelo dia."""

TRANSICOES_MESES = {
    "qM29": {"0": "qM29_0", "1": "qM1"},
    "qM30": {"0": "qM30_0", "1": "qM1"},
    "qM31": {"0": "qM31_0", "1": "qM31_1"},
    "qM29_0": {c: "qMesOK" for c in "123456789"},
    "qM30_0": {c: "qMesOK" for c in "13456789"},
    "qM31_0": {c: "qMesOK" for c in "13578"},
    "qM1": {c: "qMesOK" for c in "012"},
    "qM31_1": {c: "qMesOK" for c in "02"},
    "qMesOK": {"/": "qAno"},
}
