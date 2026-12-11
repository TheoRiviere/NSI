# Chapitre 7 — Informatique embarquée et objets connectés
## Fiche d'exercices

*Seconde SNT — MicroPython pour micro:bit*

---

### Exercice 1 — Capteur ou actionneur ?

Classer : a) moteur ; b) thermomètre ; c) haut-parleur ; d) microphone ; e) accéléromètre ; f) LED ; g) caméra ; h) servomoteur ; i) écran ; j) détecteur de fumée.

### Exercice 2 — Analyser un système

Pour chacun des systèmes suivants, identifier au moins un capteur, un actionneur et l'IHM, puis écrire l'algorithme de contrôle en langage naturel.
1. Un arrosage automatique de jardin.
2. Un radar pédagogique (affiche la vitesse des voitures avec un smiley vert ou rouge).
3. Un feu tricolore à détection de piétons (bouton d'appel).

### Exercice 3 — Lire un programme micro:bit

```python
from microbit import *

while True:
    x = accelerometer.get_x()
    if x > 300:
        display.show(Image.ARROW_E)
    elif x < -300:
        display.show(Image.ARROW_W)
    else:
        display.show(Image.SQUARE_SMALL)
    sleep(100)
```

1. Quel capteur est utilisé ? Quel actionneur ?
2. Décrire le comportement de la carte quand on l'incline.
3. Pourquoi le programme est-il dans une boucle `while True` ?

### Exercice 4 — Écrire des programmes

1. Écrire un programme qui affiche un cœur (`Image.HEART`) quand on appuie sur A et un visage triste (`Image.SAD`) quand on appuie sur B.
2. Écrire un programme qui affiche « Chaud » si la température dépasse 25 °C, « Froid » si elle est inférieure à 15 °C, et rien sinon, en répétant la mesure toutes les 5 secondes.
3. Écrire un programme « dé électronique » : quand on secoue la carte, elle affiche un nombre au hasard entre 1 et 6 (utiliser `import random` et `random.randint(1, 6)`).

### Exercice 5 — Thermostat

1. Expliquer pourquoi un thermostat qui allume le chauffage dès que t < 19 et l'éteint dès que t ≥ 19 fonctionnerait mal.
2. Proposer une amélioration.

### Exercice 6 — Sécurité des objets connectés

Citer trois bonnes pratiques pour sécuriser une caméra connectée installée à la maison.

---

## Corrigés

### Exercice 1

Capteurs : b, d, e, g, j. Actionneurs : a, c, f, h, i.

### Exercice 2

1. Capteurs : humidité du sol, pluie, horloge ; actionneur : électrovanne ; IHM : écran, boutons de programmation. Algorithme : répéter, si le sol est sec et qu'il ne pleut pas et qu'il est l'heure d'arroser, ouvrir la vanne ; sinon la fermer.
2. Capteur : radar (mesure la vitesse) ; actionneur : panneau lumineux ; IHM : le panneau lui-même. Si vitesse > limite, afficher la vitesse en rouge et un smiley triste ; sinon en vert.
3. Capteurs : bouton d'appel, éventuellement détecteur de véhicules ; actionneurs : feux ; IHM : bouton et voyant « attendez ». Quand le bouton est pressé, attendre la fin du temps minimal de vert voitures, passer à l'orange puis au rouge, allumer le vert piétons pendant une durée fixée, puis revenir.

### Exercice 3

1. Capteur : accéléromètre ; actionneur : matrice de LED.
2. Inclinée à droite (x > 300) : flèche vers la droite (Est) ; à gauche : flèche vers la gauche ; à plat : petit carré.
3. Un système embarqué doit surveiller ses capteurs en permanence : la boucle de contrôle tourne tant que la carte est alimentée.

### Exercice 4

```python
from microbit import *

while True:
    if button_a.was_pressed():
        display.show(Image.HEART)
    if button_b.was_pressed():
        display.show(Image.SAD)
    sleep(50)
```

```python
from microbit import *

while True:
    t = temperature()
    if t > 25:
        display.scroll("Chaud")
    elif t < 15:
        display.scroll("Froid")
    else:
        display.clear()
    sleep(5000)
```

```python
from microbit import *
import random

while True:
    if accelerometer.was_gesture("shake"):
        display.show(random.randint(1, 6))
    sleep(50)
```

### Exercice 5

1. Autour de 19 °C, la moindre variation ferait commuter le chauffage en permanence (usure, bruit).
2. Utiliser deux seuils : allumer en dessous de 18,5 °C et éteindre au-dessus de 19,5 °C (hystérésis).

### Exercice 6

Changer le mot de passe par défaut, installer les mises à jour, désactiver l'accès à distance s'il n'est pas utile, placer les objets connectés sur un réseau Wi-Fi séparé, choisir un fabricant sérieux.
