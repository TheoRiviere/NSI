# Chapitre 12 — Algorithmes gloutons
## Évaluation

*Première NSI — Durée : 55 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (7 points)

**Question 1 (3 pts).** Qu'est-ce qu'un algorithme glouton ? Donner le principe général en une ou deux phrases.

**Question 2 (2 pts).** Un algorithme glouton donne-t-il toujours la solution optimale à un problème d'optimisation ? Justifier brièvement.

**Question 3 (2 pts).** Pour quelle version du problème du sac à dos (fractionnaire ou 0/1) la stratégie gloutonne du rapport valeur/poids est-elle démontrée optimale ?

---

### Partie 2 — Rendu de monnaie (8 points)

On considère le système de pièces `[1, 5, 7]` (non canonique).

**Question 4 (3 pts).** Dérouler l'algorithme du rendu de monnaie glouton pour le montant `11` avec ce système : donner le détail des pièces choisies à chaque étape.

**Question 5 (3 pts).** Trouver, à la main, une solution utilisant **moins** de pièces que la solution gloutonne pour ce même montant.

**Question 6 (2 pts).** Que peut-on en conclure sur le système de pièces `[1, 5, 7]` ?

---

### Partie 3 — Sac à dos et écriture de code (5 points)

On donne les objets suivants (nom, poids, valeur) : `("P", 6, 30)`, `("Q", 3, 15)`, `("R", 4, 24)`.

**Question 7 (5 pts).** Écrire une fonction `meilleur_rapport(objets)` qui renvoie le nom de l'objet ayant le meilleur rapport valeur/poids parmi une liste d'objets `(nom, poids, valeur)`. Appliquer cette fonction sur la liste ci-dessus et donner le résultat.

---

## Corrigé et barème détaillé

### Partie 1 (7 pts)

**Q1 (3 pts)** — Un algorithme glouton construit une solution étape par étape, en effectuant à chaque étape le choix localement le plus avantageux (1,5 pt), sans jamais revenir en arrière sur les choix déjà faits (1,5 pt).

**Q2 (2 pts)** — Non : un algorithme glouton ne garantit pas toujours d'obtenir la solution globalement optimale — un choix localement avantageux peut empêcher d'atteindre l'optimum global par la suite (comme illustré par le rendu de monnaie avec un système non canonique, ou le sac à dos 0/1).

**Q3 (2 pts)** — Pour la version **fractionnaire** du sac à dos (où l'on peut prendre une fraction d'un objet), la stratégie gloutonne du rapport valeur/poids décroissant est démontrée optimale.

### Partie 2 (8 pts)

**Q4 (3 pts)** — On trie les pièces par ordre décroissant : `[7, 5, 1]`. Pour rendre `11` : on prend `7` (reste `4`), puis `5` ne convient plus (`4 < 5`), donc on prend `1` quatre fois (`4×1=4`). Résultat : `[7, 1, 1, 1, 1]`, soit **5 pièces**.

**Q5 (3 pts)** — `[5, 5, 1]` (deux pièces de 5 et une pièce de 1) permet de rendre `11` avec seulement **3 pièces**, ce qui est meilleur que la solution gloutonne.

**Q6 (2 pts)** — Le système `[1, 5, 7]` **n'est pas canonique** : l'algorithme glouton n'y garantit pas toujours la solution optimale, comme le montre ce contre-exemple pour le montant `11`.

### Partie 3 (5 pts)

**Q7 (5 pts)**
```python
def meilleur_rapport(objets):
    meilleur_nom = objets[0][0]
    meilleur_ratio = objets[0][2] / objets[0][1]
    for nom, poids, valeur in objets[1:]:
        ratio = valeur / poids
        if ratio > meilleur_ratio:
            meilleur_ratio = ratio
            meilleur_nom = nom
    return meilleur_nom
```
Rapports : P = `30/6 = 5.0`, Q = `15/3 = 5.0`, R = `24/4 = 6.0`. Le meilleur rapport est celui de **R** (`6.0`). *(3 pts pour un parcours et une comparaison corrects, 2 pts pour un résultat final correct — "R".)*

---

**Barème global : 7 + 8 + 5 = 20 points.**

---

*Ceci conclut l'ensemble du programme de Première NSI. Bravo pour ce parcours complet !*
