# 🚂 Ticket to Ride - Solucionador Heurístico 🗺️

Este projeto implementa um algoritmo heurístico para resolver uma versão simplificada e individual do jogo de tabuleiro "Ticket to Ride". O objetivo é encontrar uma rede de rotas que maximize a pontuação total, dadas as restrições de um mapa de cidades e um orçamento limitado de "trechos" (custo de rota).

Este código foi desenvolvido como parte do trabalho T2 da disciplina de Algoritmos e Estruturas de Dados 2 da PUCRS.

---

## 🎯 Descrição do Problema

O desafio é simular uma partida individual onde o jogador tem:
1.  Um **mapa de cidades** conectadas por rotas de diferentes custos (comprimento).
2.  Uma **pontuação** associada a cada cidade.
3.  Um **orçamento limitado** (`max_custo`) de trechos de rota que pode construir.

**Objetivo:** Maximizar o **valor total** (soma das pontuações das cidades conectadas) sem exceder o orçamento.

**Restrições:**
* A primeira rota pode começar em qualquer cidade.
* Todas as rotas seguintes devem partir de uma cidade que **já esteja conectada** à rede construída.
* Isso significa que a solução final deve ser uma **árvore conectada**.

Encontrar a solução *ótima* para este problema (uma variação do *Prize-Collecting Steiner Tree* ou *Budgeted Knapsack* em grafos) é um problema NP-Hard. Por isso, o trabalho pede uma **heurística razoável** que encontre uma "boa" solução, e não necessariamente a solução "ótima".

---

## 💡 A Solução: 

### A Heurística de Decisão

A "ganância" do algoritmo é definida por uma métrica de custo-benefício. Em qualquer ponto, ao decidir qual rota construir, o algoritmo escolherá a rota que oferece o **maior "valor por trecho"**.

A prioridade de cada rota disponível é calculada como:

$Heurística = \frac{\text{Valor da Nova Cidade}}{\text{Custo da Rota}}$

### Fluxo do Algoritmo

1.  **Inicialização:**
    * O algoritmo começa selecionando a cidade com o **maior valor base** como `cidade_inicial`. Isso garante o melhor ponto de partida possível.
    * O `valor_total` inicial é o valor desta cidade, e o `custo_total` é 0.
    * Uma **Fila de Prioridade (Min-Heap)**, chamada `fila_de_arestas`, é criada. Ela armazenará todas as rotas *possíveis* que partem da nossa árvore.

2.  **Adicionando Cidades (Função `adicionar_cidade_a_arvore`)**
    * Sempre que uma cidade é adicionada à nossa árvore (`cidades_conectadas`), esta função é chamada.
    * Ela "expande a fronteira": inspeciona todos os vizinhos da cidade recém-adicionada.
    * Para cada vizinho que *ainda não* está na árvore, ela calcula a **heurística (valor/custo)** e insere essa rota na `fila_de_arestas` (com prioridade negativa, pois `heapq` é uma min-heap).

3.  **Loop de Expansão (O `while` principal)**
    * O algoritmo entra em um loop que continua enquanto houver rotas na `fila_de_arestas`.
    * **a. Seleção:** A rota com a **maior prioridade** (maior valor/custo) é retirada da fila (`heapq.heappop`).
    * **b. Validação 1 (Ciclos):** O algoritmo verifica se a cidade de destino `destino` já está no conjunto `cidades_conectadas`. Se sim, essa rota é descartada (para evitar ciclos) e o loop continua.
    * **c. Validação 2 (Orçamento):** O algoritmo verifica se o custo da rota estourará o orçamento (`custo_total + custo > max_custo`). Se sim, a rota é descartada e o loop continua.
    * **d. Construção:** Se a rota passar nas duas validações, ela é "construída":
        * O `custo` e o `valor_destino` são somados aos totais.
        * A aresta é salva na `arestas_da_arvore`.
        * A função `adicionar_cidade_a_arvore(destino)` é chamada, expandindo a fronteira com as rotas que saem deste novo destino.
    * **e. Rastreamento:** A variável `melhor_solucao` é **constantemente atualizada** para refletir o estado *atual* da árvore (`valor_total`, `custo_total`, `arestas_da_arvore`).

4.  **Resultado Final:**
    * Como o algoritmo sempre pega a melhor rota de custo-benefício primeiro, ele constrói uma árvore de alto valor rapidamente.
    * O loop para quando não há mais rotas na fronteira ou quando todas as rotas restantes são muito caras (excedem o orçamento).
    * A `melhor_solucao` impressa no final é o **estado final da árvore** após a última adição bem-sucedida.

---

## 🧐 Análise de Complexidade (Big-O)

Para a análise assintótica, definimos:
* **$V$**: Número de cidades (vértices no grafo).
* **$E$**: Número de rotas (arestas no grafo).

### Análise do Problema
Como mencionado, o problema geral de encontrar a subárvore de custo restrito e valor máximo (uma variação do *Prize-Collecting Steiner Tree* ou *Budgeted Knapsack* em grafos) é **NP-Hard**. A solução é uma heurística polinomial.

### Análise da Heurística

O algoritmo é dominado pelas operações na Fila de Prioridade (Heap).

1.  **Encontrar Cidade Inicial:** Requer uma passagem pela lista de valores.
    * Complexidade: **$O(V)$**

2.  **Loop Principal (`while fila_de_arestas`)**:
    * No pior caso, todas as arestas $E$ serão inseridas e removidas do heap.
    * A função `adicionar_cidade_a_arvore` é chamada $V$ vezes (uma para cada cidade adicionada à árvore).
    * Dentro de `adicionar_cidade_a_arvore`, o loop `for` itera sobre os vizinhos. A soma de todas essas iterações (ao longo de todas as $V$ chamadas) é $E$ (ou $2E$, que é $O(E)$).
    * **Inserção no Heap (`heappush`):** Cada uma das $E$ arestas é inserida no heap no máximo uma vez. O tamanho do heap pode crescer até $E$. Uma inserção custa $O(\log E)$.
        * Custo total de inserções: **$O(E \log E)$**
    * **Extração do Heap (`heappop`):** O loop `while` pode executar até $E$ vezes (uma para cada aresta). Cada extração custa $O(\log E)$.
        * Custo total de extrações: **$O(E \log E)$**

### Complexidade Final

Somando os custos, as operações de heap são o gargalo:
$O(V) + O(E \log E) + O(E \log E) = O(E \log E)$

Em um grafo, o número de arestas $E$ pode ser no máximo $O(V^2)$. Isso significa que $\log E$ é, no máximo, $O(\log V^2)$, que é $O(2 \log V)$ ou simplesmente $O(\log V)$.

Portanto, a complexidade pode ser expressa de forma equivalente e mais padrão como:

**Complexidade Total: $O(E \log V)$**

