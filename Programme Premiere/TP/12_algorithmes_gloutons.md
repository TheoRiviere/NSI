# Chapitre 12 — Algorithmes gloutons
## TP sur machine — Mesurer les limites de l'approche gloutonne

*Première NSI — Python 3 — Durée indicative : 1h30 à 2h*

---

## Objectifs

- Comparer systématiquement une solution gloutonne à la solution optimale (obtenue par recherche exhaustive ou programmation dynamique).
- Mesurer, sur de nombreux exemples aléatoires, la fréquence à laquelle l'approche gloutonne échoue à être optimale.

---

## Partie A — Sac à dos 0/1 : glouton contre recherche exhaustive

**A.1.** Recopier `sac_a_dos_glouton_01` du cours (ou de la fiche d'exercices).

**A.2.** Écrire une fonction `sac_a_dos_exhaustif(objets, capacite)` qui teste **toutes les combinaisons possibles** d'objets (indication : le module `itertools` propose une fonction `combinations(iterable, taille)`, qu'il faudra appeler pour toutes les tailles de `0` à `len(objets)`), et renvoie la meilleure combinaison valide (poids ne dépassant pas la capacité) ainsi que sa valeur.

**A.3.** Générer aléatoirement 30 jeux de données différents (entre 3 et 8 objets chacun, poids et valeurs aléatoires, capacité aléatoire), et pour chacun, comparer la valeur obtenue par l'algorithme glouton à la valeur optimale obtenue par recherche exhaustive.

**A.4.** Sur combien de ces 30 jeux de données le résultat glouton est-il strictement inférieur à l'optimal ? Le résultat glouton est-il, au moins, toujours **inférieur ou égal** à l'optimal (jamais supérieur) ? Pourquoi cela devrait-il forcément être le cas ?

---

## Partie B — Rendu de monnaie : glouton contre programmation dynamique

**B.1.** Recopier `rendu_monnaie_glouton` du cours.

**B.2.** Écrire une fonction `rendu_monnaie_optimal(montant, pieces)` qui calcule le rendu optimal (le plus petit nombre de pièces) par **programmation dynamique** : on calcule, pour chaque montant `m` de `0` à `montant`, le nombre minimal de pièces nécessaires (`dp[m]`), en essayant chaque pièce disponible (`dp[m] = min(dp[m-p] + 1)` pour chaque pièce `p <= m`), et l'on retrouve ensuite la composition exacte du rendu en mémorisant, pour chaque montant, quelle pièce a permis d'atteindre le minimum.

**B.3.** Pour le système non canonique `[1, 3, 4]`, comparer, pour chaque montant de `1` à `19`, le nombre de pièces obtenu par la méthode gloutonne et par la méthode optimale. Afficher uniquement les montants pour lesquels les deux méthodes **diffèrent**.

**B.4.** Refaire la même comparaison avec le système euro officiel `[1, 2, 5, 10, 20, 50]`, pour des montants de `1` à `99`. Combien de montants donnent un résultat différent entre les deux méthodes ? Qu'en déduisez-vous sur ce système de pièces ?

---

## Corrigé indicatif

```python
from itertools import combinations
import random

# --- Partie A ---
def sac_a_dos_glouton_01(objets, capacite):
    objets_tries = sorted(objets, key=lambda o: o[2] / o[1], reverse=True)
    poids_total = 0
    valeur_totale = 0
    choisis = []
    for nom, poids, valeur in objets_tries:
        if poids_total + poids <= capacite:
            choisis.append(nom)
            poids_total += poids
            valeur_totale += valeur
    return choisis, valeur_totale

def sac_a_dos_exhaustif(objets, capacite):
    meilleure_valeur = 0
    meilleure_combo = []
    for taille in range(len(objets) + 1):
        for combo in combinations(objets, taille):
            poids = sum(objet[1] for objet in combo)
            valeur = sum(objet[2] for objet in combo)
            if poids <= capacite and valeur > meilleure_valeur:
                meilleure_valeur = valeur
                meilleure_combo = [objet[0] for objet in combo]
    return meilleure_combo, meilleure_valeur


random.seed(0)
nb_cas_sous_optimaux = 0
nb_tests = 30

for _ in range(nb_tests):
    n = random.randint(3, 8)
    objets = [(f"objet{i}", random.randint(1, 20), random.randint(1, 50)) for i in range(n)]
    capacite = random.randint(10, 40)

    _, valeur_glouton = sac_a_dos_glouton_01(objets, capacite)
    _, valeur_optimale = sac_a_dos_exhaustif(objets, capacite)

    assert valeur_glouton <= valeur_optimale   # le glouton ne peut jamais faire MIEUX que l'optimal
    if valeur_glouton < valeur_optimale:
        nb_cas_sous_optimaux += 1

print(f"{nb_cas_sous_optimaux} / {nb_tests} cas où le glouton est strictement sous-optimal")
# Résultat obtenu (avec la graine 0) : 6 / 30 cas sous-optimaux, soit 20% environ


# --- Partie B ---
def rendu_monnaie_glouton(montant, pieces_disponibles):
    pieces_disponibles = sorted(pieces_disponibles, reverse=True)
    rendu = []
    reste = montant
    for piece in pieces_disponibles:
        while reste >= piece:
            rendu.append(piece)
            reste -= piece
    return rendu

def rendu_monnaie_optimal(montant, pieces):
    INFINI = float("inf")
    nb_minimal = [0] + [INFINI] * montant
    derniere_piece = [None] * (montant + 1)
    for m in range(1, montant + 1):
        for piece in pieces:
            if piece <= m and nb_minimal[m - piece] + 1 < nb_minimal[m]:
                nb_minimal[m] = nb_minimal[m - piece] + 1
                derniere_piece[m] = piece

    rendu = []
    m = montant
    while m > 0:
        piece = derniere_piece[m]
        rendu.append(piece)
        m -= piece
    return rendu


print("\nSystème [1, 3, 4] — montants où glouton et optimal diffèrent :")
for montant in range(1, 20):
    r_glouton = rendu_monnaie_glouton(montant, [1, 3, 4])
    r_optimal = rendu_monnaie_optimal(montant, [1, 3, 4])
    if len(r_glouton) != len(r_optimal):
        print(f"  montant {montant} : glouton = {len(r_glouton)} pièces, optimal = {len(r_optimal)} pièces")

print("\nSystème euro [1, 2, 5, 10, 20, 50] — montants où glouton et optimal diffèrent :")
nb_differences = 0
for montant in range(1, 100):
    r_glouton = rendu_monnaie_glouton(montant, [1, 2, 5, 10, 20, 50])
    r_optimal = rendu_monnaie_optimal(montant, [1, 2, 5, 10, 20, 50])
    if len(r_glouton) != len(r_optimal):
        nb_differences += 1
        print(f"  montant {montant} : glouton = {len(r_glouton)} pièces, optimal = {len(r_optimal)} pièces")

print(f"\nNombre total de différences sur 1 à 99 : {nb_differences}")
```

**Réponse B.4 attendue :** avec le système euro `[1, 2, 5, 10, 20, 50]`, on constate qu'**aucun** montant entre 1 et 99 ne donne de résultat différent entre la méthode gloutonne et la méthode optimale (0 différence) : cela confirme, sur cette plage de montants testée expérimentalement, que le système de pièces euro est bien **canonique** (comme annoncé dans le cours), contrairement au système `[1, 3, 4]` qui présente plusieurs montants où le glouton n'est pas optimal.
