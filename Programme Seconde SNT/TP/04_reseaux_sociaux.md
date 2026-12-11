# Chapitre 4 — Les réseaux sociaux
## TP sur machine — Calculer les caractéristiques d'un graphe en Python

*Seconde SNT — Python 3 — Durée indicative : 1h30*

---

## Objectifs

- Représenter un réseau social par un dictionnaire Python.
- Calculer distances, excentricités, diamètre, rayon et centre.
- Observer l'effet « petit monde » sur un grand graphe aléatoire.

---

## Partie A — Représenter le graphe

On reprend le réseau du cours :

```python
graphe = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D", "F"],
    "F": ["E"],
}
```

**A.1.** Afficher la liste des amis de `"D"`, puis leur nombre.

**A.2.** Écrire une fonction `nb_amis(graphe, s)` qui renvoie le nombre d'amis du sommet `s`. Quel sommet a le plus d'amis ?

**A.3.** Écrire une fonction `sont_amis(graphe, s1, s2)` qui renvoie `True` si `s1` et `s2` sont voisins.

---

## Partie B — Distances

On donne la fonction suivante, qui calcule la distance d'un sommet à tous les autres (parcours « en largeur » : on explore d'abord les amis, puis les amis des amis, etc.).

```python
def distances(graphe, depart):
    dist = {depart: 0}
    a_traiter = [depart]
    while len(a_traiter) > 0:
        s = a_traiter.pop(0)          # on retire le premier de la file
        for voisin in graphe[s]:
            if voisin not in dist:
                dist[voisin] = dist[s] + 1
                a_traiter.append(voisin)
    return dist
```

**B.1.** Exécuter `distances(graphe, "A")` et vérifier le résultat avec le tableau du cours.

**B.2.** Écrire une fonction `excentricite(graphe, s)` qui renvoie la plus grande valeur du dictionnaire `distances(graphe, s)` (on pourra utiliser `max` sur `.values()`).

**B.3.** Écrire les fonctions `diametre(graphe)`, `rayon(graphe)` et `centre(graphe)`. Vérifier : diamètre 4, rayon 2, centre `["D"]`.

---

## Partie C — Un réseau de classe

**C.1.** Construire le graphe de l'exercice 3 de la fiche (Léa, Tom, Inès, Sam, Noé, Lou, Max) et vérifier vos réponses de la fiche à l'aide du programme.

**C.2.** Ajouter un lien d'amitié entre Inès et Max. Comment évoluent le diamètre, le rayon et le centre ?

---

## Partie D — Le petit monde

**D.1.** Écrire une fonction `graphe_aleatoire(n, k)` qui crée un graphe de `n` sommets numérotés de 0 à `n-1`, où chaque sommet est relié à `k` sommets choisis au hasard (en évitant de se relier à soi-même et en ajoutant le lien dans les deux sens).

**D.2.** Pour `n = 1000` et `k = 5`, calculer le diamètre. Le comparer au nombre de sommets. Que constate-t-on ?

**D.3.** (Bonus) Calculer la distance moyenne entre deux sommets.

---

## Corrigé indicatif

```python
import random

graphe = {
    "A": ["B", "C"], "B": ["A", "D"], "C": ["A", "D"],
    "D": ["B", "C", "E"], "E": ["D", "F"], "F": ["E"],
}

def nb_amis(graphe, s):
    return len(graphe[s])

def sont_amis(graphe, s1, s2):
    return s2 in graphe[s1]

def distances(graphe, depart):
    dist = {depart: 0}
    a_traiter = [depart]
    while len(a_traiter) > 0:
        s = a_traiter.pop(0)
        for voisin in graphe[s]:
            if voisin not in dist:
                dist[voisin] = dist[s] + 1
                a_traiter.append(voisin)
    return dist

def excentricite(graphe, s):
    return max(distances(graphe, s).values())

def diametre(graphe):
    return max(excentricite(graphe, s) for s in graphe)

def rayon(graphe):
    return min(excentricite(graphe, s) for s in graphe)

def centre(graphe):
    r = rayon(graphe)
    return [s for s in graphe if excentricite(graphe, s) == r]

print(diametre(graphe), rayon(graphe), centre(graphe))   # 4 2 ['D']

classe = {
    "Léa": ["Tom", "Sam"], "Tom": ["Léa", "Inès", "Noé"],
    "Inès": ["Tom"], "Sam": ["Léa", "Noé"],
    "Noé": ["Tom", "Sam", "Lou"], "Lou": ["Noé", "Max"], "Max": ["Lou"],
}
print(diametre(classe), rayon(classe), centre(classe))   # 4 2 ['Noé']
classe["Inès"].append("Max")
classe["Max"].append("Inès")
print(diametre(classe), rayon(classe), centre(classe))   # 3 2 ['Tom', 'Noé']

def graphe_aleatoire(n, k):
    g = {i: [] for i in range(n)}
    for i in range(n):
        for _ in range(k):
            j = random.randint(0, n - 1)
            if j != i and j not in g[i]:
                g[i].append(j)
                g[j].append(i)
    return g

g = graphe_aleatoire(1000, 5)
print(diametre(g))   # de l'ordre de 6 à 8 pour 1000 sommets : très petit !
```

**D.2.** Le diamètre (de l'ordre de 6 à 8) est minuscule comparé aux 1 000 sommets : c'est l'effet petit monde. Le calcul de toutes les excentricités prend quelques secondes.
