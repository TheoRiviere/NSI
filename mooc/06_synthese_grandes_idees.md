# Synthèse — Les grandes idées à avoir en tête le jour du concours

> Tout le MOOC en une fiche. À relire la veille. Chaque idée renvoie à la fiche détaillée.

---

## A. Douze idées-forces

| # | Idée | En une phrase | Fiche |
| --- | --- | --- | --- |
| 1 | **L'informatique est une science et une discipline scolaire à part entière** | Elle a ses concepts, ses méthodes, ses rétroactions sur les mathématiques ; « discipline de service » veut dire *universelle*, pas subalterne. | [03](03_didactique_epistemologie_egalite.md) §2 |
| 2 | **Outil, support ou objet d'étude : ne pas confondre** | Le cours de NSI enseigne l'informatique ; le professeur n'est ni le référent TICE ni le dépanneur. | [05](05_hartmann_enseigner_informatique.md) ch. 1-4 |
| 3 | **Concepts durables, outils périssables — et toujours relier les deux** | On enseigne la boucle *à travers* Python, pas Python. | [05](05_hartmann_enseigner_informatique.md) ch. 6, 23 |
| 4 | **Choisir les contenus par les idées fondamentales** | Cinq tests : horizontal, vertical, temps, sens, représentation. | [05](05_hartmann_enseigner_informatique.md) ch. 8 |
| 5 | **Toute activité porte des intentions qu'il faut expliciter** | Objectifs, prérequis, exercices cibles, difficultés anticipées, étayage, différenciation. | [02](02_mise_en_pratique.md) §1 |
| 6 | **L'élève apprend en faisant ; le cours magistral est le piège du débutant** | Créer la situation où **le besoin fait naître la notion**. | [02](02_mise_en_pratique.md) §1-2 |
| 7 | **Varier : approches, méthodes, représentations** | Aucune méthode unique ne convient à tous ; énactif → iconique → symbolique. | [05](05_hartmann_enseigner_informatique.md) ch. 9, 12, 19 |
| 8 | **L'hétérogénéité est la règle : différencier sans individualiser** | Chemins différents, même objectif ; fundamentum / additum ; maîtrise par 80-90 % avant d'avancer. | [02](02_mise_en_pratique.md) §3, [05](05_hartmann_enseigner_informatique.md) ch. 15 |
| 9 | **Lire avant d'écrire** | Tracer, prédire, compléter, déboguer avant de produire. | [05](05_hartmann_enseigner_informatique.md) ch. 21, [03](03_didactique_epistemologie_egalite.md) §1.3 |
| 10 | **L'erreur est un objet d'enseignement** | Mains dans le dos, questionner, faire isoler la cause. | [05](05_hartmann_enseigner_informatique.md) ch. 25-26 |
| 11 | **Évaluer pour réguler, pas seulement pour mesurer** | Diagnostique, formative, sommative ; critères annoncés à l'avance. | [02](02_mise_en_pratique.md) §4 |
| 12 | **Enseigner à toutes et à tous** | L'écart filles-garçons est un écart d'**orientation**, pas de réussite ; mêmes contenus, vigilance sur les pratiques. | [03](03_didactique_epistemologie_egalite.md) §3 |

---

## B. Le vocabulaire à maîtriser

| Terme | Définition minimale | Auteur |
| --- | --- | --- |
| **Didactique** | Étude des conditions d'enseignement et d'apprentissage d'un savoir **donné** | — |
| **Triangle didactique** | Savoir – élève – enseignant | — |
| **Transposition didactique** | Passage du savoir savant au savoir enseigné | Chevallard |
| **Contrat didactique** | Attentes réciproques *implicites* entre professeur et élèves | Brousseau |
| **Conception / représentation** | Idée, juste ou fausse, que l'élève se fait d'une notion | — |
| **Obstacle** | Conception qui fonctionne dans un domaine et bloque dans un autre (ex. le `=` des maths) | — |
| **Situation didactique** | Dispositif construit pour qu'un apprentissage se produise | Brousseau |
| **Étayage** | Aide temporaire qui permet de réussir une tâche hors de portée seul | Bruner |
| **Idée fondamentale** | Idée durable, transversale, explicable à tout niveau | Bruner, Schwill |
| **Énactif / iconique / symbolique** | Les trois modes de représentation | Bruner |
| **Structurant préalable** | Présentation initiale des idées-clés en termes déjà connus | Ausubel |
| **Taxonomie des objectifs** | Connaître, comprendre, appliquer, analyser, synthétiser, évaluer | Bloom |
| **Pédagogie de la maîtrise** | N'avancer que lorsque la grande majorité maîtrise | Bloom |
| **Effet Lundgren** | Le professeur se règle sur le tiers le plus rapide | Lundgren |
| **Pensée informatique** | Formuler un problème pour qu'un agent de calcul puisse le résoudre | Papert, Wing |
| **Instruction par les pairs** | Les élèves s'expliquent mutuellement après un quiz | Mazur |
| **Programmation en binôme** | Pilote / copilote, rôles échangés | — |
| **Puzzle de Parsons** | Remettre dans l'ordre les lignes d'un programme | Parsons |
| **Traçage** | Suivre à la main l'état des variables | — |
| **Méthode du puzzle** (*jigsaw*) | Groupes d'experts puis groupes recomposés | Aronson |
| **Programme dirigé** | Support d'auto-apprentissage avec tests de passage | Keller |
| **Débranché** | Activité d'informatique sans ordinateur | Bell et al. |
| **Progression spiralée** | Revenir plusieurs fois sur une notion en l'approfondissant | Bruner |
| **Pédagogie inversée** | Découverte en autonomie d'abord, mise en commun ensuite | — |
| **Évaluation diagnostique / formative / sommative** | Avant / pendant / après l'apprentissage | — |

*Les attributions à Chevallard, Brousseau, Mazur, Parsons, Aronson et Bell sont des compléments de culture didactique que j'ai ajoutés : le MOOC emploie ces notions sans toujours en citer l'auteur.*

---

## C. Trame d'une leçon ou d'une séquence

Le MOOC ne donne pas de « plan type » officiel ; voici la trame qui se dégage de l'ensemble de ses recommandations.

**1. Situer**
- niveau (SNT, 1re, Tle), thème et **item précis du programme** ;
- place dans la **progression** ; **prérequis** et comment on les réactive ;
- **idée directrice** : pourquoi enseigner cela ?

**2. Viser**
- **idées fondamentales** retenues ;
- **objectifs opérationnels** : « à la fin, l'élève sait… » (verbe observable) ;
- compétences du préambule mobilisées (modéliser, décomposer, concevoir, traduire, généraliser…).

**3. Faire entrer**
- un **structurant préalable** ou une situation-problème ;
- de préférence une entrée **énactive** ou débranchée.

**4. Faire travailler**
- activité où la notion **répond à un besoin** ;
- modalités (seul, binôme, groupe), supports, **minutage** ;
- ce que fait le professeur à chaque phase.

**5. Anticiper**
- **difficultés** et conceptions erronées attendues ;
- **étayage** prévu ;
- **différenciation** : remédiation d'un côté, prolongement de l'autre.

**6. Fixer**
- mise en commun, **institutionnalisation** ;
- **trace écrite** : que reste-t-il dans le cahier ?

**7. Vérifier**
- évaluation formative en cours de route, sommative ensuite ; critères.

**8. Prolonger**
- réinvestissement, lien avec les autres thèmes, projet, ouverture (histoire, enjeux sociétaux).

**Réflexes à montrer au jury** : justifier chaque choix ; nommer les difficultés des élèves ; proposer une variante si le matériel manque ; dire ce qu'on changerait après coup.

---

## D. Banque d'exemples prêts à citer

### Par thème du programme

| Thème | Exemple | Ce qu'il illustre |
| --- | --- | --- |
| **Bases de la programmation** | `turtle` : la gêne du copier-coller fait réclamer la boucle, puis la fonction, puis le paramètre | le besoin crée la notion |
| **Variable, affectation** | métaphore de la *boîte* (trompeuse) contre celle de l'*étiquette* ; le `=` n'est pas celui des maths | conception erronée, obstacle |
| **Booléens** | écrire `inferieur(a, b)` → `return b > a` | hypothèse implicite |
| **Parcours de tableau** | tester à la main → puzzle de Parsons → code à trous → tests → visualisation | remédiation graduée |
| **Tris** | méthode du puzzle avec des cartes à jouer : deviner la règle, l'appliquer, l'enseigner | travail de groupe, énactif |
| **Récursivité** | éviter Fibonacci en introduction ; courbes de Koch, du dragon | programme dirigé, additum |
| **Diviser pour régner** | le puzzle, la répartition en classes, *divide et impera* | idée fondamentale |
| **Structures de données** | la pile : interface sur papier, puis implémentations de difficulté graduée | interface / implémentation ; différenciation |
| **Graphes** | réseaux sociaux (orienté ou non) ; le « sac de bonbons » ; Dijkstra à la craie dans la cour | modélisation, énactif |
| **Plus court chemin, routage** | même algorithme pour un GPS et pour un réseau | universalité |
| **Représentation des données** | « mot binaire » et image avant la numération en base 2 ; poster collaboratif | étalement dans le temps |
| **Images** | matriciel / vectoriel ; crayons de couleur et palette | idée fondamentale ; énactif |
| **Flottants, entiers** | module d'un complexe : `sqrt(x*x+y*y)` déborde | lire du code ; dépassement |
| **Bases de données** | deux feuilles de tableur et une jointure « à la main » avant SQL | structurant préalable |
| **Réseaux** | la carte postale ; Filius ; analyseur de trames avec capture préenregistrée | analogie ; visualisation |
| **Architecture, OS** | démonter une machine ; gestionnaire de tâches | visualiser l'invisible |
| **Web** | une même page HTML sous plusieurs CSS ; naviguer les yeux bandés avec un lecteur d'écran | lire avant d'écrire ; découverte ; accessibilité |
| **POO** | « fermez votre chaussure gauche » | polymorphisme en énactif |
| **Moteurs de recherche** | l'index d'un livre ; inventer une règle de classement sur papier | structurant ; expérience |
| **Compression** | « quel texte se compresse bien ? » (Huffman) | pédagogie expérientielle |
| **Projets** | morpion, Isola ; modèle de Frey | conduite et évaluation de projet |
| **Histoire, société** | Ariane 5, Therac-25, Pentium ; Turing et Enigma | l'erreur ; culture |

### Par question d'entretien

| Question probable | Éléments de réponse | Fiche |
| --- | --- | --- |
| *L'informatique est-elle une science ?* | double filiation, rétroaction, fécondation croisée, parallèle avec les maths | [03](03_didactique_epistemologie_egalite.md) §2 |
| *Quelle différence entre SNT et NSI ?* | culture commune pour tous / spécialité ; histoire outil contre discipline | [01](01_bien_commencer.md) §1, [03](03_didactique_epistemologie_egalite.md) §1.2 |
| *Comment gérez-vous l'hétérogénéité ?* | chemins multiples, fundamentum/additum, remédiation graduée, binômes, file d'attente | [02](02_mise_en_pratique.md) §3 |
| *Un élève est bloqué par une erreur, que faites-vous ?* | mains dans le dos, questionner, diviser pour régner, FAQ | [05](05_hartmann_enseigner_informatique.md) ch. 25-26 |
| *Vous n'avez pas assez d'ordinateurs* | débranché, alternance papier/machine, binômes ; seule la programmation exige la machine | [01](01_bien_commencer.md) §3 |
| *Comment attirer plus de filles en NSI ?* | chiffres ; orientation ≠ réussite ; ne pas adapter les contenus ; présentation de la spécialité, rôles modèles, parole, confiance | [03](03_didactique_epistemologie_egalite.md) §3 |
| *Comment évaluez-vous un projet ?* | grille annoncée, compétences du préambule, processus *et* produit, oral, part individuelle | [02](02_mise_en_pratique.md) §4 |
| *Un élève vous pose une question à laquelle vous ne savez pas répondre* | le dire, montrer la démarche, revenir avec la réponse | [05](05_hartmann_enseigner_informatique.md) ch. 24 |
| *Un collègue vous demande de réparer son ordinateur* | conseiller et former, oui ; assurer la maintenance, non — c'est à l'établissement de l'organiser | [05](05_hartmann_enseigner_informatique.md) ch. 2-4 |
| *Faut-il noter ?* | fonctions de l'évaluation ; la note n'est pas obligatoire en formatif ; poids du contrôle continu | [02](02_mise_en_pratique.md) §4 |
| *Comment vous formez-vous ?* | veille, collectifs, co-construction et partage de ressources | [05](05_hartmann_enseigner_informatique.md) ch. 5 |

---

## E. Chiffres et dates-repères

- **1970** séminaire de Sèvres · **1985** plan Informatique pour Tous · **2012** ISN · **2013** rapport de l'Académie des sciences · **2019** SNT et NSI · **2020** CAPES NSI · **2022** agrégation.
- Filles en NSI : **≈ 18 %** en première, **≈ 13 %** en terminale (chiffres du rapport de 2021 cité par le MOOC — à actualiser).
- Contrôle continu : **40 %** de la note du baccalauréat.
- Pédagogie de la maîtrise : avancer quand **80 à 90 %** ont compris — et non le premier **tiers**.
- Relecture de code : détecte **60 à 90 %** des erreurs.

---

## F. Trois pièges à éviter

1. **Reprendre l'exemple de Fermat** comme preuve par ordinateur (erreur de la vidéo d'épistémologie) : citer le théorème des quatre couleurs.
2. **Présenter la pensée informatique comme transférable par nature** : le transfert n'est pas démontré.
3. **Confondre différencier et individualiser**, ou proposer d'adapter les contenus selon le genre.
