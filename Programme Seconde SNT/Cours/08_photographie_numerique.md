# Chapitre 8 — La photographie numérique

## Objectifs

- Distinguer les photosites du capteur et les pixels de l'image ; calculer une définition et un poids d'image.
- Comprendre le codage RVB d'un pixel et la profondeur de couleur.
- Retrouver et interpréter les métadonnées EXIF d'une photographie.
- Traiter une image par programme en agissant sur les composantes de ses pixels.
- Expliciter des algorithmes associés à la prise de vue et identifier les étapes de construction de l'image finale.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Photosites, pixels, résolution (du capteur, de l'image), profondeur de couleur | Distinguer les photosites du capteur et les pixels de l'image en comparant les résolutions du capteur et de l'image selon les réglages de l'appareil |
| Métadonnées EXIF | Retrouver les métadonnées d'une photographie |
| Traitement d'image | Traiter par programme une image pour la transformer en agissant sur les trois composantes de ses pixels |
| Rôle des algorithmes dans les appareils photo numériques | Expliciter des algorithmes associés à la prise de vue. Identifier les étapes de la construction de l'image finale |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1826-1827 | **Nicéphore Niépce** réalise la première photographie connue (« Point de vue du Gras ») |
| 1839 | **Daguerréotype** (Louis Daguerre) |
| 1888 | Appareil Kodak et pellicule souple : la photo se démocratise |
| 1957 | Russell Kirsch numérise la première image (176 × 176 pixels, photo de son fils) |
| 1969 | Invention du capteur **CCD** (Willard Boyle et George Smith, prix Nobel de physique 2009) |
| 1975 | Steven Sasson (Kodak) construit le premier appareil photo numérique : 0,01 mégapixel, 23 s pour enregistrer une image |
| Années 1990 | Capteurs **CMOS**, appareils numériques grand public, format **JPEG** (1992) |
| 2000 | Premier téléphone avec appareil photo intégré commercialisé (Japon) |
| 2007 | Smartphones : la photographie devient massivement numérique et partagée |
| Années 2010-2020 | **Photographie computationnelle** : HDR automatique, mode portrait, mode nuit, intelligence artificielle |

---

## 1. Du capteur à l'image

### 1.1 Les photosites

Le **capteur** d'un appareil photo (CCD ou CMOS) est une grille de millions de cellules sensibles à la lumière : les **photosites**. Chacun mesure la **quantité de lumière** reçue pendant la prise de vue et la convertit en signal électrique, puis en nombre.

Un photosite ne mesure qu'une **intensité**, pas une couleur. Pour obtenir la couleur, on place devant le capteur une **matrice de Bayer** : chaque photosite est recouvert d'un filtre rouge, vert ou bleu.

```
 R V R V R V
 V B V B V B        50 % de filtres verts (l'œil y est le plus sensible),
 R V R V R V        25 % de rouges, 25 % de bleus
 V B V B V B
```

### 1.2 Les pixels

Un **pixel** (*picture element*) est le plus petit élément d'une **image numérique**. Chaque pixel a une couleur complète, codée par trois nombres : **Rouge, Vert, Bleu** (RVB, ou RGB en anglais).

Le **dématriçage** (*demosaicing*) calcule, pour chaque pixel, les deux composantes manquantes à partir des photosites voisins (par interpolation, c'est-à-dire en faisant des moyennes).

**Photosite ≠ pixel :** le photosite est un composant physique du capteur ; le pixel est une donnée de l'image. Leur nombre peut différer : l'appareil peut produire une image de **définition plus faible** que le nombre de photosites (réglage « taille d'image » réduite, ou regroupement de 4 photosites en 1 pixel sur certains smartphones pour améliorer la qualité en basse lumière — *pixel binning*).

### 1.3 Définition et résolution

- La **définition** d'une image est son nombre de pixels : largeur × hauteur. Exemple : 4 000 × 3 000 = 12 000 000 pixels = **12 mégapixels (Mpx)**.
- La **définition du capteur** est son nombre de photosites.
- La **résolution** est le nombre de pixels par unité de longueur, en **ppp** (pixels par pouce, *dpi* en anglais ; 1 pouce = 2,54 cm). Elle dépend de la taille à laquelle on imprime ou affiche l'image.

Exemple : une image de 3 000 pixels de large imprimée sur 25,4 cm (10 pouces) a une résolution de 300 ppp, qualité photo ; imprimée sur 1 m (39,4 pouces), environ 76 ppp : les pixels deviennent visibles.

---

## 2. Codage de la couleur

### 2.1 Synthèse additive

L'écran affiche chaque pixel en mélangeant de la lumière rouge, verte et bleue (**synthèse additive**) :

| (R, V, B) | Couleur |
|---|---|
| (0, 0, 0) | noir |
| (255, 255, 255) | blanc |
| (255, 0, 0) | rouge |
| (0, 255, 0) | vert |
| (0, 0, 255) | bleu |
| (255, 255, 0) | jaune |
| (0, 255, 255) | cyan |
| (255, 0, 255) | magenta |
| (128, 128, 128) | gris moyen |

Quand R = V = B, on obtient un **gris** (plus ou moins clair).

### 2.2 Profondeur de couleur

La **profondeur de couleur** est le nombre de bits utilisés pour coder la couleur d'un pixel.

- Habituellement, chaque composante est codée sur **8 bits** (1 octet), soit 2⁸ = **256 niveaux** (de 0 à 255).
- Un pixel occupe donc 3 octets = **24 bits**, ce qui permet 256³ = 2²⁴ ≈ **16,7 millions de couleurs**.
- Une image en niveaux de gris sur 8 bits : 1 octet par pixel, 256 niveaux de gris.
- Une image en noir et blanc pur : 1 bit par pixel.
- Les formats RAW et certains capteurs utilisent 12 ou 14 bits par composante pour plus de nuances.

### 2.3 Poids d'une image

**Poids non compressé = nombre de pixels × nombre d'octets par pixel**

Exemple : 4 000 × 3 000 × 3 octets = 36 000 000 octets = **36 Mo**.

En pratique, le fichier **JPEG** pèse plutôt 3 à 6 Mo grâce à la **compression** :
- **JPEG** : compression **avec perte**, adaptée aux photos (supprime des détails peu visibles) ; chaque réenregistrement dégrade un peu l'image ;
- **PNG** : compression **sans perte**, adaptée aux dessins, captures d'écran, logos ;
- **RAW** : données brutes du capteur, non dématricées, pour les retouches professionnelles ;
- **HEIF/HEIC** : format plus récent, utilisé par certains smartphones, plus efficace que JPEG.

---

## 3. Les métadonnées EXIF

Le format **EXIF** (*Exchangeable Image File Format*) enregistre dans le fichier des **métadonnées** sur la prise de vue :

| Métadonnée | Exemple |
|---|---|
| Date et heure | 2026:06:14 18:32:05 |
| Appareil | marque et modèle |
| Définition | 4 000 × 3 000 |
| Temps de pose | 1/250 s |
| Ouverture | f/1.8 |
| Sensibilité ISO | ISO 100 |
| Focale | 4,3 mm |
| Flash | non déclenché |
| **Coordonnées GPS** | 48,8583 N ; 2,2944 E |

On les consulte avec un clic droit → Propriétés → Détails (Windows), dans les applications de galerie, ou avec un programme (module Pillow en Python).

**Risque :** les coordonnées GPS révèlent le lieu de prise de vue (par exemple son domicile). Penser à désactiver la géolocalisation de l'appareil photo ou à supprimer les métadonnées avant de partager.

---

## 4. Le rôle des algorithmes dans l'appareil photo

Un appareil photo, et plus encore un smartphone, est un **ordinateur** qui exécute de nombreux algorithmes.

### 4.1 Avant la prise de vue

- **Mise au point automatique** (*autofocus*) : l'algorithme ajuste la lentille jusqu'à maximiser le **contraste** (une image nette présente des différences fortes entre pixels voisins) ou utilise des photosites dédiés (détection de phase).
- **Exposition automatique** : mesure de la luminosité de la scène pour choisir temps de pose, ouverture et sensibilité ISO.
- **Balance des blancs** : corrige la couleur de l'éclairage (ampoule jaune, ciel bleuté) pour que le blanc apparaisse blanc.
- **Détection des visages**, des sourires, des yeux fermés.

### 4.2 Après la prise de vue : construction de l'image finale

```
Lumière → Objectif → Matrice de Bayer → Photosites (mesure)
      → Conversion analogique/numérique → Dématriçage
      → Balance des blancs → Réduction du bruit → Accentuation de la netteté
      → Corrections (distorsion de l'objectif, exposition, contraste, saturation)
      → Compression (JPEG/HEIF) + écriture des métadonnées EXIF → Fichier
```

### 4.3 La photographie computationnelle

- **HDR** (*High Dynamic Range*) : plusieurs photos prises avec des expositions différentes sont fusionnées pour conserver les détails à la fois dans les zones sombres et dans les zones claires.
- **Mode nuit** : empilement de nombreuses images pour réduire le bruit.
- **Mode portrait** : estimation de la profondeur de la scène et flou artificiel de l'arrière-plan.
- **Panorama** : assemblage d'images en repérant leurs points communs.
- **Stabilisation** et **zoom numérique** améliorés par l'intelligence artificielle.

L'image finale n'est donc pas un simple « enregistrement » de la réalité : c'est une **reconstruction** calculée.

---

## 5. Traiter une image par programme

En Python, le module **Pillow** (`PIL`) permet de lire et modifier les pixels.

```python
from PIL import Image

img = Image.open("photo.jpg").convert("RGB")
largeur, hauteur = img.size

for x in range(largeur):
    for y in range(hauteur):
        r, v, b = img.getpixel((x, y))      # lire un pixel
        gris = (r + v + b) // 3
        img.putpixel((x, y), (gris, gris, gris))   # écrire un pixel

img.save("photo_gris.png")
```

Le pixel `(0, 0)` est en **haut à gauche** ; `x` augmente vers la droite, `y` vers le bas.

| Transformation | Calcul sur chaque pixel (r, v, b) |
|---|---|
| Niveaux de gris (moyenne) | g = (r + v + b) // 3 → (g, g, g) |
| Niveaux de gris (luminance, plus fidèle à l'œil) | g = int(0,299 r + 0,587 v + 0,114 b) |
| Négatif | (255 − r, 255 − v, 255 − b) |
| Filtre rouge | (r, 0, 0) |
| Éclaircir | (min(255, r + 50), min(255, v + 50), min(255, b + 50)) |
| Noir et blanc (seuil) | blanc si g > 127, noir sinon |
| Symétrie horizontale | le pixel (x, y) prend la couleur du pixel (largeur − 1 − x, y) |

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Photosite / pixel | Photosite = cellule du capteur (une seule couleur filtrée) ; pixel = élément de l'image (3 composantes) |
| Définition | largeur × hauteur en pixels (4 000 × 3 000 = 12 Mpx) |
| Résolution | pixels par pouce (ppp) à l'impression ou à l'affichage |
| Couleur | RVB, 3 × 8 bits = 24 bits, environ 16,7 millions de couleurs |
| Poids | pixels × octets par pixel ; réduit par la compression (JPEG avec perte, PNG sans perte) |
| EXIF | Date, appareil, réglages, GPS : attention à la vie privée |
| Algorithmes | Mise au point, exposition, dématriçage, balance des blancs, HDR… |
| Traitement | Parcours de tous les pixels avec deux boucles imbriquées, `getpixel` / `putpixel` |
