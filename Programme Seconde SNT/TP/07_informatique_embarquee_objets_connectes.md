# Chapitre 7 — Informatique embarquée et objets connectés
## TP sur machine — Programmer une carte micro:bit

*Seconde SNT — MicroPython — Durée indicative : 2h*

---

## Objectifs

- Écrire des programmes d'acquisition (capteurs) et de commande (actionneurs).
- Réaliser une IHM simple avec les boutons et l'écran.
- Mettre en œuvre une boucle de contrôle et une communication radio.

Matériel : cartes micro:bit (ou le simulateur de **python.microbit.org**), câble USB. Pour transférer un programme : bouton « Send to micro:bit » de l'éditeur, ou téléchargement du fichier `.hex` à copier sur la carte.

---

## Partie A — Premiers pas

**A.1.** Faire défiler votre prénom, puis afficher `Image.HAPPY` pendant 2 secondes.

**A.2.** Créer une image personnalisée : chaque ligne indique l'intensité des 5 LED (de 0 à 9).

```python
from microbit import *
maison = Image("00900:"
               "09990:"
               "99999:"
               "90009:"
               "99999")
display.show(maison)
```

Dessiner votre propre motif.

---

## Partie B — Acquisition : une station météo

**B.1.** Écrire un programme qui affiche la température toutes les 3 secondes.

**B.2.** Modifier le programme : un appui sur A affiche la température, un appui sur B affiche le niveau de lumière. Quelle IHM avez-vous réalisée ?

**B.3.** Enregistrer les mesures : stocker 10 mesures de température (une par seconde) dans une liste, puis afficher la valeur minimale, maximale et moyenne.

---

## Partie C — Boucle de contrôle : le niveau à bulle

**C.1.** Afficher en continu la valeur de `accelerometer.get_x()` en inclinant la carte. Quelles valeurs obtient-on à plat ? Inclinée à fond à gauche ? À droite ?

**C.2.** Écrire un programme « niveau à bulle » : une seule LED allumée sur la ligne du milieu, dont la colonne (0 à 4) dépend de l'inclinaison. On utilisera `display.set_pixel(colonne, 2, 9)` après `display.clear()`. Indication : `colonne = (x + 1024) * 5 // 2049`, limitée entre 0 et 4.

**C.3.** Ajouter un son (si la carte a un haut-parleur, micro:bit V2) quand la carte est parfaitement horizontale : `music.pitch(880, 100)` après `import music`.

---

## Partie D — Objets connectés : messagerie radio

Par binômes, avec deux cartes réglées sur le même groupe radio (choisir un numéro de groupe unique par binôme, entre 0 et 255).

**D.1.** Quand on appuie sur A, la carte envoie `"oui"` ; sur B, `"non"`. La carte réceptrice affiche `Image.YES` ou `Image.NO`.

**D.2.** Alarme connectée : une carte posée sur une porte détecte un mouvement (`accelerometer.was_gesture("shake")`) et envoie `"intrusion"` ; l'autre carte affiche une alerte. Identifier capteur, actionneur, IHM et moyen de communication.

**D.3.** Quelles failles de sécurité présente ce système ? (Indice : que peut faire un autre binôme qui découvre votre numéro de groupe ?)

---

## Corrigé indicatif

```python
# --- B.2 et B.3 ---
from microbit import *

while True:
    if button_a.was_pressed():
        display.scroll(str(temperature()) + "C")
    if button_b.was_pressed():
        display.scroll(str(display.read_light_level()))
    sleep(50)
```

```python
from microbit import *

mesures = []
for i in range(10):
    mesures.append(temperature())
    sleep(1000)
moyenne = sum(mesures) / len(mesures)
display.scroll("min " + str(min(mesures)) + " max " + str(max(mesures))
               + " moy " + str(round(moyenne, 1)))
```

```python
# --- C.2 ---
from microbit import *

while True:
    x = accelerometer.get_x()          # environ de -1024 à 1024
    colonne = (x + 1024) * 5 // 2049
    colonne = max(0, min(4, colonne))
    display.clear()
    display.set_pixel(colonne, 2, 9)
    sleep(50)
```

```python
# --- D.2 : carte émettrice (porte) ---
from microbit import *
import radio
radio.on()
radio.config(group=42)
while True:
    if accelerometer.was_gesture("shake"):
        radio.send("intrusion")
    sleep(50)

# --- D.2 : carte réceptrice ---
from microbit import *
import radio
radio.on()
radio.config(group=42)
while True:
    if radio.receive() == "intrusion":
        display.show(Image.SKULL)
        sleep(2000)
        display.clear()
```

**D.2.** Capteur : accéléromètre ; actionneur : matrice de LED ; IHM : l'écran de LED ; communication : radio.

**D.3.** Les messages ne sont ni chiffrés ni authentifiés : un autre groupe peut écouter les messages ou envoyer de fausses alertes en utilisant le même numéro de groupe.
