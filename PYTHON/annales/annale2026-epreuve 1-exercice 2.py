#21 - On peut proposer pour l'échiquier deux façons de structurer les données.
# En matrice n*n (exemple m[1][b] = True
# En liste qui représente la position des reines pour chaque position dans l'ordre a,b,c,d (exemple liste = [3,1,4,2])

#22 L'avantage de la première proposition est que c'est la représentation la plus fidèle d'un échiquier, facile à lire et à comprendre
# On peut avoir un accès direct à la case que l'on veut tester pour savoir si c'est une reine ou non.
# Inconvénients : plus lourd en mémoire, retrouver les reine oblige à parcourir la matrice.
# Avantages de la seconde : Faible coût en mémoire O(n).
# Par construction, on force une seule reine par colonne.
# Inconvénient: .


echiquier_exemple = [3, 1, 4, 2]
#La liste représente un échiquier 4x4, dans l'ordre abcd on note les positions des reines
print(echiquier_exemple)


def est_sans_conflit(pos: list, new_col, new_lig) :
    for i in range (new_col):
        if pos[i] == new_lig or pos[i]+(new_col-i) == new_lig or pos[i]-(new_col-i) == new_lig :
            return False
    return True

print(est_sans_conflit(echiquier_exemple, 0, 5))


def mystere (n , col: list , pos , sol ) :
    if col == n :
        sol.append(pos.copy())
    for lig in range (n) :
        if est_sans_conflit(pos,col,lig):
            pos [ col ] = lig
            mystere (n , col +1 , pos , sol )

pos = [ -1 for _ in range (4) ]
sol = []

print (pos)
print(mystere (4 , 0 , [ -1] * 4 , []))

# sol contient [[1, 3, 0, 2], [2, 0, 3, 1]]

# Le rôle de la fonction mystère est de donner les échiquiers possible dans la variable sol à partir d'une première position de reine n sur la colonne col
# Le type est la programmation récursive, c'est à dire qu'elle s'appelle elle-même avec mystere (n , col +1 , pos , sol ), jusqu'à résolution

def est_valide(pos):
    for i in range (len(pos)):
        for j in range(i+1,len(pos)):
            if pos[i] == pos[j] or pos[i]+(j-i) == pos[j] or pos[i]-(j-i) == pos[j] :
                return False
    return True

print(est_valide([1, 3, 0, 2]))

print([1]+[2]+[3])

def inserer(val, ind, tab):
    return tab[0:ind] + [val] + tab[ind:]

print( inserer (3 , 2 , [5 , 2 , 7]))

def permutations(n):
    if n == 0 :
        return [[]]
    resultat = []
    for p in permutations(n-1):
        for i in range(len(p)+1):
            resultat.append(inserer(n, i, p))
    return sorted(resultat)
print(permutations(3))


