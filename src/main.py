"""Interface de terminal: uma data por linha, até o fim da entrada."""

from .afd import validar_data


def main():
    print("Validador de datas — DD/MM/AAAA")
    print("Para sair: Ctrl+Z e Enter (Windows) ou Ctrl+D (Linux/macOS).")

    while True:
        try:
            data = input("\nDigite uma data: ")
        except (EOFError, KeyboardInterrupt):
            print("\nPrograma encerrado.")
            break

        aceita, caminho = validar_data(data)
        print("Caminho:", " -> ".join(caminho))
        print("Resultado:", "ACEITA" if aceita else "REJEITA")


if __name__ == "__main__":
    main()
