import math

# Données
sommets = ['s', 'a', 'b', 'c', 'd']
source = 's'

matrice_adjacence = [
    [0, 1, 0, 0, 1],
    [1, 0, 1, 1, 1],
    [0, 1, 0, 1, 0],
    [0, 1, 1, 0, 1],
    [1, 1, 0, 1, 0]
]
couts = [
    [0, 8, math.inf, math.inf, 2],
    [8, 0, 5, 3, 4],
    [math.inf, 5, 0, 2, math.inf],
    [math.inf, 3, 2, 0, 2],
    [2, 4, math.inf, 2, 0]
]

couts = [
    [math.inf, 4, 1, math.inf, 5, math.inf, math.inf],
    [math.inf, math.inf, math.inf, 4, math.inf, math.inf, math.inf],
    [math.inf, math.inf, math.inf, 2, math.inf, 8, 9],
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, 2],
    [math.inf, math.inf, math.inf, math.inf, math.inf, 3, math.inf],
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, 1],
    [math.inf, math.inf, math.inf, math.inf, math.inf, math.inf, math.inf]
]

# Initialisation
lambda_ = [math.inf] * len(sommets)
pi = [None] * len(sommets)
T = sommets.copy()
V = []

source_index = sommets.index(source)
for j in range(len(sommets)):
    if j == source_index:
        lambda_[j] = 0
        pi[j] = None
    elif matrice_adjacence[source_index][j] == 1:
        lambda_[j] = couts[source_index][j]
        pi[j] = source_index
    else:
        lambda_[j] = math.inf
        pi[j] = None


print("Initialisation")
print(f"    lambda = {lambda_}")
print(f"    pi = {pi}")
print(f"    T = {T}")
print(f"    V = {V}\n")

# Fonction pour trouver le sommet de T avec le plus petit lambda
def get_i():
    min_val = math.inf
    min_index = -1
    for idx in range(len(sommets)):
        if sommets[idx] in T and lambda_[idx] < min_val:
            min_val = lambda_[idx]
            min_index = idx
    return min_index

# Boucle principale
iteration = 1
T.remove(T[0])
while T:
    i = get_i()
    if i == -1:
        break

    print(f"{iteration}e iteration")
    print(f"    i = {sommets[i]}")

    V.append(sommets[i])
    T.remove(sommets[i])

    print(f"    T = {T}")
    print(f"    V = {V}")

    for j in range(len(sommets)):
        if matrice_adjacence[i][j] == 1 and sommets[j] in T:
            print(f"    j = {sommets[j]}")
            if lambda_[j] > lambda_[i] + couts[i][j]:
                lambda_[j] = lambda_[i] + couts[i][j]
                pi[j] = i
            print(f"        lambda = {lambda_}")
            print(f"        pi = {pi}")
    
    iteration += 1
    print()

# Résultat final
print("Résultat final :")
for i in range(len(sommets)):
    chemin = []
    current = i
    while current is not None:
        chemin.insert(0, sommets[current])
        current = pi[current]
    print(f"    {sommets[i]} : coût = {lambda_[i]}, chemin = {' → '.join(chemin)}")
