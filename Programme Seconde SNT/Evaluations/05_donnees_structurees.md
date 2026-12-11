# Chapitre 5 — Les données structurées et leur traitement
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (7 points)

**Question 1 (2 pts).** Qu'est-ce qu'une donnée personnelle ? Donner un exemple de donnée personnelle qui n'est pas un nom.

**Question 2 (2 pts).** Qu'est-ce qu'une métadonnée ? Donner deux exemples pour une photographie.

**Question 3 (1 pt).** Que signifie le sigle RGPD ? Citer un droit qu'il accorde.

**Question 4 (2 pts).** Pourquoi les centres de données consomment-ils beaucoup d'électricité ? Donner un ordre de grandeur de leur part dans la consommation mondiale.

---

### Partie 2 — Analyse d'un fichier (7 points)

```
id,espece,poids_kg,longueur_cm,zoo
1,Panda,98,150,Beauval
2,Girafe,820,480,Thoiry
3,Panda,105,160,Beauval
4,Lion,190,250,Thoiry
5,Girafe,760,450,Beauval
```

**Question 5 (2 pts).** Quel est le format de ce fichier ? Combien contient-il de descripteurs et d'enregistrements ?

**Question 6 (1 pt).** Quelle est la valeur du descripteur `zoo` pour l'animal d'identifiant 4 ?

**Question 7 (4 pts).** Sans ordinateur :
a) Filtrer les animaux du zoo de Beauval.
b) Trier tous les animaux par poids croissant (donner les `id`).
c) Calculer le poids moyen des girafes.

---

### Partie 3 — Python (6 points)

Le fichier précédent est chargé dans la variable `animaux` (liste de dictionnaires) avec `csv.DictReader`.

**Question 8 (3 pts).** Écrire une fonction `compter(animaux, espece)` qui renvoie le nombre d'animaux de l'espèce donnée.

**Question 9 (3 pts).** Écrire une fonction `plus_lourd(animaux)` qui renvoie l'espèce de l'animal le plus lourd.

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — Information permettant d'identifier directement ou indirectement une personne physique (1 pt). Exemple : adresse IP, numéro de téléphone, photo, plaque d'immatriculation (1 pt).

**Q2 (2 pts)** — Donnée décrivant un fichier (« donnée sur les données ») (1 pt). Exemples : date de prise de vue, modèle d'appareil, coordonnées GPS, dimensions (1 pt).

**Q3 (1 pt)** — Règlement général sur la protection des données ; droit d'accès, de rectification, à l'effacement, à la portabilité, au consentement.

**Q4 (2 pts)** — Alimentation des serveurs et refroidissement (1 pt) ; de l'ordre de 1 à 2 % de l'électricité mondiale (1 pt).

**Q5 (2 pts)** — CSV (séparateur virgule) (1 pt) ; 5 descripteurs et 5 enregistrements (1 pt).

**Q6 (1 pt)** — Thoiry.

**Q7 (4 pts)** — a) id 1, 3, 5 (1 pt). b) 1 (98), 3 (105), 4 (190), 5 (760), 2 (820) (1,5 pt). c) (820 + 760) / 2 = 790 kg (1,5 pt).

**Q8 (3 pts)**

```python
def compter(animaux, espece):
    n = 0
    for a in animaux:
        if a["espece"] == espece:
            n = n + 1
    return n
```

**Q9 (3 pts)**

```python
def plus_lourd(animaux):
    meilleur = animaux[0]
    for a in animaux:
        if int(a["poids_kg"]) > int(meilleur["poids_kg"]):
            meilleur = a
    return meilleur["espece"]
```

Barème : parcours (1 pt), conversion `int` (1 pt), mise à jour du maximum et renvoi (1 pt).
