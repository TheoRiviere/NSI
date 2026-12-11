# Chapitre 8 — La photographie numérique
## Fiche d'exercices

*Seconde SNT — Python 3*

---

### Exercice 1 — Définition et poids

Un smartphone produit des images de 4 032 × 3 024 pixels, codées en RVB sur 24 bits.

1. Calculer la définition de l'image en mégapixels (arrondir au dixième).
2. Calculer le poids de l'image non compressée en octets, puis en Mo.
3. Le fichier JPEG obtenu pèse 3,2 Mo. Calculer le taux de compression (poids non compressé / poids compressé).
4. Combien de photos JPEG de ce type peut-on stocker sur 128 Go (1 Go = 1 000 Mo) ?

### Exercice 2 — Photosites et pixels

Un capteur comporte 48 millions de photosites. En mode standard, le téléphone regroupe les photosites par carrés de 2 × 2 pour former un pixel.

1. Quelle est la définition de l'image produite en mode standard ?
2. Expliquer pourquoi chaque photosite ne fournit qu'une seule composante de couleur.
3. Comment l'appareil calcule-t-il les deux composantes manquantes d'un pixel ?

### Exercice 3 — Couleurs RVB

1. Donner les composantes RVB du noir, du blanc, du jaune et d'un gris foncé.
2. Quelle couleur est codée par (255, 128, 0) ?
3. Combien de couleurs différentes peut-on coder avec 8 bits par composante ? Avec 4 bits par composante ?
4. Écrire le code RVB de la couleur (100, 150, 200) après passage en négatif.

### Exercice 4 — Résolution d'impression

On veut imprimer une photo de 3 000 × 2 000 pixels avec une résolution de 300 ppp (1 pouce = 2,54 cm).

1. Quelles seront les dimensions de l'impression en pouces, puis en centimètres ?
2. Peut-on imprimer cette photo en qualité 300 ppp au format A3 (42 cm × 29,7 cm) ?

### Exercice 5 — Métadonnées

On lit les métadonnées EXIF suivantes : `DateTimeOriginal: 2026:07:14 22:47:10`, `Model: XPhone 15`, `ExposureTime: 1/15`, `ISOSpeedRatings: 3200`, `Flash: Off`, `GPSLatitude: 43.2965`, `GPSLongitude: 5.3698`.

1. Dans quelles conditions de lumière la photo a-t-elle probablement été prise ? Justifier avec deux réglages.
2. Où et quand la photo a-t-elle été prise ?
3. Quel risque y a-t-il à publier cette photo sans modification ?

### Exercice 6 — Programmes de traitement

On utilise les fonctions de Pillow vues en cours.

1. Écrire une fonction `negatif(img)` qui transforme une image en son négatif.
2. Écrire une fonction `filtre_vert(img)` qui ne conserve que la composante verte.
3. Que fait le programme suivant ?

```python
for x in range(largeur):
    for y in range(hauteur):
        r, v, b = img.getpixel((x, y))
        img.putpixel((x, y), (b, v, r))
```

4. Pour une image de 4 000 × 3 000 pixels, combien de fois l'instruction `putpixel` est-elle exécutée ?

---

## Corrigés

### Exercice 1

1. 4 032 × 3 024 = 12 192 768 pixels ≈ **12,2 Mpx**.
2. 12 192 768 × 3 = 36 578 304 octets ≈ **36,6 Mo**.
3. 36,6 / 3,2 ≈ **11,4** : le fichier JPEG est environ 11 fois plus léger.
4. 128 000 / 3,2 = **40 000 photos**.

### Exercice 2

1. 48 / 4 = **12 millions de pixels**.
2. Chaque photosite est placé derrière un filtre rouge, vert ou bleu (matrice de Bayer) : il ne mesure que la lumière de cette couleur.
3. Par dématriçage : en interpolant (moyenne) les valeurs des photosites voisins de la couleur manquante.

### Exercice 3

1. Noir (0, 0, 0) ; blanc (255, 255, 255) ; jaune (255, 255, 0) ; gris foncé par exemple (60, 60, 60).
2. Orange.
3. 256³ = 16 777 216 couleurs ; 16³ = 4 096 couleurs.
4. (155, 105, 55).

### Exercice 4

1. 3 000 / 300 = 10 pouces et 2 000 / 300 ≈ 6,67 pouces, soit **25,4 cm × 16,9 cm**.
2. Non : il faudrait 42 / 2,54 × 300 ≈ 4 961 pixels de large ; l'image n'en a que 3 000. Imprimée en A3, sa résolution serait d'environ 181 ppp.

### Exercice 5

1. Dans la pénombre : temps de pose long (1/15 s) et sensibilité très élevée (ISO 3200), à 22 h 47.
2. À Marseille (43,2965 N ; 5,3698 E), le 14 juillet 2026 à 22 h 47 (sans doute un feu d'artifice).
3. Les coordonnées GPS révèlent le lieu exact ; si de nombreuses photos sont prises au même endroit, on peut en déduire le domicile.

### Exercice 6

```python
def negatif(img):
    largeur, hauteur = img.size
    for x in range(largeur):
        for y in range(hauteur):
            r, v, b = img.getpixel((x, y))
            img.putpixel((x, y), (255 - r, 255 - v, 255 - b))
    return img

def filtre_vert(img):
    largeur, hauteur = img.size
    for x in range(largeur):
        for y in range(hauteur):
            r, v, b = img.getpixel((x, y))
            img.putpixel((x, y), (0, v, 0))
    return img
```

3. Il échange les composantes rouge et bleue de chaque pixel : un ciel bleu devient orangé, un visage prend une teinte bleutée.
4. 4 000 × 3 000 = **12 millions de fois**.
