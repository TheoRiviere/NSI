# Chapitre 7 — Informatique embarquée et objets connectés

## Objectifs

- Définir un système informatique embarqué et un objet connecté.
- Identifier capteurs, actionneurs, unité de traitement et interface homme-machine dans des systèmes courants.
- Comprendre la boucle de contrôle « acquérir – traiter – agir ».
- Écrire des programmes simples d'acquisition de données et de commande d'un actionneur (carte micro:bit).
- Réaliser une interface homme-machine simple.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Systèmes informatiques embarqués | Identifier des algorithmes de contrôle des comportements physiques à travers les données des capteurs, l'IHM et les actions des actionneurs dans des systèmes courants |
| Interface homme-machine (IHM) | Réaliser une IHM simple d'un objet connecté |
| Commande d'un actionneur, acquisition des données d'un capteur | Écrire des programmes simples d'acquisition de données ou de commande d'un actionneur |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1967 | L'**Apollo Guidance Computer**, l'un des premiers systèmes embarqués, guide les missions vers la Lune |
| 1971 | **Intel 4004**, premier microprocesseur commercial |
| 1980-1990 | Électronique embarquée dans l'automobile : injection électronique, **ABS** |
| 1999 | Kevin Ashton popularise l'expression « **Internet des objets** » (*Internet of Things*, IoT) |
| 2005 | Carte **Arduino** (Italie), microcontrôleur programmable à bas coût |
| 2007 | Premier **iPhone** : smartphone bourré de capteurs (accéléromètre, GPS, capteur de lumière) |
| 2012 | **Raspberry Pi**, nano-ordinateur à 35 dollars |
| 2016 | Carte **micro:bit** (BBC) distribuée aux élèves britanniques |
| Années 2020 | Des dizaines de milliards d'objets connectés dans le monde |

---

## 1. Systèmes embarqués et objets connectés

Un **système informatique embarqué** est un système électronique et informatique **intégré** dans un objet pour lui faire accomplir une tâche précise, souvent de façon autonome et en temps réel : lave-linge, voiture, pacemaker, drone, ascenseur, montre…

Un **objet connecté** est un système embarqué qui **communique** avec d'autres objets ou avec internet (Wi-Fi, Bluetooth, réseau mobile, réseaux bas débit comme LoRa ou Sigfox) : montre connectée, thermostat intelligent, enceinte connectée, compteur Linky, capteur de qualité de l'air…

Contraintes typiques : faible consommation électrique (fonctionnement sur batterie pendant des mois), faible coût, petite taille, **fiabilité** et **réactivité** (un airbag doit se déclencher en quelques millisecondes).

---

## 2. Architecture : capteurs, unité de traitement, actionneurs

```
                     ┌─────────────────────────┐
  Monde physique ──► │ CAPTEURS                │  mesurent une grandeur
  (température,      └───────────┬─────────────┘  physique → donnée numérique
   lumière, choc…)               ▼
                     ┌─────────────────────────┐
  Utilisateur ◄────► │ UNITÉ DE TRAITEMENT     │  microcontrôleur qui exécute
        (IHM)        │ (microcontrôleur +      │  le programme
                     │  programme)             │ ◄──► réseau (objet connecté)
                     └───────────┬─────────────┘
                                 ▼
                     ┌─────────────────────────┐
  Monde physique ◄── │ ACTIONNEURS             │  agissent sur le monde
                     └─────────────────────────┘  (moteur, LED, haut-parleur…)
```

| Élément | Rôle | Exemples |
|---|---|---|
| **Capteur** | Mesure une grandeur physique et la convertit en donnée numérique | thermomètre, accéléromètre, gyroscope, capteur de lumière, micro, caméra, GPS, détecteur de présence, capteur de pression |
| **Unité de traitement** | Microcontrôleur (petit processeur avec mémoire intégrée) qui exécute le programme | puce d'une carte micro:bit ou Arduino |
| **Actionneur** | Transforme un ordre numérique en action physique | moteur, servomoteur, électrovanne, LED, écran, haut-parleur, résistance chauffante, relais |
| **IHM** | Permet à l'utilisateur d'interagir avec le système | boutons, écran tactile, voyants, commande vocale, application sur smartphone |

---

## 3. La boucle de contrôle

Le programme d'un système embarqué tourne généralement en **boucle infinie** :

```
répéter indéfiniment :
    1. ACQUÉRIR : lire les capteurs
    2. TRAITER  : comparer aux consignes, décider
    3. AGIR     : commander les actionneurs
    attendre un court instant
```

**Exemple — thermostat de chauffage :**

```
consigne ← 19 °C
répéter indéfiniment :
    t ← lire la température
    si t < consigne − 0,5 :
        allumer le chauffage
    sinon si t > consigne + 0,5 :
        éteindre le chauffage
    attendre 1 minute
```

L'écart de 0,5 °C évite que le chauffage s'allume et s'éteigne sans arrêt autour de la consigne (c'est une **hystérésis**).

**Autres exemples de systèmes courants :**

| Système | Capteur(s) | Décision | Actionneur(s) |
|---|---|---|---|
| Éclairage automatique | détecteur de présence, capteur de luminosité | s'il fait sombre **et** qu'une présence est détectée | lampe, minuterie |
| Freinage ABS | capteurs de vitesse des roues | si une roue se bloque | relâche brièvement le frein de cette roue |
| Aide au stationnement | capteurs à ultrasons | plus l'obstacle est proche, plus les bips sont rapides | haut-parleur |
| Porte de garage | télécommande, capteur d'obstacle | arrêt si obstacle pendant la fermeture | moteur |
| Robot aspirateur | capteurs de chocs, de vide (escaliers), caméra | contourner, changer de direction | moteurs des roues, brosses |

---

## 4. Programmer une carte micro:bit en Python

La carte **micro:bit** contient un microcontrôleur, 25 LED (matrice 5 × 5), deux boutons A et B, un accéléromètre, une boussole, un capteur de température, un capteur de lumière, une radio et le Bluetooth. Elle se programme en **MicroPython** (éditeur en ligne python.microbit.org, Thonny ou Mu) ; l'éditeur en ligne contient un **simulateur**.

### 4.1 Afficher (actionneur : matrice de LED)

```python
from microbit import *

display.scroll("Bonjour")     # fait défiler un texte
display.show(Image.HAPPY)     # affiche une icône
sleep(1000)                   # attend 1000 ms = 1 s
display.clear()
```

### 4.2 Lire un capteur

```python
from microbit import *

while True:
    t = temperature()                 # en °C
    display.scroll(str(t))
    sleep(2000)
```

Autres capteurs : `display.read_light_level()` (lumière, de 0 à 255), `accelerometer.get_x()` (inclinaison), `accelerometer.was_gesture("shake")` (secousse), `compass.heading()` (boussole, en degrés).

### 4.3 Une IHM avec les boutons

```python
from microbit import *

compteur = 0
while True:
    if button_a.was_pressed():
        compteur = compteur + 1
        display.show(compteur)
    if button_b.was_pressed():
        compteur = 0
        display.show(compteur)
    sleep(50)
```

### 4.4 Boucle de contrôle : veilleuse automatique

```python
from microbit import *

SEUIL = 50
while True:
    lumiere = display.read_light_level()     # ACQUÉRIR
    if lumiere < SEUIL:                      # TRAITER
        pin0.write_digital(1)                # AGIR : allume une LED branchée sur la broche 0
    else:
        pin0.write_digital(0)
    sleep(500)
```

Remarque : sur la micro:bit, les LED de la matrice servent aussi de capteur de lumière ; l'affichage et la mesure ne peuvent pas avoir lieu exactement en même temps, d'où l'utilisation d'une LED externe sur la broche 0.

### 4.5 Communiquer : un objet connecté

```python
from microbit import *
import radio

radio.on()
radio.config(group=7)        # même groupe sur les deux cartes

while True:
    if button_a.was_pressed():
        radio.send("alerte")
    message = radio.receive()
    if message == "alerte":
        display.show(Image.SKULL)
        sleep(1000)
        display.clear()
```

---

## 5. Enjeux

- **Sécurité** : un objet connecté mal protégé (mot de passe par défaut jamais changé, absence de mises à jour) peut être piraté ; en 2016, le botnet **Mirai** a utilisé des centaines de milliers de caméras et box piratées pour paralyser de grands sites web.
- **Vie privée** : montres, enceintes ou jouets connectés collectent des données intimes (santé, voix, habitudes).
- **Environnement** : fabrication (métaux rares), consommation des serveurs associés, déchets électroniques, obsolescence.
- **Sûreté de fonctionnement** : dans les transports ou la santé, une erreur logicielle peut avoir des conséquences graves ; ces logiciels sont testés et parfois prouvés mathématiquement (ligne 14 du métro parisien, programme prouvé avec la méthode B).

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Système embarqué | Informatique intégrée à un objet pour une tâche précise, souvent en temps réel |
| Objet connecté | Système embarqué qui communique (Wi-Fi, Bluetooth, radio…) |
| Capteur / actionneur | Le capteur mesure (monde → numérique) ; l'actionneur agit (numérique → monde) |
| IHM | Boutons, écran, voyants, voix, application |
| Boucle de contrôle | Répéter : acquérir → traiter → agir |
| micro:bit | `temperature()`, `display.read_light_level()`, `button_a.was_pressed()`, `display.show()`, `pin0.write_digital()` |
