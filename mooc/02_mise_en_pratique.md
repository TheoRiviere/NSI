# Bloc 2 — Mise en pratique professionnelle

> Le cœur du MOOC. Il suit **le cycle de travail du professeur en quatre temps** — c'est aussi le plan implicite de toute bonne leçon de concours.

| Temps | Question | Production |
| --- | --- | --- |
| 1. **Penser – Concevoir – Élaborer** | Quoi enseigner, pourquoi, à qui ? | Activité élève + **fiche prof** |
| 2. **Mettre en œuvre – Animer** | Comment ça se passe en classe, minute par minute ? | **Déroulé / analyse d'intention** |
| 3. **Accompagner** | Que faire pour ceux qui peinent, ceux qui vont vite, le groupe ? | Remédiation, approfondissement, projet |
| 4. **Observer – Analyser – Évaluer** | Qu'ont-ils appris ? Comment le sait-on ? | Évaluations, grilles |

**Compétences du référentiel du professeur mobilisées** (arrêté du 1er juillet 2013) : maîtriser les savoirs disciplinaires et leur didactique · maîtriser la langue française · construire, mettre en œuvre et animer des situations d'apprentissage prenant en compte la **diversité des élèves** · organiser le fonctionnement du groupe · **évaluer** les progrès et acquisitions.

---

## 1. Penser – Concevoir – Élaborer

### Idée-force
> Enseigner ne se résume pas à enchaîner des exercices et leurs corrigés. Toute activité porte des **intentions**, le plus souvent implicites. Avant de la donner aux élèves, il faut **l'interroger**.

On ne réinvente pas la roue : on réutilise beaucoup (collègues, documents d'accompagnement, web, Castor informatique). Mais on **s'approprie**.

### Les questions à se poser devant toute activité
1. Quels **objectifs**, en connaissances *et* en compétences ?
2. Quelle **place dans la progression** annuelle ? Quels **prérequis** ? Sur quels acquis antérieurs j'articule le nouveau, et comment je les fais ressortir ?
3. Quels sont les **exercices cibles**, ceux qui portent réellement l'objectif ?
4. Quelle **durée** ?
5. Quel **déroulement** ?
6. Quelles **démarches** les élèves vont-ils mettre en place ?
7. Quelles **difficultés** vont-ils rencontrer ? Qui sera en difficulté d'entrée de jeu, et pourquoi ?
8. Quel **étayage** pour lever ces difficultés ?
9. Comment gérer l'**hétérogénéité** ?

### La fiche prof (méta-informations)
Thématique (lien au programme) · Notions liées · Résumé de l'activité · **Objectifs** · Auteur · Durée · Forme de participation (individuel, binôme, groupe, autonomie) · Matériel · Préparation · Autres références.

Intérêt : gérer, partager, faire évoluer ses ressources — et surtout **expliciter sa démarche pédagogique**.

### Exemple à retenir : découverte de Python avec `turtle` (1re, 3 h, sans prérequis)

C'est le meilleur exemple du MOOC, parce qu'il montre une **situation où le besoin crée la notion**.

| Moment | Ce que vivent les élèves | Notion qui émerge |
| --- | --- | --- |
| Exercices dans l'interpréteur | Une erreur de tâtonnement oblige à tout retaper | **Script / séquence d'instructions** (intérêt de l'éditeur) |
| Figures avec un angle à trouver | Modifier la valeur sur toutes les lignes est pénible | **Affectation** (`angle = 37`) |
| Polygone à beaucoup de côtés | Le copier-coller agace ; « on ne peut pas répéter, comme dans Scratch ? » | **Boucle bornée** |
| Un élève trouve `circle` ; « et `square` ? » — ça n'existe pas | Il faut la créer | **Fonction** |
| Carrés de tailles différentes | Écrire `carre2`, `carre3`… ne tient pas | **Paramètre** |

Leçons de didactique :
- les notions sont **formalisées à la demande des élèves**, pas posées en prérequis par le professeur ;
- la frustration est **organisée** : c'est une variable didactique, pas un accident ;
- le prof circule, valide, aide au débogage ; synthèse collective en fin de séance en comparant les **différentes solutions d'élèves** ;
- hétérogénéité : exercices « défis » pour les rapides ; repérer très tôt les élèves en difficulté *technique* avec l'environnement, sinon rejet de la programmation textuelle ;
- aboutissement : une fonction `polygone(n, cote)` dont `carre` et `decagone` deviennent des cas particuliers → **généralisation, abstraction**.

### Autres ressources citées
- **Castor informatique** : exercices accessibles dès le primaire, utilisables au lycée pour *introduire* une notion, *remédier*, ou faire identifier la structure de données sous-jacente (ex. « attraper le monstre » → dichotomie).
- Activités **débranchées** (CS Unplugged, travaux de Marie Duflot-Kremer, groupe « Informatique sans ordinateur » de l'IREM de Clermont).

---

## 2. Mettre en œuvre – Animer

### Idée-force
> L'erreur classique du stagiaire : **reproduire le cours magistral** qu'il vient de vivre à l'université. Ce format suppose une maturité et un rapport au savoir que les lycéens n'ont pas encore. L'élève doit être **acteur** : c'est en produisant qu'il apprend.

Et : **on ne peut pas tout prévoir**. Une séance très bien préparée ne se déroule pas comme prévu — c'est normal.

### Ce qu'un scénario de séance doit préciser
- les **phases** et leur **durée** ;
- l'organisation des **supports** (tableau, écran, papier) ;
- l'**organisation pédagogique** (seul, binôme, groupe) ;
- les **attendus** ;
- les **interactions** (quand donner la parole, quand la reprendre) ;
- l'**activité du professeur** à chaque phase ;
- la place de la **trace écrite** ;
- les **passages délicats**.

### Trois vigilances (Hartmann, partie III)
1. **Varier les approches** : descendante (théorie → pratique), ascendante, historique, débranchée… Tout-théorique = ennui ; tout-pratique = on rate le concept.
2. **Faire retenir l'essentiel, pas le détail** : ménager des temps de restitution, garantir une trace écrite.
3. **Planifier aussi les à-côtés** : matériel en place, machines qui fonctionnent, logiciel testé sur le réseau du lycée, matériel débranché prêt.

### Exemples à retenir

**Algorithme de Dijkstra (SNT ou Tle, routage)**
- Les élèves **appliquent l'algorithme à la main** sur un graphe ; on ne le **programme pas** (trop de prérequis : représentation des graphes, files de priorité…).
- Support : vidéo/diaporama pas à pas que l'élève peut mettre en pause, laissé à disposition ensuite.
- Message de fond : **universalité de l'informatique** — un même algorithme pour un itinéraire routier et pour le routage réseau.

**« Le sac de bonbons » (Tle, graphes, ~2 h) — activité hybride**
1. Découvrir le problème (transmettre un sac en perdant le moins de bonbons).
2. **Modéliser** sur papier en binôme ; comparer les représentations.
3. **Encoder** le graphe en machine (matrice) : que mettre dans les cases vides, 0 ou une grande valeur ?
4. **Résoudre à la main**, puis formaliser sa méthode pour autrui.
5. **Programmer** (Bellman-Ford, ou Dijkstra / Floyd-Warshall en défi) avec affichage des étapes.
6. **Vérifier** en jouant la scène avec de vrais bonbons.
- Subtilité voulue : les poids sont portés par les *sommets*, il faut les reporter sur les arcs → vrai travail de modélisation.

**HTML/CSS (1re, 2 × 2 h)** : TP d'observation-modification → **document bilan rédigé par groupes** de 2-3 → un groupe présente, débat, document final commun → **le cours n'est distribué qu'après**. (Approche ascendante : la synthèse vient des élèves.)

**Réseau avec Filius (SNT)** : simulation ; le prof observe *où* ça bloque — ergonomie ? vocabulaire ? L'élève sait-il décrire ce qu'il voit ?

---

## 3. Accompagner l'individu et le collectif

### Idée-force
> **Gérer l'hétérogénéité ne signifie pas individualiser.** On peut proposer des **cheminements différents vers un même objectif**.

Quatre leviers : remédiation · approfondissement · projet · activité à parcours multiples.

### Exemple 1 — Types abstraits : la pile (Tle)
- **Temps 1, papier-crayon (2 à 4 h)** : manipuler l'**interface** de la pile sans se heurter à la syntaxe Python. Faire émerger le schéma fondamental : *« tant que la pile n'est pas vide, je traite le sommet »*. Faire naître la question : *et en Python, on fait comment ?*
- **Temps 2, machine** : **implémenter**, avec des activités de difficulté graduée :
  - avec la `list` Python (★) ;
  - par chaînage avec des `dict` (★★) ou en POO (★★) ;
  - avec un tableau surdimensionné (★★★).
- Deux **images mentales** : données contiguës vs données éparpillées (chaînées).
- Tout le monde n'a pas à tout maîtriser dès la première rencontre : ces idées reviennent avec File, Liste, Arbre, Graphe (**progression spiralée**). La question « quelle est la meilleure implémentation ? » se construit sur l'année via la **complexité**.
- Notion-clé du programme travaillée : distinction **interface / implémentation**.

### Exemple 2 — Codage d'images avant la base 2 (1re)
- Constat : démarrer l'année par un travail approfondi sur la base 2 met des élèves en difficulté et laisse croire que c'est un prérequis à tout.
- Proposition : installer d'abord l'idée de **« mot binaire »** qui *code* une information (pixels noir/blanc), et **étaler dans le temps** le passage à la numération.
- Un **poster collaboratif** sert de fil rouge motivant sur l'année.
- Leçon générale : **certains concepts demandent des semaines ou des mois** ; on y revient.

### Exemple 3 — Remédiation sur le parcours de tableau
Après un devoir raté, une même tâche proposée sous plusieurs formes, de l'étayage maximal au minimal :
1. **Tester à la main** sur des exemples (vérifie que l'énoncé est compris) ;
2. **Puzzle de Parsons** : remettre les lignes du programme dans l'ordre ;
3. puzzle avec des **lignes intruses** correspondant aux erreurs constatées ;
4. **code à trous** ;
5. **jeu de tests** pour s'auto-valider ;
6. questions de compréhension sur l'algorithme ;
7. **visualisation pas à pas** de l'exécution.

→ Boîte à outils directement réutilisable pour répondre à « comment différenciez-vous ? ».

### Exemple 4 — Projets (1re : morpion, jeu de nombres, Isola)
Pour tout projet, préciser : connaissances travaillées · format (durée, taille des groupes) · **étayages** (ex. fiche d'aide au démarrage, bibliothèque graphique fournie) · **calendrier** avec points d'étape et rendus intermédiaires.

---

## 4. Observer – Analyser – Évaluer

### Deux logiques (Perrenoud)
- la logique **traditionnelle** : mesurer, classer, sélectionner, certifier ;
- la logique de **régulation des apprentissages** : évaluation *formative*, liée à la différenciation.
→ Passer d'une évaluation « mesure » à une évaluation « régulation et communication ».

### Évaluer pour qui ?
| Destinataire | Fonction |
| --- | --- |
| **Élève** | se situer, identifier des pistes de progrès |
| **Enseignant** | **réguler** son enseignement ; prise d'information à un instant donné |
| **Parents** | disposer de repères |
| **Institution** | jalonner un parcours, orienter, certifier |

### Les types d'évaluation (définitions à connaître)
| Type | Quand | But | Note ? |
| --- | --- | --- | --- |
| **Diagnostique** | début d'année ou de séquence | connaître les acquis | indicative, hors moyenne |
| **Formative** | en cours d'apprentissage | aider l'élève à se situer et progresser | possible, peut compter |
| **Sommative** | fin d'un temps d'apprentissage | attester un niveau | oui |
| **Certificative** | — | compte pour le diplôme (contrôle continu) | oui |

Points d'attention :
- le **contrôle continu pèse 40 % du baccalauréat** → l'évaluation a un rôle certificatif fort et doit être **explicitée** ;
- les **critères sont communiqués à l'avance** aux élèves (et aux familles) ;
- une évaluation **ne se résume pas à une note** : elle s'accompagne d'une appréciation et de critères clairs.

### Exemple d'évaluation bilan (1re)
Trois parties complémentaires : **QCM** (banque GeNumSI) · **programmation sur notebook** · **exercices sur feuille**. Barème sur le sujet, **grille** pour le correcteur.

### Les compétences du préambule du programme NSI (base de toute grille de projet)

**Pensée informatique** :
1. analyser et **modéliser** un problème en termes de flux et de traitement d'informations ;
2. **décomposer** un problème en sous-problèmes, reconnaître des situations déjà analysées, réutiliser des solutions ;
3. **concevoir** des solutions algorithmiques ;
4. **traduire** un algorithme dans un langage, spécifier interfaces et interactions, comprendre et réutiliser du code existant, mettre au point et valider ;
5. **mobiliser** les concepts et technologies utiles pour acquérir, mémoriser, traiter et diffuser l'information ;
6. développer des capacités d'**abstraction** et de **généralisation**.

**Compétences transversales** : autonomie, initiative, créativité · présenter et argumenter · **coopérer** dans un projet · rechercher et partager l'information · usage **responsable et critique** de l'informatique.

### Ce qui fait une bonne production (grille du MOOC, utile comme check-list)
- **Fiche prof** : thématique dans le programme, notions cohérentes, résumé précis, objectifs que l'activité permet *réellement* d'atteindre.
- **Déroulé** : pas un simple résumé ; précise *comment* travaillent les élèves ; **minutage réaliste**.
- **Accompagnement** : en adéquation avec l'activité initiale, et qui joue sur la **diversité des approches**.
- **Devoir** : longueur et difficulté adaptées, **barème précis**.
- **Grille de projet** : précise, équilibrée, incluant la partie **orale**.
