# Chapitre 12 — Algorithmes gloutons
## Fiche d'exercices

*Première NSI — Python 3*

---

### Exercice 1 — Rendu de monnaie

1. À l'aide de `rendu_monnaie_glouton` du cours, calculer le rendu de `47` centimes avec le système `[20, 10, 5, 2, 1]`. Combien de pièces sont utilisées ?
2. Avec le système `[1, 3, 4]` (non canonique), calculer le rendu glouton de `6`. Combien de pièces sont utilisées ?
3. Trouver, à la main, une solution utilisant **moins** de pièces que la solution gloutonne pour rendre `6` avec ce même système `[1, 3, 4]`.
4. Ce système `[1, 3, 4]` est-il canonique (c'est-à-dire l'algorithme glouton y est-il toujours optimal) ? Justifier à partir de votre réponse précédente.

### Exercice 2 — Sac à dos fractionnaire

On donne les objets suivants (nom, poids, valeur) :
```python
objets = [("A", 5, 10), ("B", 10, 15), ("C", 15, 30)]
```
et une capacité de sac de `20`.

1. Calculer le rapport valeur/poids de chacun des trois objets.
2. En appliquant la stratégie gloutonne du cours (prendre en priorité les meilleurs rapports valeur/poids), déterminer quels objets (et quelles éventuelles fractions) seraient emportés.
3. Vérifier votre réponse avec `sac_a_dos_glouton_fractionnaire` du cours.
4. Quelle est la valeur totale obtenue ? L'objet `B` est-il emporté, même partiellement ? Pourquoi ?

### Exercice 3 — Sac à dos 0/1 : construire un contre-exemple

On souhaite construire un exemple, différent de celui du cours, où l'algorithme glouton du sac à dos **0/1** (objets indivisibles) échoue à trouver la solution optimale.

1. On propose les objets `("X", 10, 10)`, `("Y", 20, 15)`, `("Z", 20, 15)`, avec une capacité de `40`. Calculer les rapports valeur/poids de chacun.
2. Appliquer `sac_a_dos_glouton_01` (adaptée du cours, sans version fractionnaire) sur cet exemple. Quels objets sont choisis, et quelle est la valeur totale obtenue ?
3. Existe-t-il une combinaison d'objets, respectant la capacité de `40`, donnant une valeur **strictement supérieure** ? Si oui, laquelle ?
4. Expliquer pourquoi ce contre-exemple confirme la limite du glouton pour le sac à dos 0/1.

### Exercice 4 — Un problème d'ordonnancement glouton

On dispose d'une liste d'activités, chacune caractérisée par une heure de début et une heure de fin, et on souhaite sélectionner le plus grand nombre possible d'activités **compatibles** (ne se chevauchant pas dans le temps), sur une seule salle.

```python
activites = [
    ("A", 1, 4), ("B", 3, 5), ("C", 0, 6),
    ("D", 5, 7), ("E", 3, 9), ("F", 5, 9), ("G", 6, 10), ("H", 8, 11),
]
```

1. Une stratégie gloutonne connue pour ce problème consiste à trier les activités par heure de **fin croissante**, puis à choisir, à chaque étape, la première activité compatible avec celles déjà choisies (dont l'heure de début est supérieure ou égale à l'heure de fin de la dernière activité retenue). Écrire une fonction `selection_activites(activites)` implémentant cette stratégie.
2. Appliquer cette fonction sur l'exemple donné, et donner la liste des activités retenues.
3. (Ce résultat, contrairement au sac à dos 0/1, est en réalité toujours **optimal** pour ce problème précis — c'est un fait connu, admis ici sans démonstration complète.)

---

## Corrigés

### Exercice 1

1. `rendu_monnaie_glouton(47, [20, 10, 5, 2, 1])` renvoie `[20, 20, 5, 2]`, soit **4 pièces**.
2. `rendu_monnaie_glouton(6, [1, 3, 4])` renvoie `[4, 1, 1]`, soit **3 pièces**.
3. `[3, 3]` (deux pièces de 3) permet de rendre `6` avec seulement **2 pièces**.
4. Ce système `[1, 3, 4]` **n'est pas canonique** : l'algorithme glouton ne donne pas toujours la solution optimale, comme le montre ce contre-exemple pour le montant `6` (3 pièces au lieu de 2 possibles).

### Exercice 2

1. Rapports valeur/poids : A = `10/5 = 2`, B = `15/10 = 1.5`, C = `30/15 = 2`.
2-3-4. A et C ont le meilleur rapport (`2`), B a le rapport le plus faible (`1.5`). La stratégie gloutonne prend d'abord A (poids 5, entier), puis C (poids 15, entier) : `5 + 15 = 20`, exactement la capacité disponible. **B n'est jamais emporté**, même partiellement, car la capacité est déjà entièrement utilisée par A et C avant même d'examiner B. Valeur totale obtenue : `10 + 30 = 40`.

### Exercice 3

1. Rapports valeur/poids : X = `10/10 = 1`, Y = `15/20 = 0.75`, Z = `15/20 = 0.75`.
2. La stratégie gloutonne (0/1) prend d'abord X (meilleur rapport, poids 10 ≤ 40), puis Y (poids `10+20=30 ≤ 40`) ; Z ne rentre plus (`30+20=50 > 40`). Valeur totale : `10 + 15 = 25`, poids utilisé : `30`.
3. La combinaison `Y + Z` (poids `20+20=40`, exactement la capacité) donne une valeur de `15+15=30`, **supérieure** à `25`.
4. Ce contre-exemple confirme la limite du glouton : en privilégiant X (meilleur rapport individuel), l'algorithme immobilise de la capacité sur un objet qui, une fois combiné avec le reste, empêche d'atteindre la meilleure combinaison globale (`Y+Z`). Le choix glouton, localement optimal (le meilleur rapport valeur/poids en premier), n'est donc pas toujours compatible avec l'optimum global lorsque les objets sont indivisibles.

### Exercice 4

1-2.
```python
def selection_activites(activites):
    activites_triees = sorted(activites, key=lambda a: a[2])   # tri par heure de fin croissante
    selection = [activites_triees[0]]
    derniere_fin = activites_triees[0][2]
    for activite in activites_triees[1:]:
        nom, debut, fin = activite
        if debut >= derniere_fin:
            selection.append(activite)
            derniere_fin = fin
    return selection

selection_activites(activites)
# [("A", 1, 4), ("D", 5, 7), ("H", 8, 11)]
```
On obtient 3 activités compatibles : A (1–4), D (5–7), H (8–11) — c'est bien la plus grande sélection possible d'activités ne se chevauchant pas pour cet exemple.
