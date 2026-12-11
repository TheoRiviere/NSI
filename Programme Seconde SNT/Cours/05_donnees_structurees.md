# Chapitre 5 — Les données structurées et leur traitement

## Objectifs

- Définir une donnée, une donnée personnelle, un descripteur, une collection.
- Identifier les principaux formats de données, en particulier le format CSV.
- Retrouver les métadonnées d'un fichier.
- Réaliser des opérations de recherche, de filtre, de tri et de calcul sur une table, avec un tableur ou en Python.
- Utiliser des données ouvertes et un stockage dans le nuage.
- Connaître les ordres de grandeur de la consommation énergétique des centres de données.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Données | Définir une donnée personnelle. Identifier les principaux formats et représentations de données |
| Données structurées | Identifier les différents descripteurs d'un objet. Distinguer la valeur d'une donnée de son descripteur. Utiliser un site de données ouvertes, pour sélectionner et récupérer des données |
| Traitement de données structurées | Réaliser des opérations de recherche, filtre, tri ou calcul sur une ou plusieurs tables |
| Métadonnées | Retrouver les métadonnées d'un fichier personnel |
| Données dans le nuage (*cloud*) | Utiliser un support de stockage dans le nuage. Partager des fichiers, paramétrer des modes de synchronisation. Identifier les principales causes de la consommation énergétique des centres de données ainsi que leur ordre de grandeur |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1725 | Basile Bouchon utilise un ruban perforé pour commander un métier à tisser |
| 1890 | Herman Hollerith traite le recensement américain avec des **cartes perforées** (son entreprise deviendra IBM) |
| 1970 | Edgar F. Codd invente le **modèle relationnel** des bases de données |
| 1978 | Loi française **Informatique et Libertés**, création de la CNIL |
| 1979 | **VisiCalc**, premier tableur pour micro-ordinateur |
| 2009-2011 | Portails de **données ouvertes** : data.gov (États-Unis, 2009), data.gouv.fr (France, 2011) |
| 2018 | Entrée en application du **RGPD** |
| Années 2010-2020 | *Big data* et informatique en nuage ; explosion du volume de données produites |

---

## 1. Données et données structurées

Une **donnée** est une valeur décrivant un objet, une personne, un événement : un nom, une date, une température…

Des données sont **structurées** lorsqu'elles sont organisées selon un même modèle. On les présente sous forme de **table** :

| Nom | Prénom | Date de naissance | Ville |
|---|---|---|---|
| Martin | Léa | 2010-03-14 | Lyon |
| Diallo | Sam | 2009-11-02 | Lille |

- Une **collection** est un ensemble d'objets de même nature (ici, des élèves).
- Un **descripteur** (ou attribut) est une caractéristique décrivant chaque objet : c'est un **en-tête de colonne** (`Ville`).
- La **valeur** est la donnée prise par ce descripteur pour un objet donné (`Lyon`).
- Chaque **ligne** (enregistrement) décrit un objet.

**Ne pas confondre** le descripteur (« Ville ») et sa valeur (« Lyon »).

---

## 2. Données personnelles

Une **donnée personnelle** est une information qui permet d'identifier une personne physique, **directement** (nom, photo) ou **indirectement** (numéro de téléphone, adresse IP, plaque d'immatriculation, croisement de plusieurs informations : date de naissance + code postal + établissement…).

Certaines sont **sensibles** (santé, opinions politiques ou religieuses, orientation sexuelle, origine) : leur traitement est en principe interdit, sauf exceptions.

Le **RGPD** (Règlement général sur la protection des données, 2018) donne des droits à chacun :
- être **informé** de l'utilisation de ses données et donner son **consentement** ;
- **droit d'accès** et de **rectification** ;
- **droit à l'effacement** (« droit à l'oubli ») ;
- **droit à la portabilité** (récupérer ses données pour les transférer ailleurs).

En France, la **CNIL** veille au respect de ces règles. Avant 15 ans, l'accord des parents est nécessaire pour l'inscription aux services en ligne qui traitent les données sur la base du consentement.

---

## 3. Formats de données

| Format | Description | Exemple d'usage |
|---|---|---|
| **CSV** (*Comma-Separated Values*) | Texte brut ; une ligne par enregistrement ; valeurs séparées par une virgule ou un point-virgule ; première ligne = descripteurs | export de tableur, données ouvertes |
| **JSON** | Texte structuré en paires `"clé": valeur` | échanges entre sites web et applications |
| **XML** | Texte structuré par des balises | documents bureautiques, flux RSS |
| **vCard** (`.vcf`) | Fiche de contact | carnet d'adresses du téléphone |
| **iCalendar** (`.ics`) | Événement | agenda |
| **XLSX / ODS** | Classeurs de tableur (format binaire compressé) | bureautique |

Exemple de fichier CSV (`eleves.csv`) :

```
nom,prenom,naissance,ville
Martin,Léa,2010-03-14,Lyon
Diallo,Sam,2009-11-02,Lille
```

Le même enregistrement en JSON :

```json
{"nom": "Martin", "prenom": "Léa", "naissance": "2010-03-14", "ville": "Lyon"}
```

Les formats texte comme CSV et JSON sont **ouverts** : lisibles par de nombreux logiciels et indépendants d'un éditeur.

---

## 4. Les métadonnées

Les **métadonnées** sont des **données sur les données** : elles décrivent un fichier sans en faire partie du contenu principal.

- Pour tout fichier : nom, taille, date de création et de modification, auteur, type.
- Pour une photo (format EXIF, voir chapitre 8) : date, modèle d'appareil, réglages, **coordonnées GPS** du lieu de prise de vue.
- Pour un document : auteur, nombre de pages, logiciel utilisé.

On les consulte avec un clic droit → **Propriétés** (Windows) ou **Lire les informations** (macOS). Elles peuvent révéler des informations personnelles (lieu de résidence d'après les photos !) : on peut les supprimer avant de partager un fichier.

---

## 5. Traiter des données structurées

Les quatre opérations de base, réalisables dans un tableur (filtres, tri, formules `SOMME`, `MOYENNE`, `NB.SI`) ou en Python :

| Opération | Question type |
|---|---|
| **Recherche** | Quelle est la ville de Léa Martin ? |
| **Filtre** (sélection) | Quels élèves habitent à Lyon ? |
| **Tri** | Classer les élèves par date de naissance |
| **Calcul** | Combien d'élèves sont nés en 2010 ? Quelle est la moyenne des notes ? |

On peut aussi **croiser plusieurs tables** ayant un descripteur commun (par exemple une table des élèves et une table des notes reliées par l'identifiant de l'élève).

### En Python

Le module `csv` lit un fichier CSV ; `csv.DictReader` donne chaque ligne sous forme de **dictionnaire** dont les clés sont les descripteurs.

```python
import csv

with open("eleves.csv", encoding="utf-8") as f:
    table = list(csv.DictReader(f))
# table[0] vaut {'nom': 'Martin', 'prenom': 'Léa', 'naissance': '2010-03-14', 'ville': 'Lyon'}

# Recherche
for ligne in table:
    if ligne["nom"] == "Martin":
        print(ligne["ville"])

# Filtre
lyonnais = [ligne for ligne in table if ligne["ville"] == "Lyon"]

# Tri (les dates au format AAAA-MM-JJ se trient comme du texte)
par_age = sorted(table, key=lambda ligne: ligne["naissance"])

# Calcul
nes_2010 = 0
for ligne in table:
    if ligne["naissance"].startswith("2010"):
        nes_2010 = nes_2010 + 1
```

**Attention :** toutes les valeurs lues dans un CSV sont des **chaînes de caractères**. Pour calculer, il faut les convertir : `int(ligne["age"])`, `float(ligne["note"])`.

---

## 6. Les données ouvertes

Les **données ouvertes** (*open data*) sont publiées librement, dans des formats ouverts, et réutilisables par tous (licence ouverte). En France, la loi pour une République numérique (2016) impose aux administrations de publier leurs données par défaut.

Exemples sur **data.gouv.fr** : prénoms donnés en France depuis 1900, qualité de l'air, horaires de transport, résultats électoraux, carburants, établissements scolaires… On peut aussi utiliser les portails des villes, de l'INSEE, de Météo-France, ou **Wikidata**.

---

## 7. Les données dans le nuage

Le **nuage** (*cloud*) désigne des services de stockage et de calcul accessibles via internet, hébergés dans des **centres de données** (*data centers*) : Google Drive, OneDrive, iCloud, Dropbox, ou l'ENT du lycée.

- **Avantages** : accès depuis n'importe quel appareil, sauvegarde, **partage** de fichiers (lien en lecture seule ou en modification), travail collaboratif.
- **Synchronisation** : un dossier local est copié automatiquement dans le nuage et sur les autres appareils ; on peut choisir les dossiers synchronisés et garder certains fichiers uniquement en ligne pour économiser de l'espace.
- **Inconvénients** : dépendance à la connexion et au prestataire, confidentialité (où sont stockées les données ? qui peut y accéder ?), impact environnemental.

### Consommation énergétique

Un centre de données regroupe des milliers de serveurs. Il consomme de l'électricité pour :
1. **faire fonctionner les serveurs** (calcul et stockage) ;
2. **les refroidir** (climatisation, ventilation) — poste qui peut représenter une part importante du total ;
3. assurer la continuité (onduleurs, redondance, alimentation de secours).

Ordre de grandeur : les centres de données consomment de l'ordre de **1 à 2 % de l'électricité mondiale** au milieu des années 2020 (plusieurs centaines de TWh par an, l'équivalent de la consommation électrique d'un pays comme la France), en forte croissance avec l'essor de l'intelligence artificielle. Bonnes pratiques : supprimer les fichiers inutiles, éviter les pièces jointes lourdes, préférer les liens de partage.

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Descripteur / valeur | « Ville » est un descripteur ; « Lyon » est une valeur |
| Donnée personnelle | Permet d'identifier une personne, directement ou indirectement ; protégée par le RGPD |
| CSV | Fichier texte : une ligne par objet, valeurs séparées par des virgules ; 1re ligne = descripteurs |
| Métadonnées | Données sur les données (date, auteur, GPS…) |
| Traitements | Recherche, filtre, tri, calcul — tableur ou Python (`csv.DictReader`) |
| Open data | Données publiques librement réutilisables (data.gouv.fr) |
| Nuage | Stockage distant dans des centres de données énergivores (serveurs + refroidissement) |
