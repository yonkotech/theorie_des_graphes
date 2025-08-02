from tkinter import simpledialog, messagebox
from graphique.dessin import afficher_graphe
from utils.fonctions import est_hamiltonien, saisir_matrice_adjacence

# Demander des informations sur le graphe
oriente = messagebox.askyesno("Type de graphe", "Le graphe est-il orienté ?")
ordre = simpledialog.askinteger("Taille", "Entrez le nombre de sommets :", minvalue=1, maxvalue=20)
matrice = saisir_matrice_adjacence(ordre, oriente=oriente) if ordre else exit(0)

messagebox.showinfo("Resultat", f"Le graphe {'est hamiltonien' if est_hamiltonien(matrice, cycle=True) else 'n\'est pas hamiltonien'}.")
afficher_graphe(matrice, oriente=oriente)
