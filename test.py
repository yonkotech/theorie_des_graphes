import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt



def matrice_adjacence(ordre, oriente=False):
    root = tk.Tk()
    root.withdraw()  # Masquer la fenêtre principale

    matrice = [[0 for _ in range(ordre)] for _ in range(ordre)]

    try:
        for i in range(ordre):
            for j in range(i if not oriente else 0, ordre):
                # Éviter double saisie si non orienté
                if not oriente and j < i:
                    continue

                valeur = simpledialog.askinteger(
                    "Saisie de la matrice",
                    f"{'Arc' if oriente else 'Arête'} de {i+1} vers {j+1} (0 ou 1) :",
                    minvalue=0, maxvalue=1,
                )
                if valeur is None:
                    messagebox.showinfo("Annulé", "Saisie interrompue.")
                    return None

                matrice[i][j] = valeur
                if not oriente and i != j:
                    matrice[j][i] = valeur  # symétrie si non orienté

    finally:
        root.destroy()

    return matrice



def afficher_graphe(matrice, oriente=False, couleur_sommets="black", couleur_arcs="gray", couleur_police="black"):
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
        with_labels=False,
        node_color=couleur_sommets,
        edge_color=couleur_arcs,
        node_size=50,
        arrows=oriente,
        font_weight='bold',
        font_color=couleur_police,
        
    )

    plt.show()



# Demander si le graphe est orienté
oriente = messagebox.askyesno("Type de graphe", "Le graphe est-il orienté ?")
ordre = 8 #simpledialog.askinteger("Taille", "Entrez le nombre de sommets :", minvalue=1, maxvalue=20)
matrice = [
            [0, 1, 0, 0, 0, 0, 0, 0],
            [1, 0, 1, 1, 1, 1, 1, 1],
            [0, 1, 0, 1, 1, 1, 1, 1],
            [0, 1, 1, 0, 1, 1, 1, 1],
            [0, 1, 1, 1, 0, 1, 1, 1],
            [0, 1, 1, 1, 1, 0, 1, 1],
            [0, 1, 1, 1, 1, 1, 0, 1],
            [0, 1, 1, 1, 1, 1, 1, 0]
]


afficher_graphe(matrice, oriente=oriente)
