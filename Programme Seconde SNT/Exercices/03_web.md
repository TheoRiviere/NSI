# Chapitre 3 — Le Web
## Fiche d'exercices

*Seconde SNT*

---

### Exercice 1 — Repères historiques

Associer chaque date à un événement : 1965, 1989, 1993, 1998.
a) Création de Google ; b) Proposition du Web au CERN ; c) Invention du mot « hypertexte » ; d) Le Web entre dans le domaine public.

### Exercice 2 — Décomposer des URL

Pour chaque URL, donner le protocole, le nom de domaine, le chemin et les paramètres éventuels. La connexion est-elle sécurisée ?

1. `https://fr.wikipedia.org/wiki/Tim_Berners-Lee`
2. `http://www.meteo-locale.fr/prevision.php?ville=Lyon&jours=3`
3. `https://www.boutique.fr/panier?id=4521#total`

### Exercice 3 — Lire du HTML

```html
<h1>Recette des crêpes</h1>
<p>Ingrédients pour <strong>4 personnes</strong> :</p>
<ol>
  <li>250 g de farine</li>
  <li>4 œufs</li>
  <li>50 cl de lait</li>
</ol>
<p>Source : <a href="https://www.cuisine.fr">cuisine.fr</a></p>
```

1. Dessiner le rendu de cette page dans un navigateur.
2. Quelle est la différence entre `<ol>` et `<ul>` ?
3. Écrire la règle CSS qui affiche les titres de niveau 1 en rouge et centrés.

### Exercice 4 — Trouver les erreurs

Corriger ce code HTML :

```html
<p>Voici <strong>mon site</p></strong>
<a src="page2.html">Page suivante<a>
<img href="chat.jpg">
```

### Exercice 5 — Requête HTTP

```
GET /search?q=tour+eiffel&hl=fr HTTP/1.1
Host: www.moteur.fr
User-Agent: Mozilla/5.0 (Android 14; Mobile) Firefox/133.0
```

1. Quelle ressource est demandée, sur quel serveur ?
2. Quels paramètres sont transmis ? Que représentent-ils vraisemblablement ?
3. Quelles informations le serveur apprend-il sur l'utilisateur ?
4. Pour un formulaire de connexion avec mot de passe, pourquoi préfère-t-on la méthode `POST` et le protocole `https` ?

### Exercice 6 — Client ou serveur ?

Pour chaque action, dire si elle s'exécute sur le client ou sur le serveur :
a) vérifier qu'un mot de passe correspond au compte ; b) afficher un menu déroulant quand on survole un bouton ; c) enregistrer une commande dans la base de données ; d) appliquer la feuille de style CSS ; e) vérifier qu'un champ « e-mail » contient un `@` avant l'envoi.

### Exercice 7 — Droits et licences

1. Peut-on utiliser librement dans un exposé une photo trouvée sur un moteur de recherche d'images ?
2. Une photo est sous licence **CC BY-NC**. Que peut-on en faire ? Que ne peut-on pas faire ?

### Exercice 8 — Cookies

Expliquer ce qu'est un cookie tiers et pourquoi les régies publicitaires les utilisent. La navigation privée empêche-t-elle le site visité de savoir qui vous êtes si vous vous connectez à votre compte ?

---

## Corrigés

### Exercice 1

1965 : c ; 1989 : b ; 1993 : d ; 1998 : a.

### Exercice 2

1. `https`, `fr.wikipedia.org`, `/wiki/Tim_Berners-Lee`, pas de paramètre ; sécurisée.
2. `http`, `www.meteo-locale.fr`, `/prevision.php`, paramètres `ville=Lyon` et `jours=3` ; non sécurisée.
3. `https`, `www.boutique.fr`, `/panier`, paramètre `id=4521`, ancre `total` ; sécurisée.

### Exercice 3

1. Un grand titre « Recette des crêpes », un paragraphe avec « 4 personnes » en gras, une liste numérotée 1. 2. 3., puis un paragraphe contenant un lien cliquable « cuisine.fr ».
2. `<ol>` : liste numérotée (ordonnée) ; `<ul>` : liste à puces.
3. `h1 { color: red; text-align: center; }`

### Exercice 4

```html
<p>Voici <strong>mon site</strong></p>
<a href="page2.html">Page suivante</a>
<img src="chat.jpg" alt="Un chat">
```

### Exercice 5

1. La ressource `/search` sur le serveur `www.moteur.fr`.
2. `q=tour+eiffel` (la recherche, `+` remplaçant l'espace) et `hl=fr` (langue de l'interface).
3. Navigateur Firefox, téléphone sous Android, langue, et son adresse IP (connue par la connexion elle-même).
4. Avec `POST`, le mot de passe n'apparaît pas dans l'URL (historique, journaux) ; `https` chiffre l'échange pour qu'il ne puisse pas être lu sur le réseau.

### Exercice 6

a) serveur ; b) client ; c) serveur ; d) client ; e) client (et à revérifier sur le serveur, car le code client peut être contourné).

### Exercice 7

1. Non : elle est protégée par le droit d'auteur, sauf licence ou autorisation (le cadre pédagogique prévoit des exceptions limitées, mais il faut au minimum citer la source).
2. On peut la copier, la diffuser et la modifier en citant l'auteur (BY), mais pas en faire un usage commercial (NC).

### Exercice 8

Un cookie tiers est déposé par un autre domaine que le site visité (une régie publicitaire présente sur de nombreux sites) ; il permet de reconnaître l'internaute de site en site et de construire un profil pour cibler la publicité. Non : si l'on se connecte à son compte, le site sait évidemment qui l'on est ; la navigation privée efface seulement les traces locales à la fermeture.
