# Chapitre 2 — Internet
## TP sur machine — Explorer le réseau en ligne de commande

*Seconde SNT — Durée indicative : 1h30*

---

## Objectifs

- Trouver l'adresse IP de son poste et celle d'un serveur.
- Utiliser `ping`, `tracert` / `traceroute` et `nslookup`.
- Simuler en Python le découpage en paquets et le protocole du bit alterné.

Sous Windows, ouvrir l'**invite de commandes** (touche Windows, taper `cmd`). Sous Linux/macOS, ouvrir un **terminal**. Si les commandes sont bloquées par le réseau du lycée, utiliser un simulateur (Filius) ou un site de type « online traceroute ».

---

## Partie A — Mon adresse IP

**A.1.** Taper `ipconfig` (Windows) ou `ip a` (Linux). Relever l'adresse IPv4 de votre poste et l'adresse de la passerelle par défaut.

**A.2.** Comparer avec votre voisin : quelles parties de l'adresse sont communes ? Que peut-on en déduire ?

---

## Partie B — Du nom à l'adresse : `nslookup`

**B.1.** Taper `nslookup www.wikipedia.org`. Relever la ou les adresses IP obtenues.

**B.2.** Recommencer avec trois autres sites de votre choix. Un même nom peut-il correspondre à plusieurs adresses ? Pourquoi, à votre avis ?

**B.3.** Résolution inverse : taper `nslookup 8.8.8.8`. Quel nom obtient-on ?

---

## Partie C — Mesurer : `ping` et `tracert`

**C.1.** Taper `ping www.wikipedia.org`. Que mesure le temps affiché (en ms) ? Relever le temps moyen.

**C.2.** Taper `tracert www.wikipedia.org` (ou `traceroute`). Combien de routeurs sont traversés ?

**C.3.** Recommencer avec un site hébergé loin (par exemple `www.abc.net.au`, en Australie). Comparer le nombre de sauts et les temps. Expliquer.

---

## Partie D — Simulation en Python

**D.1.** Écrire une fonction `decouper(message, taille)` qui découpe une chaîne en une liste de paquets `(numero, morceau)` de `taille` caractères au plus.

**D.2.** Écrire une fonction `melanger(paquets)` qui renvoie les paquets dans le désordre (on pourra utiliser `random.shuffle` sur une copie), et une fonction `reassembler(paquets)` qui remet les paquets dans l'ordre grâce à leur numéro et reconstitue le message.

**D.3.** Simuler le bit alterné : écrire une fonction `envoyer(paquets, proba_perte)` qui, pour chaque paquet, tire au hasard s'il est perdu (`random.random() < proba_perte`). Tant que le paquet est perdu, on affiche « délai dépassé, réémission » et on recommence. Afficher le nombre total d'envois nécessaires.

**D.4.** Avec 20 paquets et une probabilité de perte de 0,3, combien d'envois faut-il en moyenne (répéter l'expérience 1 000 fois) ? Comparer avec 20 / (1 − 0,3).

---

## Corrigé indicatif

**A.2.** Les postes d'une même salle partagent en général les trois premiers nombres (par exemple `172.16.12.x`) : ils appartiennent au même réseau local.

**B.2.** Oui : les gros sites utilisent plusieurs serveurs (répartition de charge, serveurs proches des utilisateurs).

**B.3.** `dns.google` (serveur DNS public de Google).

**C.1.** Le temps d'aller-retour d'un petit paquet entre le poste et le serveur.

**C.3.** Plus de routeurs et des temps plus longs (souvent plus de 250 ms) : la distance physique (câbles sous-marins) et le nombre de sauts augmentent le délai.

```python
import random

def decouper(message, taille):
    paquets = []
    numero = 0
    for i in range(0, len(message), taille):
        paquets.append((numero, message[i:i + taille]))
        numero = numero + 1
    return paquets

def melanger(paquets):
    copie = list(paquets)
    random.shuffle(copie)
    return copie

def reassembler(paquets):
    tries = sorted(paquets)          # tri selon le numéro (premier élément)
    message = ""
    for numero, morceau in tries:
        message = message + morceau
    return message

p = decouper("Internet est un réseau de réseaux.", 5)
print(reassembler(melanger(p)))

def envoyer(paquets, proba_perte, afficher=True):
    envois = 0
    bit = 0
    for numero, morceau in paquets:
        recu = False
        while not recu:
            envois = envois + 1
            if random.random() < proba_perte:
                if afficher:
                    print("Paquet", numero, "bit", bit, ": délai dépassé, réémission")
            else:
                recu = True
        bit = 1 - bit                # on alterne le bit
    return envois

paquets = decouper("x" * 20, 1)      # 20 paquets
total = 0
for _ in range(1000):
    total = total + envoyer(paquets, 0.3, afficher=False)
print(total / 1000)                  # environ 28,6 = 20 / 0,7
```
