# Chapitre 5 — Les données structurées et leur traitement
## TP sur machine — Exploiter un fichier CSV avec un tableur et Python

*Seconde SNT — Python 3 — Durée indicative : 2h*

---

## Objectifs

- Ouvrir un fichier CSV dans un tableur et dans Python.
- Effectuer des recherches, filtres, tris et calculs.
- Récupérer un jeu de données ouvertes et en tirer une information.

---

## Partie A — Préparer les données

Copier le texte suivant dans un éditeur de texte (Bloc-notes) et l'enregistrer sous le nom `meteo.csv`, encodage **UTF-8**.

```
ville,region,mois,temp_moy,pluie_mm
Lille,Hauts-de-France,janvier,4.2,61
Lille,Hauts-de-France,juillet,18.6,68
Brest,Bretagne,janvier,7.1,130
Brest,Bretagne,juillet,16.4,62
Strasbourg,Grand Est,janvier,1.9,32
Strasbourg,Grand Est,juillet,20.2,72
Lyon,Auvergne-Rhône-Alpes,janvier,3.6,47
Lyon,Auvergne-Rhône-Alpes,juillet,22.1,64
Marseille,Provence-Alpes-Côte d'Azur,janvier,8.0,52
Marseille,Provence-Alpes-Côte d'Azur,juillet,25.1,9
```

*(Valeurs arrondies, à visée pédagogique.)*

**A.1.** Combien de descripteurs ? Combien d'enregistrements ?

**A.2.** Clic droit sur le fichier → Propriétés : relever ses métadonnées (taille, dates).

---

## Partie B — Avec un tableur

**B.1.** Ouvrir `meteo.csv` dans LibreOffice Calc (choisir la virgule comme séparateur et le point comme séparateur décimal si demandé).

**B.2.** Activer le filtre automatique. Afficher uniquement les données de juillet.

**B.3.** Trier les données de juillet par pluie croissante. Quelle est la ville la plus sèche en juillet ?

**B.4.** Calculer avec une formule la température moyenne des cinq villes en janvier.

---

## Partie C — Avec Python

Placer le programme Python dans le même dossier que `meteo.csv`.

```python
import csv

with open("meteo.csv", encoding="utf-8") as f:
    table = list(csv.DictReader(f))
```

**C.1.** Afficher `table[0]`, puis le nombre de lignes de `table`.

**C.2.** **Recherche.** Écrire une fonction `pluie(table, ville, mois)` qui renvoie la hauteur de pluie (en nombre) pour une ville et un mois donnés.

**C.3.** **Filtre.** Écrire une fonction `filtre_mois(table, mois)` qui renvoie la liste des lignes du mois demandé.

**C.4.** **Tri.** Trier les lignes de juillet par température décroissante avec `sorted(..., key=..., reverse=True)`. Afficher le classement.

**C.5.** **Calcul.** Écrire une fonction `ecart_temperature(table, ville)` qui renvoie la différence entre la température de juillet et celle de janvier. Quelle ville a le plus grand écart ? Le plus petit ? Expliquer à l'aide de la géographie (climat océanique / continental).

---

## Partie D — Données ouvertes

**D.1.** Sur **data.gouv.fr**, rechercher le jeu de données « Fichier des prénoms » (INSEE) ou un autre jeu de votre choix au format CSV.

**D.2.** Télécharger le fichier, l'ouvrir dans le tableur et identifier les descripteurs et le séparateur.

**D.3.** Poser une question et y répondre par un filtre, un tri ou un calcul (par exemple : en quelle année votre prénom a-t-il été le plus donné ?).

---

## Corrigé indicatif

**A.1.** 5 descripteurs, 10 enregistrements.

**B.3.** Marseille (9 mm). **B.4.** (4,2 + 7,1 + 1,9 + 3,6 + 8,0) / 5 = 4,96 °C.

```python
import csv

with open("meteo.csv", encoding="utf-8") as f:
    table = list(csv.DictReader(f))

print(table[0], len(table))

def pluie(table, ville, mois):
    for ligne in table:
        if ligne["ville"] == ville and ligne["mois"] == mois:
            return int(ligne["pluie_mm"])
    return None                        # ville ou mois absent

def filtre_mois(table, mois):
    return [ligne for ligne in table if ligne["mois"] == mois]

juillet = sorted(filtre_mois(table, "juillet"),
                 key=lambda l: float(l["temp_moy"]), reverse=True)
for l in juillet:
    print(l["ville"], l["temp_moy"])
# Marseille 25.1, Lyon 22.1, Strasbourg 20.2, Lille 18.6, Brest 16.4

def ecart_temperature(table, ville):
    t = {}
    for ligne in table:
        if ligne["ville"] == ville:
            t[ligne["mois"]] = float(ligne["temp_moy"])
    return t["juillet"] - t["janvier"]

for v in ["Lille", "Brest", "Strasbourg", "Lyon", "Marseille"]:
    print(v, round(ecart_temperature(table, v), 1))
# Lille 14.4, Brest 9.3, Strasbourg 18.3, Lyon 18.5, Marseille 17.1
```

**C.5.** Plus grand écart : Lyon (18,5 °C), très proche de Strasbourg (18,3 °C) — climats à influence continentale. Plus petit écart : Brest (9,3 °C) — climat océanique, l'océan modère les températures.
