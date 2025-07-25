from tkinter import messagebox, simpledialog
import tkinter as tk


def est_hamiltonien(matrice, cycle=False):
    n = len(matrice)

    def dfs(start, u, depth, visited):
        if depth == n:
            return (not cycle) or matrice[u][start] == 1  # cycle ? on revient au départ
        for v in range(n):
            if not visited[v] and matrice[u][v] == 1:
                visited[v] = True
                if dfs(start, v, depth + 1, visited):
                    return True
                visited[v] = False
        return False

    for s in range(n):  # on essaie tous les sommets comme départ
        visited = [False] * n
        visited[s] = True
        if dfs(s, s, 1, visited):
            return True
    return False

def saisir_matrice_adjacence(ordre, oriente=False):
    """Demande à l'utilisateur de saisir une matrice d'adjacence pour un graphe."""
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
