# « Enseigner l'informatique » — Hartmann, Näf, Reichert

> L'ouvrage de référence du MOOC, celui qui le structure de bout en bout. 26 courts chapitres, chacun bâti sur le même moule : **une situation vécue → un problème → une solution → des exemples**.
> Ce digest reformule chaque chapitre en quelques lignes : la thèse, puis ce qu'on peut en faire à l'oral.

**Plan de l'ouvrage**

| Partie | Chapitres | Question | Séquence du MOOC |
| --- | --- | --- | --- |
| I. Classification et délimitation | 1-5 | Qu'est-ce qu'un cours d'informatique ? Qu'est-ce qu'un prof d'informatique ? | Bloc 1 |
| II. Choix du contenu | 6-8 | Quoi enseigner ? | 2.1 Penser-Concevoir |
| III. Planification | 9-11 | Comment organiser ? | 2.2 Mettre en œuvre |
| IV. Méthodes d'enseignement | 12-17 | Quelles formes de travail ? | 2.3 Accompagner |
| V. Techniques d'enseignement | 18-21 | Comment rendre compréhensible ? | 2.3 Accompagner |
| VI. Mise en œuvre | 22-26 | Quels gestes en salle machine ? | 2.4 Observer-Évaluer |

---

## Partie I — Classification et délimitation

### Ch. 1 — L'informatique comme objet de l'enseignement
**Thèse** : l'expression « enseignement informatique » mélange des choses très différentes. Il faut distinguer les rôles de l'ordinateur à l'école :

| Rôle | Exemple |
| --- | --- |
| **Outil** du quotidien | traitement de texte, tableur, navigateur |
| **Outil** disciplinaire | calcul formel en maths, SIG en géographie |
| **Support** d'apprentissage | logiciels éducatifs, enseignement à distance |
| **Matière enseignée** | l'informatique elle-même |

Seul le dernier est l'objet du cours d'informatique.

**Nuance utile** : un même objet peut être outil *et* objet d'étude. Un traitement de texte illustre les notions d'objet, d'attribut, de valeur par défaut ; un logiciel de calcul formel renvoie à l'analyse syntaxique, à l'arithmétique en précision finie, à la calculabilité.

**Les cinq grands domaines selon Peter Denning** (*Great Principles of Computing*) — une cartographie commode de la discipline :
1. **Calcul** — ce qui est calculable, algorithmes, structures de données, complexité ;
2. **Communication** — transmission, codage, compression, cryptographie, réseaux ;
3. **Coordination** — coopération d'entités : interfaces, concurrence, synchronisation ;
4. **Automatisation** — faire exécuter des tâches cognitives par la machine (IA) ;
5. **Mémorisation** — stockage et recherche de l'information.

### Ch. 2 — Les professeurs d'informatique enseignent l'informatique
Le prof d'informatique n'est **pas** l'expert TICE de l'établissement. Juger de l'intérêt d'un logiciel de modélisation moléculaire relève du professeur de chimie. Confier la stratégie numérique aux seuls informaticiens conduit à des choix centrés sur la technologie plutôt que sur l'apprentissage.

### Ch. 3 — Ni la hotline…
Le prof d'informatique n'est pas le service de maintenance. (Le professeur d'économie ne tient pas la comptabilité du lycée.) Il peut conseiller ou former, pas dépanner. C'est à la direction d'organiser l'assistance.

### Ch. 4 — …ni un utilisateur privilégié
Symétriquement, il **respecte les procédures** du service informatique (demandes d'installation anticipées), même s'il « saurait le faire lui-même ». La fiabilité et la sécurité du réseau priment.
→ *Conséquence pratique : on teste ses logiciels sur les postes du lycée bien avant la séance.*

### Ch. 5 — Un besoin de formation continue très élevé
Discipline à cycle d'innovation court. Avoir une **stratégie** : suivre les tendances de fond, connaître les produits actuels, lire sur la didactique (EPI, SIGCSE), garder un lien avec le monde professionnel, **se former en équipe** (petits groupes de 2 à 6).

> **Pour l'entretien** : ces cinq chapitres répondent à « quel est le rôle du professeur de NSI dans l'établissement ? ». Réponse équilibrée : il enseigne une science ; il peut être personne-ressource et conseiller, sans devenir le dépanneur ni le décideur unique du numérique.

---

## Partie II — Choix du contenu des cours

### Ch. 6 — Connaissance des concepts et connaissance des produits

| Connaissance des **produits** | Connaissance des **concepts** |
| --- | --- |
| liée à un outil précis | indépendante de l'outil |
| durée de vie courte | durée de vie longue |
| mémorisation, restitution | compréhension, organisation |
| faits isolés | relations |
| peu transférable | transférable |
| concrète | abstraite |

**Thèse** : il faut **les deux**, et surtout **relier systématiquement l'un à l'autre**. Tout-produit = savoir périssable ; tout-concept = élèves incapables d'agir.

Exemples de la paire concept / produit :
- *copier-coller* : sélection préalable, presse-papiers, types de données ↔ `Ctrl+C` / `Ctrl+V` ;
- *système de fichiers* : arborescence, métadonnées, droits ↔ `pwd`, `cd`, `ls -al` ;
- *URL* : structure `protocole://serveur/chemin` ↔ savoir où la taper.

→ *Transposition NSI : on enseigne la boucle, la table, la requête (concepts) à travers Python, CSV, SQL (produits). L'élève doit savoir distinguer ce qui est propre à Python de ce qui est universel.*

### Ch. 7 — Adapter le contenu au public
Un même thème (ex. la sécurité) se traite différemment pour un chercheur, un ingénieur, un technicien ou un simple utilisateur. Questions préalables : **que doivent-ils apprendre ? pourquoi ? que sauront-ils faire ensuite ? quels exemples parlent à ce public ?**
Un cours qui marche en IUT peut tomber à plat ailleurs.
→ *C'est la transposition verticale : le lycéen n'est pas un étudiant de licence en plus jeune.*

### Ch. 8 — Les idées fondamentales ★ (chapitre central)

**Problème** : tout change très vite ; comment choisir un contenu qui dure ?

**Réponse** : s'appuyer sur des **idées fondamentales** (notion de **Bruner**, précisée pour l'informatique par **Schwill**). Une idée est fondamentale si elle satisfait cinq critères :

| Critère | Question-test |
| --- | --- |
| **Horizontal** | La retrouve-t-on dans de nombreux domaines, y compris hors informatique ? |
| **Vertical** | Peut-on l'expliquer à tout niveau — *même à un enfant* ? |
| **Temps** | Était-elle vraie il y a dix ans, le sera-t-elle dans dix ans ? |
| **Sens** | A-t-elle un rapport avec la vie et le langage courants des élèves ? |
| **Représentation** | Peut-on la montrer par l'action (énactif), l'image (iconique) et le symbole ? |

**À quoi ça sert pour préparer un cours** :
- le critère *vertical* fournit l'explication simple ;
- le critère *horizontal* fournit les analogies ;
- le critère *représentation* fournit l'activité débranchée et le schéma ;
- on sépare dans ses documents ce qui est **pérenne** de ce qui est lié à un produit (et qu'il faudra mettre à jour).

**Trois exemples traités**

| Idée | Horizontal | Vertical | Temps | Représentation |
| --- | --- | --- | --- | --- |
| **Image matricielle / vectorielle** | décrire par composants élémentaires vs point par point (notice de montage) | mosaïque de pions vs points à relier | pointillisme vs plans d'architecte | — |
| **Restreindre une recherche** par des métadonnées (filtrer) | orienter un patient vers le bon service | choisir des chaussures : pointure d'abord | les filtres existent partout | chercher une pièce de puzzle : d'abord les bords |
| **Diviser pour régner** | déléguer un travail | répartir les enfants en classes | *divide et impera* | méthode pour faire un puzzle ; tri rapide |

Appliqué de façon répétée, *diviser pour régner* mène à la **récursivité**, autre idée fondamentale.

Autres idées citées (croisant les cinq domaines de Denning et trois publics) : qu'est-ce qu'un programme · logique booléenne · machine de Turing · communication synchrone/asynchrone · codes correcteurs · échantillonnage · gestion de versions · accès concurrent à une ressource · filtrage · équilibrage de charge · index · **cache** (le marteau qu'on garde dans l'appartement, pas au garage) · métadonnées.

> **Pour la leçon** : soumettre sa notion aux cinq critères est une excellente façon de construire une introduction, de trouver une accroche et de justifier ses choix devant le jury.

---

## Partie III — Planification de l'enseignement

### Ch. 9 — Les différentes voies d'accès à un sujet
**Problème** : l'ordre « logique » de la discipline (des fondements vers les applications) démotive ; le tout-pratique laisse démuni face aux problèmes complexes.

**Thèse** : il n'existe pas **une** bonne voie d'accès. Ce qui compte, c'est que la **structure soit claire et visible** pour les élèves — et qu'on **varie** d'une séquence à l'autre.

| Approche | Principe |
| --- | --- |
| **Ascendante** (bottom-up) | briques de base, puis assemblage |
| **Descendante** (top-down) | partir d'un système complet et le décomposer |
| **Du particulier au général** | manipuler un exemple, dégager ensuite le concept |
| **De l'extérieur vers l'intérieur** | partir d'un système existant *imparfait* et l'améliorer |
| **Historique** | suivre la genèse des idées |
| **Deux points de vue** | ex. le logiciel vu par les données, puis par les traitements |

Exemple des bases de données : l'*utilisateur* commence par interroger une base toute faite ; l'*administrateur* par corriger une base défectueuse ; le *concepteur* par la modélisation.

### Ch. 10 — Les objectifs pédagogiques ★
**Problème** : en TP, les élèves se noient dans les détails (« l'arbre qui cache la forêt ») et ne voient pas l'idée générale. Exemple : ils butent sur les sélecteurs CSS et ne perçoivent pas l'idée de **séparation contenu / structure / mise en forme**, qui vaut aussi pour les styles d'un traitement de texte.

**Thèse** : formuler *et communiquer* des objectifs clairs. C'est utile à l'élève (savoir ce qui compte), au professeur (justifier ses choix, n'évaluer que ce qui a été travaillé) et à la communication avec parents et collègues.

**Bloom** distingue trois familles d'objectifs : **cognitifs** (penser, savoir, résoudre), **affectifs** (intérêts, attitudes, valeurs), **psychomoteurs** (gestes).

**Le modèle à quatre niveaux** — à utiliser tel quel pour bâtir une leçon :

| Niveau | Question | Lié à un produit ? |
| --- | --- | --- |
| **Idée directrice** | *Pourquoi* enseigner cela ? Dans quel cadre plus large ? | non |
| **Idées fondamentales** retenues | Quels concepts durables ? | non |
| **Objectifs de disposition** | Quelle attitude, quel réflexe l'élève aura-t-il ensuite ? | non |
| **Objectifs opérationnels** | Que saura-t-il faire *concrètement*, et **comment le vérifier** ? | parfois |

Exemple — *adressage réseau* :
- idée directrice : pas de communication sans adressage ;
- idée fondamentale : **encapsulation**, délégation à des couches ;
- disposition : penser « en couches » pour localiser une panne ;
- opérationnel : schématiser les couches, dire ce qu'identifient l'adresse MAC, l'adresse IP et le port ; retrouver l'IP de sa machine.

Exemple — *compilation* : la disposition visée est que l'élève **accepte les messages d'erreur comme une partie normale du travail** au lieu de s'en décourager.

> Un objectif opérationnel bien formulé contient un **verbe d'action observable** et une condition de réussite (« citer et expliquer avec ses mots au moins quatre… », « esquisser sans aide… »).

### Ch. 11 — Planifier soigneusement
Écrit à propos des stages courts, mais transposable à toute séance :
- **gestion du temps** : distinguer l'**incontournable** de ce qu'on peut abréger ou sauter ; garder une marge ;
- **prérequis hétérogènes** : prévoir des exercices tels que **chacun réussisse la plupart des tâches** — si seuls les plus rapides aboutissent, les autres se découragent ;
- **climat** : comment met-on les élèves en confiance pour poser des questions ?
- **infrastructure** : toujours un **plan B** (panne de vidéoprojecteur, de réseau, de serveur). « Seuls les paranoïaques survivent. »

---

## Partie IV — Méthodes d'enseignement

### Ch. 12 — Avoir un répertoire de méthodes
**Problème** : le schéma immuable « introduction → exemple → exercices sur machine → correction » finit par lasser, et ne convient pas à tous.

**Thèse** : les élèves diffèrent (rythme, goût pour le guidage ou pour la découverte) ; **aucune méthode unique ne convient à tous**. Deux raisons propres à l'informatique :
1. les groupes sont **hétérogènes** et un rythme uniforme sur machine est impossible (il y a toujours un poste qui bloque) → il faut **individualiser** ;
2. le foisonnement de **détails** propres aux outils interdit de tout traiter → il faut donner aux élèves la compétence d'**apprendre par eux-mêmes « juste à temps »**, ce qu'un cours magistral ne transmet pas.

Cinq méthodes particulièrement adaptées :

| Méthode | Durée type | Pour quoi | Ch. |
| --- | --- | --- | --- |
| **Pédagogie expérientielle** | 10-30 min | approfondir individuellement sur machine | 13 |
| **Travail en groupe** (dont puzzle / *jigsaw*) | 1 à quelques séances | sujets vastes ; compétences sociales | 14 |
| **Programme dirigé** | 2 à 10 séances | auto-apprentissage, classe hétérogène, notion abstraite | 15 |
| **Apprentissage par la découverte** | variable | autonomie, créativité, esprit critique | 16 |
| **Pédagogie de projet** | long | appréhender la complexité d'un vrai système | 17 |

### Ch. 13 — La pédagogie expérientielle
**Problème** : en TP, les rythmes divergent, et un élève concentré sur sa tâche n'écoute plus les explications données à la cantonade.

**Principe** : le professeur n'expose que **le minimum nécessaire**, puis remet **par écrit** une petite « expérience » que chacun mène seul et qui lui fait **découvrir quelque chose de nouveau** (ce n'est pas un exercice d'application répétitif).

**Check-list d'une bonne expérience** :
1. du **nouveau** — l'effet d'une petite découverte ;
2. une consigne **écrite**, claire, autosuffisante ;
3. une **démarche fixée** (ce n'est *pas* de la découverte libre) ;
4. **10 à 30 minutes**, avec une tâche bonus pour les rapides ;
5. un **format de réponse imposé** (tableau à remplir, « trois phrases maximum ») ;
6. une difficulté telle que **la majorité réussit en autonomie**.

Bénéfices : le prof est libéré pour l'aide individuelle ; confiance en soi et autonomie progressent.

Exemples : *moteur de recherche* — sur papier, inventer la règle qui classe un document comme plus pertinent qu'un autre ; puis sur machine, tester comment un moteur traite casse, accents, jokers. *Compression de Huffman* — « à quoi doit ressembler un texte pour bien se compresser ? » ; essayer plusieurs mots, répondre en trois phrases.

### Ch. 14 — Le travail en groupe
**Problème** : un outil a trop de fonctions pour tout traiter, et les prérequis sont très inégaux.

**Principes pour toute formation à un outil** : viser la **confiance pour continuer à apprendre seul** ; enseigner aussi les **concepts** (seul moyen de transférer à un autre outil) ; se limiter à un **aperçu des fonctions caractéristiques**.

**Les cinq apports du travail coopératif** (Johnson & Johnson) : interdépendance positive (« on nage ou on coule ensemble ») · motivation · responsabilité individuelle · compétences sociales · réflexion sur le fonctionnement du groupe.

**Écueil** : sans dispositif, le plus fort prend la main et fait tout. Une bonne pédagogie de groupe garantit que **chacun contribue**.

Deux formes bien adaptées à l'informatique :

| | **Méthode du puzzle** (*jigsaw*) | **Travail en binôme** |
| --- | --- | --- |
| Taille | groupes de 3 à 6 | 2 |
| Durée | 1 à 2 séances | 10 à 20 min |
| Déroulement | ① **groupes d'experts** : chaque groupe étudie une partie ; ② on **recompose** les groupes, chaque expert enseigne sa partie aux autres | petite tâche précise ; souvent **deux rôles** |
| Intérêt | devenir expert d'un sujet délimité ; expliquer avec ses mots ; estime de soi | fait vivre deux points de vue sur un même objet |
| Limite | tous ne maîtrisent pas tout également ; **déconseillé pour introduire un concept fondamental** | — |
| Convient pour | sujets à **multiples facettes** qu'on ne peut traiter en entier | sujets à deux rôles |

Conseil : donner les parties les plus simples aux élèves les plus fragiles, pour que **tous aient le sentiment d'avoir réussi**.

Exemples :
- **puzzle sur les tris** : chaque groupe reçoit une fiche montrant des cartes à jouer triées étape par étape, doit *deviner la règle*, l'appliquer à `8, 3, 1, 7, 2`, la formuler avec ses mots, puis l'enseigner ;
- **binôme dos à dos « programme / robot »** : l'un donne les instructions sans voir le monde, l'autre exécute et renvoie les valeurs des capteurs ; puis on échange ;
- **binôme tableur** : l'un voit les valeurs, l'autre les formules → références **relatives / absolues** ;
- autres thèmes à deux rôles : chiffrement / déchiffrement, client / serveur.

### Ch. 15 — Les programmes dirigés et la pédagogie de la maîtrise ★
**Deux notions à connaître** :
- l'**effet Lundgren** : sous la pression du programme, l'enseignant avance dès qu'environ **un tiers** de la classe acquiesce. Ce faisant, c'est lui qui empêche la majorité de comprendre — et le retard s'accumule, puisque la maîtrise du chapitre précédent est le premier facteur de réussite du suivant ;
- la **pédagogie de la maîtrise** (*mastery learning*, **Bloom** ; plan **Keller**) : ne passer à la suite que lorsque **80 à 90 %** des élèves ont compris.

**Le programme dirigé** : un support d'**auto-apprentissage** couvrant 2 à 10 séances, découpé en chapitres. Chaque chapitre :
1. vue d'ensemble et **objectifs** ;
2. exposé accessible, exercices (souvent sur machine), **solutions détaillées** ;
3. auto-contrôle, puis **test auprès du professeur** (écrit ou court entretien) — c'est ce contact individuel qui distingue la méthode du simple tutoriel ;
4. on ne commence le chapitre suivant qu'**après réussite**.

Deux étages :
- le **fundamentum** — ce que **tous** doivent maîtriser ;
- l'**additum** — un approfondissement *attrayant* pour les rapides (variantes, complexité, produits actuels, mini-expériences). Les élèves rapides ne veulent pas être « occupés » : ils veulent un défi.

**Atouts** : chacun à son rythme ; un sujet difficile est exposé plus précisément par écrit ; nul ne peut se cacher au fond de la classe ; confiance renforcée.
**Coût** : préparation lourde → à réserver aux thèmes récurrents et à **écrire à plusieurs**.

Exemple — **récursivité** : notion difficile, souvent mal introduite (la suite de Fibonacci mélange définition récursive et calcul itératif). Partir d'exemples du quotidien, puis de **courbes récursives** (flocon de Koch, courbe du dragon) ; en additum, arbres de Pythagore.

> La démarche de David Roche (bloc 1) est, pour l'essentiel, un programme dirigé : document écrit, « à faire vous-même », rythme individuel, bilan.

### Ch. 16 — L'apprentissage par la découverte
**Problème** : le couple « théorie puis exercices » néglige l'autonomie, la créativité et l'esprit critique — or savoir **s'approprier seul du nouveau** est le quotidien de l'informaticien.

> Papert : on ne peut pas enseigner aux gens tout ce qu'ils auront besoin de savoir ; le mieux est de les mettre en position de le trouver le moment venu.

**Principe** : les élèves construisent leurs connaissances en expérimentant, en formulant des hypothèses (parfois naïves), en les confrontant et en les abandonnant. Documenter et présenter ses résultats fait partie de l'apprentissage.

**Trois conditions** :
1. un **thème ouvert**, à plusieurs facettes et plusieurs chemins. *On ne « découvre » pas la norme IEEE 754 ni le tri rapide* — mais on peut imaginer **sa propre** façon de coder un nombre à virgule ou de trier ;
2. un **matériel complet** fourni par le professeur (le but est de produire des idées, pas de fouiller de la documentation) ;
3. des tâches admettant **plusieurs solutions**, et un professeur qui **prend toutes les propositions au sérieux** et se retient d'intervenir trop tôt.

**Limite assumée** : beaucoup de résultats ne peuvent pas être redécouverts par des élèves (RSA, Diffie-Hellman, tris efficaces).

Exemples : naviguer sur le web **les yeux bandés avec un lecteur d'écran** (→ accessibilité, balisage sémantique, parallèle avec ce que « voit » un moteur de recherche, obligations légales) ; élucider un **tour de cartes** (→ mathématiques discrètes, codage) ; explorer des **problèmes de graphes** difficiles (coloration, voyageur de commerce) pour se forger une intuition avant toute formalisation.

**Ne pas confondre** :

| | Pédagogie expérientielle (ch. 13) | Apprentissage par la découverte (ch. 16) |
| --- | --- | --- |
| Démarche | **fixée** par le professeur | **ouverte** |
| Résultat attendu | connu d'avance | plusieurs possibles |
| Durée | 10-30 min | plus longue |

### Ch. 17 — La pédagogie de projet
**Problème** : les vrais systèmes informatiques sont grands, complexes, faits en équipe. Sur de petits exemples, les bonnes pratiques paraissent inutiles : pourquoi documenter un programme de dix lignes, maquetter un site sur papier, ou faire de l'objet pour un feu tricolore ?

**Thèse** : le projet est le seul cadre où les élèves **éprouvent** le besoin de méthode (découpage, interfaces, calendrier, désaccords dans l'équipe).

**Projet réel ≠ projet pédagogique** : dans le second, les élèves fixent eux-mêmes les objectifs et s'organisent ; le but n'est pas un produit vendable mais **l'autonomie, le travail d'équipe et l'esprit critique**.

**Les sept composantes du modèle de Karl Frey** :

| # | Composante | Contenu |
| --- | --- | --- |
| 1 | **Initiative** | une idée ou un problème *ouvert* (du professeur, des élèves, d'ailleurs) |
| 2 | **Délimitation** | préciser, trier, fixer des priorités selon le temps et les moyens |
| 3 | **Plan de projet** | objectifs, démarche, répartition des tâches, circulation de l'information |
| 4 | **Exécution** | réaliser, évaluer en continu, réviser le plan si besoin |
| 5 | **Clôture** | souvent un prototype ; une **présentation** des résultats |
| 6 | **Échéances fixes** | points d'étape réguliers (transversal) |
| 7 | **Méta-interaction** | réfléchir ensemble à la façon dont on travaille : sommes-nous sur la bonne voie ? la communication fonctionne-t-elle ? — *le cœur de la méthode* |

Exemples : le « robinet qui goutte » (idée née d'un élève observant une perfusion ; groupes mécanique / électronique / acquisition / analyse ; imprévus surmontés par des séances de remue-méninges) ; un robot Lego pilotable comme un robot virtuel (ancrage dans un logiciel réel, très motivant) ; un projet de sécurité où les groupes **échangent leurs systèmes pour s'auditer mutuellement**.

> En NSI, le préambule du programme réserve aux projets une part importante de l'horaire (de l'ordre d'un quart en première, d'un tiers en terminale — à vérifier dans le texte officiel). Savoir citer *délimitation*, *échéances*, *méta-interaction* montre qu'on sait encadrer un projet sans le faire à la place des élèves.

---

## Partie V — Techniques d'enseignement

### Ch. 18 — Le structurant préalable (*advance organizer*) ★
**Problème** : ouvrir un cours par du jargon (« aujourd'hui : listes doublement chaînées, tables de hachage, arbres binaires ») perd tout le monde. L'élève ne peut pas raccrocher le nouveau à ce qu'il sait.

**Notion** (David **Ausubel**) : en tout début de séance, exposer **les idées principales du nouveau contenu en n'utilisant que des termes et des idées déjà connus**. On « va chercher les élèves là où ils sont ».

| Bon structurant | Mauvais structurant |
| --- | --- |
| modèle concret, **analogie**, exemple | simple résumé ou plan du cours |
| idée générale exprimée en termes familiers | liste de définitions |
| | consigne « faites attention à tel mot » |

Il est d'autant plus utile que le thème est **abstrait**, et il dédramatise (« ce n'est pas plus compliqué que de poster une lettre »). On y **revient tout au long de la séance**.

**Trois exemples à garder en poche** :

| Thème | Structurant | Correspondances |
| --- | --- | --- |
| **Routage IP** | une carte postale de Paris vers une ville suisse | le bureau local connaît les rues ; les centres intermédiaires ne connaissent que la *direction* ; transmission **de proche en proche** ; passerelle par défaut = bureau de poste local |
| **Moteur de recherche** | l'**index** à la fin d'un gros livre | on ne relit pas le livre, on consulte une structure de données précalculée |
| **Bases de données relationnelles** | deux feuilles de tableur (clients, animaux) | enregistrement, attribut, **clé**, **jointure** « à la main » — avant d'écrire la requête SQL |

Le troisième montre qu'un structurant peut s'appuyer sur un savoir *informatique* déjà là, pas seulement sur la vie courante.

### Ch. 19 — Les trois modes de représentation ★
**Problème** : l'informatique est abstraite — on ne touche pas un bit, un pointeur, un protocole.

Deux formes d'abstraction : **modéliser** (ne garder que l'essentiel du réel) et **encapsuler** (ignorer volontairement les niveaux inférieurs).

**Le triptyque de Bruner** (inspiré de Piaget) :

| Mode | On comprend par… | Force |
| --- | --- | --- |
| **Énactif** | l'**action**, la manipulation d'objets | idéal pour *introduire* ; ancre la mémoire |
| **Iconique** | l'**image**, le schéma | donne une vue d'ensemble |
| **Symbolique** | le **texte**, la formule, le code | précis et concis — mais suppose déjà une intuition |

**Règle** : faire **circuler** une même notion entre les trois modes ; et **commencer par l'énactif** plutôt que par le symbolique.

Variantes de l'énactif : *pur* (chaque élève manipule) · *semi-énactif* (le professeur manipule devant la classe) · *virtuel* (manipulation simulée à l'écran).

Coût de préparation : ce qui est **déjà là** (les élèves eux-mêmes, chaises, stylos) · ce qui est **facile à fabriquer** (papier, ficelle, carton) · ce qui est **long à construire** (à réserver à un usage répété).

**Exemples**

| Notion | Énactif | Iconique | Symbolique |
| --- | --- | --- | --- |
| **Plus court chemin** (Dijkstra) | graphe tracé à la craie dans la cour ; les élèves avancent en comptant leurs pas et inscrivent sur chaque sommet le plus petit total | suite d'images étape par étape | pseudo-code (qui oblige à comprendre d'abord la notation…) |
| **Profondeur de couleur, palette** | reproduire une image sur papier quadrillé avec 3, 12 ou 100 crayons ; un groupe *choisit* ses 12 crayons → palette | — | nombre de bits par pixel |
| **Polymorphisme** | « Fermez tous votre chaussure gauche » : un même message, des réalisations différentes (lacets, scratch, fermeture éclair) | hiérarchie de classes | redéfinition de méthode |
| Traitement de texte | maquette en bois avec taquets de tabulation | — | — |

**Mise en garde sur les animations** : une image **statique** est souvent préférable, car l'animation ajoute une charge cognitive (il faut suivre le temps *et* en extraire le sens). Si l'on anime, l'élève doit **piloter lui-même** le déroulement, pas à pas.

Point commun des bonnes représentations énactives : le professeur **n'annonce pas la solution**, il emmène la classe dans une courte découverte.

### Ch. 20 — Visualiser l'invisible
**Problème** : en informatique, presque rien ne s'observe directement — pour deux raisons : la machine manipule des **symboles** (des 0 et des 1 qui n'ont de sens que regroupés), et les phénomènes sont **dynamiques** et trop rapides.

**Deux techniques** :
- **rendre visible un état** — regrouper les bits en unités qui ont un sens ;
- **simuler** — reproduire un processus dans un modèle sur lequel on peut expérimenter.

**Trois sources d'outils**, par coût croissant :
1. les **outils standard** déjà présents (gestionnaire de tâches, « afficher le code source » du navigateur, commandes système) ;
2. l'**existant** en ligne (animations, simulateurs) ;
3. le **développement maison** — seulement si l'usage sera long et répété.

Exemples transposables en NSI : un **analyseur de trames** (Wireshark, successeur d'Ethereal) pour voir un échange HTTP — avec l'astuce d'**enregistrer la capture à l'avance** pour que tous partent de la même situation ; un **simulateur de réseau** (Filius) ; les outils de supervision du système pour observer processus et mémoire ; les **animations d'algorithmes de tri** ; Python Tutor pour l'état de la mémoire.

### Ch. 21 — Lire avant d'écrire ★
**Problème** : on demande aux élèves de **produire** (un programme, une page web) avant de leur avoir appris à **lire** des productions existantes. Faute de modèles, ils procèdent par **tâtonnement** (ajouter, tester, corriger, effacer, recommencer) — ce qui marche sur de petits problèmes, pas sur les grands.

**Arguments** :
- partout ailleurs on lit avant d'écrire (langue maternelle, langues étrangères ; en physique le professeur montre avant de laisser manipuler) ;
- c'est conforme à la **taxonomie de Bloom**, dont les niveaux s'empilent : *connaître → comprendre → appliquer → analyser → synthétiser → évaluer*. Comprendre précède appliquer ; analyser précède créer ;
- dans le métier, la **relecture de code** détecte 60 à 90 % des erreurs ; la **maintenance** représente 40 à 80 % du coût d'un logiciel ; et plus de la moitié du temps de maintenance se passe à *lire* ;
- les développeurs apprennent en permanence par le cycle **chercher → lire → adapter**. Risque : une compréhension superficielle, limitée au strict nécessaire.

**Comment lire un programme** : de façon *ascendante* (petits fragments, puis ensembles), *descendante* (structure globale, puis détails), ou en mêlant les deux.

Exemples :
- **HTML/CSS** : étudier une même page HTML habillée par plusieurs feuilles de style → on *voit* la séparation structure / présentation ;
- **module d'un nombre complexe** : la version naïve `sqrt(x*x + y*y)` **déborde** pour de grandes valeurs ; la version d'une bibliothèque sérieuse factorise pour l'éviter → lire un code de qualité ouvre sur le **dépassement de capacité** et la stabilité numérique ;
- des recueils comme *Programming Pearls* (Bentley), qui comparent plusieurs solutions d'un même problème.

> Cela rejoint les conseils d'O. Goletti (lire, tracer, prédire, déboguer avant d'écrire) et les sujets d'épreuve pratique du bac, où il faut compléter ou corriger un code fourni.

---

## Partie VI — Mise en œuvre de l'enseignement

### Ch. 22 — Séparer la théorie et la pratique
**Problème** : en salle machine, parler à toute la classe pendant qu'elle travaille ne sert à rien : chacun est à un endroit différent, absorbé par son écran ou par un incident.

**Trois séparations** (comme en chimie, où le cours et le laboratoire sont distincts) :

| Séparation | Comment |
| --- | --- |
| dans l'**espace** | tables « sans écran » au centre pour les temps collectifs, postes sur le pourtour ; à défaut : *écrans éteints*, *on se retourne* |
| dans le **temps** | on ne s'adresse à la **classe entière** que pendant les temps théoriques ; pendant le travail sur machine, on ne parle qu'**individuellement** |
| dans les **documents** | un support **théorique indépendant de l'outil** (durable) et des **fiches de TP** liées au logiciel (à mettre à jour) |

Bénéfice supplémentaire : la partie théorique se **réutilise** d'année en année (le tri rapide s'explique comme il y a vingt ans). L'entraînement mécanique sur un logiciel (*drill and practice*) n'a d'effet qu'à court terme.

### Ch. 23 — Distinguer les outils des objets
**Problème** : quand « ça ne marche pas », l'élève ne sait pas si la cause est l'**outil** (le logiciel), l'**objet** manipulé (le fichier, la donnée) ou leur inadéquation — et il accuse le logiciel.

**Grille à double entrée** : objet / outil × concept / mise en œuvre.

| | Concepts | Mise en œuvre |
| --- | --- | --- |
| **Outils** | ce que fait *tout* logiciel de ce type | tel produit précis |
| **Objets** | propriétés générales de ce qu'on manipule | tel format précis |

Exemples :

| Thème | Outil — concept | Outil — produit | Objet — concept | Objet — réalisation |
| --- | --- | --- | --- | --- |
| Image | calques, masques, filtres | GIMP, Photoshop | matriciel / vectoriel ; compression avec ou sans perte | PNG, JPEG, SVG |
| Système | gestion des fichiers, des processus | explorateur, gestionnaire de tâches | fichier, répertoire, processus | NTFS, ext4… |
| Algorithmique | éditeur, débogueur, compilateur | l'EDI utilisé | l'algorithme général (ex. **retour sur trace**) | son codage en Python pour un problème donné |
| Courriel | bureau, boîte aux lettres, réseau postal | client de messagerie, SMTP, IMAP | la lettre, le carnet d'adresses | message avec en-têtes, `utilisateur@domaine` |

→ *En classe : face à une erreur, apprendre à l'élève à se demander « est-ce mon **algorithme**, mon **code Python**, ou mon **environnement** ? ».*

### Ch. 24 — Le professeur ne peut pas tout savoir
Les questions d'élèves portent souvent sur un détail d'outil ou de version que nul ne peut connaître par cœur. Il ne faut **pas céder à la pression d'avoir réponse à tout**.

Au contraire, la question sans réponse immédiate devient une **occasion d'enseigner la démarche** : cerner le problème, choisir ses sources (aide intégrée, documentation, forums), formuler une bonne requête, **chercher le message d'erreur exact**.

→ Rejoint le conseil de Goletti : savoir dire « je ne sais pas *encore* », et revenir avec la réponse *et* le chemin.

### Ch. 25 — « Les mains dans le dos ! » ★
**Problème** : en TP, les incidents fusent de partout. La tentation est de jouer la **hotline** : prendre la souris et réparer. L'élève est content… et incapable de recommencer seul. De plus, ce sont les élèves **les plus insistants** qui captent l'aide, au détriment des discrets. Autre dérive : découper le TP en micro-étapes jusqu'à ne plus donner qu'une suite d'instructions à exécuter.

**Règle** : pendant le travail sur machine, le professeur **ne touche ni clavier ni souris**. Il devient un **conseiller qui questionne** :
- « Ta condition d'arrêt est-elle correcte ? »
- « Peux-tu isoler l'erreur en retirant ce qui n'est pas indispensable ? »
- « Tu as déjà eu ce problème : quelle était la cause ? »

L'objectif est l'**aide à l'auto-assistance**. Il faut l'**expliquer aux élèves**, sinon la règle est vécue comme un refus d'aider.

**Trois dispositifs complémentaires** :

| Dispositif | Fonctionnement | Effets |
| --- | --- | --- |
| **File d'attente d'assistance** | toute demande est inscrite au tableau : *nom + description précise du problème* | l'élève cherche d'abord seul ou avec un voisin ; **formuler oblige à réfléchir** (« ça ne marche pas » n'est pas recevable) ; traitement dans l'ordre, donc **équitable** ; les élèves ayant résolu un problème voisin aident ; la liste nourrit la synthèse finale |
| **Chat d'entraide** | les élèves postent leurs questions, les pairs répondent | plus anonyme, donc parfois plus utilisé ; laisse une trace |
| **Revue d'erreurs et FAQ** | on collecte et on discute régulièrement les erreurs fréquentes ; on les **affiche au mur** | on distingue l'étourderie de la difficulté de fond |

### Ch. 26 — Apprendre à gérer ses erreurs ★
**Constat** : l'erreur est **constitutive** de l'informatique. Ordres de grandeur cités : de l'ordre de 25 défauts pour 1000 lignes dans un logiciel ordinaire, moins de 0,1 pour un logiciel spatial. Et contrairement au laboratoire de chimie, la salle informatique n'est pas un environnement simplifié : les élèves travaillent sur de **vrais systèmes**.

**Problème** : en corrigeant vite lui-même, le professeur fait disparaître l'erreur et gâche une occasion d'apprentissage. L'élève repart avec un malaise : *comment a-t-il su ? que ferai-je la prochaine fois ?*

**Démarche en cinq points** :
1. **Faire accepter l'erreur** : elle est normale, et c'est un **indicateur de ce qui n'est pas encore compris**. La classer aide à la dédramatiser.
2. **Laisser l'élève chercher la cause** : le professeur questionne, suggère une procédure, et **rend explicite le processus** de recherche.
3. **Enseigner des stratégies de résolution** : analogie, spécialisation, généralisation, raisonnement en avant ou à rebours… et surtout **diviser pour régner** — éliminer des causes par des questions bien choisies, en remontant les **couches** du système (matériel → système → application ; poste local → réseau → serveur).
4. **Aider à s'aider soi-même** : sources d'information, recherche du message d'erreur exact, outils (validateurs, débogueur).
5. **Tenir une FAQ** des erreurs récurrentes.

**Typologie des erreurs** (d'après T. Grams) : *omissions*, *maladresses*, et **fautes de raisonnement**, ces dernières tenant à notre fonctionnement cognitif. Notion-clé : le **« principe du projecteur »** — la mémoire de travail étant limitée, l'attention n'éclaire qu'une petite partie de l'information ; on ne voit pas ce qui est hors du faisceau. D'où les **hypothèses implicites**.

Exemples à réutiliser :
- **écrire `inferieur(a, b)` sans l'opérateur `<`** : sur 19 développeurs, presque tous écrivent un `si … alors vrai sinon faux` ; un seul écrit directement `b > a`. Deux blocages : ne pas voir qu'une comparaison **est déjà un booléen**, et ne pas oser changer l'ordre des opérandes. → en Python : `return b > a`, et non `if b > a: return True else: return False` ;
- **un programme de dix lignes, cinq erreurs** (chercher la plus grande puissance de 2 inférieure ou égale à `z`) : un oubli de syntaxe, une entrée non validée, un **cas limite** raté (`z = 1`), une **comparaison large au lieu de stricte**, et un **dépassement de capacité** caché dans le test (`p*2 > z` au lieu de `p > z/2`) ;
- **pannes célèbres** pour un cours sur l'erreur : Ariane 5 (1996), bug de division du Pentium (1994), missile Patriot (1991), Mars Climate Orbiter, Therac-25.

---

## L'ouvrage en dix phrases

1. Le cours d'informatique a pour objet **l'informatique** — ni la bureautique, ni les TICE, ni la maintenance.
2. Enseigner **concepts et outils ensemble**, en reliant toujours l'un à l'autre.
3. Choisir les contenus avec le filtre des **idées fondamentales** (cinq critères).
4. Annoncer des **objectifs** à quatre niveaux : idée directrice, idées fondamentales, disposition, objectif opérationnel.
5. **Varier** les voies d'accès et les méthodes : il n'y a pas d'ordre ni de méthode unique.
6. **Individualiser**, parce que l'hétérogénéité est la règle : expériences courtes, puzzle, programme dirigé, découverte, projet.
7. Ne pas avancer au rythme du tiers le plus rapide : viser la **maîtrise** par le plus grand nombre.
8. Ouvrir par un **structurant préalable**, et faire passer toute notion par l'**énactif, l'iconique et le symbolique**.
9. Faire **lire avant de faire écrire** ; **séparer** temps théoriques et temps sur machine ; distinguer **outil** et **objet**.
10. En TP, **mains dans le dos** : l'erreur est un objet d'enseignement, pas un incident à faire disparaître.
