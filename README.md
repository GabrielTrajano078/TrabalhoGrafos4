# Trabalho Pratico 4 - TSP por Heuristicas de Insercao

Implementacao em Python das heuristicas `nearest insertion` e `smallest insertion` para o Traveling Salesman Problem (TSP).

## Requisitos atendidos

- modelagem das cidades como pontos 2D;
- calculo de distancia euclidiana;
- construcao incremental de um circuito;
- comparacao entre as heuristicas `nearest insertion` e `smallest insertion`;
- exibicao dos comprimentos finais;
- visualizacao dos dois circuitos com cores diferentes.

## Estrutura do projeto

```text
TrabalhoGrafos4/
├── README.md
├── T4.md
├── ROTEIRO_VIDEO.md
├── dados/
│   ├── tsp10.txt
│   ├── tsp10-nearest.txt
│   ├── tsp10-smallest.txt
│   ├── tsp10-optimal.txt
│   ├── usa13509.txt
│   └── usa13509.tsplib.txt
├── saida/
└── src/
    ├── convert_tsplib_to_plain.py
    ├── generate_references.py
    ├── main.py
    ├── point.py
    ├── tour.py
    └── visualizer.py
```

## Arquivos principais

- `src/point.py`: representa uma cidade como ponto 2D.
- `src/tour.py`: implementa a classe `Tour` com os metodos `insertNearest` e `insertSmallest`.
- `src/main.py`: le a entrada, executa as heuristicas e gera a saida.
- `src/visualizer.py`: gera a visualizacao em HTML/SVG.
- `src/generate_references.py`: regenera os arquivos de referencia para a instancia pequena.

## Formato de entrada

O arquivo de entrada segue o formato pedido no trabalho:

```text
largura altura
x0 y0
x1 y1
...
```

Observacao:

- `dados/usa13509.txt` ja foi convertido para esse formato simples.
- `dados/usa13509.tsplib.txt` foi mantido apenas como copia da fonte original em TSPLIB.

## Como executar

Na raiz do projeto:

```bash
python3 src/main.py dados/tsp10.txt
```

Instancia grande:

```bash
python3 src/main.py dados/usa13509.txt --no-open
```

Sem abrir o navegador automaticamente:

```bash
python3 src/main.py dados/tsp10.txt --no-open
```

Sem gerar a visualizacao:

```bash
python3 src/main.py dados/tsp10.txt --no-visualize
```

## Descricao das heuristicas

### `insertNearest(p)`

Para cada nova cidade `p`, o algoritmo encontra a cidade do circuito atual que esta mais proxima de `p` e insere `p` logo apos essa cidade.

### `insertSmallest(p)`

Para cada nova cidade `p`, o algoritmo testa todas as posicoes possiveis entre cidades consecutivas do circuito atual e escolhe a insercao que produz o menor aumento no comprimento total.

## Visualizacao

A visualizacao e gerada em `saida/<arquivo>_visualizacao.html` com:

- pontos da instancia em cinza escuro;
- circuito de `nearest insertion` em azul;
- circuito de `smallest insertion` em vermelho;
- comprimentos dos dois circuitos mostrados na legenda.

## Resultados obtidos

### `dados/tsp10.txt`

- `nearest insertion`: `2851.9985`
- `smallest insertion`: `2099.5580`

### `dados/usa13509.txt`

- `nearest insertion`: `31764044.6725`
- `smallest insertion`: `26738968.3986`

## Arquivos de referencia

Os arquivos `dados/tsp10-nearest.txt`, `dados/tsp10-smallest.txt` e `dados/tsp10-optimal.txt` podem ser regenerados com:

```bash
python3 src/generate_references.py
```

O arquivo `tsp10-optimal.txt` foi calculado por Held-Karp apenas para a instancia pequena de depuracao.

## Entrega

O repositorio ja contem:

- o projeto completo;
- instrucoes de execucao;
- breve descricao das heuristicas.

Falta apenas adicionar o link final do video antes da entrega:

- Link do video: `PREENCHER_ANTES_DE_ENTREGAR`
