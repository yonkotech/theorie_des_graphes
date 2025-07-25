import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt

def afficher_graphe(matrice, oriente=False, couleur_sommets="blue", couleur_arcs="black", couleur_police="black"):
    n = len(matrice)    
    G = nx.DiGraph() if oriente else nx.Graph()
    G.add_nodes_from(range(1, n+1))

    for i in range(n):
        for j in range(n):
            if matrice[i][j]:
                G.add_edge(i+1, j+1)

    pos = nx.spring_layout(G)

   

    nx.draw(
        G,
        pos,
        with_labels=True,
        node_color=couleur_sommets,
        edge_color=couleur_arcs,
        node_size=600,
        arrows=oriente,
        font_weight='bold',
        font_color=couleur_police,
        
    )

    plt.show()

