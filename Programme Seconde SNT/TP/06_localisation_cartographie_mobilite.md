# Chapitre 6 — Localisation, cartographie et mobilité
## TP sur machine — Trames NMEA, cartes et itinéraires

*Seconde SNT — Python 3 — Durée indicative : 2h*

---

## Objectifs

- Décoder automatiquement une trame NMEA en Python.
- Afficher la position obtenue sur une carte en ligne.
- Explorer les couches de Géoportail et calculer un itinéraire.

---

## Partie A — Décoder une trame en Python

On rappelle que `chaine.split(",")` découpe une chaîne selon les virgules et renvoie une liste.

```python
trame = "$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47"
champs = trame.split(",")
print(champs)
```

**A.1.** Exécuter ce code. À quels indices de la liste se trouvent la latitude, la direction N/S, la longitude, la direction E/O, le nombre de satellites et l'altitude ?

**A.2.** Écrire une fonction `vers_decimal(valeur, direction)` qui convertit une coordonnée au format NMEA en degrés décimaux. Indications :
- pour une **latitude** (`"4807.038"`), les degrés sont les 2 premiers caractères ; pour une **longitude** (`"01131.000"`), les 3 premiers. Plus simplement, quel que soit le cas, `degres = int(float(valeur) // 100)` et `minutes = float(valeur) - degres * 100` ;
- le résultat est négatif si la direction est `"S"` ou `"W"`.

**A.3.** Écrire une fonction `decoder_gga(trame)` qui renvoie un dictionnaire `{"heure": ..., "lat": ..., "lon": ..., "satellites": ..., "altitude": ...}`. Tester sur la trame ci-dessus (on doit obtenir lat ≈ 48,1173 et lon ≈ 11,5167).

**A.4.** Ajouter un test : si la qualité (indice 6) vaut `"0"`, la fonction renvoie `None` (pas de position valide).

---

## Partie B — Une suite de trames : un trajet

```python
trajet = [
    "$GPGGA,100000,4851.500,N,00217.664,E,1,08,0.9,35.0,M,46.0,M,,*00",
    "$GPGGA,100100,4851.620,N,00218.110,E,1,08,0.9,36.0,M,46.0,M,,*00",
    "$GPGGA,100200,4851.790,N,00218.560,E,1,07,1.0,34.0,M,46.0,M,,*00",
    "$GPGGA,100300,4851.900,N,00219.020,E,0,00,99.9,,M,,M,,*00",
    "$GPGGA,100400,4852.010,N,00219.480,E,1,09,0.8,33.0,M,46.0,M,,*00",
]
```

*(Les sommes de contrôle sont fictives.)*

**B.1.** Décoder toutes les trames et afficher les positions valides.

**B.2.** Copier une position dans la barre de recherche d'OpenStreetMap (www.openstreetmap.org) sous la forme `48.8583, 2.2944`. Dans quel lieu se trouve-t-on ?

**B.3.** (Bonus) Avec le module `folium` (s'il est installé), placer les positions sur une carte enregistrée en HTML :

```python
import folium
carte = folium.Map(location=[48.86, 2.30], zoom_start=15)
folium.Marker([48.8583, 2.2944], popup="Départ").add_to(carte)
carte.save("trajet.html")
```

---

## Partie C — Géoportail et itinéraires

**C.1.** Sur **geoportail.gouv.fr**, rechercher votre lycée. Afficher successivement les couches « Photographies aériennes », « Cartes IGN », « Parcelles cadastrales ». Comparer avec la couche « Photographies aériennes 1950-1965 » : qu'est-ce qui a changé ?

**C.2.** Avec l'outil de mesure, déterminer la distance à vol d'oiseau entre le lycée et la mairie de la commune.

**C.3.** Sur OpenStreetMap, utiliser l'outil d'itinéraire (flèche à côté de la recherche) pour aller du lycée à la gare, en voiture, à vélo et à pied. Comparer distances et durées. Pourquoi les itinéraires diffèrent-ils ?

**C.4.** Dessiner le graphe simplifié (5 à 6 carrefours) du quartier autour du lycée, avec les distances, et chercher à la main le plus court chemin entre deux points.

---

## Corrigé indicatif

```python
def vers_decimal(valeur, direction):
    v = float(valeur)
    degres = int(v // 100)
    minutes = v - degres * 100
    resultat = degres + minutes / 60
    if direction == "S" or direction == "W":
        resultat = -resultat
    return round(resultat, 5)

def decoder_gga(trame):
    c = trame.split(",")
    if c[6] == "0":
        return None
    return {
        "heure": c[1][0:2] + "h" + c[1][2:4] + "min" + c[1][4:6] + "s",
        "lat": vers_decimal(c[2], c[3]),
        "lon": vers_decimal(c[4], c[5]),
        "satellites": int(c[7]),
        "altitude": float(c[9]),
    }

print(decoder_gga("$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47"))
# {'heure': '12h35min19s', 'lat': 48.1173, 'lon': 11.51667, 'satellites': 8, 'altitude': 545.4}

for t in trajet:
    p = decoder_gga(t)
    if p is not None:
        print(p["heure"], p["lat"], p["lon"])
```

**A.1.** Indices : latitude 2, N/S 3, longitude 4, E/O 5, qualité 6, satellites 7, altitude 9.

**B.1.** La 4e trame (qualité 0) est ignorée. Le trajet part du pied de la tour Eiffel (48,8583 ; 2,2944) et se dirige vers le nord-est.

**C.3.** Le graphe n'est pas le même selon le mode de transport (sens interdits, voies piétonnes, pistes cyclables) et le critère optimisé (durée ou distance) non plus.
