import tkinter as tk
from tkinter import simpledialog, messagebox
import networkx as nx
import matplotlib.pyplot as plt

from graphique.dessin import afficher_graphe

ordre = 8 # Nombre de sommets du graphe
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


afficher_graphe(matrice, oriente=False)
