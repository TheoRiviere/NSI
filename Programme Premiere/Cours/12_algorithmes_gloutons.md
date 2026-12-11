# Chapitre 12 — Algorithmes gloutons

## Objectifs

- Comprendre le principe d'un algorithme glouton.
- Écrire l'algorithme du rendu de monnaie glouton, et en connaître les limites.
- Écrire une résolution gloutonne du problème du sac à dos.
- Comprendre qu'un algorithme glouton ne garantit pas toujours une solution optimale.

## Prérequis

- Tris et tableaux — chapitres 2 et 10.

---

## 1. Le principe d'un algorithme glouton

Un **algorithme glouton** (*greedy algorithm*) construit une solution à un problème d'optimisation **étape par étape**, en effectuant à chaque étape le choix qui semble **localement le meilleur** (le plus avantageux dans l'immédiat), sans jamais revenir en arrière sur les choix précédents.

Cette approche est souvent simple à mettre en œuvre et rapide à exécuter, mais elle ne garantit **pas toujours** d'obtenir la solution globalement optimale — c'est l'un des points essentiels de ce chapitre, illustré par plusieurs exemples ci-dessous.

---

## 2. Le rendu de monnaie glouton

### 2.1 Principe

Le problème : étant donné un montant à rendre et un ensemble de pièces (ou billets) disponibles en quantité illimitée, trouver une façon de rendre exactement ce montant en utilisant le **moins de pièces possible**.

La stratégie gloutonne consiste à utiliser, à chaque étape, la **plus grande pièce possible** ne dépassant pas le montant restant à rendre.

```python
def rendu_monnaie_glouton(montant, pieces_disponibles):
    pieces_disponibles = sorted(pieces_disponibles, reverse=True)
    rendu = []
    reste = montant
    for piece in pieces_disponibles:
        while reste >= piece:
            rendu.append(piece)
            reste -= piece
    return rendu, reste
```

Avec le système de pièces euro `[50, 20, 10, 5, 2, 1]`, rendre `78` centimes donne : `[50, 20, 5, 2, 1]` (5 pièces), et `reste` vaut `0` (le montant a bien été rendu intégralement).

### 2.2 Une limite importante : un contre-exemple

Avec le système de pièces `[1, 3, 4]`, la stratégie gloutonne pour rendre `6` choisit d'abord `4` (la plus grande pièce ne dépassant pas 6), puis il reste `2`, pour lequel elle choisit deux fois `1` (aucune pièce de valeur 2 ou 3 ne convient mieux dans l'immédiat après avoir pris le 4) : au total, `[4, 1, 1]`, soit **3 pièces**.

Or, la solution optimale pour ce même montant est `[3, 3]`, soit seulement **2 pièces** ! L'algorithme glouton, en faisant à chaque étape le choix localement le plus avantageux (la plus grande pièce), **passe à côté** de la solution optimale dans ce cas précis.

**Conclusion importante :** l'algorithme glouton du rendu de monnaie ne donne une solution garantie **optimale** que pour certains systèmes de pièces particuliers, dits **canoniques** (comme le système euro officiel) — mais pas pour tous les systèmes possibles. Il n'existe pas de moyen simple de vérifier a priori si un système donné est canonique sans une analyse plus poussée (hors programme ici).

---

## 3. Le problème du sac à dos

### 3.1 Version fractionnaire

Le problème du **sac à dos** : on dispose d'objets, chacun avec un poids et une valeur, et d'un sac de capacité limitée ; on veut maximiser la valeur totale des objets emportés sans dépasser la capacité.

Dans la version **fractionnaire** du problème (on peut prendre une **fraction** d'un objet, comme s'il s'agissait d'une matière divisible — de l'or en poudre, par exemple), la stratégie gloutonne consiste à privilégier les objets ayant le meilleur **rapport valeur/poids**.

```python
def sac_a_dos_glouton_fractionnaire(objets, capacite):
    """objets : liste de tuples (nom, poids, valeur)."""
    objets_tries = sorted(objets, key=lambda o: o[2] / o[1], reverse=True)
    poids_total = 0
    valeur_totale = 0
    contenu = []
    for nom, poids, valeur in objets_tries:
        if poids_total + poids <= capacite:
            contenu.append((nom, poids, valeur, 1.0))   # objet pris en entier
            poids_total += poids
            valeur_totale += valeur
        else:
            fraction = (capacite - poids_total) / poids
            if fraction > 0:
                contenu.append((nom, poids * fraction, valeur * fraction, fraction))
                valeur_totale += valeur * fraction
                poids_total = capacite
            break
    return contenu, valeur_totale
```

**Résultat remarquable :** pour la version **fractionnaire** du sac à dos, on peut démontrer que la stratégie gloutonne (prendre les objets par rapport valeur/poids décroissant) donne bien la solution **optimale**. C'est l'un des rares cas où l'approche gloutonne est garantie optimale.

### 3.2 Version 0/1 (objets indivisibles) : la limite de l'approche gloutonne

Dans la version **0/1** du problème (chaque objet est soit pris en entier, soit pas pris du tout — on ne peut pas le fractionner, ce qui est plus réaliste dans la plupart des situations concrètes), la même stratégie gloutonne (choisir les objets par rapport valeur/poids décroissant, tant qu'ils rentrent dans le sac) **ne garantit plus** la solution optimale.

```python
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
```

**Contre-exemple :** avec les objets `("or", 10, 60)`, `("argent", 20, 100)`, `("bronze", 30, 120)` (poids, valeur) et une capacité de `50` :

- Rapports valeur/poids : or = 6, argent = 5, bronze = 4.
- La stratégie gloutonne prend l'or (10) puis l'argent (20), pour un poids total de 30 ≤ 50 ; le bronze (30) ne rentre plus (30 + 30 = 60 > 50) : valeur totale obtenue = `160`.
- Pourtant, la combinaison **argent + bronze** (poids `20+30=50`, exactement la capacité) donne une valeur de `100+120 = 220`, nettement **supérieure** !

L'algorithme glouton, ayant « gaspillé » de la capacité sur l'or (rentable en rapport valeur/poids, mais empêchant ensuite de combiner argent et bronze), rate ici la solution optimale.

**Pour résoudre optimalement le sac à dos 0/1, il faut recourir à d'autres méthodes**, comme la programmation dynamique (étudiée en terminale), qui explore plus systématiquement les combinaisons possibles.

---

## 4. Quand utiliser un algorithme glouton ?

| Situation | L'approche gloutonne est-elle optimale ? |
|---|---|
| Rendu de monnaie, système canonique (ex : euros) | Oui |
| Rendu de monnaie, système quelconque | Pas toujours |
| Sac à dos fractionnaire | Oui (démontrable) |
| Sac à dos 0/1 | Pas toujours |

Un algorithme glouton reste néanmoins souvent utilisé en pratique, même lorsqu'il n'est pas garanti optimal, car il est **rapide** et **simple**, et donne fréquemment une **bonne approximation** de la solution optimale, ce qui peut suffire dans de nombreux contextes (par exemple lorsque le problème exact est trop coûteux à résoudre pour de grandes instances).

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Algorithme glouton | Fait à chaque étape le choix localement le meilleur, sans retour en arrière |
| Rendu de monnaie glouton | Optimal pour un système canonique (ex : euros), pas toujours sinon |
| Sac à dos fractionnaire | La stratégie gloutonne (rapport valeur/poids) est optimale |
| Sac à dos 0/1 | La même stratégie gloutonne n'est **pas** garantie optimale |
| Limite fondamentale | Un choix localement optimal peut empêcher d'atteindre l'optimum global |

*Ce chapitre conclut le programme de Première NSI. Bon courage pour la suite du parcours en Terminale !*
