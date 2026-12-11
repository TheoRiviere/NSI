# Chapitre 8 — La photographie numérique
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (7 points)

**Question 1 (2 pts).** Quelle est la différence entre un photosite et un pixel ?

**Question 2 (2 pts).** Qu'est-ce que la matrice de Bayer ? Pourquoi contient-elle deux fois plus de filtres verts ?

**Question 3 (1 pt).** Qu'appelle-t-on métadonnées EXIF ? Donner deux exemples.

**Question 4 (2 pts).** Citer deux algorithmes utilisés par un appareil photo numérique et préciser leur rôle.

---

### Partie 2 — Calculs (6 points)

Un appareil produit des images de 6 000 × 4 000 pixels, codées en RVB sur 24 bits.

**Question 5 (1 pt).** Quelle est la définition de l'image en mégapixels ?

**Question 6 (2 pts).** Quel est le poids de l'image non compressée, en Mo ?

**Question 7 (1 pt).** Combien de couleurs différentes peut-on coder avec 24 bits ? (on pourra donner une puissance de 2 et un ordre de grandeur)

**Question 8 (2 pts).** Le fichier JPEG pèse 8 Mo. Quel est le taux de compression ? La compression JPEG est-elle avec ou sans perte ?

---

### Partie 3 — Traitement d'image (7 points)

**Question 9 (2 pts).** Un pixel a pour couleur (200, 40, 90). Donner sa couleur après : a) passage en négatif ; b) passage en niveaux de gris par la moyenne des trois composantes.

**Question 10 (2 pts).** Que fait le programme suivant ?

```python
for x in range(largeur):
    for y in range(hauteur):
        r, v, b = img.getpixel((x, y))
        if r > v and r > b:
            img.putpixel((x, y), (255, 0, 0))
        else:
            img.putpixel((x, y), (255, 255, 255))
```

**Question 11 (3 pts).** Écrire une fonction `assombrir(img)` qui divise par 2 chacune des trois composantes de chaque pixel de l'image (on utilisera la division entière `//`).

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — Le photosite est une cellule physique du capteur qui mesure la quantité de lumière (d'une seule couleur filtrée) (1 pt) ; le pixel est le plus petit élément de l'image numérique, avec trois composantes RVB (1 pt).

**Q2 (2 pts)** — Une grille de filtres rouges, verts et bleus placée devant les photosites, pour que chacun mesure une couleur (1 pt). L'œil humain est plus sensible au vert (1 pt).

**Q3 (1 pt)** — Données sur la prise de vue enregistrées dans le fichier : date, appareil, temps de pose, ISO, coordonnées GPS… (deux exemples).

**Q4 (2 pts)** — Deux parmi : mise au point automatique (netteté), exposition automatique (luminosité), balance des blancs (couleurs), dématriçage (reconstruction des couleurs), réduction du bruit, HDR, compression (1 pt chacun).

**Q5 (1 pt)** — 6 000 × 4 000 = 24 000 000 pixels = **24 Mpx**.

**Q6 (2 pts)** — 24 000 000 × 3 = 72 000 000 octets = **72 Mo**.

**Q7 (1 pt)** — 2²⁴ = 16 777 216, soit environ **16,7 millions** de couleurs.

**Q8 (2 pts)** — 72 / 8 = **9** (1 pt) ; avec perte (1 pt).

**Q9 (2 pts)** — a) (55, 215, 165) (1 pt) ; b) (200 + 40 + 90) // 3 = 110, donc (110, 110, 110) (1 pt).

**Q10 (2 pts)** — Les pixels où la composante rouge domine deviennent rouge vif, tous les autres deviennent blancs : le programme met en évidence les zones rouges de l'image.

**Q11 (3 pts)**

```python
def assombrir(img):
    largeur, hauteur = img.size
    for x in range(largeur):
        for y in range(hauteur):
            r, v, b = img.getpixel((x, y))
            img.putpixel((x, y), (r // 2, v // 2, b // 2))
    return img
```

Barème : double boucle sur toutes les coordonnées (1 pt), lecture du pixel (1 pt), écriture correcte (1 pt).
