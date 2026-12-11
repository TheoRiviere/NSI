# Chapitre 3 — Le Web

## Objectifs

- Connaître les grandes étapes du développement du Web et quelques notions juridiques.
- Distinguer le contenu (HTML) et le style (CSS) d'une page, et modifier une page simple.
- Décomposer une URL et le contenu d'une requête HTTP.
- Comprendre le modèle client-serveur et distinguer ce qui s'exécute côté client et côté serveur.
- Analyser de façon critique les résultats d'un moteur de recherche.
- Maîtriser les réglages de sécurité et de confidentialité d'un navigateur.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Repères historiques | Connaître les étapes du développement du Web |
| Notions juridiques | Connaître certaines notions juridiques (licence, droit d'auteur, droit d'usage, valeur d'un bien) |
| Hypertexte | Maîtriser les renvois d'un texte à différents contenus |
| Langages HTML et CSS | Distinguer ce qui relève du contenu d'une page et de son style de présentation. Étudier et modifier une page HTML simple |
| URL | Décomposer l'URL d'une page. Reconnaître les pages sécurisées |
| Requête HTTP | Décomposer le contenu d'une requête HTTP et identifier les paramètres passés |
| Modèle client/serveur | Inspecter le code d'une page hébergée par un serveur et distinguer ce qui est exécuté par le client et par le serveur |
| Moteurs de recherche : principes et usages | Mener une analyse critique des résultats fournis par un moteur de recherche. Comprendre les enjeux de la publication d'informations |
| Paramètres de sécurité d'un navigateur | Maîtriser les réglages les plus importants concernant la gestion des cookies, la sécurité et la confidentialité d'un navigateur. Sécuriser sa navigation en ligne et analyser les pages et fichiers |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1965 | Ted Nelson invente le mot **hypertexte** |
| 1989 | Tim Berners-Lee propose au **CERN** (Genève) un système de documents reliés |
| 1990-1991 | Premier navigateur, premier serveur, premières pages : **HTML, HTTP, URL** (avec Robert Cailliau) |
| 1993 | Le CERN place le Web dans le **domaine public** ; navigateur graphique **Mosaic** |
| 1994 | Création du **W3C**, organisme de normalisation du Web |
| 1995 | Apparition de **JavaScript** et de **PHP** |
| 1996 | Première version de **CSS** |
| 1998 | Création de **Google** |
| 2001 | Lancement de Wikipédia |
| Années 2000 | « Web 2.0 » : les utilisateurs publient (blogs, réseaux sociaux, vidéo) |
| 2014 | **HTML5** devient une recommandation du W3C |

---

## 1. L'hypertexte

Un **hypertexte** est un document contenant des **liens** vers d'autres documents. Le Web est un immense hypertexte réparti sur des millions de serveurs : chaque page peut pointer vers n'importe quelle autre grâce à son adresse (URL).

---

## 2. HTML et CSS : contenu et style

### 2.1 HTML : la structure et le contenu

**HTML** (*HyperText Markup Language*) décrit le **contenu** et la **structure** d'une page à l'aide de **balises**.

```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="utf-8">
    <title>Mon lycée</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Bienvenue</h1>
    <p>Le lycée propose l'enseignement de <strong>SNT</strong>.</p>
    <img src="lycee.jpg" alt="Photo du lycée">
    <ul>
      <li>Internet</li>
      <li>Le Web</li>
    </ul>
    <a href="https://www.education.gouv.fr">Site du ministère</a>
  </body>
</html>
```

| Balise | Rôle |
|---|---|
| `<head>` | informations sur la page (titre, encodage, lien vers le CSS), non affichées |
| `<body>` | contenu affiché |
| `<h1>` … `<h6>` | titres de niveaux 1 à 6 |
| `<p>` | paragraphe |
| `<a href="…">` | lien hypertexte |
| `<img src="…" alt="…">` | image (balise orpheline) ; `alt` : texte de remplacement, utile pour l'accessibilité |
| `<ul>`, `<ol>`, `<li>` | listes à puces, numérotées, élément de liste |
| `<strong>`, `<em>` | mise en valeur forte, accentuation |

La plupart des balises s'ouvrent et se ferment (`<p>` … `</p>`) ; elles doivent être correctement **imbriquées**.

### 2.2 CSS : la présentation

**CSS** (*Cascading Style Sheets*) décrit le **style** : couleurs, polices, tailles, marges, disposition.

```css
body {
  font-family: Arial, sans-serif;
  background-color: #f5f5f5;
}
h1 {
  color: darkblue;
  text-align: center;
}
p {
  font-size: 18px;
}
```

Chaque règle se compose d'un **sélecteur** (`h1`) et de **déclarations** `propriété: valeur;`.

**Intérêt de la séparation :** une seule feuille CSS peut habiller tout un site ; changer l'apparence ne touche pas au contenu ; le contenu reste lisible par les lecteurs d'écran et les moteurs de recherche.

---

## 3. L'URL

Une **URL** (*Uniform Resource Locator*) est l'adresse d'une ressource sur le Web.

```
https://www.exemple.fr:443/actualites/sport.html?page=2&tri=date#resultats
└─┬─┘   └──────┬─────┘ └┬┘ └────────┬─────────┘ └───────┬──────┘ └───┬───┘
protocole  nom de domaine port   chemin de la ressource   paramètres   ancre
```

- **Protocole** : `http` ou `https`. Le `s` signifie *secure* : les échanges sont **chiffrés** (TLS), et le navigateur affiche un cadenas. Une page en `https` protège la confidentialité des échanges, mais **ne garantit pas** que le site soit honnête (les sites d'hameçonnage ont souvent un cadenas).
- **Nom de domaine** : traduit en adresse IP par le DNS (chapitre 2).
- **Port** : généralement omis (80 pour HTTP, 443 pour HTTPS).
- **Paramètres** : après le `?`, des couples `nom=valeur` séparés par `&`.
- **Ancre** : après le `#`, une position dans la page.

---

## 4. Le modèle client-serveur et le protocole HTTP

### 4.1 Client et serveur

- Le **client** est le navigateur : il envoie des **requêtes** et affiche les pages.
- Le **serveur** est un ordinateur qui héberge le site : il reçoit les requêtes et renvoie des **réponses**.

```
Navigateur (client)                         Serveur web
     │  1. requête DNS : adresse IP ?           │
     │  2. requête HTTP : GET /index.html  ───► │
     │                                           │ 3. prépare la page
     │  ◄─── 4. réponse HTTP : 200 OK + HTML    │
     │  5. requêtes pour les images, CSS, JS ──►│
     │  6. affiche la page                       │
```

### 4.2 La requête HTTP

```
GET /recherche?q=volcan&lang=fr HTTP/1.1
Host: www.exemple.fr
User-Agent: Mozilla/5.0 (Windows NT 10.0) Firefox/133.0
Accept-Language: fr-FR
Cookie: session=a8f3e2
```

- La **méthode** : `GET` (demander une ressource ; les paramètres apparaissent dans l'URL) ou `POST` (envoyer des données, par exemple un formulaire ; les paramètres sont dans le corps de la requête, invisibles dans l'URL).
- La **ressource** demandée et ses **paramètres** (`q=volcan`, `lang=fr`).
- Des **en-têtes** : nom du serveur, navigateur utilisé, langue, cookies…

### 4.3 La réponse HTTP

Elle commence par un **code d'état** :

| Code | Signification |
|---|---|
| 200 | OK : la ressource est envoyée |
| 301 | ressource déplacée définitivement (redirection) |
| 403 | accès interdit |
| 404 | ressource introuvable |
| 500 | erreur interne du serveur |

### 4.4 Ce qui s'exécute côté client et côté serveur

| Côté serveur | Côté client (navigateur) |
|---|---|
| Programmes en PHP, Python, Java… | HTML et CSS interprétés pour l'affichage |
| Accès à la base de données (comptes, produits…) | **JavaScript** : interactivité (menus, vérification d'un formulaire, animations) |
| Génère une page HTML **différente selon la requête** (page dynamique) | |

Avec l'outil « Afficher le code source » (Ctrl+U) ou l'**inspecteur** (F12), on voit le HTML, le CSS et le JavaScript reçus, mais **jamais** le code PHP ou Python du serveur : seul son résultat est envoyé.

---

## 5. Les moteurs de recherche

Un moteur de recherche fonctionne en trois étapes :

1. **Exploration (crawl)** : des robots parcourent le Web en suivant les liens et téléchargent les pages.
2. **Indexation** : pour chaque mot, le moteur stocke la liste des pages qui le contiennent (comme l'index d'un livre).
3. **Classement** : à chaque requête, les pages correspondantes sont triées selon leur pertinence. Le célèbre algorithme **PageRank** de Google (1998) considère qu'une page est importante si beaucoup de pages importantes pointent vers elle. D'autres critères interviennent : position géographique, historique de l'utilisateur, fraîcheur, etc.

**Analyse critique :**
- les premiers résultats peuvent être des **annonces payantes** ;
- les résultats sont **personnalisés** : deux personnes n'obtiennent pas la même liste ;
- certains sites optimisent leur référencement (SEO) sans être plus fiables ;
- il faut **croiser les sources**, vérifier l'auteur, la date et l'origine de l'information.

**Modèle économique :** la recherche est gratuite, financée par la **publicité ciblée**, rendue possible par la collecte de données sur les utilisateurs.

---

## 6. Notions juridiques

| Notion | Définition |
|---|---|
| **Droit d'auteur** | Protège automatiquement une œuvre originale (texte, image, musique, code) ; l'auteur décide de son utilisation. En France, les droits patrimoniaux durent jusqu'à 70 ans après la mort de l'auteur |
| **Droit d'usage** | Ce que l'on a le droit de faire avec une œuvre : la consulter n'autorise pas à la copier ni à la republier |
| **Licence** | Contrat précisant les droits accordés. Les licences **Creative Commons** (CC BY, CC BY-SA, CC BY-NC…) autorisent la réutilisation sous conditions (citer l'auteur, pas d'usage commercial, partage à l'identique…) |
| **Valeur d'un bien** | Une ressource numérique « gratuite » a une valeur : elle peut être financée par la publicité, les données personnelles, des dons ou du bénévolat |

**Publier une information** (photo, commentaire) engage son auteur : droit à l'image des personnes, respect de la vie privée, responsabilité pénale en cas de diffamation. Une publication en ligne est difficile à effacer totalement.

---

## 7. Sécurité et confidentialité dans le navigateur

- **Cookies** : petits fichiers déposés par un site dans le navigateur (session, panier, préférences). Les **cookies tiers**, déposés par des régies publicitaires, servent à suivre l'internaute d'un site à l'autre. Le RGPD impose de demander le **consentement** pour les cookies non indispensables.
- **Historique** et **cache** : peuvent être effacés ; la **navigation privée** n'enregistre rien localement, mais ne rend **pas anonyme** vis-à-vis des sites, du réseau du lycée ou du fournisseur d'accès.
- **Bonnes pratiques** : vérifier l'URL avant de saisir un mot de passe (hameçonnage), mettre à jour le navigateur, n'installer que des extensions de confiance, se méfier des pièces jointes et fichiers téléchargés (les analyser avec un antivirus).

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Web | Inventé en 1989-1991 au CERN par Tim Berners-Lee ; service utilisant internet |
| HTML / CSS | HTML = contenu et structure ; CSS = style |
| URL | protocole://domaine/chemin?paramètres#ancre ; `https` = échanges chiffrés |
| HTTP | Requête (méthode GET/POST, ressource, en-têtes) → réponse (code d'état + contenu) |
| Client / serveur | JavaScript s'exécute dans le navigateur ; PHP/Python sur le serveur |
| Moteur de recherche | Exploration, indexation, classement ; résultats personnalisés et financés par la publicité |
| Juridique | Droit d'auteur, licences Creative Commons, droit à l'image |
| Cookies | Consentement obligatoire pour le suivi ; navigation privée ≠ anonymat |
