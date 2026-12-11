# Chapitre 1 — Programmation en Python
## TP sur machine — Simuler et modéliser

*Seconde SNT — Python 3 — Durée indicative : 1h30*

---

## Objectifs

- Écrire des fonctions utilisant conditions et boucles.
- Utiliser un programme pour modéliser un phénomène et répondre à une question chiffrée.

Environnement : Thonny, EduPython, Capytale ou tout éditeur Python 3.

---

## Partie A — Le juste prix

**A.1.** À l'aide du module `random` (`random.randint(1, 100)` renvoie un entier aléatoire entre 1 et 100 inclus), écrire un programme qui choisit un nombre secret.

**A.2.** Le programme demande des propositions au joueur et répond « trop grand » ou « trop petit » jusqu'à ce que le nombre soit trouvé. Quelle boucle faut-il utiliser ? Pourquoi ?

**A.3.** Afficher à la fin le nombre de tentatives.

**A.4.** Quelle stratégie permet de toujours trouver en 7 essais au plus ? (indication : couper l'intervalle en deux à chaque fois)

---

## Partie B — Modéliser une épidémie simple

On modélise la propagation d'une rumeur dans un lycée de 1 200 élèves : chaque jour, le nombre de personnes au courant est multiplié par 1,5, sans dépasser l'effectif du lycée.

**B.1.** Écrire une fonction `jours_pour_tous(depart, effectif, taux)` qui renvoie le nombre de jours nécessaires pour que tout le lycée soit au courant, en partant de `depart` personnes.

**B.2.** Combien de jours faut-il en partant de 2 personnes avec un taux de 1,5 ? Et avec un taux de 2 ?

**B.3.** Afficher, jour par jour, le nombre de personnes au courant (arrondi à l'entier inférieur avec `int`).

---

## Partie C — Fonctions mathématiques utiles

**C.1.** Écrire une fonction `est_bissextile(annee)` : une année est bissextile si elle est divisible par 4 mais pas par 100, ou si elle est divisible par 400.

**C.2.** Tester : 2024 (oui), 1900 (non), 2000 (oui), 2026 (non).

**C.3.** Écrire une fonction `nb_bissextiles(debut, fin)` qui compte les années bissextiles entre `debut` et `fin` inclus. Combien y en a-t-il entre 1901 et 2000 ?

---

## Corrigé indicatif

```python
import random

# --- Partie A ---
secret = random.randint(1, 100)
essais = 0
trouve = False
while not trouve:
    prop = int(input("Proposition : "))
    essais = essais + 1
    if prop > secret:
        print("Trop grand")
    elif prop < secret:
        print("Trop petit")
    else:
        trouve = True
print("Gagné en", essais, "essais")
# On ne connaît pas le nombre de tours : boucle while.
# Stratégie dichotomique : proposer le milieu de l'intervalle restant ;
# 2**7 = 128 >= 100, donc 7 essais suffisent toujours.

# --- Partie B ---
def jours_pour_tous(depart, effectif, taux):
    personnes = depart
    jours = 0
    while personnes < effectif:
        personnes = min(personnes * taux, effectif)
        jours = jours + 1
        print("Jour", jours, ":", int(personnes))
    return jours

print(jours_pour_tous(2, 1200, 1.5))   # 16 jours
print(jours_pour_tous(2, 1200, 2))     # 10 jours

# --- Partie C ---
def est_bissextile(annee):
    return (annee % 4 == 0 and annee % 100 != 0) or annee % 400 == 0

def nb_bissextiles(debut, fin):
    n = 0
    for a in range(debut, fin + 1):
        if est_bissextile(a):
            n = n + 1
    return n

print(nb_bissextiles(1901, 2000))   # 25
```
