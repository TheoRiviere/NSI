# Chapitre 3 — Le Web
## Évaluation

*Seconde SNT — Durée : 45 min — Barème sur 20 points*

---

### Partie 1 — Questions de cours (6 points)

**Question 1 (2 pts).** Qui a inventé le Web, où et à quelle période ?

**Question 2 (2 pts).** Quel est le rôle du langage HTML ? Celui du langage CSS ?

**Question 3 (2 pts).** Que signifie le « s » de `https` ? Une page en `https` est-elle forcément digne de confiance ?

---

### Partie 2 — URL et HTTP (7 points)

On considère l'URL : `https://www.cinema-ville.fr/seances.php?film=dune&jour=samedi`

**Question 4 (3 pts).** Indiquer le protocole, le nom de domaine, la ressource demandée et les paramètres.

**Question 5 (2 pts).** Le fichier `seances.php` est un programme. Où est-il exécuté ? Pourquoi l'internaute ne peut-il pas voir son code ?

**Question 6 (2 pts).** Le serveur répond avec le code `404`. Que cela signifie-t-il ?

---

### Partie 3 — HTML et CSS (4 points)

**Question 7 (4 pts).** Écrire le code HTML d'une page (seulement le contenu du `<body>`) comportant : un titre « Mes films préférés », une liste à puces de trois films, et un lien vers `https://www.imdb.com` avec le texte « Base de données ». Écrire ensuite une règle CSS qui affiche les éléments de liste en bleu.

---

### Partie 4 — Usages (3 points)

**Question 8 (3 pts).** Donner deux raisons pour lesquelles deux élèves qui tapent la même recherche dans un moteur de recherche peuvent obtenir des résultats différents, puis une règle à respecter pour vérifier la fiabilité d'une information trouvée.

---

## Corrigé et barème détaillé

**Q1 (2 pts)** — Tim Berners-Lee (1 pt), au CERN à Genève, entre 1989 et 1991 (1 pt).

**Q2 (2 pts)** — HTML décrit le contenu et la structure de la page (1 pt) ; CSS décrit la mise en forme, le style (1 pt).

**Q3 (2 pts)** — *Secure* : les échanges entre navigateur et serveur sont chiffrés (1 pt). Non : un site malveillant peut aussi utiliser `https` ; le cadenas garantit la confidentialité de l'échange, pas l'honnêteté du site (1 pt).

**Q4 (3 pts)** — Protocole `https` (0,5 pt), domaine `www.cinema-ville.fr` (0,5 pt), ressource `/seances.php` (1 pt), paramètres `film=dune` et `jour=samedi` (1 pt).

**Q5 (2 pts)** — Sur le serveur (1 pt) ; seul le résultat (une page HTML) est envoyé au navigateur (1 pt).

**Q6 (2 pts)** — La ressource demandée n'a pas été trouvée sur le serveur.

**Q7 (4 pts)**

```html
<h1>Mes films préférés</h1>
<ul>
  <li>Film 1</li>
  <li>Film 2</li>
  <li>Film 3</li>
</ul>
<a href="https://www.imdb.com">Base de données</a>
```

```css
li { color: blue; }
```

Barème : titre (0,5 pt), liste correcte (1,5 pt), lien (1 pt), règle CSS (1 pt).

**Q8 (3 pts)** — Deux raisons parmi : personnalisation selon l'historique ou le compte, localisation, langue, annonces publicitaires différentes (2 pts). Règle : croiser plusieurs sources, vérifier l'auteur, la date, l'origine du site (1 pt).
