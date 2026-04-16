# Roteiro Curto do Video

## 1. Apresentacao do problema

- explicar rapidamente o que e o TSP;
- dizer que o objetivo do trabalho e comparar duas heuristicas construtivas;
- citar as heuristicas: `nearest insertion` e `smallest insertion`.

## 2. Estrutura do projeto

- mostrar `src/point.py`;
- mostrar `src/tour.py`;
- destacar os metodos `insertNearest` e `insertSmallest`;
- mostrar `src/main.py` e `src/visualizer.py`.

## 3. Explicacao das heuristicas

- `nearest insertion`: escolhe a nova cidade pela proximidade ao circuito atual;
- `smallest insertion`: escolhe a posicao que causa o menor aumento no comprimento do circuito.

## 4. Execucao com a instancia pequena

Comando:

```bash
python3 src/main.py dados/tsp10.txt
```

Mostrar:

- numero de pontos;
- comprimento de cada heuristica;
- visualizacao com os dois circuitos.

## 5. Execucao com a instancia final

Comando:

```bash
python3 src/main.py dados/usa13509.txt --no-open
```

Mostrar:

- numero de pontos;
- comprimento final de `nearest insertion`;
- comprimento final de `smallest insertion`.

## 6. Fechamento

- comentar que `smallest insertion` produziu circuito menor nos testes;
- mencionar que o trabalho atende modelagem por pontos, calculo euclidiano, construcao incremental e visualizacao.
