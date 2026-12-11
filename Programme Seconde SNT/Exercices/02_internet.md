# Chapitre 2 — Internet
## Fiche d'exercices

*Seconde SNT*

---

### Exercice 1 — Vrai ou faux ?

Justifier chaque réponse.

1. Internet et le Web désignent la même chose.
2. Le protocole IP garantit que tous les paquets arrivent à destination.
3. Les paquets d'un même fichier empruntent toujours le même chemin.
4. TCP garantit que les données arrivent dans l'ordre.
5. TCP garantit que les données arrivent en moins d'une seconde.

### Exercice 2 — Adresses IP

1. L'adresse `192.168.1.300` est-elle une adresse IPv4 valide ? Pourquoi ?
2. Combien de bits comporte une adresse IPv4 ? Une adresse IPv6 ?
3. Pourquoi a-t-on dû créer IPv6 ?

### Exercice 3 — Découpage en paquets

Un fichier de 3 Mo (3 000 000 octets) est envoyé en paquets transportant chacun 1 460 octets de données.

1. Combien de paquets faut-il au minimum ?
2. Chaque paquet ajoute 40 octets d'en-têtes (TCP + IP). Quel volume total est réellement transmis ? Quel pourcentage représentent les en-têtes ?
3. Le paquet n°1 200 est perdu. Que se passe-t-il avec TCP ? Que se passerait-il si on n'avait pas découpé le fichier ?

### Exercice 4 — Routage

On donne le réseau suivant ; les nombres indiquent le temps de transit en millisecondes entre deux routeurs.

```
   A ──5── B ──3── D
   │       │       │
   2       4       1
   │       │       │
   C ──8── E ──6── F
```

1. Donner deux chemins possibles de A vers F.
2. Quel est le chemin le plus rapide ? Quelle est sa durée ?
3. Le lien B–D tombe en panne. Quel est alors le chemin le plus rapide ?
4. Pourquoi la tolérance aux pannes est-elle un atout d'internet ?

### Exercice 5 — Bit alterné

Compléter le chronogramme suivant (l'émetteur envoie 3 paquets P1, P2, P3 ; l'accusé de réception de P2 se perd).

```
Émetteur                      Récepteur
P1 (bit ?) ────────────────►
           ◄──────────────── ACK ?
P2 (bit ?) ────────────────►
           ◄──────X          ACK ?   (perdu)
...
```

Expliquer comment le récepteur sait qu'il reçoit P2 en double.

### Exercice 6 — DNS

1. Décomposer le nom `www.lemonde.fr` en indiquant le domaine de premier niveau.
2. Expliquer le rôle d'un serveur DNS.
3. Pourquoi un serveur DNS garde-t-il les réponses en cache ?

### Exercice 7 — Pair-à-pair

Citer deux usages légaux et un usage illicite des réseaux pair-à-pair. Expliquer pourquoi un fichier très populaire se télécharge plus vite en pair-à-pair.

---

## Corrigés

### Exercice 1

1. Faux : internet est le réseau, le Web un service qui l'utilise.
2. Faux : IP achemine « au mieux », sans garantie ; c'est TCP qui détecte les pertes.
3. Faux : chaque paquet est routé indépendamment.
4. Vrai : grâce aux numéros de séquence.
5. Faux : TCP garantit la fiabilité, pas le délai.

### Exercice 2

1. Non : chaque nombre doit être compris entre 0 et 255.
2. 32 bits ; 128 bits.
3. Les 2³² ≈ 4,3 milliards d'adresses IPv4 ne suffisent plus face au nombre d'appareils connectés.

### Exercice 3

1. 3 000 000 / 1 460 ≈ 2 054,8, donc **2 055 paquets**.
2. 2 055 × 40 = 82 200 octets d'en-têtes ; total ≈ 3 082 200 octets ; les en-têtes représentent environ 2,7 % du total.
3. TCP détecte l'absence du paquet 1 200 (pas d'accusé de réception) et seul ce paquet est réémis. Sans découpage, il faudrait renvoyer les 3 Mo.

### Exercice 4

1. A–B–D–F et A–C–E–F (ou A–B–E–F).
2. A–B–D–F : 5 + 3 + 1 = **9 ms** (A–B–E–F : 15 ms ; A–C–E–F : 16 ms).
3. A–B–E–F : 5 + 4 + 6 = **15 ms**.
4. Si un lien ou un routeur tombe, les paquets passent par un autre chemin : le réseau continue de fonctionner.

### Exercice 5

P1 bit 0, ACK 0 ; P2 bit 1, ACK 1 perdu ; le minuteur de l'émetteur expire, il renvoie P2 bit 1 ; le récepteur reçoit à nouveau un bit 1 alors qu'il attendait un bit 0 : c'est un doublon, il l'ignore et renvoie ACK 1 ; l'émetteur envoie P3 bit 0, ACK 0.

### Exercice 6

1. `fr` (premier niveau), `lemonde` (domaine), `www` (machine).
2. Il traduit un nom de domaine en adresse IP.
3. Pour répondre plus vite aux demandes suivantes et limiter le nombre de requêtes sur le réseau.

### Exercice 7

Légaux : distribution de distributions Linux, mises à jour de jeux, blockchain. Illicite : partage de films ou musiques protégés sans autorisation. Un fichier populaire est partagé par beaucoup de pairs : on en télécharge des morceaux depuis de nombreuses sources simultanément.
