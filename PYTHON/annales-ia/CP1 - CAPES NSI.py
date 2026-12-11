## Partie A
# Problème 1
planeur = [[0, 1, 0, 0, 0, 0],
           [0, 0, 1, 0, 0, 0],
           [1, 1, 1, 0, 0, 0],
           [0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0]]

print(planeur[0])
print(len(planeur))

def nb_voisines(grille, i, j):
    nb = 0
    for k in (-1, 0, 1):
        for l in (-1, 0, 1):
            if ((k, l) != (0,0)):
                a, b = i + k, j + l
                if (a >= 0 and a <len(grille)) and (b >= 0 and b <len(grille[0])):
                    nb += grille[a][b]
    return nb

def generation_suivante(grille):
    L, C = len(grille), len(grille[0])
    nouvelle = [[0] * C for _ in range(L)]
    for i in range(L):
        for j in range(C):
            v = nb_voisines(grille, i, j)
            if grille[i][j] == 1:
                nouvelle[i][j] = 1 if v in (2, 3) else 0
            else:
                nouvelle[i][j] = 1 if v == 3 else 0
    return nouvelle
# On ne peut pas modifier la grille en place cellule par cellule car sinon les cellules déjà mises à jour fausseraient le comptage.

planeur = [[0, 1, 0, 0, 0, 0],
           [0, 0, 1, 0, 0, 0],
           [1, 1, 1, 0, 0, 0],
           [0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0],
           [0, 0, 0, 0, 0, 0]]

def decale(grille, di, dj):
    L, C = len(grille), len(grille[0])
    resultat = [[0]*C for _ in range(L)]
    for i in range (L):
        for j in range (C):
            i_source = i - di
            j_source = j - dj
            if 0 <= i_source < L and 0 <= j_source < C:
                resultat[i][j] = grille[i_source][j_source]
    return resultat

g = planeur
for _ in range(4):
    g = generation_suivante(g)
print(g == decale(planeur, 1, 1))
