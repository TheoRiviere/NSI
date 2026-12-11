# Chapitre 1 — Programmation en Python
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (6 points)

**Question 1 (2 pts).** Que fait l'instruction `x = x * 2` ?

**Question 2 (2 pts).** Quelle est la différence entre une boucle `for` et une boucle `while` ? Dans quel cas utilise-t-on chacune ?

**Question 3 (2 pts).** Quelle est la différence entre `print(resultat)` et `return resultat` dans une fonction ?

---

### Partie 2 — Lire du code (6 points)

```python
def mystere(n):
    r = 0
    for i in range(1, n + 1):
        if i % 2 == 0:
            r = r + i
    return r
```

**Question 4 (3 pts).** Que renvoie `mystere(6)` ? Détailler les valeurs de `i` et `r` à chaque tour.

**Question 5 (3 pts).** Décrire en une phrase ce que calcule cette fonction.

---

### Partie 3 — Écrire du code (8 points)

**Question 6 (4 pts).** Écrire une fonction `mention(note)` qui renvoie `"Très bien"` si la note est supérieure ou égale à 16, `"Bien"` si elle est entre 14 (inclus) et 16, `"Assez bien"` entre 12 (inclus) et 14, et `"Sans mention"` sinon.

**Question 7 (4 pts).** Un smartphone perd 15 % de sa valeur chaque année. Il coûte 800 € neuf. Écrire un programme utilisant une boucle `while` qui détermine au bout de combien d'années sa valeur devient inférieure à 200 €.

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — On calcule `x * 2` (1 pt) puis on range le résultat dans `x` : la valeur de `x` est doublée (1 pt).

**Q2 (2 pts)** — `for` répète un nombre de fois connu à l'avance (1 pt) ; `while` répète tant qu'une condition est vraie, sans connaître le nombre de tours (1 pt).

**Q3 (2 pts)** — `print` affiche la valeur à l'écran mais la fonction ne la transmet pas (1 pt) ; `return` renvoie la valeur au programme appelant, qui peut la réutiliser, et termine la fonction (1 pt).

**Q4 (3 pts)** — `i = 1` : `r = 0` ; `i = 2` : `r = 2` ; `i = 3` : `r = 2` ; `i = 4` : `r = 6` ; `i = 5` : `r = 6` ; `i = 6` : `r = 12`. La fonction renvoie **12**.

**Q5 (3 pts)** — Elle calcule la somme des entiers pairs compris entre 1 et `n`.

**Q6 (4 pts)**

```python
def mention(note):
    if note >= 16:
        return "Très bien"
    elif note >= 14:
        return "Bien"
    elif note >= 12:
        return "Assez bien"
    else:
        return "Sans mention"
```

Barème : structure `if/elif/else` (2 pts), bornes correctes (1 pt), `return` (1 pt).

**Q7 (4 pts)**

```python
valeur = 800
annees = 0
while valeur >= 200:
    valeur = valeur * 0.85
    annees = annees + 1
print(annees)   # 9 ans
```

Barème : initialisation (1 pt), condition du `while` (1 pt), mise à jour correcte (coefficient 0,85) (1 pt), compteur (1 pt).
