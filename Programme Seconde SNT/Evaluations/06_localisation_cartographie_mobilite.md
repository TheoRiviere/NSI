# Chapitre 6 — Localisation, cartographie et mobilité
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (7 points)

**Question 1 (1 pt).** Citer deux systèmes de géolocalisation par satellites et le pays ou l'organisation qui les exploite.

**Question 2 (3 pts).** Expliquer comment un récepteur calcule sa distance à un satellite. Pourquoi faut-il au moins quatre satellites ?

**Question 3 (1 pt).** Un téléphone en mode GPS envoie-t-il sa position aux satellites ? Justifier.

**Question 4 (2 pts).** Qu'est-ce qu'OpenStreetMap ? En quoi diffère-t-il de Google Maps ?

---

### Partie 2 — Trame NMEA (6 points)

```
$GPGGA,154230,4336.120,N,00126.580,E,1,06,1.4,151.0,M,49.5,M,,*41
```

**Question 5 (1 pt).** À quelle heure UTC la mesure a-t-elle été faite ?

**Question 6 (4 pts).** Calculer la latitude et la longitude en degrés décimaux (arrondir au millième).

**Question 7 (1 pt).** Combien de satellites ont servi au calcul ?

---

### Partie 3 — Itinéraire (5 points)

```
            7
     D ──────────── F
     │ \            │
   3 │   \ 2        │ 2
     │     \        │
     G ───── H ──── K
         4      6
```

**Question 8 (3 pts).** Déterminer le plus court chemin de D à K en justifiant (liste des chemins et longueurs).

**Question 9 (2 pts).** Que représentent concrètement les sommets, les arêtes et les poids dans un logiciel de calcul d'itinéraire ?

---

### Partie 4 — Confidentialité (2 points)

**Question 10 (2 pts).** Pourquoi la position est-elle une donnée personnelle sensible ? Donner un réglage permettant de la protéger.

---

## Corrigé et barème détaillé

**Q1 (1 pt)** — Deux parmi : GPS (États-Unis), Galileo (Union européenne), GLONASS (Russie), BeiDou (Chine).

**Q2 (3 pts)** — Le satellite envoie sa position et l'heure d'émission ; le récepteur mesure la durée du trajet (1 pt) et calcule distance = vitesse de la lumière × durée (1 pt). Trois distances suffiraient pour déterminer la position (trilatération), mais l'horloge du récepteur est imprécise : la 4e mesure permet de corriger son décalage (1 pt).

**Q3 (1 pt)** — Non : le récepteur ne fait que recevoir des signaux ; ce sont éventuellement les applications qui transmettent la position via internet.

**Q4 (2 pts)** — Une carte libre et collaborative, alimentée par des bénévoles (1 pt) ; ses données sont réutilisables librement, alors que Google Maps est un service d'une entreprise privée financé par la publicité et les données (1 pt).

**Q5 (1 pt)** — 15 h 42 min 30 s UTC.

**Q6 (4 pts)** — Latitude : 43 + 36,120/60 = 43 + 0,602 = **43,602° N** (2 pts). Longitude : 1 + 26,580/60 = 1 + 0,443 = **1,443° E** (2 pts). (Il s'agit de Toulouse.)

**Q7 (1 pt)** — 6 satellites.

**Q8 (3 pts)** — D–F–K : 7 + 2 = 9 ; D–H–K : 2 + 6 = 8 ; D–G–H–K : 3 + 4 + 6 = 13 ; D–H–F–K n'existe pas (pas d'arête H–F). Le plus court chemin est **D–H–K (8)**. (2 pts pour la liste, 1 pt pour la conclusion.)

**Q9 (2 pts)** — Sommets : carrefours ; arêtes : tronçons de route ; poids : distance, durée ou coût (0,5 pt chacun, 0,5 pt pour la cohérence).

**Q10 (2 pts)** — Elle révèle le domicile, les habitudes, les lieux fréquentés (1 pt). Réglage : n'autoriser l'accès à la position qu'aux applications qui en ont besoin, seulement pendant l'utilisation ; désactiver l'historique de localisation ou la géolocalisation des photos (1 pt).
