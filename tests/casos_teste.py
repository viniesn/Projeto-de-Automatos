"""Resultados esperados definidos independentemente do AFD."""

OBRIGATORIOS = [
    ("31/12/2025", True),
    ("29/02/2024", True),
    ("15/08/2099", True),
    ("30/02/2024", False),
    ("31/04/2025", False),
    ("00/10/2025", False),
    ("15/13/2025", False),
    ("1/1/2025", False),
    ("15/08/1899", False),
]

ADICIONAIS = [
    # 10 válidas
    ("01/01/1900", True),
    ("31/12/2099", True),
    ("29/02/2025", True),  # Não se verifica ano bissexto.
    ("30/04/2000", True),
    ("30/06/1999", True),
    ("30/09/2026", True),
    ("30/11/2001", True),
    ("31/01/2002", True),
    ("31/08/2010", True),
    ("31/10/2020", True),
    # 10 inválidas
    ("", False),             # Palavra vazia
    ("01/01/190", False),   # Um símbolo a menos
    ("01/01/19000", False), # Um símbolo a mais
    ("01-01-1900", False),  # Fora do alfabeto
    ("32/01/2025", False),
    ("01/00/2025", False),
    ("31/06/2025", False),
    ("31/11/2025", False),
    ("01/01/2100", False),
    (" 01/01/1900", False), # Espaço fora do alfabeto
]
