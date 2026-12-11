# Chapitre 3 — Le Web
## TP sur machine — Créer une page web et observer HTTP

*Seconde SNT — Durée indicative : 2h*

---

## Objectifs

- Écrire une page HTML structurée et la mettre en forme avec CSS.
- Inspecter une page réelle et les requêtes HTTP avec les outils de développement.
- Régler les paramètres de confidentialité du navigateur.

Matériel : un éditeur de texte (Notepad++, VS Code, ou un éditeur en ligne comme Capytale / CodePen) et un navigateur.

---

## Partie A — Ma première page

**A.1.** Créer un dossier `mon_site`, et dedans un fichier `index.html` contenant le squelette HTML du cours (`<!DOCTYPE html>`, `<html>`, `<head>`, `<body>`). Le titre de l'onglet sera « Ma page SNT ».

**A.2.** Dans le `<body>`, ajouter :
- un titre `<h1>` avec votre sujet (un sport, un film, un pays…) ;
- deux paragraphes, dont un mot en gras ;
- une liste à puces d'au moins trois éléments ;
- une image libre de droits (par exemple depuis Wikimedia Commons), avec un attribut `alt` et la mention de l'auteur et de la licence ;
- un lien vers une page de Wikipédia.

**A.3.** Ouvrir le fichier dans le navigateur (double-clic). Vérifier le rendu.

**A.4.** Créer une deuxième page `page2.html` et relier les deux pages par des liens dans les deux sens.

---

## Partie B — La mise en forme CSS

**B.1.** Créer un fichier `style.css` et le relier aux deux pages avec `<link rel="stylesheet" href="style.css">`.

**B.2.** Écrire des règles pour : la police de toute la page, la couleur et l'alignement des titres, la couleur de fond, la taille de l'image (`width: 300px;`).

**B.3.** Modifier une seule règle du CSS et constater que les deux pages changent. Expliquer l'intérêt de séparer contenu et style.

---

## Partie C — Inspecter une page réelle

**C.1.** Ouvrir une page de Wikipédia et afficher son code source (Ctrl+U). Retrouver la balise `<title>` et un lien `<a>`.

**C.2.** Ouvrir l'**inspecteur** (F12), onglet « Inspecteur » ou « Éléments ». Modifier le texte d'un titre directement dans l'inspecteur. La modification est-elle faite sur le serveur ? Que se passe-t-il si on recharge la page ?

**C.3.** Onglet « Réseau » : recharger la page. Combien de requêtes ont été nécessaires pour afficher la page ? Cliquer sur la première : relever la méthode, le code d'état, le `User-Agent`.

**C.4.** Effectuer une recherche dans le champ de recherche de Wikipédia et observer l'URL obtenue. Quel paramètre contient la recherche ?

---

## Partie D — Confidentialité

**D.1.** Dans les paramètres du navigateur, afficher la liste des cookies stockés. Combien de sites en ont déposé ?

**D.2.** Activer le blocage des cookies tiers. Effacer l'historique de la dernière heure.

**D.3.** Visiter un site d'actualité et observer la bannière de consentement : quelles options sont proposées ? Est-il aussi facile de refuser que d'accepter ?

---

## Corrigé indicatif

```html
<!DOCTYPE html>
<html lang="fr">
  <head>
    <meta charset="utf-8">
    <title>Ma page SNT</title>
    <link rel="stylesheet" href="style.css">
  </head>
  <body>
    <h1>Le volcan Etna</h1>
    <p>L'Etna est le volcan le plus actif d'<strong>Europe</strong>.</p>
    <p>Il culmine à environ 3 300 mètres en Sicile.</p>
    <ul>
      <li>Type : stratovolcan</li>
      <li>Pays : Italie</li>
      <li>Dernière éruption : très fréquente</li>
    </ul>
    <img src="etna.jpg" alt="L'Etna en éruption">
    <p>Photo : auteur X, licence CC BY-SA 4.0, Wikimedia Commons</p>
    <a href="https://fr.wikipedia.org/wiki/Etna">L'Etna sur Wikipédia</a>
    <a href="page2.html">Page suivante</a>
  </body>
</html>
```

```css
body {
  font-family: Verdana, sans-serif;
  background-color: #fdf6e3;
}
h1 {
  color: #b22222;
  text-align: center;
}
img {
  width: 300px;
}
```

**B.3.** Une seule feuille de style s'applique à toutes les pages : on change l'apparence du site entier sans toucher au contenu.

**C.2.** Non : la modification est faite seulement dans la copie locale de la page affichée par le navigateur ; un rechargement redemande la page au serveur et la modification disparaît.

**C.3.** Plusieurs dizaines de requêtes (HTML, CSS, scripts, images…). Première requête : méthode `GET`, code `200`.

**C.4.** L'URL contient un paramètre `search=...` avec les mots recherchés.

**D.3.** La CNIL impose qu'il soit aussi simple de refuser que d'accepter les cookies.
