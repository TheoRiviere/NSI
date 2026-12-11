# Chapitre 6 — Localisation, cartographie et mobilité
## Fiche d'exercices

*Seconde SNT*

---

### Exercice 1 — Conversions de coordonnées

1. Convertir en degrés décimaux : 45° 45′ 36″ N (latitude approximative de Lyon).
2. Convertir 43,2965° en degrés et minutes décimales (format `ddmm.mmm` d'une trame NMEA).
3. Un point a pour coordonnées −33,86 ; 151,21. Dans quels hémisphères se trouve-t-il ?

### Exercice 2 — Distance à un satellite

1. Un signal met 0,075 s pour parvenir d'un satellite au récepteur. À quelle distance se trouve le satellite ? (c = 300 000 km/s)
2. L'horloge du récepteur se trompe de 1 milliseconde. Quelle erreur sur la distance cela entraîne-t-il ? Conclure sur le rôle du 4e satellite.

### Exercice 3 — Trilatération sur une carte

Sur un plan, trois émetteurs sont placés en A(0 ; 0), B(10 ; 0) et C(0 ; 10) (unités en km). Un récepteur mesure : distance à A = 5 km, à B ≈ 8,06 km, à C ≈ 6,71 km.

1. Expliquer pourquoi une seule distance ne suffit pas.
2. Montrer que le point P(3 ; 4) est compatible avec les trois mesures.
3. Combien de points sont compatibles avec les seules mesures de A et B ?

### Exercice 4 — Décoder une trame NMEA

```
$GPGGA,084512.00,4542.180,N,00450.420,E,1,09,1.1,172.3,M,48.2,M,,*5C
```

1. À quelle heure (UTC) la mesure a-t-elle été faite ?
2. Donner la latitude et la longitude en degrés décimaux (arrondir à 10⁻⁴).
3. Combien de satellites ont été utilisés ? Quelle est l'altitude ?
4. La mesure est-elle valide ? Justifier.

### Exercice 5 — Plus court chemin

```
         6
    S ─────── A
    │         │ \
  2 │       1 │   \ 5
    │         │     \
    B ─────── C ──── T
         3       4
```

1. Lister tous les chemins de S vers T qui ne passent pas deux fois par le même sommet, avec leur longueur.
2. Quel est le plus court chemin ?
3. Les poids représentent maintenant des durées en minutes, et un bouchon ajoute 10 minutes sur l'arête B–C. Quel est le chemin le plus rapide ?

### Exercice 6 — Confidentialité

Pour chaque application, dire quel niveau d'accès à la position semble adapté (jamais / pendant l'utilisation / toujours) : a) une lampe de poche ; b) une application de navigation GPS ; c) un jeu de cartes ; d) une application de météo ; e) une application de suivi de course à pied.

---

## Corrigés

### Exercice 1

1. 45 + 45/60 + 36/3600 = 45 + 0,75 + 0,01 = **45,76°** N.
2. 0,2965 × 60 = 17,79′ → `4317.790`.
3. Latitude négative : hémisphère **Sud** ; longitude positive : **Est** (c'est Sydney).

### Exercice 2

1. 300 000 × 0,075 = **22 500 km**.
2. 300 000 × 0,001 = **300 km** ! Une horloge de récepteur n'est pas assez précise ; on traite son décalage comme une inconnue supplémentaire, d'où la nécessité d'une 4e mesure.

### Exercice 3

1. Une distance place le récepteur sur un cercle (une sphère dans l'espace) : une infinité de positions.
2. PA = √(3² + 4²) = 5 ; PB = √(7² + 4²) = √65 ≈ 8,06 ; PC = √(3² + 6²) = √45 ≈ 6,71. Les trois mesures sont vérifiées.
3. Deux cercles se coupent en deux points : P(3 ; 4) et son symétrique P′(3 ; −4).

### Exercice 4

1. 08 h 45 min 12 s UTC.
2. Latitude : 45 + 42,180/60 = **45,7030° N** ; longitude : 4 + 50,420/60 ≈ **4,8403° E** (région lyonnaise).
3. 9 satellites ; altitude 172,3 m.
4. Oui : l'indicateur de qualité vaut 1.

### Exercice 5

1. S–A–T : 11 ; S–A–C–T : 6 + 1 + 4 = 11 ; S–B–C–T : 2 + 3 + 4 = 9 ; S–B–C–A–T : 2 + 3 + 1 + 5 = 11.
2. **S–B–C–T** (9).
3. S–B–C–T passe à 19 min, S–B–C–A–T à 21 min ; S–A–T et S–A–C–T valent 11 min : deux chemins les plus rapides, **11 minutes**.

### Exercice 6

a) jamais ; b) pendant l'utilisation (voire toujours pendant un trajet en arrière-plan) ; c) jamais ; d) pendant l'utilisation, ou position approximative ; e) pendant l'utilisation.
