# Bloc 3 — Prendre du recul : didactique, épistémologie, pédagogie de l'égalité

> Le bloc le plus « théorique ». C'est lui qui fournit le **vocabulaire** et les **arguments de fond** attendus dans un entretien : qu'est-ce que la didactique, pourquoi l'informatique est une science, comment enseigner de façon égalitaire.

---

## 1. Didactique

### 1.1 Définition (d'après Philippe Meirieu)

La **didactique** est l'ensemble des procédés, méthodes et techniques qui visent l'enseignement de **connaissances déterminées** (elle est donc toujours liée à une discipline, là où la pédagogie est transversale).

Son ambition : construire des dispositifs — des **situations didactiques** — qui rendent l'appropriation du savoir possible **par tous**, en réduisant la part d'aléa social et psychologique.

**Le triangle didactique** : *savoir – apprenant – enseignant*. Derrière ces trois sommets, trois pôles de réflexion et leurs concepts :

| Pôle | Concept-clé | Définition courte |
| --- | --- | --- |
| **Épistémologique** (le savoir) | **Transposition didactique** | Transformations que subit un *savoir savant* pour devenir un *savoir enseigné* |
| **Psychologique** (l'apprenant) | **Représentation** (ou conception) | Manière dont un apprenant stabilise, à un moment donné, une idée sur un objet |
| | **Opération mentale** | Manière de traiter l'information |
| **Situation de formation** (la relation) | **Contrat didactique** | Règles **implicites** qui régissent la relation enseignant / apprenant |

En anglais : *Computing Education Research*. Finalité rappelée par tous les intervenants : être **au service de l'enseignant dans sa classe**.

### 1.2 Histoire de l'informatique dans l'enseignement français

Fil rouge : une oscillation de cinquante ans entre **l'informatique-outil** et **l'informatique-discipline**.

| Date | Événement | Lecture |
| --- | --- | --- |
| Années 50-60 | Premiers enseignements à l'université ; **Plan Calcul** | |
| **1970** | **Séminaire de Sèvres** (OCDE) | Acte de naissance symbolique |
| 1970-1976 | **Expérience des « 58 lycées »** ; stages « lourds » d'un an pour ~530 enseignants de *toutes* disciplines | Choix assumé : introduire l'informatique **à travers les disciplines existantes**, pas comme matière nouvelle |
| 1971 | Création de l'**EPI** (Enseignement Public et Informatique) | Défend trois approches complémentaires : matière, méthode de pensée, outil |
| 1980 | **Option informatique** au lycée | |
| **1985** | **Plan Informatique pour Tous** | Équipement massif ; vision *outil* |
| 1988 | 1er colloque francophone de didactique de l'informatique (→ AFDI) | |
| 1992, puis 1998 | Suppression (deux fois) de l'option informatique | |
| 2000 | **B2i** | Compétences d'usage sans connaissances définies ; ne décolle pas |
| années 2000 | **C2i** (et C2i2e pour les enseignants) | |
| **2005** | Débat à l'Académie des sciences (Berry, Dowek, Nivat) | Le **tournant** : il faut un véritable enseignement d'algorithmique et de programmation |
| 2009 → 2012 | Annonce puis ouverture de la spécialité **ISN** en Tle S | 4 piliers : **information, algorithmes, langages, machines** |
| **2013** | Rapport de l'Académie des sciences : *« Il est urgent de ne plus attendre »* | Préconise un enseignement **non optionnel**, dès le collège |
| 2015-2016 | Informatique dans les programmes du primaire et du collège ; option **ICN** | |
| **2019** | **SNT** et **NSI** | |
| 2020 / 2022 | **CAPES NSI** / **agrégation d'informatique** | |

> Les trois approches de l'EPI (1971) recoupent les trois visages de l'informatique chez Hartmann (matière / outil / support). C'est le même débat, qui dure depuis cinquante ans.

### 1.3 Ce que dit la recherche (Olivier Goletti, UCLouvain)

**Résultats à connaître**

- **Apprendre à programmer est difficile**, et c'est documenté. En particulier, *exécuter mentalement* un programme est coûteux : il faut garder en tête l'état de la mémoire.
  → remède : le **traçage** (*tracing*) — noter sur papier, en marge du code, l'évolution des variables ligne par ligne.
- Les **conceptions erronées** (*misconceptions*) sont nombreuses et dépendent des **métaphores** choisies par le professeur.
  - Exemple : la variable comme **boîte** → l'élève croit qu'elle peut contenir plusieurs valeurs, ou garder l'ancienne. La métaphore de l'**étiquette / post-it** qu'on décolle et recolle induit une autre image.
- Il n'existe **pas de « gène de l'informatique »** (pas plus que de bosse des maths). Tout le monde peut apprendre, avec plus ou moins de facilité.
- **Lire du code comme on apprend à lire** : convenir d'une façon de *lire à voix haute* un programme clarifie les notions. De même, introduire la syntaxe **au fur et à mesure des besoins**, comme la ponctuation à l'école.
- **Instruction par les pairs** (*peer instruction*, venue de la didactique de la physique) : quiz → les élèves s'expliquent mutuellement leurs réponses. Celui qui *vient* de comprendre explique souvent mieux que l'expert.
- **Stades néo-piagétiens** : pour *chaque* nouveau concept, l'élève repasse par trois stades — **sensori-moteur** (bribes) → **pré-opératoire** (suit localement) → **opératoire** (maîtrise). Conséquence importante : apprendre un nouveau concept peut faire **régresser temporairement** sur les précédents.

**La « pensée informatique »**

- **Papert** : formuler les problèmes et leurs solutions de façon qu'un agent de traitement de l'information puisse les exécuter.
- **Jeannette Wing** (article de **2006** — le MOOC écrit 2001) : décomposer, évaluer, généraliser/abstraire… une compétence pour tous.
- **Margarida Romero** : ouverture vers la démarche créative.
- **Deux réserves critiques à savoir formuler** :
  1. ces compétences ne sont pas propres à l'informatique (la pensée algorithmique préexistait en mathématiques) ;
  2. le **transfert** vers d'autres domaines est un espoir, **pas un fait démontré** : les apprentissages restent liés à leur contexte.

**Conseils pratiques pour la classe**

1. **Varier les exemples de code** : plusieurs exemples pour un concept (ne pas confondre concept et contexte) ; exemples corrects à lire ; exemples **erronés à déboguer** ; exemples à améliorer.
2. **Programmer en direct** devant la classe : on montre la démarche, l'ordre des opérations, les erreurs et leur correction (« même le prof en fait »). Viser l'atteignable, pas la démonstration d'élite.
3. **Diversifier les exercices** :
   - associer des programmes à leurs résultats ; **prédire** une exécution ;
   - exercices **isomorphes** (même compétence, énoncé différent — ex. décaler à droite au lieu d'à gauche) ;
   - **justifier** pourquoi une réponse est juste *et* pourquoi l'autre est fausse ;
   - déboguer son code ou celui d'un autre ;
   - **expliquer à un pair** (stade suivant de la maîtrise) ;
   - alterner **branché / débranché**.
4. **Organisation** :
   - **programmation en binôme** (un pilote au clavier, un copilote qui relit et challenge ; on inverse les rôles) ;
   - **enseignement explicite** : annoncer le plan, dire où l'on en est, à quoi ça sert, relier aux séances passées ;
   - **oser dire « je ne sais pas encore »**, et revenir avec la réponse *et* la façon dont on l'a trouvée.

**Autres chercheurs cités** : Cédric Fluckiger (Lille) sur l'apport de la didactique aux nouvelles disciplines scolaires ; Béatrice Drot-Delange (projet ANR Renoir-IUT) sur l'**ancrage des situations d'apprentissage dans le quotidien** et la fonction didactique des **projets** « ressemblant à la vie réelle ».

---

## 2. Épistémologie de l'informatique (Violaine Prince, 5 vidéos)

> **Question centrale** : l'informatique est-elle une science, une sous-discipline, une technologie ? Un professeur qui ne sait pas répondre transmet son doute à ses élèves.

### 2.1 Définitions

- **Épistémologie** : *épistémê* (connaissance) + *logos* (discours) → étude des connaissances constitutives d'une science : ses **concepts fondateurs**, leur **évolution**, leur rapport à l'esprit humain, leurs **relations avec les autres sciences** et avec la société.
- **Cognition** : processus qui permet d'**acquérir, stocker, modifier, restituer** des connaissances. L'informatique fait cela pour l'**information** (forme symbolique de la connaissance) → on peut la ranger parmi les sciences cognitives.
- Canguilhem : il n'y a **pas de rupture épistémologique entre les disciplines** — la spécialisation est une limite de nos esprits, pas une frontière des savoirs.
- **« Désarroi ontologique »** : l'informatique ne sait pas dire ce qu'elle est. Deux questions pour le lever : sa **singularité** (qu'est-ce qui la distingue ?) et sa **légitimité** (a-t-elle rang de science ?).

### 2.2 Science ou technologie ? Les critères

| Statut | Critère |
| --- | --- |
| **Technologie / sous-discipline** | **importe** des concepts et les **vulgarise** (diffuse, industrialise) sans en produire |
| **Science à part entière** | **rétroaction** sur ses disciplines mères **+ fécondation croisée** avec les autres |

- **Filiation** : de qui vient la discipline.
- **Rétroaction** : la discipline fille **modifie** la discipline mère.
- **Fécondation croisée** : on importe, on **s'approprie** (on transforme), puis on **exporte** — un véritable échange, non une relation hiérarchique.

### 2.3 La double filiation : une discipline hybride

| Parent | Nature de la filiation | Ce qu'il transmet |
| --- | --- | --- |
| **Mathématiques** (algèbre, logique) | **conceptuelle** | modèles de calcul, façon rationnelle et formalisée de penser, exigence de preuve |
| **Électronique numérique** | **technologique** | le processeur, qui contraint et rend possible |

L'informatique est **hybride** : un parent très *désincarné*, l'autre très *incarné*. D'où l'inconfort identitaire des informaticiens — mais aussi une richesse : les idées sont **mises à l'épreuve du réel** par la machine.

### 2.4 Rétroactions vers les mathématiques (exemples à citer)

- La **preuve par la machine** : externaliser une démonstration, la faire vérifier par un processeur radicalement différent de nous.
  *(Attention : la vidéo cite ici la conjecture de Fermat. C'est une erreur — Fermat-Wiles est une preuve « classique ». L'exemple canonique de preuve assistée par ordinateur est le **théorème des quatre couleurs**, 1976. Ne reprenez pas l'exemple de Fermat à l'oral.)*
- Calcul poussé des décimales de π, e.
- **Désambiguïsation du signe `=`** : en mathématiques il désigne indistinctement une comparaison, une définition, une copie. L'informatique sépare **l'affectation** de **l'égalité-test** (prédicat booléen).
  → **obstacle didactique majeur** en 1re : `x = x + 1` est absurde pour un élève qui lit une équation.
- **Désambiguïsation de la notion de variable** (typage, état en mémoire) — voir les travaux de **Simon Modeste**.
- Priorité à l'**itération / récurrence** (raisonnement incrémental) plutôt qu'à la solution analytique.
- Le formalisme n'a plus l'humain pour seul destinataire : il doit être **commun à l'humain et à la machine**.
- Un nouveau **régime de preuve** : la **simulation**, à côté de la démonstration et de l'expérience.
- Une vision **systémique** (éléments interreliés → graphes).
- L'**information** comme notion fondamentale, à côté de la matière (Shannon).

### 2.5 Fécondation croisée : les modèles partagés

| Discipline | Terrain commun |
| --- | --- |
| Psychologie cognitive, neurosciences | IA, réseaux de neurones, vision |
| Sciences de gestion | systèmes d'information |
| Ergonomie | interaction humain-machine |
| Sociologie | systèmes multi-agents |
| Linguistique | langages formels, traitement automatique des langues, cryptographie (Turing et Enigma) |
| Biologie | bio-informatique |
| Économie | théorie des jeux |
| Physique | physique numérique, simulation |
| Philosophie | philosophie de l'esprit et du langage |
| Architecture | conduite de projet, vocabulaire commun (« architecture », « génie ») |

**L'argument à retenir** : on reproche à l'informatique d'être une **discipline de service**. Mais la plus grande discipline de service, ce sont les **mathématiques**. Rendre service à toutes les sciences, ce n'est pas être inféodé : c'est être **universel**.

### 2.6 De quoi est faite l'informatique ?

**Définition proposée** : une *discipline de médiation entre deux processeurs, humain et artificiel, dont l'objectif est de faire résoudre par le second les problèmes que lui soumet le premier.*

Rappel : en français, « informatique » (Philippe Dreyfus, 1962) = science de l'**information**, là où l'anglais dit *computer science*.

Trois composantes en continuum, plus des extensions :

| Composante | Contenu | Lien avec le programme NSI |
| --- | --- | --- |
| **Cœur de métier** | langages de programmation, génie logiciel, bases de données, usage de l'algorithmique | Langages et programmation ; Bases de données |
| **Substrat matériel** | architecture des machines, systèmes, réseaux, protocoles | Architectures matérielles, OS, réseaux |
| **Fondements formels** | structures discrètes, automates, grammaires, récursivité, logique, **algèbre relationnelle**, calculabilité | Algorithmique ; Structures de données ; Données en tables |
| **Extensions** | IA, bio-informatique, IHM, web, systèmes d'information, EIAH… | |

**Paradigmes de langages** : fonctionnel · impératif/procédural · déclaratif-logique (Prolog) · objet · à balises (HTML) · d'interrogation (SQL).

**Qui est informaticien dans un domaine pluridisciplinaire ?** Celui dont l'objectif est d'**améliorer l'informatique elle-même** (modèles, concepts, méthodes pour le chercheur ; pratiques et applications pour l'ingénieur) — et non seulement de servir la discipline cible.

### 2.7 Perspectives : les invariants

Si le processeur change (quantique, ADN), un des « parents » change, donc les paradigmes aussi (du discret et du certain vers le continu, le probabiliste). Que reste-t-il ?

1. l'**externalisation** d'un problème vers un autre processeur ;
2. la **dualité** humain / machine, et leur collaboration par un langage ;
3. la prise en charge du **volume** (ce qui fatigue l'humain), donc le souci d'**efficacité** et de **qualité** — c'est-à-dire la **complexité**.

Conclusion de l'auteure : l'informatique n'est ni tout à fait une science de la matière, ni du vivant, ni de l'artefact, ni de l'esprit — mais elle touche aux quatre.

---

## 3. Pédagogie de l'égalité

### 3.1 Le constat chiffré

| Indicateur | Valeur |
| --- | --- |
| Filles en spécialité NSI, **1re** | ≈ **18 %** |
| Filles en spécialité NSI, **Tle** | ≈ **13 %** (‑5 points) |
| Filles en maths, 1re → Tle | ≈ 50 % → ≈ 42 % |
| Élèves de 1re ayant choisi NSI (2020) | **2,9 % des filles** contre **16,8 % des garçons** |
| Femmes parmi les spécialistes du numérique | ≈ 12 % en France (> 20 % en Europe) |
| Diplômées du numérique | en **baisse** en France (‑2 %) quand l'UE progresse (+20 %) |

**Le point décisif** : c'est une inégalité d'**orientation**, pas de **réussite**.
- École et collège : résultats **identiques** en sciences.
- Enquête internationale **ICILS 2018** (élèves de 4e) : les filles sont **meilleures** en littératie numérique et **à égalité** en pensée informatique.
- L'écart se creuse au moment des **choix de filière**.

**Causes** : déficit de culture numérique ; **méconnaissance des métiers** (plus de 80 métiers, les élèves ne citent que « informaticien ») et image « technique » ; **stéréotypes et biais de genre** qui écartent progressivement les filles.

**Enjeu** : économique, mais surtout de **démocratie et de citoyenneté** — le numérique se construit avec les deux moitiés de l'humanité.

### 3.2 Le cadre : Isabelle Collet

Informaticienne de formation, professeure en sciences de l'éducation à Genève, autrice de *Les oubliées du numérique* (2019).

**Thèse** : dépasser les « éducations à… » ponctuelles ; viser une **pédagogie de l'égalité** qui revisite **l'ensemble** de l'activité enseignante (contenus, exemples, interactions, évaluation, orientation, organisation de la classe) afin que chacun·e construise un **rapport au savoir aussi indépendant que possible des rapports sociaux**.

**Posture** : œuvrer *pour* l'égalité plutôt que *lutter contre* ; sans concession mais avec bienveillance — tout le monde a à progresser.

### 3.3 Que faire concrètement ? (synthèse MOOC + témoignages)

| À faire | À éviter |
| --- | --- |
| Présenter la NSI comme une **science**, ouverte à tous | L'image « spécialité pour geeks » |
| **Mêmes contenus, mêmes exigences** pour tous | Adapter le contenu « pour les filles » (condescendant) |
| Veiller à la **répartition de la parole** et des rôles dans les binômes (qui tient le clavier ?) | Laisser les garçons monopoliser machine et parole |
| Montrer des **rôles modèles** variés, sans en faire des exceptions héroïques | Rôles modèles qui transmettent malgré eux des biais |
| Faire découvrir la **diversité des métiers** du numérique | Réduire le débouché au seul « développeur » |
| Travailler la **confiance en soi** ; s'appuyer sur des critères explicites | Se fier à l'auto-évaluation spontanée (les filles se sous-estiment) |
| **Nommer** le problème avec les élèves, garçons compris | Faire comme si la question n'existait pas |
| Langage **épicène**, exemples et énoncés non stéréotypés | |

Trois tutoriels d'I. Collet sont signalés : *animer un atelier mixte* · *représenter un rôle modèle* · *favoriser l'intérêt des filles*.

> En entretien, la question des **valeurs de la République** et de l'égalité filles-garçons est quasi systématique. Ce chapitre fournit les **chiffres**, le **diagnostic** (orientation ≠ réussite) et des **gestes professionnels** précis.
