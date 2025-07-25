
# Initilisation
import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt
import math

def afficher_graphe(matrice, oriente=False, couleur_sommets="black", couleur_arcs="gray", couleur_police="white"):
    n = len(matrice)    
    G = nx.DiGraph() if oriente else nx.Graph()
    G.add_nodes_from(range(1, n+1))

    for i in range(n):
        for j in range(n):
            if matrice[i][j]:
                G.add_edge(i+1, j+1)

    pos = nx.spring_layout(G)

   # Association des labels avec les sommets
    labels = {i+1: f"{sommets[i]}" for i in range(len(sommets))}

    nx.draw(
        G,
        pos,
        with_labels=True,
        labels=labels,
        node_color=couleur_sommets,
        edge_color=couleur_arcs,
        node_size=600,
        arrows=oriente,
        font_weight='bold',
        font_color=couleur_police,
        
    )

    plt.show()



sommets = ['s', 'a', 'b', 'c', 'd', 'e', 'f']
# Association des sommets avec les indices
sommets_indices = {sommets[i]: i + 1 for i in range(len(sommets))}
source = 's'

matrice_adjacence = [
    #s  a  b  c  d  e  f
    [0, 1, 1, 0, 1, 0, 0], #s
    [0, 0, 0, 1, 0, 0, 0], #a
    [0, 0, 0, 1, 0, 1, 1], #b
    [0, 0, 0, 0, 0, 0, 1], #c
    [0, 0, 0, 0, 0, 1, 0], #d
    [0, 0, 0, 0, 0, 0, 1], #e
    [0, 0, 0, 0, 0, 0, 0]  #f
]

couts = [
    #s  a  b  c  d  e  f
    [0, 4, 1, math.inf, 5, math.inf, math.inf], #s
    [math.inf, math.inf, math.inf, 4, math.inf, math.inf, math.inf], #a
    [math.inf, math.inf, math.inf, 2, math.inf, 8, 9], #b
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, 2], #c
    [math.inf, math.inf, math.inf, math.inf, math.inf, 3, math.inf], #d
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, 1], #e
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, math.inf]  #f
]

# matrice_adjacence = [
#     [0, 1, 0, 0, 1],
#     [1, 0, 1, 1, 1],
#     [0, 1, 0, 1, 0],
#     [0, 1, 1, 0, 1],
#     [1, 1, 0, 1, 0]
# ]
# couts = [
#     [0, 8, math.inf, math.inf, 2],
#     [8, math.inf, 5, 3, 4],
#     [math.inf, 5, math.inf, 2, math.inf],
#     [math.inf, 3, 2, math.inf, 2],
#     [2, 4, math.inf, 2, math.inf]
# ]


A = []
T = []
V = []
lambda_ = couts[0].copy()  # Initialisation de lambda_ avec les coûts du sommet source
pi = [None for _ in range(len(couts))]  # Initialisation de pi

for i in range(len(sommets)):
    if i != sommets_indices[source] - 1:
        T.append(i+1)  # Ajouter les sommets à T (1-indexé)
    else:
        V.append(i+1)  # Ajouter le sommet source à V (1-indexé)

for i in range(len(matrice_adjacence)):
    for j in range(len(matrice_adjacence)):
        if matrice_adjacence[i][j] == 1:
            pi[i] = None if lambda_[i] == 0 or lambda_[i] == math.inf else 1
            A.append((i+1, j+1))  # Ajouter les arcs à A (1-indexé)
           
# Fonction pour trouver le sommet de T avec le plus petit lambda different de 0
def get_i():
    min_val = math.inf
    min_index = -1
    print("T:", T,"\tlambda:", lambda_)
    
    for idx in T:
        if  lambda_[idx - 1] < min_val:
            min_val = lambda_[idx - 1]
            min_index = idx - 1
    return min_index

print("\t\tInitialisation")
print("\t\t================\n")
print(f"\tlambda = {lambda_}")
print(f"\tpi = {pi}")
print(f"\tT = {T}")
print(f"\tV = {V}\n\n")


# Iterations
iteration = 1

while T and iteration <= len(sommets):
    print(f"{iteration}e Iteration")
    print(f"________________\n")    
    i = get_i()
    
    print(f"\ti = {i+1}\tT = {T}\tV = {V}")
    
    try:
        T.remove(i+1)  # Enlever le sommet de T (1-indexé)
        V.append(i+1)  # Ajouter le sommet à V (1-indexé)
        print(f"\t\tOn enleve {i+1} de T et on ajoute à V")
        print(f"\tT = {T}\tV = {V}")
    except:
        print(f"Erreur : sommet {i+1} n'existe pas dans T")

    voisins = [j+1 for j in range(len(sommets)) if matrice_adjacence[i][j] == 1 and j+1 in T]
    print(f"\tLes voisins de {i+1} sont  dans T sont : {voisins}")

    for j in voisins:
        print(f"\tPour j = {j}")
        print(f"\t-------------")
        if matrice_adjacence[i][j-1] == 1:
            if(lambda_[j-1] > lambda_[i] + couts[i][j-1]):
                print(f"\t\tlambda({j}) > lambda({i+1}) + couts({i+1}, {j}) donc on met à jour")
                lambda_[j-1] = lambda_[i] + couts[i][j-1]
                pi[j-1] = i+1
                print(f"\t\t\tlambda({j}) = {lambda_[j-1]}")
                print(f"\t\t\tpi({j}) = {i+1}")
            else:
                print(f"\t\tlambda({j}) <= lambda({i+1}) + couts({i+1}, {j}) donc on ne met pas à jour")

        else:
            print()
    iteration += 1 
    # print()   
    
print("\n\nFin de l'algorithme")
  
print("lambda : ", lambda_)
print("pi : ", pi)


# Matrice d'adjacence du chemin le plus court 
matrice_adjacence_chemin_les_plus_court = [[0 for _ in range(len(sommets))] for _ in range(len(sommets))]
for i in range(len(sommets)):
    for j in range(len(sommets)):
        if pi[j] is not None and pi[j] == i + 1:
            matrice_adjacence_chemin_les_plus_court[i][j] = 1
# Affichage du graphe
# afficher_graphe(matrice_adjacence_chemin_les_plus_court, oriente=True)
