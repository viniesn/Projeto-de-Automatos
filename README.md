# AFD — Validador de datas (Tema 7)

Trabalho de Linguagens Formais e Autômatos — validação de datas no formato DD/MM/AAAA.

**Integrantes:** Vinicius Emanuel, Israell Garibaldi, Ana Beatriz Costa.

## Requisitos

Python 3.9 ou superior. Nenhuma biblioteca externa necessária.

## Execução

Abra o terminal na pasta que contém este README e execute:

```bash
python -m src.main
```

Digite uma data por linha. O programa mostra o caminho completo e se a data é aceita ou rejeitada. A entrada vazia é rejeitada. Para sair, envie EOF (Ctrl+Z e Enter no Windows, Ctrl+D em Linux/macOS) ou Ctrl+C.

## Testes

Na mesma pasta, execute:

```bash
python -m testes.executar_testes
```

O script compara o resultado esperado com o obtido em 9 casos obrigatórios e 20 adicionais, exibe o caminho de estados e termina com código de saída 0 se todos passarem ou 1 se houver falhas.

## Organização

- `src/afd.py`: 5-tupla, estado morto e simulador.
- `src/dias.py`: transições do dia e primeira barra.
- `src/meses.py`: transições do mês e segunda barra.
- `src/anos.py`: transições do ano.
- `src/main.py`: interface de terminal.
- `testes/casos_teste.py`: casos obrigatórios e adicionais.
- `testes/executar_testes.py`: executor automático.

## Decisões

O AFD possui 23 estados, incluindo o inicial, o final e o morto. A tabela é completada com o estado morto para todo par estado/símbolo não especificado. O dia é representado em três categorias: 01–29, 30 e 31. O ano deve estar entre 1900 e 2099. Fevereiro aceita 29 dias em qualquer ano, conforme o enunciado. Não há regex, conversão de datas, nem validação numérica fora do autômato.

## Documentação

- [Relatório do projeto](docs/relatorio.pdf) — definição formal, modelagem, tabela completa, expressão regular e testes.
- [Diagrama do autômato](docs/diagrama.png) — representação dos 23 estados.
- [Fonte editável do diagrama (Graphviz)](docs/diagrama.dot).
- [Tabela de transições em CSV](docs/tabela_transicoes.csv).
