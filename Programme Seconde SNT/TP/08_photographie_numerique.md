# Chapitre 8 — La photographie numérique
## TP sur machine — Traiter une image en Python

*Seconde SNT — Python 3 (module Pillow) — Durée indicative : 2h*

---

## Objectifs

- Lire la définition et les métadonnées EXIF d'une photographie.
- Modifier une image en agissant sur les composantes RVB de ses pixels.
- Programmer quelques filtres et transformations géométriques.

Préparation : installer Pillow si nécessaire (`pip install pillow`, ou menu « Outils → Gérer les paquets » dans Thonny). Placer une photo `photo.jpg` (de préférence prise avec un téléphone, avec ses métadonnées) dans le dossier du programme. Pour un traitement rapide, choisir une image de moins de 1 000 pixels de large, ou la réduire avec `img = img.resize((640, 480))`.

---

## Partie A — Informations sur l'image

```python
from PIL import Image
from PIL.ExifTags import TAGS

img = Image.open("photo.jpg")
print(img.format, img.size, img.mode)

exif = img.getexif()
for cle, valeur in exif.items():
    print(TAGS.get(cle, cle), ":", valeur)
```

**A.1.** Relever le format, la définition (en pixels et en mégapixels) et le mode de couleur.

**A.2.** Calculer le poids non compressé de l'image et le comparer à la taille du fichier (clic droit → Propriétés). Calculer le taux de compression.

**A.3.** Relever la date de prise de vue et le modèle d'appareil. *(Selon l'image, certaines métadonnées, notamment le GPS, sont rangées dans des sous-sections et n'apparaissent pas ici ; on peut les consulter dans les propriétés du fichier.)*

---

## Partie B — Manipuler des pixels

**B.1.** Créer une image noire de 200 × 100 pixels : `img = Image.new("RGB", (200, 100), (0, 0, 0))`. Avec une double boucle, colorer la moitié gauche en bleu et la moitié droite en rouge. Enregistrer et afficher (`img.show()`).

**B.2.** Dessiner le drapeau français sur une image de 300 × 200 pixels.

**B.3.** Dessiner un dégradé horizontal du noir au blanc : la colonne `x` prend la couleur grise `(g, g, g)` avec `g = x * 255 // (largeur - 1)`.

---

## Partie C — Filtres sur une photographie

Pour chaque question, écrire une fonction qui prend une image et renvoie une **nouvelle** image (créée avec `Image.new("RGB", img.size)`), puis l'enregistrer sous un nom différent.

**C.1.** `niveaux_de_gris(img)` avec la formule de luminance `g = int(0.299 * r + 0.587 * v + 0.114 * b)`.

**C.2.** `negatif(img)`.

**C.3.** `seuil(img, s)` : chaque pixel devient blanc si sa luminance dépasse `s`, noir sinon. Tester avec `s = 100`, `128`, `180`.

**C.4.** `eclaircir(img, k)` : ajoute `k` à chaque composante, sans dépasser 255. Que se passe-t-il pour les zones déjà très claires ?

**C.5.** `sepia(img)` : on utilise
`r2 = 0.393 r + 0.769 v + 0.189 b`, `v2 = 0.349 r + 0.686 v + 0.168 b`, `b2 = 0.272 r + 0.534 v + 0.131 b` (valeurs arrondies à l'entier et limitées à 255).

---

## Partie D — Transformations géométriques

**D.1.** `miroir(img)` : symétrie gauche-droite (le pixel `(x, y)` de la nouvelle image prend la couleur du pixel `(largeur - 1 - x, y)` de l'ancienne).

**D.2.** `retourner(img)` : symétrie haut-bas.

**D.3.** (Bonus) `pixeliser(img, n)` : découper l'image en carrés de `n × n` pixels et donner à chaque carré la couleur de son pixel en haut à gauche. Lien avec la définition de l'image ?

---

## Corrigé indicatif

```python
from PIL import Image

# --- B.2 ---
drapeau = Image.new("RGB", (300, 200))
for x in range(300):
    for y in range(200):
        if x < 100:
            drapeau.putpixel((x, y), (0, 85, 164))      # bleu
        elif x < 200:
            drapeau.putpixel((x, y), (255, 255, 255))   # blanc
        else:
            drapeau.putpixel((x, y), (239, 65, 53))     # rouge
drapeau.save("drapeau.png")

# --- C ---
def luminance(r, v, b):
    return int(0.299 * r + 0.587 * v + 0.114 * b)

def appliquer(img, f):
    """Crée une nouvelle image en appliquant f(r, v, b) à chaque pixel."""
    nouvelle = Image.new("RGB", img.size)
    largeur, hauteur = img.size
    for x in range(largeur):
        for y in range(hauteur):
            r, v, b = img.getpixel((x, y))
            nouvelle.putpixel((x, y), f(r, v, b))
    return nouvelle

def niveaux_de_gris(img):
    def f(r, v, b):
        g = luminance(r, v, b)
        return (g, g, g)
    return appliquer(img, f)

def negatif(img):
    return appliquer(img, lambda r, v, b: (255 - r, 255 - v, 255 - b))

def seuil(img, s):
    def f(r, v, b):
        if luminance(r, v, b) > s:
            return (255, 255, 255)
        return (0, 0, 0)
    return appliquer(img, f)

def eclaircir(img, k):
    return appliquer(img, lambda r, v, b: (min(255, r + k), min(255, v + k), min(255, b + k)))

def sepia(img):
    def f(r, v, b):
        r2 = min(255, round(0.393 * r + 0.769 * v + 0.189 * b))
        v2 = min(255, round(0.349 * r + 0.686 * v + 0.168 * b))
        b2 = min(255, round(0.272 * r + 0.534 * v + 0.131 * b))
        return (r2, v2, b2)
    return appliquer(img, f)

# --- D ---
def miroir(img):
    largeur, hauteur = img.size
    nouvelle = Image.new("RGB", img.size)
    for x in range(largeur):
        for y in range(hauteur):
            nouvelle.putpixel((x, y), img.getpixel((largeur - 1 - x, y)))
    return nouvelle

def retourner(img):
    largeur, hauteur = img.size
    nouvelle = Image.new("RGB", img.size)
    for x in range(largeur):
        for y in range(hauteur):
            nouvelle.putpixel((x, y), img.getpixel((x, hauteur - 1 - y)))
    return nouvelle

def pixeliser(img, n):
    largeur, hauteur = img.size
    nouvelle = Image.new("RGB", img.size)
    for x in range(largeur):
        for y in range(hauteur):
            nouvelle.putpixel((x, y), img.getpixel((x - x % n, y - y % n)))
    return nouvelle

photo = Image.open("photo.jpg").convert("RGB")
niveaux_de_gris(photo).save("gris.png")
negatif(photo).save("negatif.png")
seuil(photo, 128).save("seuil.png")
sepia(photo).save("sepia.png")
miroir(photo).save("miroir.png")
pixeliser(photo, 10).save("pixel.png")
```

**C.4.** Les composantes déjà proches de 255 sont plafonnées : les zones claires deviennent uniformément blanches, des détails sont perdus définitivement (on dit que l'image est « brûlée »).

**D.3.** Pixeliser revient à diminuer la définition effective de l'image : chaque carré de `n × n` pixels ne porte plus qu'une information de couleur.
