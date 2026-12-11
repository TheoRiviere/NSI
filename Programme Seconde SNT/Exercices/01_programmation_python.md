# Chapitre 1 — Programmation en Python
## Fiche d'exercices

*Seconde SNT — Python 3*

---

### Exercice 1 — Prévoir l'affichage

Sans ordinateur, donner la valeur de chaque variable à la fin du programme.

```python
a = 3
b = a + 2
a = b * 2
b = b - a
```

### Exercice 2 — Conversion de durée

Écrire un programme qui demande un nombre de secondes et affiche la durée correspondante en heures, minutes et secondes (par exemple `3725` → `1 h 2 min 5 s`). On utilisera `//` (quotient entier) et `%` (reste).

### Exercice 3 — Tarif de cinéma

Un cinéma pratique les tarifs suivants : 5 € pour les moins de 14 ans, 7,50 € pour les 14-25 ans, 10 € au-delà. Écrire une fonction `tarif(age)` qui renvoie le prix d'une place.

### Exercice 4 — Table de multiplication

1. Écrire une boucle `for` qui affiche la table de multiplication de 7 (de `7 x 1` à `7 x 10`).
2. Transformer ce programme en une fonction `table(n)` qui affiche la table de `n`.

### Exercice 5 — Boucle `while`

Un forfait mobile coûte 20 € par mois. Léa dispose de 150 €.

1. Écrire un programme utilisant une boucle `while` qui calcule le nombre de mois complets qu'elle peut payer.
2. Pourquoi une boucle `for` serait-elle moins naturelle ici ?

### Exercice 6 — Trouver l'erreur

Le programme suivant doit afficher la somme des entiers de 1 à 10 (soit 55). Trouver et corriger les erreurs.

```python
somme = 0
for i in range(1, 10)
    somme = somme + i
print(somme)
```

### Exercice 7 — Moyenne d'une liste

Écrire une fonction `moyenne(liste)` qui renvoie la moyenne des nombres d'une liste non vide, **sans** utiliser `sum`.

---

## Corrigés

### Exercice 1

`a = 3`, `b = 5`, puis `a = 10`, puis `b = 5 - 10 = -5`. À la fin : `a = 10`, `b = -5`.

### Exercice 2

```python
duree = int(input("Nombre de secondes : "))
h = duree // 3600
m = (duree % 3600) // 60
s = duree % 60
print(h, "h", m, "min", s, "s")
```

### Exercice 3

```python
def tarif(age):
    if age < 14:
        return 5
    elif age <= 25:
        return 7.5
    else:
        return 10
```

### Exercice 4

```python
def table(n):
    for i in range(1, 11):
        print(n, "x", i, "=", n * i)

table(7)
```

### Exercice 5

```python
argent = 150
mois = 0
while argent >= 20:
    argent = argent - 20
    mois = mois + 1
print(mois)   # 7 mois (il reste 10 €)
```

On ne connaît pas à l'avance le nombre de répétitions : c'est la condition « il reste assez d'argent » qui arrête la boucle, d'où le `while`.

### Exercice 6

Il manque `:` après `range(1, 10)`, et `range(1, 10)` s'arrête à 9 : il faut `range(1, 11)`.

```python
somme = 0
for i in range(1, 11):
    somme = somme + i
print(somme)   # 55
```

### Exercice 7

```python
def moyenne(liste):
    total = 0
    for x in liste:
        total = total + x
    return total / len(liste)
```
