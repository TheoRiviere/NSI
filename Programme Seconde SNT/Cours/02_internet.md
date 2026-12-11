# Chapitre 2 — Internet

## Objectifs

- Distinguer le rôle des protocoles IP et TCP.
- Comprendre le découpage des données en paquets, leur encapsulation et leur routage.
- Associer une adresse symbolique (nom de domaine) à une adresse IP grâce au DNS.
- Décrire l'intérêt et les usages des réseaux pair-à-pair.
- Caractériser quelques réseaux physiques et l'ordre de grandeur du trafic.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Protocole TCP/IP : paquets, routage des paquets | Distinguer le rôle des protocoles IP et TCP. Caractériser les principes du routage et ses limites. Distinguer la fiabilité de transmission et l'absence de garantie temporelle |
| | Sur des exemples réels, retrouver une adresse IP à partir d'une adresse symbolique et inversement |
| | Mettre en évidence l'intérêt du découpage des données en paquets et de leur encapsulation |
| | Dérouler le fonctionnement d'un protocole simple de récupération de perte de paquets |
| Adresses symboliques et serveurs DNS | Sur des exemples réels, retrouver une adresse IP à partir d'une adresse symbolique et inversement |
| Réseaux pair-à-pair | Décrire l'intérêt des réseaux pair-à-pair ainsi que les usages illicites qu'on peut en faire |
| Indépendance d'internet par rapport au réseau physique | Caractériser quelques types de réseaux physiques : obsolètes ou actuels, rapides ou lents, filaires ou non. Caractériser l'ordre de grandeur du trafic de données sur internet et son évolution |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1969 | **ARPANET**, réseau financé par l'armée américaine, relie 4 universités |
| 1971-1973 | Réseau français **Cyclades** (Louis Pouzin) : invention du **datagramme**, paquet acheminé indépendamment des autres |
| 1974 | Vinton Cerf et Robert Kahn publient le principe de **TCP/IP** |
| 1983 | ARPANET adopte TCP/IP : naissance d'**internet** au sens actuel |
| 1983-1984 | Création du **DNS** (Paul Mockapetris) |
| 1989-1991 | Invention du **Web** au CERN (voir chapitre 3) |
| Années 2000 | Haut débit (ADSL), Wi-Fi, puis 3G/4G ; essor du pair-à-pair |
| Années 2010-2020 | Fibre optique, 5G ; plus de la moitié de l'humanité connectée |

**À ne pas confondre :** internet est le **réseau** (l'infrastructure et ses protocoles) ; le Web n'est qu'**un service** utilisant internet, comme la messagerie, la visioconférence ou les jeux en ligne.

---

## 1. Internet, un réseau de réseaux

Internet interconnecte des millions de réseaux (domestiques, d'entreprises, d'opérateurs) grâce à des **routeurs**. Chaque machine connectée possède une **adresse IP** :

- **IPv4** : 32 bits, notée en 4 nombres de 0 à 255 séparés par des points, par exemple `192.168.1.12`. Environ 4,3 milliards d'adresses (2³²), aujourd'hui insuffisantes.
- **IPv6** : 128 bits, notée en hexadécimal, par exemple `2001:db8::1`. Nombre d'adresses quasi illimité (2¹²⁸).

---

## 2. Les paquets et leur encapsulation

Les données (un fichier, une page, une vidéo) sont **découpées en paquets** de petite taille (environ 1 500 octets au maximum sur Ethernet).

**Intérêts du découpage :**
- un paquet perdu ou abîmé est réémis seul, pas tout le fichier ;
- plusieurs communications partagent la même ligne en même temps ;
- les paquets peuvent emprunter des chemins différents si une route est encombrée ou coupée.

**Encapsulation :** chaque couche de protocole ajoute ses informations (un **en-tête**) autour des données, comme des enveloppes emboîtées :

```
[ En-tête IP | [ En-tête TCP | [ Données de l'application ] ] ]
  adresses IP    numéros de port,
  source/dest.   numéro de séquence
```

---

## 3. Rôle des protocoles IP et TCP

| Protocole | Rôle | Analogie |
|---|---|---|
| **IP** (*Internet Protocol*) | **Adressage et acheminement** de chaque paquet de la machine source vers la machine destination, de routeur en routeur | l'adresse sur l'enveloppe et le réseau postal |
| **TCP** (*Transmission Control Protocol*) | **Fiabilité** : numérote les paquets, remet les données dans l'ordre, détecte les pertes et redemande les paquets manquants (accusés de réception) | le recommandé avec accusé de réception |

IP seul ne garantit rien : un paquet peut être perdu, dupliqué ou arriver dans le désordre. TCP, installé sur les machines aux deux extrémités, rend la transmission **fiable**.

**Fiabilité ≠ rapidité :** TCP garantit que les données arrivent complètes et dans l'ordre, mais **pas en combien de temps**. Il n'y a aucune garantie temporelle : c'est pourquoi une visioconférence peut « saccader ». Pour les applications où la rapidité prime (jeux, appels vidéo), on utilise souvent **UDP**, plus léger mais sans garantie de livraison.

---

## 4. Le routage

Un **routeur** reçoit un paquet, lit l'adresse IP de destination et consulte sa **table de routage** pour choisir le prochain routeur. Chaque routeur ne connaît que le prochain saut, pas le chemin complet.

```
PC ──► Box ──► Routeur FAI ──► Routeur A ──► Routeur B ──► Serveur
                                    └──► Routeur C ──┘   (chemin alternatif)
```

**Limites du routage :**
- un paquet peut être perdu si un routeur est saturé (sa file d'attente est pleine) ;
- un paquet peut tourner en boucle : chaque paquet porte une durée de vie (**TTL**, *Time To Live*) diminuée de 1 à chaque routeur ; à 0, le paquet est détruit ;
- les chemins ne sont pas forcément les plus courts.

La commande `tracert` (Windows) ou `traceroute` (Linux, macOS) affiche la liste des routeurs traversés pour atteindre une destination.

---

## 5. Un protocole de récupération des pertes : le bit alterné

Le **protocole du bit alterné** est un exemple simple de mécanisme de fiabilité :

1. L'émetteur envoie un paquet marqué d'un bit `0`, et lance un minuteur.
2. Le récepteur, s'il reçoit le paquet, renvoie un **accusé de réception** (ACK) portant le même bit `0`.
3. À réception de l'ACK `0`, l'émetteur envoie le paquet suivant marqué `1`, et ainsi de suite en alternant.
4. Si l'émetteur ne reçoit pas l'ACK avant la fin du minuteur, il **renvoie** le même paquet.
5. Si le récepteur reçoit deux fois un paquet avec le même bit (parce que l'ACK s'était perdu), il reconnaît le **doublon**, l'ignore et renvoie l'ACK.

```
Émetteur                 Récepteur
  P1 (bit 0) ──────────►  reçu, ACK 0
             ◄──────────
  P2 (bit 1) ────X        perdu !
  (délai dépassé)
  P2 (bit 1) ──────────►  reçu, ACK 1
             ◄──────────
```

TCP utilise des mécanismes plus perfectionnés reposant sur la même idée (numéros de séquence, accusés de réception, réémission).

---

## 6. Adresses symboliques et DNS

Retenir `142.250.179.110` est difficile ; on utilise un **nom de domaine** (adresse symbolique) comme `www.education.gouv.fr`.

Le **DNS** (*Domain Name System*) est un annuaire réparti dans le monde entier qui traduit les noms de domaine en adresses IP. Il est **hiérarchique** :

```
                 . (racine)
        ┌────────┼────────┐
       fr       com      org        ← domaines de premier niveau (TLD)
        │
       gouv                          ← sous-domaine
        │
    education                        ← domaine
        │
       www                           ← nom de la machine
```

**Résolution d'un nom :** l'ordinateur demande à un serveur DNS (souvent celui du fournisseur d'accès) ; si celui-ci ne connaît pas la réponse, il interroge un serveur racine, qui l'oriente vers le serveur de `.fr`, puis vers celui de `gouv.fr`, etc. Les réponses sont gardées en **cache** pour accélérer les demandes suivantes.

Commandes utiles : `nslookup www.wikipedia.org` donne l'adresse IP ; `nslookup <adresse IP>` donne, quand il existe, le nom associé (résolution inverse).

---

## 7. Réseaux pair-à-pair

Dans le modèle **client-serveur**, un serveur central fournit les données à des clients. Dans un réseau **pair-à-pair** (*peer-to-peer*, P2P), chaque machine est à la fois cliente et serveur : elle télécharge et partage en même temps.

| Intérêts | Limites et usages illicites |
|---|---|
| Pas de serveur central coûteux ni de point de panne unique | Partage d'œuvres protégées sans autorisation (téléchargement illégal, sanctionné en France — dispositif Hadopi, aujourd'hui Arcom) |
| Plus il y a d'utilisateurs, plus la diffusion est rapide | Diffusion de logiciels malveillants |
| Usages légaux : distribution de logiciels libres (images Linux), mises à jour de jeux, BitTorrent, blockchain | Difficulté de contrôle des contenus |

---

## 8. Indépendance vis-à-vis du réseau physique

Les protocoles d'internet fonctionnent quel que soit le support physique : c'est ce qui a permis son extension.

| Réseau physique | Type | Débit (ordre de grandeur) | Statut |
|---|---|---|---|
| Modem RTC (ligne téléphonique) | filaire | 56 kbit/s | obsolète |
| ADSL | filaire (cuivre) | quelques Mbit/s à 20 Mbit/s | en fin de vie (arrêt progressif du cuivre en France d'ici 2030) |
| Fibre optique | filaire (lumière) | 1 à 10 Gbit/s | actuel |
| Wi-Fi | sans fil (radio) | 100 Mbit/s à quelques Gbit/s | actuel |
| 4G / 5G | sans fil (radio) | dizaines de Mbit/s à 1 Gbit/s | actuel |
| Satellite | sans fil | de dizaines à centaines de Mbit/s | zones isolées |
| Câbles sous-marins | fibre | des centaines de Tbit/s par câble | transportent l'essentiel du trafic intercontinental |

**Trafic :** le volume de données échangées sur internet croît très vite (de l'ordre de +20 à 30 % par an) et se compte en **centaines d'exaoctets par mois** (1 Eo = 10¹⁸ octets). La **vidéo** en représente la majorité.

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Paquet | Morceau de données avec un en-tête ; acheminé indépendamment |
| IP | Adresse et achemine chaque paquet (pas de garantie) |
| TCP | Fiabilise : ordre, accusés de réception, réémission (pas de garantie de délai) |
| Routage | De routeur en routeur grâce aux tables de routage ; TTL contre les boucles |
| DNS | Annuaire hiérarchique : nom de domaine → adresse IP |
| Pair-à-pair | Chaque machine est client et serveur |
| Réseau physique | Internet fonctionne sur tous les supports (cuivre, fibre, radio…) |
