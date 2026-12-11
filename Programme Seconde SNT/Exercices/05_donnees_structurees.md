# Chapitre 5 — Les données structurées et leur traitement
## Fiche d'exercices

*Seconde SNT*

---

### Exercice 1 — Vocabulaire

Dans la table suivante, identifier : la collection, les descripteurs, un enregistrement, la valeur du descripteur « Genre » pour le deuxième objet.

| Titre | Réalisateur | Année | Genre | Durée (min) |
|---|---|---|---|---|
| Film A | Réal. 1 | 2019 | Animation | 95 |
| Film B | Réal. 2 | 2021 | Science-fiction | 155 |
| Film C | Réal. 1 | 2023 | Animation | 102 |

### Exercice 2 — Données personnelles

Parmi ces données, lesquelles sont personnelles ? Lesquelles sont sensibles ?
a) le nom d'une personne ; b) la température à Paris le 1er janvier ; c) l'adresse IP d'un ordinateur personnel ; d) un dossier médical ; e) le nombre d'habitants d'une commune ; f) une plaque d'immatriculation ; g) une opinion religieuse.

### Exercice 3 — Écrire un CSV

Écrire le contenu du fichier CSV correspondant à la table de l'exercice 1.

### Exercice 4 — Lire un CSV

```
pays;capitale;continent
France;Paris;Europe
Japon;Tokyo;Asie
Brésil;Brasilia;Amérique
```

1. Quel est le séparateur utilisé ?
2. Combien de descripteurs et combien d'objets ce fichier contient-il ?
3. Ce fichier a-t-il été produit par un tableur en français ? Pourquoi le point-virgule est-il souvent utilisé en France ?

### Exercice 5 — Traitements à la main

On reprend la table de l'exercice 1.
1. Filtrer les films d'animation.
2. Trier les films par durée décroissante.
3. Calculer la durée moyenne des films.
4. Rechercher le réalisateur du film sorti en 2021.

### Exercice 6 — Traitements en Python

On suppose que la table de l'exercice 1 a été chargée dans une variable `films` avec `csv.DictReader` (liste de dictionnaires).

1. Écrire une boucle qui affiche le titre de tous les films sortis après 2020.
2. Pourquoi faut-il écrire `int(film["Année"]) > 2020` et non `film["Année"] > 2020` ?
3. Écrire une fonction `duree_totale(films)` qui renvoie la somme des durées.

### Exercice 7 — Métadonnées

Une élève publie sur un réseau social une photo prise dans son jardin, sans retoucher le fichier. Quelles métadonnées peuvent être contenues dans le fichier ? Quel risque cela présente-t-il ?

### Exercice 8 — Le nuage

1. Citer deux avantages et deux inconvénients du stockage dans le nuage.
2. Quelles sont les deux principales causes de consommation d'électricité d'un centre de données ?

---

## Corrigés

### Exercice 1

Collection : les films. Descripteurs : Titre, Réalisateur, Année, Genre, Durée. Un enregistrement : `Film A, Réal. 1, 2019, Animation, 95`. Valeur : « Science-fiction ».

### Exercice 2

Personnelles : a, c, d, f, g. Sensibles : d (santé), g (opinion religieuse). Non personnelles : b, e.

### Exercice 3

```
Titre,Réalisateur,Année,Genre,Durée (min)
Film A,Réal. 1,2019,Animation,95
Film B,Réal. 2,2021,Science-fiction,155
Film C,Réal. 1,2023,Animation,102
```

### Exercice 4

1. Le point-virgule.
2. 3 descripteurs, 3 objets.
3. Probablement : en France, la virgule sert de séparateur décimal (12,5), donc les tableurs utilisent le point-virgule pour séparer les valeurs.

### Exercice 5

1. Film A et Film C.
2. Film B (155), Film C (102), Film A (95).
3. (95 + 155 + 102) / 3 ≈ 117,3 minutes.
4. Réal. 2.

### Exercice 6

```python
for film in films:
    if int(film["Année"]) > 2020:
        print(film["Titre"])
```

2. Les valeurs lues dans un CSV sont des chaînes : on ne peut pas comparer une chaîne à un nombre (`TypeError`).

```python
def duree_totale(films):
    total = 0
    for film in films:
        total = total + int(film["Durée (min)"])
    return total
```

### Exercice 7

Date et heure, modèle du téléphone, et surtout les coordonnées GPS : n'importe qui peut retrouver l'adresse de son domicile. (Certains réseaux sociaux suppriment ces métadonnées, mais pas tous les services d'envoi.)

### Exercice 8

1. Avantages : accès depuis tout appareil, sauvegarde, partage, travail collaboratif. Inconvénients : dépendance à internet et au fournisseur, confidentialité, consommation d'énergie.
2. L'alimentation des serveurs et leur refroidissement.
