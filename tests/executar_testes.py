"""Executa todos os casos e compara resultado esperado e obtido."""

from src.afd import validar_data
from .casos_teste import OBRIGATORIOS, ADICIONAIS


def rotulo(aceita):
    return "ACEITA" if aceita else "REJEITA"


def main():
    acertos = 0
    total = 0

    for grupo, casos in [("OBRIGATÓRIOS", OBRIGATORIOS), ("ADICIONAIS", ADICIONAIS)]:
        print(f"\n--- {grupo} ---")
        for palavra, esperado in casos:
            obtido, caminho = validar_data(palavra)
            passou = obtido == esperado
            acertos += passou
            total += 1
            print(f"{palavra!r:16} | Esperado: {rotulo(esperado):7} | "
                  f"Obtido: {rotulo(obtido):7} | {'OK' if passou else 'FALHOU'}")
            print("  Caminho:", " -> ".join(caminho))

    print(f"\nResultado: {acertos}/{total} testes passaram.")
    return 0 if acertos == total else 1


if __name__ == "__main__":
    raise SystemExit(main())
