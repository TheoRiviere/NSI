# Chapitre 7 — Informatique embarquée et objets connectés
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (6 points)

**Question 1 (2 pts).** Définir un système embarqué. Quelle différence avec un objet connecté ?

**Question 2 (2 pts).** Quel est le rôle d'un capteur ? D'un actionneur ? Donner un exemple de chacun.

**Question 3 (2 pts).** Qu'est-ce qu'une IHM ? Donner deux exemples.

---

### Partie 2 — Analyse d'un système (6 points)

Un store banne automatique se déploie quand il y a du soleil et se replie en cas de vent fort, pour éviter d'être arraché. L'utilisateur peut aussi le commander avec une télécommande.

**Question 4 (3 pts).** Identifier les capteurs, l'actionneur et l'IHM.

**Question 5 (3 pts).** Écrire l'algorithme de contrôle en langage naturel. Quelle condition doit être prioritaire ? Pourquoi ?

---

### Partie 3 — Programmation micro:bit (8 points)

```python
from microbit import *

while True:
    if button_a.is_pressed() and button_b.is_pressed():
        display.show(Image.HEART)
    elif button_a.is_pressed():
        display.show("A")
    else:
        display.clear()
    sleep(100)
```

**Question 6 (3 pts).** Décrire ce qu'affiche la carte : a) sans appui ; b) en appuyant sur A ; c) en appuyant sur B ; d) en appuyant sur A et B.

**Question 7 (5 pts).** Écrire un programme pour une carte posée dans une serre : toutes les 10 secondes, elle mesure la température ; si elle dépasse 30 °C, elle affiche `Image.ANGRY` et met la broche 1 à l'état haut (`pin1.write_digital(1)`) pour mettre en marche un ventilateur ; sinon, elle affiche `Image.HAPPY` et coupe le ventilateur.

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — Un système embarqué est un système informatique intégré à un objet pour accomplir une tâche précise, souvent de façon autonome (1 pt). Un objet connecté est un système embarqué qui communique avec d'autres objets ou avec internet (1 pt).

**Q2 (2 pts)** — Un capteur mesure une grandeur physique et la convertit en donnée numérique, ex. thermomètre (1 pt) ; un actionneur agit sur le monde physique à partir d'un ordre numérique, ex. moteur (1 pt).

**Q3 (2 pts)** — Interface homme-machine : moyen par lequel l'utilisateur interagit avec le système (1 pt). Exemples : boutons, écran tactile, voyants, commande vocale (1 pt).

**Q4 (3 pts)** — Capteurs : capteur d'ensoleillement, anémomètre (capteur de vent) (1,5 pt). Actionneur : moteur du store (1 pt). IHM : télécommande (0,5 pt).

**Q5 (3 pts)**

```
répéter indéfiniment :
    si le vent est fort : replier le store
    sinon si l'utilisateur a donné un ordre : exécuter l'ordre
    sinon si il y a du soleil : déployer le store
    sinon : replier le store
```

Algorithme cohérent (2 pts). Le vent est prioritaire, même sur la commande de l'utilisateur, car c'est une condition de sécurité : sinon le store risquerait d'être endommagé (1 pt).

**Q6 (3 pts)** — a) rien ; b) la lettre A ; c) rien (aucune condition ne teste B seul) ; d) un cœur (la première condition est testée en premier). (b, c et d : 1 pt chacun.)

**Q7 (5 pts)**

```python
from microbit import *

while True:
    if temperature() > 30:
        display.show(Image.ANGRY)
        pin1.write_digital(1)
    else:
        display.show(Image.HAPPY)
        pin1.write_digital(0)
    sleep(10000)
```

Barème : import et boucle infinie (1 pt), lecture du capteur (1 pt), condition (1 pt), commandes des deux actionneurs dans les deux cas (1 pt), attente de 10 000 ms (1 pt).
