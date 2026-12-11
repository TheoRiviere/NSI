# Chapitre 2 — Internet
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (8 points)

**Question 1 (2 pts).** Quelle est la différence entre internet et le Web ?

**Question 2 (3 pts).** Expliquer le rôle du protocole IP et celui du protocole TCP.

**Question 3 (1 pt).** Que signifie l'expression « TCP est fiable mais ne garantit pas de délai » ?

**Question 4 (2 pts).** À quoi sert le DNS ? Donner un exemple.

---

### Partie 2 — Paquets et routage (7 points)

On a obtenu l'affichage suivant (simplifié) avec la commande `tracert` :

```
 1    1 ms   192.168.1.1
 2    9 ms   80.10.237.205
 3   11 ms   193.252.98.161
 4   24 ms   193.251.240.94
 5   26 ms   185.15.59.224
```

**Question 5 (2 pts).** Combien de routeurs sont traversés avant d'atteindre la destination ? À quoi correspond vraisemblablement la ligne 1 ?

**Question 6 (2 pts).** Donner deux avantages du découpage des données en paquets.

**Question 7 (3 pts).** Un émetteur utilise le protocole du bit alterné. Il envoie P1 (bit 0), reçoit ACK 0, envoie P2 (bit 1), mais P2 est perdu. Décrire la suite des échanges jusqu'à la bonne réception de P2.

---

### Partie 3 — Réseaux (5 points)

**Question 8 (2 pts).** Qu'est-ce qu'un réseau pair-à-pair ? Donner un usage légal.

**Question 9 (3 pts).** Classer les réseaux suivants du plus lent au plus rapide et préciser s'ils sont filaires ou non : 4G, modem 56k, fibre optique, ADSL.

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — Internet est le réseau mondial interconnectant des réseaux (1 pt) ; le Web est un service (pages reliées par des liens hypertextes) qui fonctionne grâce à internet (1 pt).

**Q2 (3 pts)** — IP : adressage et acheminement des paquets de routeur en routeur, sans garantie (1,5 pt). TCP : fiabilité, numérotation des paquets, remise en ordre, accusés de réception et réémission des paquets perdus (1,5 pt).

**Q3 (1 pt)** — Toutes les données arriveront complètes et dans l'ordre, mais on ne sait pas en combien de temps.

**Q4 (2 pts)** — Le DNS traduit un nom de domaine en adresse IP (1 pt). Exemple : `www.wikipedia.org` → `185.15.58.224` (ou toute adresse plausible) (1 pt).

**Q5 (2 pts)** — 4 routeurs intermédiaires avant la destination (ligne 5) (1 pt). La ligne 1 est la box / passerelle du réseau local (1 pt).

**Q6 (2 pts)** — Deux parmi : seul un paquet perdu est réémis ; plusieurs communications partagent la ligne ; les paquets peuvent contourner une panne ou un encombrement.

**Q7 (3 pts)** — L'émetteur n'obtient pas d'ACK 1 avant la fin de son minuteur (1 pt) ; il renvoie P2 avec le bit 1 (1 pt) ; le récepteur le reçoit et renvoie ACK 1, l'émetteur passe à P3 avec le bit 0 (1 pt).

**Q8 (2 pts)** — Réseau où chaque machine est à la fois client et serveur (1 pt). Exemple : distribution de logiciels libres, mises à jour de jeux (1 pt).

**Q9 (3 pts)** — Modem 56k (filaire) < ADSL (filaire) < 4G (sans fil) < fibre optique (filaire). Ordre : 2 pts ; nature filaire / sans fil : 1 pt. (On acceptera 4G et ADSL inversés avec justification, les débits réels étant variables.)
