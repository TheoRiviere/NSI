# Chapitre 6 — Localisation, cartographie et mobilité

## Objectifs

- Décrire le principe de la géolocalisation par satellites (GPS, Galileo).
- Repérer un point par ses coordonnées géographiques (latitude, longitude).
- Décoder une trame NMEA pour obtenir une position.
- Exploiter les couches d'une carte numérique (Géoportail) et contribuer à OpenStreetMap.
- Représenter un calcul d'itinéraire comme un problème de plus court chemin dans un graphe.
- Régler les paramètres de confidentialité de la localisation d'un téléphone.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| GPS, Galileo | Décrire le principe de fonctionnement de la géolocalisation |
| Cartes numériques | Identifier les différentes couches d'information de GeoPortail pour extraire différents types de données. Contribuer à OpenStreetMap de façon collaborative |
| Protocole NMEA 0183 | Décoder une trame NMEA pour trouver des coordonnées géographiques |
| Calculs d'itinéraires | Utiliser un logiciel pour calculer un itinéraire. Représenter un calcul d'itinéraire comme un problème sur un graphe |
| Confidentialité | Régler les paramètres de confidentialité d'un téléphone pour partager ou non sa position |

---

## Repères historiques

| Date | Événement |
|---|---|
| Antiquité – XVIIIe s. | Cartes, boussole, astrolabe ; mesure de la longitude en mer grâce aux chronomètres de marine (John Harrison, XVIIIe s.) |
| 1747-1790 | Carte de France des **Cassini**, première carte géométrique d'un pays |
| 1973 | Lancement du programme **GPS** par l'armée américaine |
| 1995 | GPS pleinement opérationnel (24 satellites) |
| 2000 | Les États-Unis cessent de dégrader volontairement la précision du GPS civil |
| 2004 | Création d'**OpenStreetMap**, carte libre et collaborative |
| 2005 | Google Maps |
| 2006 | **Géoportail** de l'IGN |
| 2016 | Mise en service des premiers services du système européen **Galileo** |
| 2020 | Le système chinois **BeiDou** devient mondial |

Les systèmes mondiaux de positionnement par satellites (**GNSS**) actuels : **GPS** (États-Unis), **GLONASS** (Russie), **Galileo** (Union européenne, civil), **BeiDou** (Chine). Les smartphones récents utilisent plusieurs systèmes à la fois.

---

## 1. Se repérer sur la Terre : latitude et longitude

Une position est repérée par deux angles :
- la **latitude** : angle par rapport à l'**équateur**, de 0° à 90° **Nord** ou **Sud** ;
- la **longitude** : angle par rapport au **méridien de Greenwich**, de 0° à 180° **Est** ou **Ouest**.

On y ajoute parfois l'**altitude**.

Deux notations :
- **degrés, minutes, secondes** (1° = 60′, 1′ = 60″) : 48° 51′ 30″ N ;
- **degrés décimaux** : 48,8583 (positif au Nord et à l'Est, négatif au Sud et à l'Ouest).

Conversion : `degrés décimaux = degrés + minutes / 60 + secondes / 3600`.

Exemple : la tour Eiffel est à environ 48° 51′ 30″ N, 2° 17′ 40″ E, soit **48,8583° ; 2,2944°**.

---

## 2. Principe de la géolocalisation par satellites

### 2.1 Le segment spatial

Une constellation d'environ 30 satellites par système tourne autour de la Terre (vers 20 200 km d'altitude pour le GPS, 23 222 km pour Galileo). Chaque satellite embarque une **horloge atomique** très précise et émet en permanence un signal contenant **sa position** et **l'heure d'émission**.

### 2.2 Mesurer une distance avec le temps

Le récepteur (le téléphone) compare l'heure d'émission et l'heure de réception. Le signal voyage à la vitesse de la lumière, c ≈ 300 000 km/s :

**distance = c × durée du trajet**

Exemple : un signal qui met 0,07 s pour arriver provient d'un satellite situé à 300 000 × 0,07 = 21 000 km.

Une erreur d'une microseconde (10⁻⁶ s) sur l'horloge donne une erreur de 300 m sur la distance : d'où la nécessité d'horloges extrêmement précises.

### 2.3 La trilatération

- Connaître sa distance à **un** satellite place le récepteur sur une **sphère** centrée sur ce satellite.
- Avec **deux** satellites, il est sur l'intersection de deux sphères : un **cercle**.
- Avec **trois** satellites, il reste **deux points**, dont un seul est à la surface de la Terre.
- En pratique, il faut un **quatrième** satellite, car l'horloge du récepteur (bon marché) n'est pas assez précise : la 4e mesure permet de corriger son décalage d'heure.

```
     Sat 1 ●             ● Sat 2
             \         /
              \       /       les sphères de rayon d1, d2, d3
               \     /        se coupent au point recherché
                 ✕  ← récepteur
                 |
                 ● Sat 3
```

**Précision :** de l'ordre de quelques mètres pour un téléphone, mais elle se dégrade sous un tunnel, entre de hauts immeubles (réflexions du signal) ou à l'intérieur. Le téléphone complète alors avec les antennes de téléphonie mobile et les bornes Wi-Fi environnantes.

**Important :** le récepteur **reçoit** seulement les signaux : il n'émet rien vers les satellites. Les satellites ne savent donc pas où il se trouve ; ce sont les **applications** du téléphone qui peuvent transmettre la position.

---

## 3. Le protocole NMEA 0183

Les récepteurs GPS transmettent leurs résultats sous forme de **trames** texte au format **NMEA 0183** (norme de la *National Marine Electronics Association*). La trame **GGA** donne la position :

```
$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47
```

| Champ | Valeur | Signification |
|---|---|---|
| `$GPGGA` | | `GP` = GPS, `GGA` = type de trame (position) |
| heure | `123519` | 12 h 35 min 19 s (temps universel UTC) |
| latitude | `4807.038,N` | **48° 07,038′ Nord** (format ddmm.mmm) |
| longitude | `01131.000,E` | **11° 31,000′ Est** (format dddmm.mmm) |
| qualité | `1` | 1 = position GPS valide (0 = pas de position) |
| satellites | `08` | 8 satellites utilisés |
| précision | `0.9` | dilution horizontale de précision (plus c'est petit, mieux c'est) |
| altitude | `545.4,M` | 545,4 m au-dessus du niveau de la mer |
| | `46.9,M` | hauteur du géoïde (correction) |
| `*47` | | somme de contrôle pour détecter les erreurs de transmission |

**Conversion en degrés décimaux :**
- latitude : 48 + 7,038 / 60 = **48,1173°** N ;
- longitude : 11 + 31,000 / 60 = **11,5167°** E.

Ce point se trouve près de Munich, en Allemagne.

**Attention au format :** la latitude utilise 2 chiffres pour les degrés (`ddmm.mmm`), la longitude **3 chiffres** (`dddmm.mmm`), car elle peut aller jusqu'à 180°.

---

## 4. Les cartes numériques

Une carte numérique superpose des **couches** d'information sur un fond de carte :

- **Géoportail** (IGN, geoportail.gouv.fr) : cartes topographiques, photographies aériennes actuelles et anciennes, cadastre, altitudes, routes, limites administratives, zones inondables, forêts… On peut afficher, masquer et rendre transparentes les couches, mesurer des distances et des surfaces.
- **OpenStreetMap** (OSM) : carte **libre et collaborative**, construite par des millions de contributeurs bénévoles, comme Wikipédia. Tout le monde peut ajouter un bâtiment, un chemin, un commerce. Ses données sont réutilisées par de nombreuses applications.
- **Services commerciaux** (Google Maps, Apple Plans…) : gratuits pour l'utilisateur, financés notamment par la publicité et la collecte de données de déplacement.

Une carte numérique est stockée sous deux formes :
- **données vectorielles** : points, lignes et polygones avec leurs coordonnées et des attributs (nom de la rue, type de route, vitesse maximale) ;
- **images (tuiles)** : petits carrés d'image assemblés selon le niveau de zoom.

---

## 5. Calcul d'itinéraire : un problème de graphe

Pour calculer un itinéraire, le réseau routier est modélisé par un **graphe pondéré** :
- les **sommets** sont les carrefours ;
- les **arêtes** sont les tronçons de route ;
- chaque arête porte un **poids** : distance, durée, coût (péage), consommation…

```
          4 km
     A ─────────── B
     │ \           │
  2 km  \ 5 km     │ 1 km
     │    \        │
     C ──── D ──── E
       1 km   3 km
```

Chercher l'itinéraire le plus court, c'est chercher le **plus court chemin** dans ce graphe. De A à E :
- A–B–E : 4 + 1 = 5 km ;
- A–C–D–E : 2 + 1 + 3 = 6 km ;
- A–D–E : 5 + 3 = 8 km.

Le plus court chemin est **A–B–E** (5 km).

Les logiciels utilisent des algorithmes efficaces comme l'**algorithme de Dijkstra** (1959) et ses variantes, capables de traiter des millions de carrefours en une fraction de seconde. Le « meilleur » itinéraire dépend du **critère** choisi (plus court, plus rapide, sans péage, à pied, à vélo) et de données en temps réel (bouchons signalés par les autres utilisateurs).

---

## 6. Confidentialité de la localisation

La position d'une personne est une **donnée personnelle** très révélatrice : domicile, lieu de travail ou d'études, habitudes, lieux de culte, de soin…

- Le téléphone enregistre souvent un **historique des positions** (chronologie Google, « lieux importants » sur iPhone).
- Les **photos** contiennent souvent les coordonnées GPS dans leurs métadonnées.
- Les applications demandent l'**autorisation** d'accéder à la position : « toujours », « seulement pendant l'utilisation », « demander à chaque fois » ou « jamais » ; on peut aussi choisir une position **approximative**.
- Certaines applications proposent de **partager sa position** en continu avec des amis (Snap Map) : à régler avec prudence.

**Bon réflexe :** vérifier dans les paramètres du téléphone (Confidentialité → Localisation) quelles applications ont accès à la position, et n'accorder l'accès qu'à celles qui en ont réellement besoin, seulement pendant leur utilisation.

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Coordonnées | Latitude (N/S, depuis l'équateur), longitude (E/O, depuis Greenwich) ; degrés décimaux = d + m/60 + s/3600 |
| Géolocalisation | distance = c × temps ; trilatération ; 4 satellites minimum (le 4e corrige l'horloge) |
| GNSS | GPS (USA), Galileo (UE), GLONASS (Russie), BeiDou (Chine) |
| NMEA | Trame GGA : heure, latitude ddmm.mmm, longitude dddmm.mmm, nombre de satellites, altitude |
| Cartes | Couches (Géoportail) ; OpenStreetMap collaborative et libre |
| Itinéraire | Plus court chemin dans un graphe pondéré (Dijkstra) |
| Confidentialité | Régler l'accès des applications à la position |
