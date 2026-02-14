import networkx as nx
import matplotlib.pyplot as plt
from networkx.algorithms.community import greedy_modularity_communities

# 1. Dados da Turma (Substitua pelos dados reais depois)
amizades = [
    ("Pessoa1", "Pessoa2"), ("Pessoa1", "Pessoa3"), ("Pessoa4", "Pessoa5"),  # Grupo 1
    ("Pessoa5", "Pessoa6"), ("Pessoa5", "Pessoa7"), ("Pessoa5", "Pessoa8"),  # Grupo 2
    ("Pessoa9", "Pessoa5"), ("Pessoa9", "Pessoa8"), ("Pessoa9", "Pessoa3"),  # Grupo 3
    ("Pessoa10", "Pessoa11"), ("Pessoa10",
                               "Pessoa9"), ("Pessoa10", "Pessoa3"),  # Grupo 4
    ("Pessoa12", "Pessoa13"), ("Pessoa12",
                               # Grupo 5
                               "Pessoa14"), ("Pessoa12", "Pessoa15"),
    ("Pessoa10", "Pessoa12")  # conexão para melhor layout
]

# 2. Construção do Grafo
G = nx.Graph()
G.add_edges_from(amizades)
G.add_node("Marcos")

# 3. Visualização
plt.figure(figsize=(10, 7))
pos = nx.spring_layout(G)  # Algoritmo para organizar os nós
nx.draw(G, pos, with_labels=True, node_size=2000, node_color="skyblue",
        font_size=10, font_weight="bold", edge_color="gray")
plt.title("Rede de Amizades da Turma")

# 4. Análises (Printando os resultados)
print("--- ANÁLISE DA REDE ---")

# Grau de Conexão
grau = nx.degree_centrality(G)
mais_popular = max(grau, key=grau.get)
print(f"\nAluno mais conectado: {mais_popular}")

# Comunidades
comunidades = list(greedy_modularity_communities(G))
print("\nGrupos (Comunidades) encontrados:")
for i, grupo in enumerate(comunidades):
    print(f"Grupo {i+1}: {list(grupo)}")

# Intermediação (Quem liga os grupos)
intermediação = nx.betweenness_centrality(G)
ponte = max(intermediação, key=intermediação.get)
print(f"\nAluno que mais conecta grupos (Ponte): {ponte}")

# Mostra o gráfico na tela
plt.show()
