class Graph:
    def __init__(self, tamanho):
        # Inicializa a lista de adjacência (uma lista de listas)
        self.lista = [[] for i in range(tamanho)]
        
    def add(self, um, outro, peso):
        # Adiciona aresta não-direcionada
        self.lista[um].append((outro,peso))
        self.lista[outro].append((um,peso))
        
    def vizinhos(self, um):
        return self.lista[um]
    
    def todas_arestas(self):
        arestas_unicas = set()
        
        for u, vizinhos in enumerate(self.lista):
            for v, peso in vizinhos:
                # Garante que a tupla seja canônica para evitar duplicatas (u < v)
                if u < v:
                    aresta = (u, v, peso) # (origem, destino, custo)
                    arestas_unicas.add(aresta)
                    
        return arestas_unicas     
        
    # Função utilizada para debug da modelagem do mapa
    def visualizar_grafo(self, nome_cidades):
        id_para_nome = {id: nome for nome, id in nome_cidades.items()}
        print("--- Visualização do Grafo de Cidades (Ticket to Ride) ---")
        
        for i, vizinhos_com_peso in enumerate(self.lista):
            cidade_origem = id_para_nome.get(i, f"ID {i} (Desconhecido)")
            
            if not vizinhos_com_peso:
                continue

            # Converte a lista de tuplas (ID, Peso) para strings legíveis
            nomes_vizinhos = []
            for vizinho, peso in vizinhos_com_peso:
                nome = id_para_nome.get(vizinho, f"ID {vizinho}")
                nomes_vizinhos.append(f"{nome} ({peso})")
            
            # Formata a saída: Cidade A -> [Vizinho 1 (Peso), Vizinho 2 (Peso), ...]
            print(f"**{cidade_origem}** conecta-se com: {', '.join(sorted(nomes_vizinhos))}")

        print("---------------------------------------------------------")