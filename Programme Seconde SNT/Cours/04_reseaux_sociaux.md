# Chapitre 4 — Les réseaux sociaux

## Objectifs

- Connaître les principales étapes de l'histoire des réseaux sociaux et les distinguer selon leurs caractéristiques.
- Comprendre l'identité numérique, l'e-réputation, l'identification et l'authentification.
- Identifier le modèle économique des réseaux sociaux.
- Modéliser un réseau social par un graphe ; calculer distance, excentricité, diamètre, rayon et centre.
- Comprendre la notion de « petit monde ».
- Connaître les formes de cyberviolence, la loi et les ressources pour y faire face.

## Programme officiel

| Contenus | Capacités attendues |
|---|---|
| Identité numérique, e-réputation, identification, authentification | Connaître les principaux concepts liés à l'usage des réseaux sociaux |
| Réseaux sociaux existants | Distinguer plusieurs réseaux sociaux selon leurs caractéristiques, y compris un ordre de grandeur de leurs nombres d'abonnés. Paramétrer des abonnements pour assurer la confidentialité de données personnelles |
| Modèle économique des réseaux sociaux | Identifier les sources de revenus des entreprises de réseautage social |
| Rayon, diamètre et centre d'un graphe | Déterminer ces caractéristiques sur des graphes simples |
| Notion de « petit monde ». Expérience de Milgram | Décrire comment l'information présentée par les réseaux sociaux est conditionnée par le choix préalable de ses amis |
| Cyberviolence | Connaître les dispositions de l'article 222-33-2-2 du code pénal. Connaître les différentes formes de cyberviolence (harcèlement, discrimination, sexting…) et les ressources disponibles pour lutter contre la cyberviolence |

---

## Repères historiques

| Date | Événement |
|---|---|
| 1967 | Expérience du **petit monde** de Stanley Milgram |
| 1995 | Classmates.com (retrouver d'anciens camarades) |
| 2003 | LinkedIn (réseau professionnel), MySpace |
| 2004 | **Facebook** (d'abord réservé aux étudiants de Harvard) |
| 2005 | YouTube |
| 2006 | Twitter (devenu X en 2023) |
| 2010 | Instagram |
| 2011 | Snapchat |
| 2016-2018 | TikTok (Douyin en Chine en 2016, international en 2017-2018) |
| 2018 | Entrée en application du **RGPD** en Europe |
| 2024 | Application du **DSA** (règlement européen sur les services numériques) |

Ordres de grandeur (milieu des années 2020) : Facebook dépasse les 3 milliards d'utilisateurs actifs mensuels, YouTube environ 2,5 milliards, Instagram et WhatsApp plus de 2 milliards, TikTok plus d'un milliard. Ces chiffres évoluent vite : on retient surtout les ordres de grandeur.

---

## 1. Qu'est-ce qu'un réseau social ?

Un **réseau social** est un service en ligne permettant de créer un profil, de se relier à d'autres utilisateurs (amis, abonnés) et de partager des contenus.

| Réseau | Type de lien | Contenu principal | Public dominant |
|---|---|---|---|
| Facebook | amitié (symétrique) | publications, groupes | adultes |
| Instagram | abonnement (asymétrique) | photos, vidéos courtes | jeunes adultes, adolescents |
| TikTok | abonnement + recommandation | vidéos courtes | adolescents |
| Snapchat | amitié | messages éphémères | adolescents |
| X (Twitter) | abonnement | messages courts, actualité | journalistes, personnalités |
| LinkedIn | relation professionnelle | CV, offres d'emploi | actifs |
| YouTube | abonnement | vidéos | tous publics |

Un lien d'**amitié** est réciproque (A est ami de B ⇔ B est ami de A) ; un lien d'**abonnement** ne l'est pas forcément (je peux suivre une célébrité qui ne me suit pas).

---

## 2. Identité numérique et e-réputation

- L'**identité numérique** est l'ensemble des traces qu'une personne laisse en ligne : profils, publications, photos, commentaires, mais aussi ce que les autres publient sur elle, et les traces techniques (adresse IP, cookies, géolocalisation).
- L'**e-réputation** est l'image que ces traces donnent d'une personne. Elle peut être consultée par un futur employeur, une école…

**Identification et authentification :**
- **s'identifier**, c'est dire qui l'on est (un identifiant, une adresse e-mail) ;
- **s'authentifier**, c'est **prouver** qu'on est bien cette personne (mot de passe, code reçu par SMS, empreinte digitale).

L'**authentification à deux facteurs** combine deux preuves de nature différente (ce que je sais : mot de passe ; ce que je possède : téléphone ; ce que je suis : empreinte). Elle protège le compte même si le mot de passe est volé.

**Bonnes pratiques :** un mot de passe long et différent pour chaque service, profil en mode privé, vérifier qui peut voir les publications, réfléchir avant de publier (une publication peut être copiée par d'autres et ne jamais disparaître).

---

## 3. Le modèle économique

« **Si c'est gratuit, c'est vous le produit.** » La plupart des réseaux sociaux sont gratuits pour l'utilisateur. Leurs revenus proviennent :

1. principalement de la **publicité ciblée** : les annonceurs paient pour montrer leurs publicités aux profils qui les intéressent (âge, centres d'intérêt, localisation), profils construits à partir des **données personnelles** collectées ;
2. d'**abonnements payants** (options premium, comptes certifiés, suppression des publicités) ;
3. de la vente de services (commerce en ligne intégré, monnaies virtuelles, dons aux créateurs).

Pour maximiser les revenus, les plateformes cherchent à maximiser le **temps passé** : défilement infini, notifications, recommandations par algorithme.

---

## 4. Modéliser un réseau social par un graphe

Un **graphe** est formé de **sommets** (les personnes) reliés par des **arêtes** (les liens d'amitié).

```
    A ─── B
    │     │
    C ─── D ─── E ─── F
```

- Deux sommets reliés par une arête sont **voisins** (adjacents).
- La **distance** entre deux sommets est le nombre minimal d'arêtes à parcourir pour aller de l'un à l'autre. Ici, la distance de A à F vaut 4 (A–B–D–E–F ou A–C–D–E–F).
- L'**excentricité** d'un sommet est la plus grande distance entre ce sommet et tous les autres.
- Le **diamètre** du graphe est la **plus grande** excentricité.
- Le **rayon** du graphe est la **plus petite** excentricité.
- Le **centre** est l'ensemble des sommets dont l'excentricité est égale au rayon.

### Exemple de calcul

| Sommet | A | B | C | D | E | F | Excentricité |
|---|---|---|---|---|---|---|---|
| A | 0 | 1 | 1 | 2 | 3 | 4 | **4** |
| B | 1 | 0 | 2 | 1 | 2 | 3 | **3** |
| C | 1 | 2 | 0 | 1 | 2 | 3 | **3** |
| D | 2 | 1 | 1 | 0 | 1 | 2 | **2** |
| E | 3 | 2 | 2 | 1 | 0 | 1 | **3** |
| F | 4 | 3 | 3 | 2 | 1 | 0 | **4** |

Diamètre = 4 ; rayon = 2 ; centre = {D}. D est la personne la mieux placée pour diffuser rapidement une information à tout le réseau.

### En Python

Un graphe peut être représenté par un **dictionnaire** associant à chaque sommet la liste de ses voisins :

```python
graphe = {
    "A": ["B", "C"],
    "B": ["A", "D"],
    "C": ["A", "D"],
    "D": ["B", "C", "E"],
    "E": ["D", "F"],
    "F": ["E"],
}
```

---

## 5. Le « petit monde »

En **1967**, le psychologue **Stanley Milgram** demande à des habitants du Nebraska et du Kansas de faire parvenir une lettre à un inconnu de Boston, en la transmettant uniquement à une connaissance personnelle susceptible d'être « plus proche » du destinataire. Les lettres arrivées ont été transmises en moyenne environ **6 fois** : c'est l'origine de l'expression « **six degrés de séparation** ».

Un graphe de **petit monde** a :
- un très grand nombre de sommets,
- mais une **distance moyenne faible** entre deux sommets quelconques.

En 2016, Facebook a calculé que la distance moyenne entre deux de ses utilisateurs était d'environ **3,5**.

**Bulle de filtres :** ce que l'on voit sur un réseau social dépend des personnes que l'on suit et des algorithmes de recommandation, qui privilégient les contenus proches de ceux qu'on a déjà aimés. On risque alors de ne voir que des opinions semblables aux siennes (**chambre d'écho**). Les fausses informations, souvent spectaculaires, se diffusent très vite grâce à l'effet petit monde.

---

## 6. La cyberviolence

La **cyberviolence** regroupe les violences commises à l'aide des outils numériques :
- **cyberharcèlement** : messages insultants ou menaçants répétés, rumeurs, moqueries collectives ;
- **discrimination** : propos racistes, sexistes, homophobes… ;
- **usurpation d'identité**, création de faux comptes ;
- **happy slapping** : filmer et diffuser une agression ;
- **diffusion d'images intimes** sans consentement (le **sexting** — envoi de contenus à caractère sexuel — peut conduire à ce type de diffusion ; on parle de *revenge porn*) ;
- **exclusion** volontaire d'un groupe en ligne.

### La loi : article 222-33-2-2 du code pénal

Il punit le **harcèlement moral** : des propos ou comportements **répétés** ayant pour effet une **dégradation des conditions de vie** de la victime (santé physique ou mentale).

- Peine de base : jusqu'à **1 an d'emprisonnement et 15 000 € d'amende**.
- Peines aggravées (jusqu'à **2 ans et 30 000 €**, voire **3 ans et 45 000 €** si plusieurs circonstances se cumulent) notamment lorsque la victime a moins de 15 ans ou lorsque les faits sont commis **par un service de communication en ligne**.
- Le harcèlement est constitué même si chaque auteur n'a agi qu'une fois, dès lors que plusieurs personnes agissent de manière **concertée** ou en sachant que leurs propos s'ajoutent à ceux des autres (**« raid » numérique**).
- Depuis 2022, le **harcèlement scolaire** est un délit spécifique (article 222-33-2-3).

### Ressources

- Le **3018** : numéro national gratuit, anonyme et confidentiel contre le cyberharcèlement (aussi par application et tchat) ; il peut faire supprimer des contenus.
- Le **3020** : numéro contre le harcèlement scolaire (désormais regroupé avec le 3018).
- **Pharos** (internet-signalement.gouv.fr) : signalement des contenus illicites.
- En parler à un adulte de confiance, au CPE, à l'infirmière scolaire ; faire des **captures d'écran** comme preuves ; **signaler** et **bloquer** l'auteur sur la plateforme.

---

## Synthèse

| Notion | Point clé à retenir |
|---|---|
| Identité numérique | Ensemble des traces en ligne ; l'e-réputation en est l'image |
| Authentification | Prouver son identité ; deux facteurs = plus sûr |
| Modèle économique | Publicité ciblée grâce aux données personnelles |
| Graphe | Sommets + arêtes ; distance = plus court nombre d'arêtes |
| Excentricité, diamètre, rayon, centre | Diamètre = max des excentricités ; rayon = min ; centre = sommets d'excentricité égale au rayon |
| Petit monde | Milgram (1967), « six degrés » ; distance moyenne faible |
| Cyberviolence | Délit puni par l'article 222-33-2-2 ; numéro 3018 |
