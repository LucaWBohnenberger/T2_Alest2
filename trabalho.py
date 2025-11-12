import heapq
import math

C = {
    "Calgary": 0, "Winnipeg": 1, "Montreal": 2, "New York": 3, "Washington": 4,
    "Miami": 5, "Atlanta": 6, "New Orleans": 7, "Dallas": 8, "Albuquerque": 9,
    "Los Angeles": 10, "San Francisco": 11, "Seattle": 12, "Helena": 13,
    "Duluth": 14, "Chicago": 15, "Kansas City": 16, "Denver": 17, "Salt Lake City": 18
}

C_reverse = {v: k for k, v in C.items()}

from grafo import Graph

mapa = Graph(19)

# Modelando o tabuleiro (Rotas de Trens e Barcos, sem duplicação)

# Albuquerque Correto
mapa.add(C["Albuquerque"], C["Dallas"], 2)
mapa.add(C["Albuquerque"], C["Denver"], 1)
mapa.add(C["Albuquerque"], C["Los Angeles"], 3)
mapa.add(C["Albuquerque"], C["Salt Lake City"], 2)


# Atlanta Correto
mapa.add(C["Atlanta"], C["Chicago"], 2)
mapa.add(C["Atlanta"], C["Dallas"], 3)
mapa.add(C["Atlanta"], C["Kansas City"], 3)
mapa.add(C["Atlanta"], C["Miami"], 2)
mapa.add(C["Atlanta"], C["New Orleans"], 1)
mapa.add(C["Atlanta"], C["Washington"], 2)

# Calgary Correto
mapa.add(C["Calgary"], C["Helena"], 1)
mapa.add(C["Calgary"], C["Seattle"], 3)
mapa.add(C["Calgary"], C["Winnipeg"], 3)

# Chicago Correto 
mapa.add(C["Chicago"], C["Duluth"], 1)
mapa.add(C["Chicago"], C["Kansas City"], 1)
mapa.add(C["Chicago"], C["Montreal"], 3)
mapa.add(C["Chicago"], C["New York"], 3)
mapa.add(C["Chicago"], C["Washington"], 3)

# Dallas Correto
mapa.add(C["Dallas"], C["New Orleans"], 2)
mapa.add(C["Dallas"], C["Kansas City"], 1)

# Denver (17)
mapa.add(C["Denver"], C["Duluth"], 4)
mapa.add(C["Denver"], C["Helena"], 2)
# Rota Faltante 1: Denver <-> Kansas City
mapa.add(C["Denver"], C["Kansas City"], 2) 
mapa.add(C["Denver"], C["Salt Lake City"], 2)

# Duluth (14)
mapa.add(C["Duluth"], C["Kansas City"], 2)
mapa.add(C["Duluth"], C["Montreal"], 3)

# Helena (13)
mapa.add(C["Helena"], C["Seattle"],2)
mapa.add(C["Helena"], C["Salt Lake City"],1)

# Los Angeles Correto
mapa.add(C["Los Angeles"], C["Salt Lake City"], 2)
mapa.add(C["Los Angeles"], C["San Francisco"], 1)

# Miami Correto
mapa.add(C["Miami"], C["New Orleans"], 3)
mapa.add(C["Miami"], C["Washington"], 4)

# Montreal Correto
mapa.add(C["Montreal"], C["New York"],1)

# New York (3)
mapa.add(C["New York"], C["Washington"], 1)

# Seattle Correto
mapa.add(C["Seattle"], C["Salt Lake City"],3)

# Winnipeg Correto
mapa.add(C["Winnipeg"], C["Helena"], 3)
mapa.add(C["Winnipeg"], C["Duluth"], 1)

# San Francisco (11)
mapa.add(C["San Francisco"], C["Salt Lake City"],2)
mapa.add(C["San Francisco"], C["Seattle"], 3)

# Fim da modelagem


# Definir variaveis do jogo
# ================================================================================================
valores = [1 for i in range(19)]
valores[C["Seattle"]] = 100
valores[C["San Francisco"]] = 699
valores[C["Los Angeles"]] = 99
valores[C["Salt Lake City"]] = 55
max_custo =5 # Orçamento de trechos
# ================================================================================================



# Escolhendo a primeira cidade (Heuristica inicial)
cidade_inicial = -1
maior = 0
for index, valor in enumerate(valores):
    if valor > maior:
        maior = valor
        cidade_inicial = index



# Estrutura da heap: (neg_coeficiente_local, custo_aresta, cidade_origem, cidade_destino)
# Usamos -coeficiente pois heapq é uma min-heap
fila_de_arestas = []

cidades_conectadas = set()
arestas_da_arvore = []
custo_total = 0
# O valor inicial é o da primeira cidade. O custo é 0 (ainda não usamos trechos).
valor_total = valores[cidade_inicial]

def adicionar_cidade_a_arvore(cidade_id):
    """Adiciona uma cidade ao conjunto e coloca suas arestas na fila."""
    if cidade_id in cidades_conectadas:
        return
        
    cidades_conectadas.add(cidade_id)
    
    # Adiciona todas as arestas de saída da *nova* cidade à fronteira
    for vizinho, custo_aresta in mapa.vizinhos(cidade_id):
        if vizinho not in cidades_conectadas:
            if custo_aresta <= 0: # Evitar divisão por zero ou custos inválidos
                continue 
            
            valor_vizinho = valores[vizinho]
            # Heurística
            coeficiente_local = valor_vizinho / custo_aresta
            
            # (prioridade, custo, origem, destino, valor_do_destino)
            heapq.heappush(fila_de_arestas, (-coeficiente_local, custo_aresta, cidade_id, vizinho, valor_vizinho))


adicionar_cidade_a_arvore(cidade_inicial)

melhor_solucao = (valor_total, 0, [])

while fila_de_arestas:
    # 1. Pegar a melhor aresta da fronteira (maior ganho/custo)
    neg_coef, custo, origem, destino, valor_destino = heapq.heappop(fila_de_arestas)

    # 2. Verificar se já conectamos esse destino
    if destino in cidades_conectadas:
        continue

    # 3. Verificar "orçamento"
    if custo_total + custo > max_custo:
        continue
        
    # 4. Adicionar aresta/cidade
    custo_total += custo
    valor_total += valor_destino
    arestas_da_arvore.append((origem, destino))
    
    # 5. Adicionar a nova cidade e expandir a fronteira a partir dela
    adicionar_cidade_a_arvore(destino)
    
    melhor_solucao = (valor_total, custo_total, list(arestas_da_arvore))

# --- Fim do Algoritmo ---


# Impressão dos Resultados
print(f"\n--- Resultado ---")
(valor, custo, arestas) = melhor_solucao

arestas_nomes = [(C_reverse[u], C_reverse[v]) for u, v in arestas]
cidades_nomes = set([C_reverse[cidade_inicial]])
for u, v in arestas_nomes:
    cidades_nomes.add(u)
    cidades_nomes.add(v)
    

print(f"Cidade Inicial: {C_reverse[cidade_inicial]}")
print(f"Valor Total Coletado: {valor}")
print(f"Custo Total de Trechos: {custo} (de {max_custo} disponíveis)")
print(f"Cidades Conectadas na Árvore: {list(cidades_nomes)}")
print(f"Arestas (Rotas) Construídas: {arestas_nomes}")