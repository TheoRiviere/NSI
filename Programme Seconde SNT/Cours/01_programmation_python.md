# Chapitre 1 — Programmation en Python (partie transversale)

## Objectifs

- Utiliser des variables et l'affectation.
- Écrire des séquences d'instructions, des instructions conditionnelles et des boucles (bornées et non bornées).
- Définir et appeler des fonctions.
- Écrire et mettre au point de petits programmes pour répondre à un problème ou modéliser un phénomène.

## Place dans le programme

Le programme de SNT précise que la programmation est **transversale** : elle n'est pas un thème à part entière, mais un outil mobilisé dans les sept thèmes (traitement de tables de données, d'images, objets connectés, graphes…). Le langage utilisé est **Python 3**.

| Contenus (BO) | Capacités attendues |
|---|---|
| Affectations, variables | Écrire et développer des programmes pour répondre à des problèmes et modéliser des phénomènes physiques, économiques et sociaux |
| Séquences d'instructions | |
| Instructions conditionnelles | |
| Boucles bornées et non bornées | |
| Définitions et appels de fonctions | |

---

## 1. Variables et affectation

Une **variable** est un nom qui désigne une valeur stockée en mémoire. L'**affectation** se note `=` en Python : on évalue d'abord l'expression de droite, puis on associe le résultat au nom de gauche.

```python
prix = 12.5          # un nombre décimal (float)
quantite = 3         # un entier (int)
nom = "clé USB"      # une chaîne de caractères (str)
total = prix * quantite
print("Total :", total)     # Total : 37.5
```

**Attention :** `=` n'est pas le « égal » des mathématiques. L'instruction `n = n + 1` signifie : « calculer `n + 1`, puis ranger le résultat dans `n` ».

### Types de base

| Type | Exemple | Remarque |
|---|---|---|
| `int` | `42` | entier |
| `float` | `3.14` | nombre à virgule (le séparateur est le **point**) |
| `str` | `"bonjour"` | texte, entre guillemets |
| `bool` | `True`, `False` | valeur de vérité |

La fonction `type(x)` donne le type d'une valeur. `int("12")` convertit une chaîne en entier, `str(12)` fait l'inverse.

### Entrées et sorties

```python
age = int(input("Quel âge as-tu ? "))   # input renvoie toujours une chaîne
print("Dans 10 ans tu auras", age + 10, "ans")
```

---

## 2. Séquence d'instructions

Les instructions s'exécutent **dans l'ordre**, de haut en bas. Échanger deux variables illustre l'importance de cet ordre :

```python
a = 5
b = 8
temp = a     # on sauvegarde a
a = b
b = temp     # a vaut 8, b vaut 5
```

---

## 3. Instructions conditionnelles

```python
temperature = 23
if temperature > 25:
    print("Il fait chaud")
elif temperature > 15:
    print("Il fait doux")
else:
    print("Il fait frais")
```

- Les deux-points `:` et l'**indentation** (4 espaces) délimitent les blocs : elle fait partie de la syntaxe.
- Opérateurs de comparaison : `==`, `!=`, `<`, `<=`, `>`, `>=`.
- Opérateurs logiques : `and`, `or`, `not`.

---

## 4. Boucles

### 4.1 Boucle bornée : `for`

On l'utilise quand on connaît **à l'avance** le nombre de répétitions.

```python
for i in range(5):        # i prend les valeurs 0, 1, 2, 3, 4
    print(i, "au carré vaut", i ** 2)
```

`range(a, b)` va de `a` inclus à `b` **exclu** ; `range(a, b, p)` avance avec un pas `p`.

On peut aussi parcourir directement une chaîne ou une liste :

```python
for lettre in "SNT":
    print(lettre)
```

### 4.2 Boucle non bornée : `while`

On l'utilise quand on répète **tant qu'une condition est vraie**, sans connaître le nombre de tours.

```python
capital = 1000
annees = 0
while capital < 2000:
    capital = capital * 1.05    # placement à 5 % par an
    annees = annees + 1
print("Capital doublé en", annees, "ans")   # 15 ans
```

**Piège classique :** si la condition ne devient jamais fausse, la boucle est **infinie**. Il faut vérifier que le corps de la boucle fait évoluer la condition.

---

## 5. Fonctions

Une **fonction** regroupe des instructions sous un nom, prend des **paramètres** et peut **renvoyer** un résultat avec `return`.

```python
def imc(masse, taille):
    """Renvoie l'indice de masse corporelle."""
    return masse / taille ** 2

resultat = imc(70, 1.75)      # appel de la fonction
print(round(resultat, 1))     # 22.9
```

- `def` définit la fonction ; elle ne s'exécute qu'au moment de l'**appel**.
- `return` renvoie une valeur et **termine** la fonction ; `print` se contente d'afficher.
- La chaîne entre `"""` (docstring) documente la fonction.

### Fonction avec condition et boucle

```python
def est_premier(n):
    if n < 2:
        return False
    for d in range(2, n):
        if n % d == 0:      # % : reste de la division entière
            return False
    return True
```

---

## 6. Listes (pour aller plus loin)

Les listes ne figurent pas explicitement au BO de SNT mais sont indispensables dans les thèmes « données » et « photographie ».

```python
notes = [12, 15, 9, 17]
notes.append(14)             # ajout en fin de liste
print(len(notes))            # 5
print(notes[0])              # 12 (les indices commencent à 0)
somme = 0
for n in notes:
    somme = somme + n
print(somme / len(notes))    # moyenne : 13.4
```

---

## 7. Modéliser un phénomène

Exemple : évolution d'une population de bactéries qui double toutes les 20 minutes.

```python
population = 100
temps = 0                       # en minutes
while population < 1_000_000:
    population = population * 2
    temps = temps + 20
print("Un million dépassé après", temps, "minutes")   # 280 minutes
```

---

## 8. Mettre au point un programme

| Type d'erreur | Exemple | Message Python |
|---|---|---|
| Syntaxe | oubli du `:` après `if` | `SyntaxError` |
| Indentation | bloc mal décalé | `IndentationError` |
| Nom inconnu | variable mal orthographiée | `NameError` |
| Type | `"3" + 2` | `TypeError` |
| Logique | `range(1, 10)` au lieu de `range(1, 11)` | aucun : le résultat est faux |

Méthodes : lire le message d'erreur (il indique la ligne), ajouter des `print` pour suivre les valeurs, tester sur des cas simples dont on connaît la réponse.

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Affectation | `x = expr` : on calcule à droite, on range à gauche |
| Conditionnelle | `if / elif / else`, blocs délimités par l'indentation |
| Boucle bornée | `for i in range(n)` : nombre de tours connu |
| Boucle non bornée | `while condition` : attention aux boucles infinies |
| Fonction | `def`, paramètres, `return` ; s'exécute à l'appel |
