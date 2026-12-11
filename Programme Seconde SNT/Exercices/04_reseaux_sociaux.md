# Chapitre 4 — Les réseaux sociaux
## Fiche d'exercices

*Seconde SNT*

---

### Exercice 1 — Identification ou authentification ?

Classer chaque élément : a) l'adresse e-mail ; b) le mot de passe ; c) le code reçu par SMS ; d) le pseudo ; e) la reconnaissance faciale du téléphone.

### Exercice 2 — Modèle économique

1. Pourquoi les réseaux sociaux sont-ils gratuits pour l'utilisateur ?
2. Citer trois données personnelles qui intéressent un annonceur.
3. Pourquoi une plateforme a-t-elle intérêt à ce que l'utilisateur passe le plus de temps possible sur l'application ?

### Exercice 3 — Calculs sur un graphe

```
  Léa ─── Tom ─── Inès
   │       │
  Sam ─── Noé ─── Lou ─── Max
```

1. Quels sont les amis de Noé ?
2. Quelle est la distance entre Léa et Max ? Entre Inès et Max ?
3. Recopier et compléter le tableau des distances, puis calculer l'excentricité de chaque sommet.
4. En déduire le diamètre, le rayon et le centre du graphe.
5. Qui faut-il informer en premier pour qu'une nouvelle atteigne tout le monde le plus vite possible ?

### Exercice 4 — Graphes particuliers

1. Quel est le diamètre d'un graphe en « étoile » de 10 sommets (un sommet central relié aux 9 autres, et aucune autre arête) ? Son rayon ? Son centre ?
2. Quel est le diamètre d'un graphe « chaîne » de 10 sommets (A1–A2–…–A10) ? Son centre ?
3. Lequel de ces deux graphes ressemble le plus à un « petit monde » ?

### Exercice 5 — Amitié ou abonnement ?

1. Sur Instagram, Lina suit un chanteur qui ne la suit pas. Pourquoi ne peut-on pas représenter cette relation par une simple arête ?
2. Comment pourrait-on la représenter ?

### Exercice 6 — Cyberviolence

Pour chaque situation, dire s'il s'agit de cyberviolence, et si oui de quel type, puis indiquer ce que la victime peut faire :
1. Un groupe de classe publie chaque jour des moqueries sur l'apparence d'un élève.
2. Un élève crée un faux compte au nom d'un camarade et y publie des messages.
3. Chacun des 30 internautes n'a envoyé qu'un seul message insultant à la même personne, après qu'un influenceur l'a désignée.

---

## Corrigés

### Exercice 1

Identification : a, d. Authentification : b, c, e.

### Exercice 2

1. Ils sont financés par la publicité ciblée, rendue efficace par la collecte des données personnelles des utilisateurs.
2. Âge, localisation, centres d'intérêt (pages aimées), historique d'achats, etc.
3. Plus l'utilisateur reste, plus il voit de publicités et plus la plateforme collecte de données : ses revenus augmentent.

### Exercice 3

1. Sam, Tom et Lou.
2. Léa–Max : 4 (Léa–Sam–Noé–Lou–Max ou Léa–Tom–Noé–Lou–Max) ; Inès–Max : 4 (Inès–Tom–Noé–Lou–Max).
3. Excentricités : Léa 4, Tom 3, Inès 4, Sam 3, Noé 2, Lou 3, Max 4.

| | Léa | Tom | Inès | Sam | Noé | Lou | Max |
|---|---|---|---|---|---|---|---|
| Léa | 0 | 1 | 2 | 1 | 2 | 3 | 4 |
| Tom | 1 | 0 | 1 | 2 | 1 | 2 | 3 |
| Inès | 2 | 1 | 0 | 3 | 2 | 3 | 4 |
| Sam | 1 | 2 | 3 | 0 | 1 | 2 | 3 |
| Noé | 2 | 1 | 2 | 1 | 0 | 1 | 2 |
| Lou | 3 | 2 | 3 | 2 | 1 | 0 | 1 |
| Max | 4 | 3 | 4 | 3 | 2 | 1 | 0 |

4. Diamètre 4, rayon 2, centre {Noé}.
5. Noé.

### Exercice 4

1. Diamètre 2 (deux sommets périphériques passent par le centre), rayon 1, centre = le sommet central.
2. Diamètre 9 ; centre {A5, A6} (excentricité 5).
3. L'étoile : beaucoup de sommets mais des distances très courtes.

### Exercice 5

1. Une arête est symétrique : elle dirait que le chanteur suit aussi Lina.
2. Par une **flèche** (arc) de Lina vers le chanteur : on parle de graphe **orienté**.

### Exercice 6

1. Cyberharcèlement (moqueries répétées). 2. Usurpation d'identité. 3. Cyberharcèlement en « raid » : la loi punit chaque participant même s'il n'a agi qu'une fois, car les messages sont concertés ou s'additionnent. Dans tous les cas : faire des captures d'écran, signaler et bloquer, en parler à un adulte, appeler le 3018.
