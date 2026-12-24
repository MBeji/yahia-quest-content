# Technologie (Génie mécanique et génie électrique) — Baccalauréat Sciences techniques · programme officiel CNP

> **Sources** (voir README § « Sources officielles combinées ») :
>
> - **Guide enseignant** (programme) : **aucun au corpus CNP pour ce couple.** Le catalogue des
>   346 PDF ne contient, pour la matière 28 (technologie) en 4ème année secondaire, que des
>   manuels d'activités destinés à l'élève — aucun guide méthodologique / dossier pédagogique.
>   **Conséquence assumée** : le manuel élève fait référence, et la fiche ne peut pas citer de
>   compétence terminale ni de progression trimestrielle « officielle » autres que celles que le
>   manuel affiche lui-même (§1).
> - **Manuel élève** (contenu/exemples/exercices) : `228462P01.pdf` + `228462P02.pdf` —
>   « TECHNOLOGIE — Génie mécanique — Manuel d'activités — 4ème année Sciences Techniques »,
>   République Tunisienne, Ministère de l'Éducation, Centre National Pédagogique.
>   **288 pages imprimées**, pagination **continue** sur les deux tomes : tome 1 = p.1–144,
>   tome 2 = p.145–288. **Pages lues** : voir le registre `suivi/bac-techniques.json` (la fiche
>   ne redéclare pas ce que le registre calcule).
>
> **Transcrit le** : 2026-09-06. **Statut** : transcription fidèle (source unique — manuel élève).
> **Langue d'enseignement** : `fr`. **gradeSlug** : `bac-techniques`.
> **subject id** attendu : `technologie-bac-techniques`.

> **Deux spécialités, une fiche.** Génie mécanique : manuel `228462` (§ 1 à 2). Génie électrique : manuel
> `228461P01/P02/P03`, 240 pages lues à l'image, transcrit le 2026-12-24 (§ 2 bis, chapitres 26 à 41 au § 4).

## 1. Cadre & compétences (les objectifs généraux)

Le manuel n'étant accompagné d'aucun guide enseignant au corpus, le cadre transcrit ci-dessous
est celui que le manuel affiche lui-même (Introduction p.6–7, Carte du manuel p.8–11).

### 1.1 Enjeux du curriculum de la discipline (p.6, verbatim)

> Les principaux enjeux du curriculum de la discipline sont :
>
> - L'activité de l'apprenant soit fondamentale ;
> - Le savoir devient un construit et non plus un donné ;
> - Les apprentissages seront motivants et significatifs ;
> - Les apprentissages disciplinaires seront orientés vers des acquis fonctionnels ;
> - Les valeurs sociétales et humanistes et les intelligences de l'apprenant participent au
>   développement des compétences de vie.

Le manuel précise sa propre place (p.6) : il « constitue un cadre de référence pour la formation
dans la discipline technologie », « est conçu de façon à respecter la progression des
apprentissages et les thèmes du curriculum de technologie en quatrième année sciences techniques
de génie mécanique », et propose « une combinaison de connaissances et de compétences dans la
spécialité de génie mécanique ».

### 1.2 Les trois compétences disciplinaires (p.8, verbatim)

| Code    | Compétence disciplinaire                                                                              |
| ------- | ------------------------------------------------------------------------------------------------------ |
| **CD1** | S'approprier des connaissances et des habiletés pour résoudre des problèmes d'ordre scientifique et technologique. |
| **CD2** | Mobiliser ses connaissances et ses habiletés pour concevoir, créer et réaliser des produits technologiques. |
| **CD3** | Communiquer à l'aide de textes, codes et langages scientifiques et technologiques.                     |

⚠️ **Notation à connaître pour lire la suite de la fiche** : chaque page d'activité du manuel
affiche, dans un bandeau en haut à gauche, les compétences visées sous la forme **`CD 1.3`,
`CD 2.3`, `CD 1.9`** — c'est-à-dire la compétence disciplinaire suivie du numéro de sa
**composante**. Le manuel **n'imprime nulle part la liste de ces composantes numérotées** : ni la
carte du manuel (p.8–11), ni l'introduction ne les détaillent. Les codes sont donc transcrits
**tels qu'affichés**, sans être développés — les développer serait une invention (§6).

### 1.3 Les trois axes du manuel

Les **intitulés** sont ceux de la carte du manuel (p.8), verbatim. La colonne « pages » n'y figure
pas : elle est **déduite du sommaire (p.4–5)** et confirmée par les en-têtes courants — elle est
donnée ici parce qu'elle sert, pas parce que la source l'imprime.

| Axe       | Intitulé (verbatim p.8)              | Pages (déduites du sommaire) |
| --------- | ------------------------------------ | ---------------------------- |
| **AXE 1** | L'analyse fonctionnelle              | 12–40                        |
| **AXE 2** | L'analyse structurelle et conception | 41–251                       |
| **AXE 3** | La réalisation et la production      | 252–288                      |

> En cohérence avec le curriculum de la discipline, le manuel considère que l'observation, le
> questionnement, l'expérimentation et l'argumentation sont essentiels dans l'apprentissage de la
> technologie. (p.8)

### 1.4 Compétences de vie (p.10–11)

Le manuel adosse aux activités un référentiel de **compétences de vie** en quatre dimensions,
signalées par des logos dans les activités. Transcription des **quatre tableaux** de la p.10 (un par dimension), réunis ici en un seul par ajout d'une colonne « Dimension ». Titre imprimé de la page : « Légende des compétences de vie et les éducations à… » :

| Dimension          | Compétences essentielles                          | Compétences associées (verbatim)                                                                                                                                                                                                            |
| ------------------ | ------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Cognitive**      | Créativité                                        | Pensée novatrice, pensée divergente, formulation des idées, analyse et synthèse, capacité d'agir…                                                                                                                                            |
| **Cognitive**      | Pensée critique                                   | Compétences métacognitives (penser à réfléchir/réfléchir à la pensée), questionnement, interprétation de l'information et synthèse, l'écoute, l'autoprotection, la responsabilité sociale…                                                  |
| **Cognitive**      | Résolution de problèmes                           | Curiosité, attention, pensée analytique, engagement actif…                                                                                                                                                                                  |
| **Instrumentale**  | Coopération                                       | Travail d'équipe pour atteindre des objectifs communs, collaboration dans le lieu de travail, respect des autres…                                                                                                                            |
| **Instrumentale**  | Négociation                                       | Capacités d'influence et de leadership, coopération, relation avec la clientèle, planification de carrière, communication efficace…                                                                                                          |
| **Instrumentale**  | Prise de décisions                                | Planification d'actions, établissement d'objectifs, compétences de leadership, prise de risques, compétences en matière de sûreté, raisonnement éthique…                                                                                     |
| **Personnelle**    | Autogestion                                       | Auto-efficacité, établissement d'objectifs, planification de vie, autonomie, capacité d'agir, auto-assistance, motivation…                                                                                                                   |
| **Personnelle**    | Résilience                                        | Cran, détermination, contrôle du stress, adaptabilité, auto-efficacité, auto-développement, capacité d'agir, régulation émotionnelle et comportementale, adaptation à l'adversité, préparation aux urgences…                               |
| **Personnelle**    | Communication                                     | Gestion des relations, réalisation personnelle, auto-présentation, écoute active, communication, empathie bidirectionnelle, affirmation de soi appropriée…                                                                                   |
| **Sociale**        | Respect de la diversité                           | Tolérance active et interaction sociale, estime de soi, maîtrise de soi, pensée analytique, écoute active…                                                                                                                                   |
| **Sociale**        | Empathie                                          | Compréhension des autres, intérêt pour les autres, identification des comportements abusifs et non abusifs, comportement altruiste, gestion de conflits, résolution de conflits, compréhension et gestion de ses émotions…                  |
| **Sociale**        | Participation                                     | Dialogue, écoute active, pensée analytique et critique, confiance en soi, capacité d'agir                                                                                                                                                    |

La roue p.11 regroupe ces douze compétences en quatre finalités : **APPRENTISSAGE** (créativité,
pensée critique, résolution des problèmes), **EMPLOYABILITÉ** (coopération, négociation, prise de
décisions), **DÉVELOPPEMENT PERSONNEL** (communication, résilience, autogestion) et **CITOYENNETÉ
ACTIVE** (participation, empathie, respect de la diversité). Les sigles imprimés dans les logos
sont : CREA, CRITI, R.PRO, COOP, NEGO, DECI, A.GES, RESI, COMM, PARTI, EMPA, DIVER.

> **Remarque:** L'indication des logos des compétences de vie dans les activités, signifie que
> l'apprenant est amené à les développer soit en autonomie, soit à travers des activités
> collectives. (p.11)

## 2. Plan annuel — thèmes, activités et contenus transcrits

Ce qui suit est la transcription du manuel, thème par thème et **activité par activité**, dans
l'ordre des pages. Chaque activité est restituée avec son support, ses ressources, ses données
chiffrées et son travail demandé question par question ; les encadrés officiels sont en citation.

### AXE 1 — L'analyse fonctionnelle (p.12–40)

#### Thème : Analyse fonctionnelle interne d'un produit (p.12–40)

**Page d'ouverture (p.12).** Bandeaux successifs imprimés en tête de page :

> **AXE 1**
> **ANALYSE FONCTIONNELLE**
>
> **THÈME**
> **TYPOLOGIE DES ASSEMBLAGES**
>
> **SÉQUENCE**
> **Analyse fonctionnelle interne d'un produit**
>
> **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES**
> CD 1.2: Décomposer un produit en chaines fonctionnelles.
> CD 1.4: Ordonner les fonctions techniques qui contribuent à la satisfaction des fonctions d'usage.
> CD 1.5: Rechercher les processeurs, les solutions constructives et les composants associés aux fonctions techniques.

⚠️ Le bandeau « THÈME » de la p.12 porte **TYPOLOGIE DES ASSEMBLAGES** [sic] : c'est le thème de
l'AXE 2 (p.87–128). Le sommaire p.4, le bandeau « SÉQUENCE » de cette même page et l'en-tête
courant de **toutes** les pages 13 à 40 donnent le thème réel : « Analyse fonctionnelle interne
d'un produit ». Erreur de gabarit de la source, signalée en § Incertitudes.

**Tableau « Analyse fonctionnelle interne d'un produit » (p.12)** — trois colonnes : `CD`,
`Savoirs et savoir-faire`, `Critères d'évaluation`. Transcription verbatim :

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 1.2 | Organisation fonctionnelle d'un produit: <br> - Chaines fonctionnelles. <br> - Fonctions techniques associées aux fonctions de service. <br> - Composants assurant une fonction technique. | - Décomposition correcte du produit en chaine fonctionnelle. |
| CD 1.4 | *(idem — la cellule « Savoirs et savoir-faire » est fusionnée sur les 3 lignes)* | - Repérage adéquat des solutions techniques et des processeurs. |
| CD 1.5 | *(idem)* | - Justification adéquate des solutions choisies |

*(La dernière cellule est imprimée sans point final.)*

La page porte en bas un **QR code étiqueté `PDF`** (ressource numérique du thème).

**Compétences affichées dans l'en-tête des pages d'activité** : les pages de présentation des
supports (p.13, 14, 15, 19–25, 31–34) n'affichent **aucun** code CD ; toutes les pages de travail
de l'élève (p.16, 17, 18, 26, 27, 28, 29, 30, 35, 36, 37, 38, 39, 40) affichent **CD 2.2** et
**CD 3.8** dans la pastille de gauche. Les pages 16, 26 et 35 portent en plus les deux pictogrammes
de tête **COMM** et **COOP**.

---

##### Activité 1 — Micro-fraiseuse (p.13–18)

- **Système / support d'étude** : **Micro-fraiseuse** — machine-outil de C F A O (fraisage à
  commande numérique). L'étude porte plus précisément sur son **chariot transversal** (c'est le
  titre du cartouche du dessin d'ensemble, p.15).
- **Compétences affichées** : aucune sur p.13–15 ; **CD 2.2** et **CD 3.8** sur p.16, 17 et 18
  (+ pictogrammes **COMM** / **COOP** sur p.16).

###### Présentation du support d'activité (p.13–15)

**1. Mise en situation (p.13)** — texte verbatim :

> La C F A O permet, à l'aide de logiciels spécifiques de dessiner la pièce et d'optimiser les
> trajectoires de sa découpe. On pourra avec la C F A O lancer une simulation avant l'usinage ou
> éditer un prototype avant de lancer la production.
> Les machines utilisées en conception et fabrication assistée par ordinateur (C F A O) sont
> principalement des ordinateurs et des machines de fabrication.
> La micro-fraiseuse, qui fait l'objet de notre étude, est composée essentiellement comme
> l'indique la figure ci-dessous :
> - D'un ordinateur (unité centrale et ses périphériques).
> - D'un directeur de commande numérique (Carte de commande).
> - D'un logiciel de C F A O servant à créer le fichier d'usinage.
> - De moteurs, chariots, bâti, boutons, capteurs ….

**Figure p.13** : photographie de l'installation — à gauche l'ordinateur (écran, unité centrale,
clavier, souris), à droite la micro-fraiseuse dans son carter bleu, portière ouverte. Quatre
légendes fléchées : **Moteur broche**, **Chariot longitudinal**, **Bâti**, **Chariot transversal**.

**2. Caractéristiques de la micro-fraiseuse (p.13)** — texte verbatim :

> Le chariot transversal et la table de la machine portant la pièce (voir figure à la page
> suivante) se déplacent respectivement en translation suivant les 2 axes x et y.
> L'outil se déplace verticalement suivant l'axe z et tourne autour de cet axe.
> On appelle :
> - Om : origine machine, c'est la position de la machine en butée.
> - Op : origine pièce, définie par l'opérateur.

**Figure p.14** (vue 3D du sous-ensemble chariot transversal, en haut de page) — 9 légendes
fléchées : **Vis de manoeuvre**, **Noix**, **Table**, **Chariot transversal**, **Moteur d'axe X**,
**Moteur d'axe Y**, **Volant**, **Bâti**, **Semelle**, **Accouplement**.

**3. Nomenclature (p.14)** — 20 repères, verbatim :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Semelle | EN-GJL-200 | |
| 2 | 1 | Chariot transversal | C 60 | |
| 3 | 1 | Support de connexion | C 60 | |
| 4 | 1 | Support électromoteur | EN-GJL-200 | |
| 5 | 1 | Moteur | | |
| 6 | 5 | Vis à tête cylindrique à six pans creux ISO 4762-M4×12 | | |
| 7 | 1 | Volant de manœuvre | | |
| 8 | 1 | Arbre moteur | | |
| 9 | 1 | Manchon | | |
| 10 | 4 | Vis tête cylindrique à six pans creux ISO 4762-M4×16 | | |
| 11 | 1 | Vis de manœuvre | | |
| 12 | 1 | Noix du chariot longitidunal [sic] | Cu Zn 10 | |
| 13 | 3 | Cale | Cu Sn 8 | |
| 14 | 10 | Vis sans tête à six pans creux à téton long ISO 4728-M4×16 | | |
| 15 | 10 | Ecrou bas hexagonal ISO 4035- M4 | | |
| 16 | 1 | Cale | Cu Sn 8 | |
| 17 | 1 | Axe | C 35 | |
| 18 | 1 | Poignet | PVC | |
| 19 | 4 | Vis tête cylindrique à six pans creux ISO 4762-M4×20 | | |
| 20 | 1 | Noix du chariot transversal | Cu Zn 10 | |

**4. Dessin d'ensemble (p.15)** — planche pleine page, imprimée **en rotation de 90°**.
Cartouche : **« Chariot Transversal "Micro-Fraiseuse" »**, **Echelle : 2:5**, symbole de projection
européenne (cône). Contenu de la planche :

- **Vue principale en coupe** (coupe longitudinale du chariot), avec le trièdre **x, y, z** en
  haut à gauche. Repères pointés : **1** (semelle), **2** (chariot transversal, légendé « Table »
  au-dessus du repère 2), **12**, **11**, **3**, **4**, **10**, **9**, **8**, **19**, **5**, **6**,
  **7**, **18**, **17**. Plans de coupe repérés **A-A**, **B-B**, et zone de détail **C**.
- **Coupe A - A** (en haut à droite) : un seul repère pointé, **16**.
- **Détail C à l'échelle 1:1** : repères **13**, **14**, **15** (cale + vis sans tête + écrou).
- **Coupe B - B à l'échelle 1:1** (en bas à droite) : repères **5**, **10**, **11**, **9**, **4**.
- **QR code étiqueté `PDF`** en bas à gauche de la planche.

Aucune cote chiffrée n'est portée sur cette planche : seules les échelles (2:5, 1:1) sont données.

###### I. Situation déclenchante (p.16)

Encadré officiel, verbatim :

> Le besoin étant exprimé dans le CdCF de la micro-fraiseuse.
> L'analyse fonctionnelle interne consiste à rechercher les fonctions techniques, les solutions
> constructives et les composants qui doivent satisfaire aux fonctions de service.
> **Comment procéder pour faire cette analyse ?**

###### II. Travail demandé (p.16–18)

**A. Chaines fonctionnelles (p.16)**

Consigne verbatim :

> Compléter l'architecture fonctionnelle de la micro-fraiseuse (chaine d'énergie, chaine
> d'information).

Diagramme à compléter (les `…………` sont les cases laissées vides par le manuel) :

- **Chaîne d'information** — trois blocs en série : **Acquérir** → **Traiter** → **Communiquer**.
  - Entrée de gauche : « Information provenant d'un programme G-code de l'utilisateur et de
    l'environnement ».
  - Sortie de droite : « Utilisateur ».
  - Retour bas : « Information provenant du fonctionnement de la micro-fraiseuse ».
  - Processeurs déjà donnés sous les blocs : Acquérir → « Interrupteurs / Boutons poussoirs /
    Capteurs… » ; Traiter → « Micro-processeur » ; Communiquer → « Ecran / Voyants… ».
- Liaison verticale entre les deux chaînes : « **Ordres à exécuter de la chaine d'information** ».
- **Chaîne d'énergie** — quatre blocs en série puis une case vide :
  **Alimenter/Stocker** → **Distribuer** → **Convertir** → **Transmettre** → `…………` (bloc final
  à nommer, celui de l'action), avec la sortie « **Pertes** » et deux libellés à compléter
  (`…………………..` au-dessus et `……………………..` en dessous du bloc final).
  - Entrée de gauche : « Source d'énergie ».
  - Natures d'énergie portées sur les liaisons : **EE\*** (Alimenter→Distribuer), **EE\***
    (Distribuer→Convertir), **EM\*\*** (Convertir→Transmettre), **EM\*\*** (Transmettre→bloc final).
  - Processeurs déjà donnés (avec photo) : Alimenter/Stocker → « Unité d'alimentation : Prise
    secteur » ; Distribuer → « Carte de puissance » ; Convertir → « Actionneurs / Moteurs X, Y, Z /
    Moteur broche » ; Transmettre → « Elément de transmission de puissance ».
- Légende imprimée : **(\*) : énergie électrique ; (\*\*) : énergie mécanique**

**B. Mise en œuvre de la micro-fraiseuse (p.17)**

Consignes de sécurité (imprimées en rouge, avec le pictogramme triangulaire ⚠) — verbatim :

> Respecter les règles de sécurité durant le déroulement de l'activité.
> Enclencher le bouton d'arrêt d'urgence. Utiliser les clés appropriées.
> Effectuer les manipulations avec des gants résistants aux coupures.

Questions :

1. « Citer dans l'ordre les étapes à entreprendre pour monter l'outil fraise à deux lèvres de
   diamètre **3mm**. » *(4 lignes pointillées de réponse — la source imprime « 3mm », sans espace)*
2. « Justifier la présence du **capteur de portière**. » *(2 lignes pointillées)*
3. « La machine et le fichier G-code étant préparés à l'avance par l'enseignant. Charger
   « G-code » et régler l'origine pièce et suivre les étapes de fabrication de la pièce. »

Ressource associée : photo de la **Pince porte-outil** (légendée, flèche rouge) et un **QR code
étiqueté `Gcode`** donnant le fichier G-code.

**C. Fonctions techniques associées aux fonctions de service (FAST) (p.17–18)**

*Question 1 (p.17)* — consigne verbatim :

> 1. Compléter le diagramme d'analyse fonctionnelle FAST partiel descriptif ci-dessous de la
>    fonction de service FS1.

Arbre imprimé (colonnes : **Fonction technique FT** | **Processeur**) :

| Fonction de service | Fonction technique FT | Processeur |
| --- | --- | --- |
| **FS1 : Usiner une pièce** | FT1 : Positionner et maintenir la pièce | *(à compléter)* |
| | FT2 : Positionner et maintenir l'outil | *(à compléter)* |
| | FT3 : Animer l'outil d'un mouvement de rotation autour de son axe Z | *(à compléter)* |
| | FT4 : Assurer les déplacements relatifs de l'outil et de la pièce. | *(2 cases à compléter)* puis **Directeur de commande DCN** *(déjà donné)* |

*Question 2 (p.18)* — consigne verbatim :

> 2. En se référant au dessin d'ensemble de la micro-fraiseuse, on demande de compléter le
>    diagramme F.A.S.T relatif à la fonction technique FT4 en indiquant les composants.

Colonne de droite intitulée **Composants** — toutes les cases sont vides (2 lignes pointillées
chacune, 3 lignes pour les cases de FT4271 et FT4272). Arbre imprimé :

- **FT4: Animer la pièce d'un mouvement de translation suivant (oy).**
  - **FT41 : Déplacer manuellement le chariot transversal suivant (oy)**
    - FT411 : Utiliser un moteur à double sorties d'arbre → *composant à trouver*
    - FT412 : Tourner l'arbre moteur manuellement → *composant à trouver*
  - **FT42 : Déplacer le chariot transversal automatiquement suivant (oy)**
    - FT421 : Gérer les ordres de commandes → *composant à trouver*
    - FT422 : Convertir les consignes numériques en signaux analogiques → *composant à trouver*
    - FT423 : Distribuer l'énergie électrique → *composant à trouver*
    - FT424 : Convertir l'énergie → *composant à trouver*
    - FT425 : Transmettre le mouvement de rotation de l'arbre moteur à la **vis (11)** → *composant à trouver*
    - FT426 : Transformer le mouvement de rotation en translation → *composant à trouver*
    - FT427 : Guider en translation
      - FT4271 : Prévoir un guidage prismatique → *composant à trouver*
      - FT4272 : Régler et rattraper le jeu. → *composant à trouver*

⚠️ **Contradiction interne de la source** : FT4 est libellée « Assurer les déplacements relatifs
de l'outil et de la pièce. » en p.17 et « Animer la pièce d'un mouvement de translation suivant
(oy). » en p.18. Signalée en § Incertitudes.

- **Données numériques de l'énoncé (activité 1)** : outil fraise à deux lèvres **Ø 3 mm** (p.17) ;
  échelles de la planche **2:5**, **1:1** (détail C), **1:1** (coupe B-B) (p.15) ; vis
  **ISO 4762-M4×12** (×5), **ISO 4762-M4×16** (×4), **ISO 4728-M4×16** (×10),
  **ISO 4762-M4×20** (×4), écrous **ISO 4035-M4** (×10) (p.14) ; matières **EN-GJL-200**, **C 60**,
  **C 35**, **Cu Zn 10**, **Cu Sn 8**, **PVC** (p.14).
- **Vocabulaire & terminologie officielle (activité 1)** : C F A O ; directeur de commande
  numérique (carte de commande) / DCN ; chariot longitudinal, chariot transversal, table, bâti,
  semelle, noix, vis de manœuvre, volant de manœuvre, accouplement, manchon, moteur broche,
  pince porte-outil, capteur de portière ; origine machine **Om**, origine pièce **Op** ; chaine
  d'énergie / chaine d'information ; Acquérir, Traiter, Communiquer ; Alimenter/Stocker,
  Distribuer, Convertir, Transmettre ; énergie électrique (EE), énergie mécanique (EM) ; pertes ;
  fonction de service **FS1**, fonctions techniques **FT**, processeur, composant ; diagramme
  **FAST / F.A.S.T** ; guidage prismatique, rattrapage de jeu.

---

##### Activité 2 — Imprimante 3D (p.19–30)

- **Système / support d'étude** : **Imprimante 3D** de type **FDM** (dépôt de filament fondu),
  volume utile 200×200×200 mm.
- **Compétences affichées** : aucune sur p.19–25 ; **CD 2.2** et **CD 3.8** sur p.26 à 30
  (+ **COMM** / **COOP** sur p.26).

###### Présentation du support d'activité (p.19–25)

**1. Mise en situation (p.19)** — texte verbatim :

> L'impression 3D FDM consiste à fondre un filament et à le déposer couche par couche à l'aide
> d'une buse d'impression. Entre chaque couche, le plateau d'impression descend afin de permettre
> l'extrusion de la couche suivante. Ce procédé de dépôt de couches fondues se répète jusqu'à ce
> que l'objet conçu soit entièrement réalisé par l'imprimante 3D.

**Figures p.19** : deux photographies de la même imprimante 3D (châssis rouge/noir, écran tactile
en façade, bobine de filament en fond de bac) — vue capot ouvert et vue capot fermé.

**Principe de fonctionnement (p.19)** — sous-titre imprimé en rouge, suivi de « (voir dessins
pages 21, 22 et 23) ». Texte verbatim :

> La tête d'impression, est dotée d'un moteur pas à pas (43 + 44), le galet cranté (46) entraine
> le filament (58) contre le galet presseur (59), par adhérence pour l'avancer ou le reculer, cela
> permet de gérer d'une manière précise la quantité de matière à utiliser. La cartouche chauffante
> (67) permet de fondre le filament, la thermistance (66) permet de contrôler la température. Le
> filament fondu est poussé à travers la buse (57) pour calibrer la section du filament à déposer.
> La matière extrudée est déposée en fines couches sur le plateau (8), qui peut être chauffé pour
> améliorer l'adhésion. Le ventilateur (63) et le dissipateur thermique (62) permettent de
> refroidir constamment la tête d'impression.

Suite du principe (p.20) — texte verbatim :

> Le moteur d'axe X(12), entraine un système poulies-courroie, la courroie(13) est fixée sur la
> tête d'impression assurant sa translation suivant X par rapport au bâti, son guidage en
> translation est assuré par des douilles à billes (50) montées sur la platine d'axe X(35) qui
> glisse sur deux colonnes rectifiées (21).
>
> La tête d'impression, se déplace selon Y par l'intermédiaire du moteur d'axe Y(17) qui entraine
> deux systèmes poulies-courroies, la courroie (18) liée à la platine assure sa translation
> suivant Y par rapport au bâti.
>
> Le moteur d'axe Z à arbre fileté (24+25) transmet le mouvement de rotation aux deux tiges
> filetées (27), par l'intermédiaire d'un système poulies-courroies. Les trois écrous T8 (28),
> assemblés sur le plateau(7) transforment cette rotation en translation suivant l'axe Z de ce
> dernier.

**2. Extrait du cahier des charges fonctionnel de l'imprimante 3D (p.20)** — tableau verbatim
(colonnes : `F. S`, `Expression`, `Critères d'appréciation`, `Niveaux- Flexibilités`) :

| F. S | Expression | Critères d'appréciation | Niveaux- Flexibilités |
| --- | --- | --- | --- |
| FP | Permettre l'impression d'une pièce à partir d'un modèle numérique | -Taille maximale <br> -Précision d'impression | 200x200x200mm ±5mm <br> 0.2 mm ±0.1mm |
| FC2 | Être compatible avec le fil d'impression | -Matière du filament <br> -Diamètre de filament | Matière plastique (PLA-ABS...) <br> Ø1.75mm ±0.05 mm |
| FC4 | S'alimenter en énergie électrique | -Tension du secteur <br> -Tension d'alimentation | U =220V AC ±20V <br> UE=24V DC ±2V |
| FC7 | Communiquer avec l'ordinateur | -Type de fichier <br> -Interface de connexion <br> -Stockage amovible | ISO (Gcode) <br> USB <br> Catre Micro-SD [sic] |
| FC8 | Être stable | -Poids <br> -Surface d'appui | 7Kg ±50g <br> 3 points au minimum |

*(Le CdCF imprimé ne comporte que FP, FC2, FC4, FC7 et FC8 — c'est un « extrait » ; FC1, FC3, FC5
et FC6 ne figurent pas.)*

**3. Dessins d'ensembles (p.21–23)** — trois planches pleines pages, imprimées **en rotation de
90°**, chacune avec son cartouche et un **QR code étiqueté `PDF`**.

*Planche p.21* — cartouche : **« Imprimante 3D »**, **Echelle : 1:6**, projection européenne.
Elle regroupe quatre représentations :
- **Vue d'ensemble en perspective** de la machine complète, repères pointés : **13, 8, 29, 21, 35,
  34, 10, 20, 36, 16, 6, 14, 7, 23, 22, 5, 9, 3, 30, 4, 27, 1, 11, 2, 12, 15, 18, 19, 17, 25, 26**,
  avec la mention **« (2),(3),(4),(5) et (9) en coupe locale »** et un repère de détail **A**.
- **« Assemblage de (12) avec (15) — Echelle:3:10 »** (vue éclatée) : repères **12, 32, 33, 19, 15**.
- **« DÉTAIL A — Echelle:2:5 »** : repères **31, 27, 28**.
- **Sous-ensemble d'axe Z en perspective** (trièdre X, Y, Z) : repères **30, 27, 25, 20, 24, 14, 26**.

*Planche p.22* — cartouche : **« Tête d'impression en vue éclatée »**, **Echelle : 1:2**. Contient :
- La **vue éclatée** de la tête d'impression, repères pointés : **48, 49, 47, 38, 37, 50, 35, 43,
  44, 40, 55, 46, 41, 54, 60, 59, 62, 68, 65, 64, 67, 66, 39, 56, 36, 58, 61, 45, 63, 53, 42, 57,
  52, 69, 51**.
- **« Ensemble monté — Echelle:1:2 »** (perspective de la tête assemblée).
- **« Système d'entraînement du fil seul — Echelle:3:10 »** (perspective du seul extrudeur).

*Planche p.23* — cartouche : **« Tête d'impression »**, **Echelle : 5:6**. Contient :
- une **vue de côté** (celle qui porte le plan de coupe **A-A**, flèches « A » en haut et en
  bas) — repères **43, 47, 48, 49, 37, 50, 35, 69, 66, 67** ;
- la **coupe A-A** (au centre) : repères **54, 45, 62, 41, 40, 38, 65** ; elle porte aussi les
  repères de zones **B** et **C** ;
- une **seconde vue de côté** (face au ventilateur radial) : repères **36, 56, 53, 55, 39, 63,
  52, 51, 42** ;
- **« Détail C — Echelle:5:3 »** : repères **68, 64, 57** (tube guide intérieur + bloc chauffant
  + buse) ;
- **« Détail B — Echelle:5:3 »** : repères **59, 58, 46, 60, 44** (galet presseur / filament /
  galet cranté).
*(Aucune des trois vues principales n'est titrée sur la planche, hormis « A-A » pour la coupe.)*

**4. Nomenclature (p.24–25)** — 69 repères, verbatim :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Ecran tactile | | |
| 2 | 1 | Cache châssis avant | | |
| 3 | 1 | Cache châssis latéral | | |
| 4 | 1 | Châssis avant | | |
| 5 | 1 | Châssis latéral | | |
| 6 | 1 | Plateau supérieur fixe | | |
| 7 | 1 | Plateau mobile | | |
| 8 | 1 | Plateau porte-pièce | | |
| 9 | 1 | Plateau inférieur fixe | | |
| 10 | 1 | Tête d'impression | | |
| 11 | 1 | Bobine filament | PLA | |
| 12 | 1 | Moteur d'axe X (SL42STH34-1504A) | | |
| 13 | 1 | Courroie crantée ouverte d'axe X | | GT2 |
| 14 | 4 | Poulie folle lisse ; Øarbre=3mm | | |
| 15 | 1 | Platine mobile d'axe Y | ABS | |
| 16 | 1 | Platine guide d'axe Y | ABS | |
| 17 | 1 | Moteur d'axe Y (SL42STH34-1504A) | | |
| 18 | 1 | Courroie crantée ouverte d'axe Y | | GT2 |
| 19 | 2 | Poulie dentée Z=20 ; Øarbre=5mm | | GT2 |
| 20 | 5 | Poulie dentée Z=20 ; Øarbre=8mm | | GT2 |
| 21 | 2 | Colonne rectifiée de guidage d'axe X | | |
| 22 | 1 | Courroie crantée fermée d'axe Y | | GT2 |
| 23 | 2 | Colonne rectifiée de guidage d'axe Y | | |
| 24 | 1 | Stator moteur d'axe Z (SL42STH34-1504A) | | |
| 25 | 1 | Arbre moteur fileté d'axe Z | | T8 |
| 26 | `26-interruptions-microcontroleur` | Microcontrôleurs — Les interruptions : interruption, routine d'interruption, registre INTCON (GIE, INTE, INTF, RBIE, RBIF), sources INT/RB0 et RB4 à RB7, structure d'un programme MikroC avec interruption | `228461` · p.12–23 |
| 27 | `27-timer0-temporisation` | Microcontrôleurs — Le Timer0 en temporisateur : TIMER0, registre OPTION_REG, prédiviseur, durée d'un cycle de comptage, indicateur T0IF, temporisations longues par itérations | `228461` · p.24–33 |
| 28 | `28-convertisseur-analogique-numerique` | Microcontrôleurs — Le convertisseur analogique-numérique : C.A.N. 10 bits du PIC, N = 1023·V/5, registres ADRESH/ADRESL et ADCON1, lecture ADC, affichage LCD | `228461` · p.34–43 |
| 29 | `29-additionneur-soustracteur-comparateur` | Logique combinatoire — Additionner, soustraire, comparer : additionneurs 74283 et 4560, soustraction en complément à 2, comparateur 7485, mises en cascade, solutions MikroC | `228461` · p.50–65, 74–75 |
| 30 | `30-multiplexeur-demultiplexeur-ual` | Logique combinatoire — Multiplexeur, démultiplexeur et U.A.L. : multiplexeur 74151, démultiplexeur 74138, unité arithmétique et logique 74381, U.A.L. à microcontrôleur | `228461` · p.65–73, 75–77 |
| 31 | `31-compteurs-integres-synchrones` | Logique séquentielle — Les compteurs intégrés : compteurs/décompteurs 4510, 4516, 74192, 74193, 74160, 74163, cycle complet et incomplet, recyclage, cascade | `228461` · p.82–94, 102–103 |
| 32 | `32-compteurs-programmes-timer0` | Logique séquentielle — Compter avec le microcontrôleur : TIMER0 en mode compteur, modulo, pré-division, décompteur par interruption RB0, afficheurs multiplexés | `228461` · p.95–101 |
| 33 | `33-grafcet-synchronise` | Logique séquentielle — Le GRAFCET synchronisé : GRAFCET de coordination et GRAFCET de tâche, dialogue appel-exécution-réponse-initialisation, sécurité, conduite, forçage, hiérarchie, traduction en MikroC | `228461` · p.104–121 |
| 34 | `34-ali-regime-lineaire` | Amplificateurs linéaires intégrés — L'A.L.I. en régime linéaire : amplificateur linéaire intégré, réaction négative, montages inverseur, non inverseur, sommateurs, différentiel, suiveur, courant-tension | `228461` · p.126–141, 152–153 |
| 35 | `35-ali-comparateurs-astable` | Amplificateurs linéaires intégrés — L'A.L.I. en comparateur et l'astable : régime saturé, comparateurs à simple seuil et à double seuils, multivibrateur astable, comparateurs intégrés du PIC (CMCON) | `228461` · p.142–151, 154–155 |
| 36 | `36-reseau-triphase` | Systèmes triphasés et moteur asynchrone — Le réseau triphasé : tensions simples et composées, relation entre U et V, déphasages, représentation de Fresnel, système équilibré | `228461` · p.160–166 |
| 37 | `37-moteur-asynchrone-constitution-couplage` | Systèmes triphasés et moteur asynchrone — Le moteur asynchrone : vitesse et couplage : constitution, champ tournant, vitesse de synchronisme, glissement, plaque signalétique, couplages étoile et triangle | `228461` · p.168–172, 198–199 |
| 38 | `38-moteur-asynchrone-puissances` | Systèmes triphasés et moteur asynchrone — Le moteur asynchrone : puissances et caractéristiques : bilan des puissances, pertes, essais à vide et en charge, mesure aux wattmètres, caractéristiques, point de fonctionnement | `228461` · p.173–185, 189–190, 199–200 |
| 39 | `39-moteur-asynchrone-demarrage-protection` | Systèmes triphasés et moteur asynchrone — Le moteur asynchrone : démarrer et protéger : démarrage direct à un et deux sens, démarrage étoile-triangle, circuits de puissance et de commande, choix des appareils | `228461` · p.186–197, 201–202 |
| 40 | `40-moteur-courant-continu` | Moteur à courant continu — Le moteur à courant continu : constitution, f.c.é.m., schéma équivalent de l'induit, bilan de puissances, couples, rendement, caractéristiques, point de fonctionnement | `228461` · p.206–226, 234–235 |
| 41 | `41-hacheur-serie-variation-vitesse` | Moteur à courant continu — Le hacheur série et la variation de vitesse : hacheur série, rapport cyclique, valeur moyenne, diode de roue libre, bobine de lissage, variateur à A.L.I., commande MLI par microcontrôleur | `228461` · p.226–233, 235 |
| 26 | 1 | Courroie crantée fermée d'axe Z | | GT2 |
| 27 | 2 | Tige filetée d'entraînement | | T8 |
| 28 | 3 | Écrou T8 | | |
| 29 | 1 | Arbre lisse | | |
| 30 | 2 | Colonne de guidage d'axe Z | | Rectifiée |
| 31 | 2 | Douille à billes à bride | | LMF8LUU |
| 32 | 3 | Capteur fin de course | | |
| 33 | 2 | Douille à billes | | LM8LUU |
| 34 | 1 | Pièce à imprimer | PLA | |
| 35 | 1 | Platine mobile d'axe X | ABS | |
| 36 | 1 | Tube guide extérieur | PTFE | |
| 37 | 1 | Insert  M3x4 | CuZn10 | |
| 38 | 1 | Support de montage | S 235 | |
| 39 | 1 | Levier presseur | ABS | |
| 40 | 1 | Corps d'extrudeuse | ABS | |
| 41 | 1 | Ressort cylindrique de compression | 55 Cr 3 | |
| 42 | 2 | Vis sans tête à six pans creux M3x3 ISO 4026 | | |
| 43 | 1 | Stator moteur (SL42STH40-1504A) | | |
| 44 | 1 | Rotor moteur | | |
| 45 | 2 | Vis sans tête à six pans creux M4x4 ISO 4026 | | |
| 46 | 1 | Galet cranté d'entrainement | | |
| 47 | 1 | Capot | ABS | |
| 48 | 1 | Vis à tête cylindrique bombée à six pans creux M3x10 ISO 7380 | | |
| 49 | 1 | Vis à tête cylindrique bombée à six pans creux M3x8 ISO 7380 | | |
| 50 | 2 | Douille à billes | | LM8LUU |
| 51 | 2 | Vis à tête cylindrique bombée à empreinte cruciforme M2x16 ISO 7045 | | |
| 52 | 2 | Vis à tête cylindrique bombée à empreinte cruciforme M2x8 ISO 7045 | | |
| 53 | 3 | Vis à tête cylindrique à six pans creux M3x20 ISO 4762 | | |
| 54 | 1 | Coussinet cylindrique de centrage | CuSn8Pb | |
| 55 | 1 | Vis à tête fraisée à six pans creux M3x10 ISO 10642 | | |
| 56 | 1 | Raccord pneumatique PC4-M6 | | |
| 57 | 1 | Buse Ø 0.4mm | CuZn15 | |
| 58 | 1 | Filament | PLA | |
| 59 | 1 | Galet presseur | | |
| 60 | 1 | Roulement BC | | |
| 61 | 1 | Palier porte galet | ABS | |
| 62 | 1 | Dissipateur thermique | EN AW-1050 | |
| 63 | 1 | Ventilateur brushless BEF0412MS | | |
| 64 | 1 | Bloc chauffant | EN AW-1050 | |
| 65 | 1 | Tube d'alimentation | X5 Cr Ni 18-10 | |
| 66 | 1 | Thermistance | | NTC 100K |
| 67 | 1 | Cartouche chauffante | | 24V-40W |
| 68 | 1 | Tube guide intérieur | PTFE | |
| 69 | 1 | Tuyère | ABS | |

###### I. Situation déclenchante (p.26)

Encadré officiel, verbatim :

> Le besoin étant exprimé dans le CdCF de l'imprimante 3D.
> L'analyse fonctionnelle interne consiste à rechercher les fonctions techniques, les solutions
> constructives et les composants qui doivent satisfaire une fonction de service.
> **Comment procéder pour faire cette analyse ?**

###### II. Travail demandé (p.26–30)

Consignes de sécurité en tête du travail demandé (p.26, avec pictogramme ⚠) — verbatim :

> - Ne jamais toucher à l'intérieur de l'imprimante 3D pendant le fonctionnement.
> - A l'arrêt de la machine, vérifier le refroidissement total de l'ensemble avant la manipulation.
> - Déconnecter le bloc d'alimentation du secteur en cas d'urgence.
> - Placer l'imprimante 3D dans un endroit propre et bien aéré.
> - Toutes les manipulations seront faites en présence de l'enseignant.

**A. Mise en œuvre de l'imprimante 3D — Préparation de la machine (p.26)**

1. « Justifier l'utilisation des pièces **(36)** et **(56)** » *(1 ligne pointillée)*
   — c'est-à-dire le **tube guide extérieur PTFE** et le **raccord pneumatique PC4-M6**.
2. « Mettre la machine sous tension, sur l'écran tactile, toucher : » *(suivi de trois captures
   d'écran annotées d'un doigt : menu **System / Tool / Print** → sous-menu **Manual / Preheat /
   Filament / Level / Fan / Stop / Z offset / Back** → pavé de déplacement **X, Y, Z, E**, avec une
   barre de choix du pas dont seuls les boutons **0.01mm** et **10mm** sont lisibles — les deux
   boutons intermédiaires sont masqués par la main du doigt : `[?]` et `[?]`)*. Puis :

   > Après l'observation des mouvements, compléter le tableau suivant en cochant la case
   > appropriée :

   Tableau à compléter (toutes cases vides) :

   | | Déplacements : X | Déplacements : Y | Déplacements : Z |
   | --- | --- | --- | --- |
   | Tête d'impression | | | |
   | Plateau mobile | | | |

3. « Pour vérifier l'écoulement correct de la matière fondue, toucher : » *(captures d'écran :
   menu **Manual / Preheat / Filament / Level / Fan / Stop / Z offset / Back**, puis la commande
   d'extrusion **E1** avec les affichages de température **23/200** puis **200/200**)*.

**Impression de la pièce (p.27)** — texte verbatim :

> La machine et le fichier G-code étant préparés à l'avance par l'enseignant.
> Toucher [pictogramme **Print**] et charger le fichier permettant d'obtenir un support de
> rangement des clés.
> Ficher G-CODE : [QR code étiqueté **ZIP**]
> Suivre les étapes de fabrication de la pièce.

*(La pièce à fabriquer est un support de rangement de clés ; une photo de jeu de clés mâles et
d'un tournevis illustre la page. « Ficher G-CODE » est imprimé ainsi [sic] pour « Fichier ».)*

**B. Chaines fonctionnelles (p.27)**

Consigne verbatim :

> Compléter l'architecture fonctionnelle de l'imprimante 3D (chaine d'énergie, chaine
> d'information).

Diagramme à compléter :

- **Chaîne d'information** : **Acquérir** → **Traiter** → **Communiquer**, sortie « Afficheur ».
  Entrées de gauche : « **Programme GCODE** » (en rouge). Processeurs déjà donnés : Acquérir →
  « Capteurs » (photo d'un micro-interrupteur) ; Traiter → « Carte électronique » ; Communiquer →
  « Fils de liaison ». Liaison vers le bas étiquetée « **Ordres** ».
- **Chaîne d'énergie** : **Alimenter** → **Distribuer** → **Convertir** → **Transmettre** →
  bloc final `………` (5 lignes vides à remplir), avec **deux** sorties de pertes imprimées en
  rouge — « **Pertes** » en regard de l'entrée EM\*\* et « **Perte** » en regard de l'entrée
  E<sub>Th</sub>\*\*\* — et deux libellés `………………` à compléter (au-dessus et au-dessous du bloc
  final). Entrée de gauche : « **E.E\*** ».
  Natures d'énergie sur les liaisons : **EE\***, **EE\***, **EM\*\***, **EM\*\***.
  Processeurs déjà donnés (avec photos) : Alimenter → « Bloc d'alimentation » ; Distribuer →
  « Contrôleur moteur pas à pas » ; Convertir → « Moteur pas à pas » ; Transmettre → « Eléments de
  transmission ».
- **Deuxième branche de conversion** (dérivée de Distribuer) : un second bloc **Convertir**,
  alimenté en **EE\*** et sortant en **E<sub>Th</sub>\*\*\***, dont le processeur donné est la
  « Résistance chauffante ».
- Légende imprimée : **(\*) : Énergie électrique ; (\*\*) : Énergie mécanique ;
  (\*\*\*) : Énergie thermique**

**C. Fonctions techniques associées aux fonctions de service (FAST) (p.28–30)**

*Question 1 (p.28)* — consigne verbatim :

> 1. Inscrire les solutions constructives associées aux fonctions techniques qui contribuent à la
>    satisfaction de la fonction principale FP : « Permettre l'impression d'une pièce à partir d'un
>    modèle numérique ».

Colonne de droite : **Solutions associées aux fonctions techniques** (toutes vides). Arbre imprimé :

- **FP1 : Permettre l'impression d'une pièce à partir d'un modèle numérique**
  - **FT1 : Recevoir et transmettre l'information** → *solution à trouver*
  - **FT2 : Déposer la matière sur le plateau porte-pièce (8)**
    - FT21 : Alimenter en fil d'impression → *solution à trouver*
    - FT22 : Chauffer la matière → *solution à trouver*
    - FT23 : Calibrer la matière fondue → *solution à trouver*
  - **FT3 : Déplacer la tête d'impression**
    - FT31 : Déplacer la tête d'impression suivant l'axe X → *solution à trouver*
    - FT32 : Déplacer la tête d'impression suivant l'axe Y → *solution à trouver*
  - **FT4 : Déplacer le plateau (7) suivant l'axe Z** *(pas de case solution sur cette ligne)*

*Question 2 (p.29)* — consigne verbatim :

> 2. En se référant au dossier technique, compléter le diagramme F.A.S.T relatif à la fonction
>    technique FT21 : « Alimenter en fil d'impression » en indiquant les noms de composants.

Colonne **Composants** (vide). Arbre :

- **FT21 : Alimenter en fil d'impression**
  - FT211 : Convertir l'énergie électrique en énergie mécanique de rotation → *composant à trouver*
  - FT212 : Guider le fil d'impression → *composant à trouver*
  - FT213 : Transformer le mouvement de rotation en mouvement de translation du **filament (58)** → *composant à trouver*

*Question 3 (p.29)* — consigne verbatim :

> 3. En se référant au dossier technique, compléter le diagramme F.A.S.T relatif à la fonction
>    technique FT31 : « déplacer la tête d'impression suivant l'axe X» en indiquant les noms de
>    composants.

Colonne **Composants** (vide). Arbre :

- **FT31 : Déplacer la tête d'impression suivant l'axe X**
  - FT311 : Convertir l'énergie électrique en énergie mécanique de rotation → *composant à trouver*
  - FT312 : Transformer le mouvement de rotation en mouvement de translation de la tête d'impression → *composant à trouver*
  - FT313 : Guider la tête d'impression en translation → *composant à trouver*

*Question 4 (p.30)* — consigne verbatim :

> 4. En se référant au dossier technique, compléter le diagramme F.A.S.T relatif à la fonction
>    technique FT4 : « déplacer le plateau (7) suivant l'axe Z» en indiquant les noms de
>    composants.

Colonne **Composants** (vide, 2 lignes pointillées par case). Arbre :

- **FT4 : Déplacer le plateau (7) suivant l'axe Z**
  - FT41 : Convertir l'énergie électrique en énergie mécanique de rotation → *composant à trouver*
  - FT42 : Transmettre le mouvement de rotation de l'**arbre moteur (25)** aux deux **tiges filetées d'entraînement (27)** → *composant à trouver*
  - FT43 : Transformer le mouvement de rotation en mouvement de translation du **plateau (7)** → *composant à trouver*
  - FT44 : Guider en translation le **plateau (7)** → *composant à trouver*

- **Données numériques de l'énoncé (activité 2)** : taille maximale imprimable
  **200×200×200 mm ±5 mm** ; précision d'impression **0.2 mm ±0.1 mm** ; filament **Ø 1.75 mm
  ±0.05 mm**, matière plastique (PLA-ABS...) ; tension secteur **U = 220 V AC ±20 V** ; tension
  d'alimentation **UE = 24 V DC ±2 V** ; poids **7 Kg ±50 g** ; **3 points d'appui au minimum**
  (p.20). Buse **Ø 0.4 mm** ; poulies folles **Øarbre = 3 mm** ; poulies dentées **Z = 20** avec
  **Øarbre = 5 mm** et **Øarbre = 8 mm** ; courroies **GT2** ; tiges filetées et arbre moteur
  **T8** ; **3 écrous T8** ; **2 colonnes rectifiées** de guidage X et **2** de guidage Y ;
  **2 colonnes de guidage d'axe Z** ; douilles **LM8LUU** et **LMF8LUU** ; thermistance
  **NTC 100K** ; cartouche chauffante **24 V-40 W** ; ventilateur **BEF0412MS** ; moteurs
  **SL42STH34-1504A** (X, Y, Z) et **SL42STH40-1504A** (extrudeur) ; **3 capteurs fin de course**
  (p.24-25). Températures affichées à l'écran : **23/200** puis **200/200** ; pas de déplacement
  **0.01mm** et **10mm** (les deux pas intermédiaires sont masqués sur la photo, `[?]`) (p.26).
  Échelles des planches : **1:6**, **3:10** et **2:5** (p.21) ; **1:2** et **3:10** (p.22) ; **5:6** et **5:3**
  (p.23).
- **Vocabulaire & terminologie officielle (activité 2)** : impression 3D **FDM** ; buse
  d'impression, plateau d'impression, extrusion, couches fondues ; tête d'impression, galet cranté
  d'entraînement, galet presseur, cartouche chauffante, thermistance, dissipateur thermique,
  ventilateur brushless, bloc chauffant, tuyère, tube guide intérieur / extérieur, raccord
  pneumatique, coussinet cylindrique de centrage, palier porte galet ; système poulies-courroie,
  courroie crantée ouverte / fermée, poulie dentée, poulie folle lisse, douille à billes (à bride),
  colonne rectifiée, tige filetée d'entraînement, écrou T8, platine mobile / platine guide,
  capteur fin de course ; cahier des charges fonctionnel (**CdCF**), fonction principale **FP**,
  fonctions contraintes **FC2, FC4, FC7, FC8**, critères d'appréciation, niveaux-flexibilités ;
  Gcode / G-code ; solutions constructives ; **F.A.S.T**.

---

##### Activité 3 — Micro-tour (p.31–38)

- **Système / support d'étude** : **Micro-tour** à commande numérique (tour CNC de table).
- **Compétences affichées** : aucune sur p.31–34 ; **CD 2.2** et **CD 3.8** sur p.35 à 38
  (+ **COMM** / **COOP** sur p.35).

###### Présentation du support d'activité (p.31–34)

**1. Mise en situation (p.31)** — texte verbatim :

> Le Micro-tour (représenté ci-dessous) est une machine-outil à commande numérique. Elle est
> commandée par ordinateur muni d'un logiciel qui assure la lecture et le traitement du G-code
> (le langage qui décrit les opérations à effectuer).
> Actuellement, on peut utiliser un logiciel ayant des fonctions optimisées qui rendent rapide et
> facile la génération de programmes nécessaires à un usinage.

**Figure p.31** : photographie du micro-tour (bâti noir, capot rouge, carter de protection
transparent) accompagnée de l'ordinateur (écran affichant le logiciel de CN, unité centrale,
clavier, souris).

**2. Description de la machine (voir machine et dessin d'ensemble) (p.31–32)** — texte verbatim :

> Les vis d'entraînement du traînard et du chariot transversal sont commandées par des moteurs
> pas à pas.
>
> La commande manuelle des chariots est accessible au moyen de volants.
>
> La broche est entraînée par un moteur à courant continu et un système de transmission par
> poulies courroie.
>
> La machine et sa commande sont constituées essentiellement par:
> - Un ordinateur (unité centrale et ses périphériques)
> - Un logiciel de F.A.O servant à créer le fichier d'usinage.
> - Des actionneurs (moteurs), des capteurs et des organes de sécurité (carter et bouton d'arrêt
>   d'urgence).
>
> La pièce à usiner est placée dans le mandrin et serrée par l'intermédiaire des mors. Un moteur
> permet la mise en rotation du mandrin fixé sur la broche. L'outil coupant, est positionné et
> serré à l'aide des vis (41) dans un porte-outil (5). Le porte-outil (5) est mis en place sur un
> chariot porte-outil (7). Le chariot transversal d'axe X et longitudinal d'axe Z assurent les
> mouvements de l'outil par des moteurs d'avance (38).
>
> La poupée mobile permet de réaliser des opérations de pointage, centrage, perçage et alésage en
> bout de pièce.
>
> Pratiquement, on distingue :
> - L'origine machine **Om**. C'est la position de la machine en butée.
> - L'origine pièce **Op**, est définie par l'opérateur.

**Figure p.32** : photographie du micro-tour, capot de sécurité relevé, avec 9 légendes fléchées
portant les repères de nomenclature : **Chariot porte outil (7)**, **Capot de sécurité**,
**Mandrin porte pièce (8)**, **Poupée mobile (1)**, **Bouton d'arrêt d'urgence**, **Moteur
d'entraînement du Traînard (38)**, **Vis mère (26)**, **Banc (22)**, **Moteur d'entraînement du
chariot porte outil**.

**3. Dessin d'ensemble (p.33)** — planche pleine page. Cartouche : **« MICRO TOUR »**,
**Echelle : 1:5**, projection européenne, **QR code étiqueté `PDF`**. Contenu :
- **Vue principale en coupe longitudinale** (trièdre Y en haut, Z à droite) : repères pointés
  **14, 13, 12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 37, 15, 16, 17, 38, 39, 18, 19, 20, 21, 22, 23,
  24, 25, 26, 40** ; plans de coupe **A-A**, **B-B**, **C-C** ; zones de détail **D** et **E**.
- **Coupe B-B (Echelle:2:5)** : repères **21, 51, 50, 49, 22, 48**, avec la mention **« Vue suivant
  F »** et le repère de sens **F**.
- **Coupe C-C** (sous-ensemble chariot transversal / traînard, axe **X**) : repères **41, 32, 33,
  34, 35, 36, 27, 28, 29, 30, 31**, plan de coupe **A-A** repris.
- **détail D (Echelle :1:2)** : repère **42**.
- **détail E (Echelle :4:5)** : repère **43**, axe **Z**.
- **Détail du palier de vis mère** (en bas à gauche) : repères **47, 26, 44, 45, 46**, axe **Z**.

**Figure p.34** (en haut de page) : **« Sous-ensemble support pièce (Echelle : 1:2) »** — coupe du
mandrin et de la broche, repères **53, 9, 52, 11, 8** et la légende **« Pièce »**.

**4. Nomenclature (p.34)** — 53 repères, imprimée en deux colonnes (Rep. | Nbr. | Désignation),
sans colonnes Matière / Observation. Verbatim :

| Rep. | Nbr. | Désignation |
| --- | --- | --- |
| 1 | 1 | Poupée mobile |
| 2 | 1 | Tambour gradué |
| 3 | 1 | Palier |
| 4 | 1 | Vis d'entraînement chariot porte-outil |
| 5 | 1 | Tourelle porte-outil |
| 6 | 1 | Poignée de blocage |
| 7 | 1 | Chariot porte-outil |
| 8 | 1 | Mandrin |
| 9 | 1 | Couvercle |
| 10 | 2 | Roulement à rouleaux coniques |
| 11 | 1 | Broche |
| 12 | 6 | Vis à tête cylindrique à six pans creux |
| 13 | 1 | Poulie réceptrice |
| 14 | 1 | Flasque |
| 15 | 1 | Clavette parallèle |
| 16 | 1 | Encodeur |
| 17 | 2 | Écrou à encoches KM-M38 |
| 18 | 1 | Cage |
| 19 | 1 | Courroie crantée |
| 20 | 1 | Poulie motrice |
| 21 | 1 | Moteur électrique |
| 22 | 1 | Banc |
| 23 | 1 | Contre glissière |
| 24 | 1 | Axe de centrage |
| 25 | 1 | Écrou de la vis mère |
| 26 | 1 | Vis mère du traînard |
| 27 | 1 | Outil |
| 28 | 1 | Écrou de guidage chariot transversal |
| 29 | 1 | Chariot transversal |
| 30 | 1 | Vis de manœuvre chariot transversal |
| 31 | 1 | Traînard |
| 32 | 1 | Cale |
| 33 | 1 | Indicateur de position |
| 34 | 1 | Palier |
| 35 | 2 | Butée à billes |
| 36 | 1 | Tablier de chariot |
| 37 | 2 | Accouplement |
| 38 | 2 | Moteur pas à pas |
| 39 | 2 | Vis HC M6x8 |
| 40 | 2 | Volant |
| 41 | 6 | Vis CHC M6x25 à téton long |
| 42 | 2 | Vis CHC M6 x 20 |
| 43 | 1 | Roulement |
| 44 | 2 | Butée à billes |
| 45 | 1 | Palier vis mère |
| 46 | 2 | Écrou à encoches  KM-M10 |
| 47 | 2 | Vis CHC M5 x 16 |
| 48 | 2 | Rondelle |
| 49 | 2 | Vis HC M6 x 25 |
| 50 | 2 | Rondelle Grower |
| 51 | 2 | Écrou H |
| 52 | 3 | Goujon M8 x 28 |
| 53 | 3 | Rondelle Grower |

###### I. Situation déclenchante (p.35)

Encadré officiel, verbatim :

> Le besoin étant exprimé dans le CdCF du micro-tour.
> L'analyse fonctionnelle interne consiste à rechercher les fonctions techniques, les solutions
> constructives et les composants qui doivent satisfaire chaque fonction de service.
> **Comment procéder pour faire cette analyse ?**

###### II. Travail demandé (p.35–38)

**A. Chaines fonctionnelles (p.35)**

Consigne verbatim :

> Compléter l'architecture fonctionnelle du micro-tour (chaine d'énergie, chaine d'information).

Diagramme à compléter :

- **Chaîne d'information** : **Acquérir** → **Traiter** → **Communiquer**, sortie « Utilisateur ».
  Entrée de gauche : « Information provenant d'un programme G-CODE, de l'utilisateur et de
  l'environnement ». Retour bas : « Information provenant du fonctionnement du micro-tour ».
  Processeurs déjà donnés : Acquérir → « Interrupteurs / Boutons poussoirs » ; Traiter →
  « Microcontrôleur » ; Communiquer → « Ecran ».
- Liaison verticale : « **Ordres à exécuter de la chaine d'information** ».
- **Chaîne d'énergie** : **Alimenter/Stocker** → **Distribuer** → **Convertir** → **Transmettre** →
  bloc final `…………` (4 lignes vides), sortie « **Pertes** », deux libellés `…………………`
  à compléter. Entrée de gauche : « Source d'énergie ». Natures d'énergie : **EE\***, **EE\***,
  **EM\*\***, **EM\*\***. Processeurs déjà donnés (photos) : Alimenter/Stocker → « Unité
  d'alimentation : » ; Distribuer → « Carte de puissance » ; Convertir → « Moteurs pas à pas X, Z »
  **et** « Moteur électrique » ; Transmettre → « Eléments de transmission ».
- Légende imprimée : **(\*) : énergie électrique ; (\*\*) : énergie mécanique**

**B. Mise en œuvre du micro-tour (p.36)**

Consignes de sécurité (en rouge, pictogramme ⚠) — verbatim :

> - Respecter les règles de sécurité durant le déroulement de l'activité.
> - Enclencher le bouton d'arrêt d'urgence. Utiliser les clés appropriées.
> - Effectuer les manipulations avec des gants résistants aux coupures.
> - Ranger immédiatement les outils non utilisés.

Questions :

1. « Citer dans l'ordre les étapes à entreprendre pour monter l'outil dans la tourelle porte
   outils. » *(3 lignes pointillées)*
2. « Comment entreprendre pour monter une pièce de grand diamètre dans le mandrin ? »
   *(3 lignes pointillées)*
3. « La machine et le fichier G-code étant préparés à l'avance par l'enseignant. Charger
   « G-code », régler l'origine pièce et observer les étapes de fabrication de la pièce. »
   *(QR code étiqueté `Gcode`)*

**C. Fonctions techniques associées aux fonctions de service (FAST) (p.36–38)**

Phrase de cadrage (p.36) : « En se référant au micro-tour et à son dessin d'ensemble. »

*Question 1 (p.36)* — consigne verbatim :

> 1. Compléter, le diagramme d'analyse fonctionnelle FAST descriptif, partiel ci-dessous du
>    micro-tour, en indiquant les solutions associées aux fonctions techniques correspondantes à
>    la fonction principale FP1.

Arbre imprimé (colonne de solutions non intitulée, cases vides à 2 lignes) :

- **FP1 : Permettre à l'utilisateur de réaliser des pièces à partir de brut**
  - FT1 : Fixer la pièce → *solution à trouver*
  - FT2 : Fixer l'outil → *solution à trouver*
  - FT3 : Alimenter la machine → *solution à trouver*
  - FT4 : Commander la machine → *solution à trouver*
  - FT5 : Déplacer l'outil selon l'axe X et l'axe Z → *(pas de case en regard)*
  - FT6 : Animer la pièce d'un mouvement de rotation → *(pas de case en regard)*
  - FT7 : Sécuriser la machine → *solution à trouver*

*Question 2 (p.37)* — consigne verbatim :

> 2. Compléter le diagramme F.A.S.T relatif à la fonction technique : FT5 : « Déplacer l'outil
>    selon l'axe X et l'axe Z »

Colonne **Solutions associées aux fonctions techniques** (cases vides). Arbre :

- **FT5 : Déplacer l'outil selon l'axe X et l'axe Z**
  - **FT51 : Déplacer le traînard (31) suivant l'axe Z** → *solution à trouver*
    - FT511 : Convertir l'énergie → *solution à trouver*
    - FT512 : Transformer la rotation de l'**arbre moteur (38)** en translation du **traînard (31)**
      suivant l'axe Z *(pas de case solution)*
      - **FT5121:....................................** *(intitulé lui-même à compléter par l'élève)*
    - FT513 : Assurer le guidage en translation du **traînard (31)** suivant l'axe Z →
      *solution à trouver*
  - **FT52 : Déplacer le chariot porte outil (7) suivant l'axe X** *(pas de case solution, pas de
    sous-arbre)*

*Question 3 (p.37)* — consigne verbatim :

> 3. Compléter le diagramme FAST relatif à la fonction technique FT5121

Colonne **Solutions technologiques** (cases vides). Arbre :

- **FT5121 : Interposer une liaison hélicoïdale**
  - **FT51211 : Assurer la rotation de la vis (26)**
    - FT512111 : Lier la vis à l'arbre moteur → *solution à trouver*
    - FT512112 : Guider la vis en rotation → *solution à trouver*
  - **FT51212 : Assurer la translation de l'écrou (25)**
    - FT512121 : Lier l'écrou au **traînard (31)** → *solution à trouver*

*Question 4 (p.38)* — consigne verbatim :

> 4. Compléter le schéma cinématique en précisant l'emplacement de chaque fonction technique
>    figurant dans les F.A.S.T. qui précèdent.

**Schéma cinématique à compléter (p.38)** : schéma cinématique plan de la chaîne
moteur → vis mère → traînard. Éléments donnés : la légende **Traînard** (flèche vers la liaison
supérieure), la légende **Moteur (38)** (boîtier à droite), le repère **FT₅₁₃** (flèche vers la
liaison basse) et le symbole de bâti (hachures) sous l'ensemble. Cinq liaisons de la chaîne sont
entourées de bulles en pointillés. **Quatre** d'entre elles attendent une étiquette `………` vide et
fléchée : la liaison haute du traînard (étiquette en haut à gauche), la **liaison hélicoïdale**
(étiquette sur la gauche, sous « Traînard »), le palier intermédiaire posé sur le bâti et
l'accouplement moteur (étiquettes en haut). La cinquième, la liaison glissière basse, est déjà
repérée **FT₅₁₃**. La liaison hélicoïdale (symbole en trait bleu ondulé) et l'axe de la vis
sont tracés ; la liaison glissière du traînard est en trait rouge.

*Question 5 (p.38)* — consigne verbatim :

> 5. Compléter le diagramme F.A.S.T relatif à la fonction technique FT6 : « Animer la pièce d'un
>    mouvement de rotation » en indiquant les noms de composants.

Colonne **Processeurs** (cases vides). Arbre :

- **FT6 : Animer la pièce d'un mouvement de rotation**
  - FT61 : Convertir l'énergie électrique en énergie mécanique → *processeur à trouver*
  - FT62 : Adapter l'énergie mécanique en rotation à la **broche (11)** → *deux cases processeur à
    trouver*
  - FT63 : Lier la **poulie réceptrice (13)** à la **broche (11)** → *processeur à trouver*
  - FT64 : Assurer Le guidage en rotation de la **broche (11)** → *processeur à trouver*
  - FT65 : Lier le **mandrin porte pièce (8)** à la **broche (11)** → *processeur à trouver*
  - FT66 : Lier le moteur au **banc de la machine (22)** → *processeur à trouver*

- **Données numériques de l'énoncé (activité 3)** : échelles de la planche p.33 — **1:5**
  (ensemble), **2:5** (coupe B-B), **1:2** (détail D), **4:5** (détail E) ; **1:2** pour le
  sous-ensemble support pièce (p.34). Éléments filetés de la nomenclature : **Vis HC M6x8** (×2),
  **Vis CHC M6x25 à téton long** (×6), **Vis CHC M6 x 20** (×2), **Vis CHC M5 x 16** (×2),
  **Vis HC M6 x 25** (×2), **Goujon M8 x 28** (×3), **Écrou à encoches KM-M38** (×2),
  **Écrou à encoches KM-M10** (×2) ; **2 moteurs pas à pas (38)**, **2 volants (40)**,
  **2 accouplements (37)**, **2 roulements à rouleaux coniques (10)**, **4 butées à billes**
  (2 en rep. 35 + 2 en rep. 44), **6 vis à tête cylindrique à six pans creux (12)**.
- **Vocabulaire & terminologie officielle (activité 3)** : machine-outil à commande numérique ;
  G-code ; **F.A.O** ; traînard, chariot transversal, chariot porte-outil, tourelle porte-outil,
  porte-outil, tablier de chariot, banc, contre glissière, vis mère, écrou de la vis mère, palier
  vis mère, vis d'entraînement, vis de manœuvre, volant, tambour gradué, indicateur de position ;
  broche, mandrin (porte pièce), mors, poupée mobile, flasque, clavette parallèle, poulie motrice /
  poulie réceptrice, courroie crantée, encodeur, cage, axe de centrage, écrou à encoches, rondelle
  Grower, vis à téton long ; moteur pas à pas, moteur à courant continu, moteur d'avance,
  microcontrôleur, carte de puissance ; opérations de pointage, centrage, perçage, alésage ;
  origine machine **Om**, origine pièce **Op** ; **liaison hélicoïdale**, guidage en translation,
  guidage en rotation, **schéma cinématique** ; carter et bouton d'arrêt d'urgence, capot de
  sécurité.

---

##### Synthèse — Analyse fonctionnelle interne d'un produit (p.39–40)

*(Bandeau « Synthèse » en tête de la p.39 ; en-tête CD 2.2 / CD 3.8 sur les deux pages.)*

**1. Auto-évaluation (p.39)** — verbatim :

> Tester vos connaissances avec les Quiz avant de passer à la synthèse.

*(Accompagné d'un **QR code étiqueté `EXE`** donnant accès aux quiz.)*

**2. Synthèse architecture fonctionnelle d'un système technique (p.39)** — encadré officiel
(fond vert), verbatim :

> Un système automatisé est composé de plusieurs éléments qui exécutent un ensemble de tâches
> programmées sans que l'intervention de l'homme ne soit nécessaire.
>
> **1. Chaîne d'information**
>
> C'est la partie du système automatisé qui capte l'information et qui la traite.
> On peut découper cette chaîne en plusieurs blocs fonctionnels.
>
> *(schéma : **Acquérir** → **Traiter** → **Communiquer** ; entrées à gauche « Consigne de
> l'utilisateur » et « Information extérieure au système » ; sorties à droite « Information pour
> l'utilisateur » et « Ordres pour la chaîne d'énergie »)*
>
> - **Acquérir :** Fonction qui permet de prélever des informations à l'aide de capteurs.
> - **Traiter :** C'est la partie commande composée d'un automate ou d'un microcontrôleur.
> - **Communiquer :** Cette fonction assure l'interface entre l'utilisateur et/ou d'autres
>   systèmes et l'environnement de la partie commande.
>
> **2. Chaîne d'énergie**
>
> Dans un système automatisé, on appelle une chaîne d'énergie l'ensemble des procédés qui vont
> réaliser une action.
> On peut découper cette chaîne en plusieurs blocs fonctionnels.
>
> *(schéma : **Alimenter** → **Distribuer** → **Convertir** → **Transmettre** ; entrée à gauche
> « Energie d'entrée » ; entrée verticale « Ordres » au-dessus du bloc Distribuer ; sortie à
> droite « Réalisation de l'action »)*
>
> - **Alimenter :** Mise en forme de l'énergie externe en énergie compatible pour créer une
>   action.
> - **Distribuer :** Distribution de l'énergie à l'actionneur réalisée par un distributeur, un
>   contacteur (interrupteur commandé à distance) ou une carte de puissance.
> - **Convertir :** L'organe de conversion d'énergie appelé actionneur peut être un vérin, un
>   moteur…
> - **Transmettre :** Cette fonction est remplie par l'ensemble des organes mécaniques de
>   transmission de mouvement et d'effort : engrenages, courroies,

*(La dernière phrase de la p.39 s'arrête bien sur « engrenages, courroies, » — virgule finale,
énumération inachevée dans la source ; elle n'est pas reprise en p.40.)*

**3. Fonctions techniques associées aux fonctions de service (p.40)** — encadré officiel
(fond vert), verbatim :

> La méthode F.A.S.T aide à penser au problème de façon objective et permet de déterminer la
> portée du projet en illustrant les relations logiques entre les fonctions.
> Un diagramme F.A.S.T aborde trois questions clés :
> - Comment accomplit-on cette fonction ?
> - Pourquoi réalise-t-on cette fonction ?
> - Quand on fait cette fonction, quelles autres fonctions doivent être faites ?
>
> Le diagramme suivant illustre la façon dont une fonction est étendue dans les directions
> «Quand ?», «Comment ?» et «Pourquoi ?» d'un diagramme F.A.S.T.

**Diagramme type F.A.S.T (p.40)** — trois colonnes titrées **Fonction de service** |
**Fonctions techniques** | **Solutions technologiques**. Structure imprimée :

- **Fonction de service** (bloc vert) se décompose en :
  - **Fonctions techniques 1** (bloc rose) → **Solutions technologiques 1** (bloc bleu)
  - **Fonctions techniques 2** (bloc rose) → **Solutions technologiques 2** *et*
    **Solutions technologiques 3** (bloc bleu), les deux solutions étant reliées par un
    opérateur **ET** (flèches en pointillés)
  - **Fonctions techniques 3** (bloc rose) → **Solutions technologiques 4** (bloc bleu)
- L'opérateur **OU** (flèches en pointillés) est porté à la bifurcation qui sépare la branche
  directe de **Fonctions techniques 1** du tronc vertical desservant **Fonctions techniques 2**
  et **3**.

**Savoirs plus (p.40)** — verbatim :

> **Savoirs plus** (espace réservé pour les remarques, astuces, conseils… à rédiger par
> l'apprenant)

*(Suivi de 15 lignes pointillées vierges.)*

En pied de p.40 : **« Grille d'évaluation des savoirs et savoir-faire de l'apprenant »** avec un
**QR code étiqueté `PDF`**.

##### Bornes de scope observées — p.12–40

- ✅ INCLUS :
  - **Décomposition d'un produit en chaînes fonctionnelles** : chaîne d'information
    (Acquérir / Traiter / Communiquer) et chaîne d'énergie (Alimenter ou Alimenter-Stocker /
    Distribuer / Convertir / Transmettre), avec identification des **processeurs** de chaque bloc
    et des **natures d'énergie** échangées (EE électrique, EM mécanique, E<sub>Th</sub> thermique)
    et des **pertes** — traité trois fois, sur trois supports (p.16, 27, 35) et synthétisé p.39.
  - **Fonctions techniques associées aux fonctions de service** via le **diagramme F.A.S.T**
    descriptif : construction de l'arbre FS/FP → FT → sous-FT → processeur / composant / solution
    constructive (p.17, 18, 28, 29, 30, 36, 37, 38), et la règle générale + les opérateurs **OU** /
    **ET** en synthèse p.40.
  - **Trois supports d'étude complets** avec dossier technique : micro-fraiseuse (dessin d'ensemble
    du chariot transversal + nomenclature 20 repères), imprimante 3D (3 planches + nomenclature
    69 repères + extrait de CdCF), micro-tour (dessin d'ensemble + nomenclature 53 repères).
  - **Mise en œuvre réelle des machines** : montage d'outil, réglage de l'origine pièce, chargement
    d'un fichier G-code, observation des déplacements, vérification de l'écoulement de matière —
    avec les consignes de sécurité associées (p.17, 26, 36).
  - **Lecture d'un extrait de CdCF** (FP / FC, critères d'appréciation, niveaux-flexibilités) —
    uniquement pour l'imprimante 3D (p.20).
  - **Lecture / complètement d'un schéma cinématique** (une seule occurrence : p.38).
  - Notions d'**origine machine (Om)** et d'**origine pièce (Op)** (p.13 et p.32).
- ⛔ EXCLU / seulement mentionné :
  - **L'analyse fonctionnelle EXTERNE** (bête à cornes, pieuvre, rédaction du CdCF) : le CdCF est
    posé comme **déjà exprimé** (« Le besoin étant exprimé dans le CdCF… », p.16, 26, 35) ; seul
    un **extrait** de CdCF est fourni, jamais construit.
  - **Le G-code lui-même** : le langage est nommé (p.31) et les fichiers sont fournis par QR code,
    mais aucune instruction, aucune syntaxe, aucune programmation n'est enseignée. Les fichiers
    sont « préparés à l'avance par l'enseignant » (p.17, 27, 36).
  - **Les conditions de coupe, la génération de trajectoires, la simulation d'usinage** : la C F A O
    et la F.A.O sont citées (p.13, 31) sans être traitées.
  - **La modélisation / le dimensionnement des liaisons et des solutions constructives** : la
    typologie des assemblages, la transmission de puissance et le comportement du solide déformable
    sont les thèmes de l'AXE 2 (p.87 et suivantes) ; ici on **nomme** guidage prismatique, liaison
    hélicoïdale, rattrapage de jeu sans les étudier.
  - **L'électronique de commande** : carte de puissance, microcontrôleur, DCN, encodeur, capteurs
    fin de course sont désignés comme processeurs, jamais analysés.
  - **Toutes les cases des diagrammes et des tableaux à compléter sont vierges** dans le manuel
    d'activités : aucun corrigé, aucune solution n'est imprimée dans cette tranche (le manuel est
    un manuel d'**activités** ; aucun guide enseignant n'accompagne le couple).
  - **La grille d'évaluation** (p.40) et les **quiz d'auto-évaluation** (p.39) ne sont pas imprimés :
    ils sont renvoyés à des ressources externes par QR code (`PDF`, `EXE`).

### AXE 2 — L'analyse structurelle et conception (p.41–251)

#### Thème : COMMUNICATION TECHNIQUE (p.41–86)

*(Le thème est transcrit en entier ci-dessous, p.41 à p.86.)*

##### Ouverture du thème — Séquence « Définition des éléments d'un produit » (p.41)

Page d'ouverture, composée de quatre bandeaux empilés puis d'un tableau.

Bandeaux, transcrits tels qu'imprimés :

> **AXE 2**
> **ANALYSE STRUCTURELLE ET CONCEPTION**
>
> **THÈME**
> **COMMUNICATION TECHNIQUE**
>
> **SÉQUENCE**
> **Définition des éléments d'un produit**

Encadré **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES** (verbatim) :

> **CD 3.2: Décoder un dessin d'ensemble.**
> **CD 3.5: Déterminer une condition fonctionnelle.**
> **CD 3.7: Tracer une chaine de cotes et calculer une cote fonctionnelle.**
> **CD 2.5: Modéliser une pièce d'un mécanisme en 3D et 2D en utilisant des logiciels appropriés.**
> **CD 3.3: Représenter le dessin de définition d'une pièce extraite d'un système.**

Tableau « **Définition des éléments d'un produit** » (colonnes : CD / Savoirs et savoir-faire /
Critères d'évaluation). La colonne « Savoirs et savoir-faire » est une cellule unique fusionnée
en regard des cinq CD ; les critères sont répartis en quatre cellules.

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 3.2 | **Définition des éléments d'un produit:**<br>- Lecture d'un dessin d'ensemble.<br>-Graphe de montage et démontage.<br>- Cotation fonctionnelle.<br>- Représentation d'un produit fini :<br>•Coupes particulières.<br>•Sections.<br>- Modélisation numérique (3D et 2D).<br>- Désignation des matériaux (Rappel). | Décodage adéquat d'un dessin d'ensemble. |
| CD 3.5 | *(cellule fusionnée, voir ci-dessus)* | *(vide — un QR code « PDF » occupe la case)* |
| CD 3.7 | *(cellule fusionnée)* | Calcul correct des cotes fonctionnelles. |
| CD 3.3 | *(cellule fusionnée)* | Respect avec exactitude des règles et des conventions de représentation. |
| CD 2.5 | *(cellule fusionnée)* | Modélisation exacte d'une pièce en 3D et 2D. |

- **Ressource numérique** : un QR code étiqueté **PDF** est placé dans le tableau (p.41).
- **Bandeau de page (p.42 à p.64)** : toutes les pages de la séquence portent le bandeau jaune
  « **DÉFINITION DES ELEMENTS D'UN PRODUIT** » [sic — « ELEMENTS » sans accent]. La pastille bleue
  de gauche porte la ou les compétences travaillées (CD 3.2, CD 3.5, CD 3.7, CD 3.3) sur les pages
  de travail, et **reste vide sur les pages de présentation de support** (p.42–44, p.51–52,
  p.60–64).

---

##### Activité 1 — Perceuse sensitive : Présentation du support d'activité (p.42–44)

- **Système / support d'étude** : **perceuse sensitive** (machine-outil de perçage).
- **Compétences affichées** : aucune pastille CD sur p.42, p.43 et p.44 (la pastille du bandeau
  est vide sur ces trois pages de présentation).
- **Mise en situation (p.42, verbatim)** :

  > **1. Mise en situation**
  > La perceuse sensitive est une machine-outil servant à réaliser des opérations de perçage.
  > Elle se compose essentiellement :
  > - D'un moteur électrique ;
  > - D'un système de transmission de mouvement ;
  > - D'une colonne ;
  > - D'une broche et un mandrin portant l'outil ;
  > - D'un étau pour le maintien de la pièce.

- **Photo légendée (p.42)** : perspective couleur de la perceuse, sept annotations —
  « Bloc de transmission », « Couvercle », « Moteur électrique », « Mandrin », « Etau » [sic —
  sans accent], « Colonne », « Support ». Le bloc de transmission (poulies étagées + courroie)
  est cerclé en pointillés rouges.

- **Description (p.42, verbatim)** :

  > **2. Description**
  > Le dessin d'ensemble représente partiellement la partie de transmission de puissance de la
  > perceuse ainsi que le mécanisme de commande de déplacement de la broche.

- **Dessin d'ensemble (p.43)** — cartouche : **« Perceuse sensitive »**, **Echelle: 3:5**,
  symbole de disposition des vues (projection européenne). Le dessin comporte :
  - une **coupe B-B** (moitié haute) montrant l'ensemble poulie étagée / moyeu / broche /
    roulements ; repères portés à gauche, de haut en bas : **12, 11, 10, 9, 8, 7, 6, 5, 4, 3, 2, 1** ;
    à droite, de haut en bas : **17, 16, 15, 14, 13**. Axe **y** en haut ;
  - une **coupe A-A** (moitié basse) montrant le boîtier de commande ; repères à gauche :
    **21, 20, 19, 18** ; à droite : **23, 22, 25, 24**. Axes **x** et **z** ;
  - les plans de coupe repérés **A-A**, **B-B**, **C-C**, **D-D** sur les vues ;
  - une **coupe D-D (5 seule)**, **Echelle: 1:1** — section circulaire de la broche (5) montrant
    la forme carrée du tronçon guidé ;
  - une **coupe C-C**, **Echelle: 1:1** — section du ressort spiral logé dans le couvercle ;
  - une **perspective annotée** du mécanisme de commande : « **Foureau (4) (crémaillère)** »
    [sic — « Foureau », alors que la nomenclature p.44 écrit « Fourreau »], « **Pignon (13)** »,
    « **Bras de commande (24)** » ;
  - une **perspective annotée** du ressort spiral : « **Ressort (22)** », « **Couvercle (21)** ».

- **Nomenclature (p.44)** — 25 repères :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 2 | Roulement à une rangée de billes à contact radial | 100 Cr6 | |
| 2 | 1 | Bague entretoise | C60 | |
| 3 | 1 | Bâti | EN GJL 250 | |
| 4 | 1 | Fourreau | C35 | |
| 5 | 1 | Broche | C35 | |
| 6 | 1 | Anneau élastique pour arbre | | |
| 7 | 1 | Rondelle plate | | |
| 8 | 2 | Roulement à une rangée de billes à contact radial | 100 Cr6 | |
| 9 | 1 | Bague entretoise | C60 | |
| 10 | 1 | Anneau élastique pour alésage | | |
| 11 | 1 | Moyeu | 36 Ni Cr Mo16 | |
| 12 | 1 | Poulie étagée | Al Si 10 Mg | |
| 13 | 1 | Pignon | C35 | |
| 14 | 1 | Anneau élastique pour arbre | | |
| 15 | 1 | Boîtier | EN GJL 200 | |
| 16 | 4 | Vis à tête cylindrique à six pans creux | | |
| 17 | 1 | Écrou spécial | | |
| 18 | 1 | Écrou-frein | | |
| 19 | 1 | Vis sans tête à six pans creux à téton long | | |
| 20 | 1 | Anneau élastique pour arbre | | |
| 21 | 1 | Couvercle | C60 | |
| 22 | 1 | Ressort spiral | 60 Si Cr 7 | |
| 23 | 2 | Écrou hexagonal | | |
| 24 | 3 | Bras de commande | S235 | |
| 25 | 1 | Coussinet | Cu Sn 8 | |

- **Vocabulaire & terminologie officielle** : perceuse sensitive, machine-outil, perçage, bloc de
  transmission, broche, mandrin, fourreau (crémaillère), pignon, bras de commande, poulie étagée,
  moyeu, ressort spiral, coussinet, bague entretoise, anneau élastique (pour arbre / pour alésage),
  écrou-frein, vis sans tête à téton long, bâti, boîtier.

---

##### Activité 1.1 (p.45–46)

*(Intitulé porté par le sommaire p.4 : « Lecture d'un dessin d'ensemble ». La page elle-même
n'imprime que « Activité 1.1 ».)*

- **Système / support d'étude** : perceuse sensitive (dossier technique p.42–44).
- **Compétences affichées** : **CD 3.2** (p.45 et p.46).
- **Pictogrammes de compétences transversales (p.45)** : **COOP**, **CREA**.
- **Ressources fournies** : dossier technique de la « Perceuse Sensitive » (dessin d'ensemble
  p.43, nomenclature p.44) ; la machine réelle (manipulation) ; un tableau Fonction/Processeur à
  compléter (p.45) ; un tableau des liaisons mécaniques à compléter (p.46).
- **Données numériques de l'énoncé** : foret de **diamètre 5 mm** ; trou débouchant de
  **diamètre 5 mm** (p.45).

- **Encadrés officiels (verbatim)** :

  > **I. Situation déclenchante**
  > Un dessin d'ensemble est destiné à mettre en évidence comment des pièces sont assemblées les
  > unes avec les autres afin de comprendre le fonctionnement d'un système.
  > **Comment peut-on décoder un dessin d'ensemble et découvrir ses détails ?**

  Consigne de sécurité imprimée en rouge, avec pictogramme triangulaire d'avertissement :

  > Vérifier les consignes de sécurité à respecter relativement à cette activité.

- **Travail demandé** :

  **A. Préparation de la machine pour une opération de perçage**

  1. Monter un foret de diamètre 5mm dans le mandrin et fixer la pièce.
  2. Régler en hauteur le plateau porte pièce.
  3. Mettre la machine en marche en présence de l'enseignant.
  4. Percer un trou débouchant de diamètre 5mm.

  **B. Analyse fonctionnelle** — « En se référant au dossier technique de la "Perceuse
  Sensitive" ; »

  1. Déterminer :
     - La fonction globale ……
     - La matière d'œuvre entrante ……
     - La matière d'œuvre sortante ……
  2. Compléter le tableau suivant soit par la fonction technique, soit par le processeur associé.

     | Fonction | Processeur |
     | --- | --- |
     | Fixer la poulie étagée (12) au moyeu (11) | *(à compléter)* |
     | *(à compléter)* | Deux roulements (8) |
     | Guider en translation la broche (5) par rapport au moyeu (11) | *(à compléter)* |
     | Guider en rotation la broche (5) | *(à compléter)* |
     | *(à compléter)* | Vis sans tête (19) + Écrou frein (18) |

  3. Par quoi est assurée la liaison encastrement entre le moyeu (11) et la poulie étagée (12)?
     (Obstacle ou Adhérence) : …… / Justifier : ……
  4. Décrire les fonctions des pièces suivantes :
     - Ressort (22) : ……
     - Coussinet (25) : ……
     - Écrou (18) + Vis sans tête (19) : ……
     - Les deux écrous (23) : ……
  5. Pourquoi le constructeur a-t-il choisi la forme carrée pour le guidage en translation de la
     broche par rapport au moyeu (11) ? Proposer une autre solution technologique.
     …… / Autre solution : ……
  6. Donner la désignation normalisée des composants suivants. (Voir dessin d'ensemble)
     - L'élément (8) : ……
     - L'élément (19) : ……
     - L'élément (20) : ……
  7. Déchiffrer les désignations des matériaux suivants :
     - 100 Cr 6 : ……
     - EN GJL 250 : ……
     - Al Si 10 Mg : ……
  8. Remplir le tableau des liaisons mécaniques suivant :

     | Repères | Nature de la liaison | Symbole |
     | --- | --- | --- |
     | (13)/(3) | *(à compléter)* | *(à compléter)* |
     | (4)/(13) | *(à compléter)* | *(à compléter)* |
     | (4)/(3) | *(à compléter)* | *(à compléter)* |
     | (4)/(3+18+19) | *(à compléter)* | *(à compléter)* |

- **Vocabulaire & terminologie officielle** : dessin d'ensemble, décoder, fonction globale,
  matière d'œuvre entrante / sortante, fonction technique, processeur, liaison encastrement,
  obstacle / adhérence, désignation normalisée, guidage en translation, guidage en rotation,
  nature de la liaison, symbole (de liaison).

---

##### Activité 1.2 — Graphe de montage et de démontage (p.47)

- **Système / support d'étude** : perceuse sensitive.
- **Compétences affichées** : **CD 3.2**.
- **Pictogramme de compétence transversale** : **CREA**.
- **Ressources fournies** : un **graphe de démontage « filogramme » partiel** accompagné d'un
  tableau Outillages / Observations ; un **graphe de montage « râteau »** partiel sur trame
  quadrillée.
- **Données numériques de l'énoncé** : outillage « **Clé plate de 8** » (deux fois).

- **Encadré officiel (verbatim)** :

  > **I. Situation problème**
  > Dans le cadre d'une maintenance corrective, l'équipe chargée d'entretien a décidé de changer
  > le ressort défectueux (22) ;
  > **Comment doit-on procéder pour le changer ?**

  *(Sur cette page, la rubrique « II. Travail demandé » n'est pas imprimée : elle est remplacée
  par le titre en gras « Graphe de montage et de démontage ».)*

- **Travail demandé** :

  1. Compléter le graphe de démontage "filogramme" partiel ci-dessous relatif à la perceuse
     sensitive, permettant l'intervention pour remplacer le ressort défectueux (22).

     Structure du filogramme imprimé (axe vertical intitulé « **Repère d'ordre** ») : boîte de
     tête « **Perceuse sensitive** » ; sorties numérotées **1 → « 23' »**, **2 → « .... »**
     (à compléter), **3 → « ............. »** (à compléter), puis une sous-étape
     **3.1 → « ..... »** (à compléter) et une boîte « **21** » ; boîte de pied
     « **Sous- ensemble restant** ».

     Tableau associé, imprimé en regard :

     | Outillages | Observations |
     | --- | --- |
     | Clé plate de 8 | Prévoir deux clés — Déposer le contre écrou (23') |
     | Clé plate de 8 | Déposer l'écrou (23) |
     | Manuelle | Déposer le couvercle (21) avec le ressort (22) |
     | Extracteur de ressort | Extraire le ressort (22) à changer |

  2. Compléter le graphe de montage "râteau" ci-dessous relatif à la perceuse sensitive pour le
     changement du ressort (22).

     Trame quadrillée pré-remplie : colonne de boîtes **23'**, **23**, **22**, **21** ; boîte
     « **Sous- ensemble restant « Cabestan »** » ; flèche vers « **Ensemble perceuse sensitive** ».

- **Vocabulaire & terminologie officielle** : maintenance corrective, graphe de démontage,
  filogramme, graphe de montage, râteau, repère d'ordre, sous-ensemble restant, contre écrou,
  extracteur de ressort, cabestan.

- **Remarque de lecture** : le repère **23'** (contre-écrou) est utilisé ici et sur la figure de
  la p.48, alors que la nomenclature p.44 ne porte que le repère **23 — Écrou hexagonal, Nbr. 2**.

---

##### Activité 1.3 (p.48–49)

*(Intitulé porté par le sommaire p.4 : « Cotation fonctionnelle ». La page n'imprime que
« Activité 1.3 ».)*

- **Système / support d'étude** : perceuse sensitive.
- **Compétences affichées** : **CD 3.5** et **CD 3.7** (p.48 et p.49).
- **Pictogrammes de compétences transversales (p.48)** : **COMM**, **COOP**, **CRITI**.
- **Ressources fournies** : trois figures à annoter — (a) p.48, coupe partielle du boîtier de
  commande support de la condition **JA** ; (b) p.49, dessin de définition partiel du **pignon
  (13)** ; (c) p.49, coupe de l'ensemble poulie/moyeu/broche support des conditions **JB** et
  **JC** ; (d) p.49, dessin de définition partiel du **Moyeu (11)**.
- **Données numériques de l'énoncé (p.48, question 4)** :
  **0 ≤ JA ≤ 0,2 ; A3 = 58±0,02 ; A20 = 1h11 ; A25 = 2±0,02**.

- **Encadré officiel (verbatim, p.48)** :

  > **I. Situation problème**
  > La détermination des côtes [sic] d'une pièce, nécessite le respect d'une (ou des) condition
  > (s) fonctionnelle(s), assurant le bon fonctionnement du mécanisme ;
  > **Comment doit-on procéder pour justifier ces conditions et tracer leurs chaines de cotes ?**

- **Travail demandé** :

  1. Justifier la présence de la condition JA ……
  2. Tracer la chaîne de cotes relative à la condition JA.

     Figure (p.48) : coupe verticale du boîtier de commande. Repères portés en haut :
     **21, 22, 23, 23'** ; à gauche, de haut en bas : **20, 25, 3, 19, 18, 13, 24**. La condition
     **JA** est figurée à droite par une flèche verticale (jeu axial du sous-ensemble ressort /
     couvercle sur l'axe du pignon).
  3. Établir les équations permettant de trouver :
     - J<sub>A</sub> = ……
     - J<sub>AMaxi</sub> = ……
     - J<sub>Amin</sub> = ……
  4. A partir de la chaine de cotes relative à la condition JA, Calculer la cote tolérancée
     A<sub>13</sub> de la pièce (13). On donne : 0≤JA≤0,2 ; A3 = 58<sup>±0,02</sup> ; A20 = 1h11;
     A25 = 2<sup>±0,02</sup>
  5. Sur le dessin de définition du pignon (13), porter la cote fonctionnelle relative à la
     condition JA.

     Figure (p.49) : dessin de définition partiel du pignon **(13)** — arbre étagé avec denture,
     tronçon fileté et extrémité prismatique, dessiné sans cotes.
  6. La condition J<sub>C</sub> est-elle minimale ou maximale ? Justifier.
  7. Tracer ci-dessous les chaînes de cotes relatives aux deux conditions J<sub>B</sub> et
     J<sub>C</sub>.

     Figure (p.49) : coupe de l'ensemble poulie étagée / moyeu / broche / roulements. Repères
     portés à gauche, de haut en bas : **17, 12, 11, 10, 16, 8', 9, 8, 3, 15, 7, 14**. Trois
     repérages de conditions à droite : **JB** (en haut), **Jeu** (au milieu), **JC** (en bas) ;
     une ligne horizontale repérée « **Plan de Jauge** » traverse la vue.
  8. Sur le dessin de définition du Moyeu (11), porter les cotes fonctionnelles relatives aux
     conditions J<sub>B</sub> et J<sub>C</sub>.

     Figure (p.49) : dessin de définition partiel du moyeu **(11)** — pièce tubulaire étagée en
     coupe, avec repère **11** et une ligne repérée « **Plan de Jauge** ».

- **Vocabulaire & terminologie officielle** : condition fonctionnelle, chaîne de cotes, cote
  fonctionnelle, cote tolérancée, condition minimale / maximale, plan de jauge, jeu, dessin de
  définition, tolérance ISO (h11).

- **Remarque de lecture** : le repère **8'** (p.49) désigne le second roulement de la paire
  repérée **8** (Nbr. 2) à la nomenclature p.44 ; il n'a pas de ligne propre au tableau.

---

##### Activité 1.4 (p.50)

*(Intitulé porté par le sommaire p.4 : « Dessin de définition ». La page n'imprime que
« Activité 1.4 ».)*

- **Système / support d'étude** : perceuse sensitive — pièces **fourreau (4)** et **moyeu (11)**.
- **Compétences affichées** : **CD 3.3**, **CD 3.5**, **CD 3.7**.
- **Pictogrammes de compétences transversales** : **COMM**, **COOP**, **CREA**.
- **Ressources fournies** : deux amorces de dessin de définition à compléter (fourreau (4) et
  moyeu (11)), avec cadres de tolérances géométriques et symboles d'état de surface déjà placés.
- **Données numériques de l'énoncé** : **Echelle 3:4** (les deux dessins).

- **Encadré officiel (verbatim)** :

  > **I. Situation problème**
  > Certaines pièces présentent des formes situées dans des plans parallèles ou sécants. Une coupe
  > particulière est nécessaire pour montrer ces formes sur une même vue.
  > **Quelle méthode peut-on utiliser pour réaliser cette coupe ?**

- **Travail demandé** :

  1. Compléter le dessin de définition du fourreau (4) à l'échelle 3:4 par :
     - La vue de face en coupe B-B ;
     - La vue de droite en coupe A-A ;
     - Inscrire les spécifications géométriques et les états de surfaces demandés.
     - Placer la tolérance nécessaire au bon fonctionnement du mécanisme.

     Figure : à gauche la vue **A-A** (contour circulaire, plan de coupe **B-B** repéré, un
     cadre de tolérance géométrique vide attaché à une cote fléchée, sans lettre de référence) ;
     à droite la vue **B-B** (fourreau en long, plan de coupe **A-A** repéré, deux cadres de
     tolérance vides, **deux** symboles de rugosité, la référence encadrée **A** attachée à
     l'épaulement gauche, un Ø porté sur une cote). Mention **Echelle: 3:4**.
  2. Compléter le dessin de définition du moyeu (11) par :
     - La vue de face en demi coupe A-A ;
     - La vue de gauche en coupe B-B.

     Figure : moyeu **11** dessiné en long (alésage conique, tronçon fileté croisé), plans de
     coupe **A-A** et **B-B** repérés, vue de gauche amorcée par un cercle. Mention
     **Echelle: 3:4**.
  3. Modéliser le fourreau (4) en utilisant des logiciels appropriés.

- **Vocabulaire & terminologie officielle** : coupe particulière, plans parallèles ou sécants,
  vue de face, vue de droite, vue de gauche, demi coupe, spécifications géométriques, états de
  surfaces, tolérance, modélisation, dessin de définition.

---

##### Activité 2 — Poupée mobile : Présentation du support d'activité (p.51–52)

- **Système / support d'étude** : **poupée mobile** d'un **tour**.
- **Compétences affichées** : aucune pastille CD sur p.51 et p.52.
- **Mise en situation (p.51, verbatim)** :

  > **1. Mise en situation**
  > La poupée mobile d'un tour sert essentiellement à :
  > - Maintenir les pièces longues à usiner (montage mixte ; montage entre pointes).
  > - Supporter un mandrin de perçage (opérations : centrage, perçage...)
  > - Centrer l'outil.

  Une perspective couleur de la poupée mobile accompagne le texte (non légendée).

- **Nomenclature (p.51)** — 28 repères :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Banc | ENGJL200 | |
| 2 | 1 | Semelle | ENGJL200 | |
| 3 | 1 | Lardon | S275 | |
| 4 | 1 | Corps | ENGJL200 | |
| 5 | 1 | Clavette à ergot | S275 | |
| 6 | 1 | Pointe | | |
| 7 | 1 | Fourreau | 35NiCr6 | Trempé, rectifié |
| 8 | 1 | Écrou | S275 | |
| 9 | 1 | Manette | S275 | |
| 10 | 1 | Vis de manœuvre | 35NiCr6 | |
| 11 | 1 | Écrou | CuSn10P | |
| 12 | 4 | Vis à tête Hexagonale ISO4014-M6x60 | C30 | |
| 13 | 4 | Graisseur | | |
| 14 | 1 | Poignée | S275 | |
| 15 | 1 | Palier | ENGJL200 | |
| 16 | 1 | Bague vernier | | |
| 17 | 1 | Volant | ENGJL200 | |
| 18 | 1 | Vis à tête cylindrique à six pans creux ISO4762-M10x70 | | |
| 19 | 1 | Tampon | C30 | |
| 20 | 1 | Contre-tampon | C30 | |
| 21 | 1 | Goupille cylindrique ISO 8734-12x30-A | | |
| 22 | 1 | Anneau élastique | | |
| 23 | 1 | Axe–excentrique | C40 | |
| 24 | 1 | Manette | S275 | |
| 25 | 4 | Vis à tête cylindrique à six pans creux ISO 4762-M6x35 | | |
| 26 | 1 | Tirant | S 275 | |
| 27 | 1 | Écrou spécial | S 275 | |
| 28 | 1 | Bride | ENGJL200 | |

- **Dessin d'ensemble (p.52)** — cartouche : **« Poupée mobile »**, **Echelle: 1:4**, symbole de
  disposition des vues. Le dessin, imprimé en rotation (à lire page tournée), comporte :
  - une **coupe B-B**, portant la mention « **9-14-17 non représentées** » ; repères visibles :
    **18, 19, 20, 22, 23** ; axes **z** et **y** ; plan de coupe **A-A** repéré ;
  - une **coupe A-A** (vue principale) ; repères portés à gauche, de haut en bas : **21, 17, 16,
    15, 14, 13, 12, 11, 10, 9, 8, 7, 6** ; en bas : **5, 4, 3, 2, 28, 1** ; à droite : **24, 25,
    26, 27** ; axe **x** ; plans de coupe **A**, **B** et zones de détail **A** et **B** repérées ;
  - un **détail B**, **Echelle 1:1** — repères **25**, **15**, **4** ;
  - un **détail A**, **Echelle 1:1** — repères **4**, **12**, **11**, **7** ;
  - un **QR code étiqueté PDF**.

- **Vocabulaire & terminologie officielle** : poupée mobile, tour, montage mixte, montage entre
  pointes, mandrin de perçage, centrage, banc, semelle, lardon, corps, clavette à ergot, pointe,
  fourreau, vis de manœuvre, graisseur, bague vernier, volant, tampon / contre-tampon, goupille
  cylindrique, axe–excentrique, tirant, bride, palier.

---

##### Activité 2.1 (p.53–54)

*(Intitulé porté par le sommaire p.4 : « Lecture d'un dessin d'ensemble ». La page n'imprime que
« Activité 2.1 ».)*

- **Système / support d'étude** : poupée mobile (dossier technique p.51–52).
- **Compétences affichées** : **CD 3.2** (p.53 et p.54).
- **Pictogrammes de compétences transversales (p.53)** : **COMM**, **COOP**.
- **Ressources fournies** : la machine réelle (manipulation) ; un **diagramme FAST** partiel à
  compléter (p.53) ; un tableau de **classes d'équivalences cinématiques** à compléter et un
  **schéma cinématique** partiel à annoter (p.54).
- **Données numériques de l'énoncé** : « un foret de diamètre … mm » (valeur laissée en pointillés
  par le manuel, à choisir avec l'enseignant) ; matériaux à déchiffrer **S 275**,
  **35 Ni Cr 6**, **C30**.

- **Encadré officiel (verbatim, p.53)** :

  > **I. Situation déclenchante**
  > Un dessin d'ensemble est destiné à mettre en évidence comment des pièces sont assemblées les
  > unes avec les autres afin de comprendre le fonctionnement d'un système.
  > **Comment peut-on décoder un dessin d'ensemble et découvrir ses détails ?**

  Consigne de sécurité imprimée en rouge, avec pictogramme triangulaire :

  > Vérifier les consignes de sécurité à respecter relativement à cette activité.

  Consigne intermédiaire imprimée en gras entre les étapes 6 et 7 :

  > **Appeler l'enseignant pour choisir le diamètre de perçage et les conditions de coupe.**

- **Travail demandé** :

  **A. Préparation de la poupée pour une opération de perçage**

  1. Tourner le volant (17) à l'aide de la manette (24) pour démonter la pointe (6).
  2. Monter un mandrin de perçage à la place de la pointe (6).
  3. Monter un foret à centrer dans le mandrin de perçage.
  4. Fixer la pièce dans le mandrin porte pièce.
  5. Débloquer la poupée à l'aide du poignée (14), puis la déplacer près de la pièce à percer.
  6. Bloquer la poupée
  *(consigne en gras : appeler l'enseignant — voir ci-dessus)*
  7. Mettre la machine en marche en présence de l'enseignant.
  8. Tourner doucement le volant (17) jusqu'à l'exécution du centrage.
  9. Arrêter la machine, changer le foret à centrer par un foret de diamètre … mm.
  10. Mettre la machine en marche et terminer le perçage.
  11. Arrêter la machine, démonter la pièce et le mandrin de perçage, nettoyer la machine et
      ranger les outils.

  **B. Analyse fonctionnelle**

  1. Compléter le diagramme FAST de la "Poupée mobile" ;

     Diagramme FAST imprimé (colonne de droite intitulée « **Composants** ») :

     | Niveau | Contenu imprimé |
     | --- | --- |
     | FP | **FP:** Supporter un mandrin de perçage |
     | FT1 | FT1: Maintenir en position la poupée par rapport au banc → *(case à compléter)* → composants : **(14) ;(23) ;(26) ;(27) et (28)** |
     | FT2 | FT2: Assurer le déplacement du mandrin par rapport à la poupée → *(case à compléter)* → **FT211** Guider la vis de manœuvre (10) en rotation → *(composants à compléter)* ; **FT212** Guider le fourreau (7) en translation → *(composants à compléter)* |
     | FT3 | FT3: Maintenir le mandrin en position voulue → **FT31: Bloquer le fourreau à la position voulue** → *(composants à compléter)* |

  2. Justifier la présence des formes suivantes :
     - La forme conique à l'intérieur du fourreau (7) : ……
     - Deux méplats sur la manette (24) : ……
     - La rainure sur l'écrou (11) : ……
  3. Déchiffrer les désignations des matériaux des pièces suivantes :
     - La manette (9) est en S 275 : ……
     - La vis de manœuvre (10) est en 35 Ni Cr 6 : ……
     - Le tampon (19) est en C30 : ……
  4. Donner la fonction de chaque élément suivant :
     - Lardon (3) : ……
     - Graisseurs (13) : ……

  **C. Analyse du fonctionnement**

  1. Compléter les classes d'équivalences cinématiques ci-dessous par les pièces :1 ; 3 ; 5 ; 6 ;
     11 ; 12 ; 13 et 15.

     | Classe | Contenu imprimé |
     | --- | --- |
     | A | 2; …………… |
     | B | 6 ; …………… |
     | C | 10 ; …………… |

     Une figure accompagne le tableau : **schéma cinématique** partiel en perspective (liaison
     pivot, liaison glissière hachurée au bâti, liaison hélicoïdale figurée par un ressort/filet),
     avec trois étiquettes en pointillés à renseigner.

  2. Décrire la solution constructive réalisant la liaison encastrement entre le tampon (19) +
     contre tampon (20) et le fourreau (7), pendant la phase de blocage de ce dernier. ……
  3. Quelle est la solution technologique utilisée pour le guidage en translation de la semelle
     (2) par rapport au banc (1) ? Comment est rattrapé le jeu dans ce cas ? ……

- **Vocabulaire & terminologie officielle** : diagramme FAST, FP / FT / FT211 / FT212 / FT31,
  composants, classe d'équivalence cinématique, schéma cinématique, solution constructive,
  liaison encastrement, guidage en translation, rattrapage de jeu, méplat, rainure, forme conique,
  foret à centrer, conditions de coupe.

- **Remarque de lecture** : le matériau de la vis de manœuvre (10) est écrit **35NiCr6** à la
  nomenclature p.51 et **35 Ni Cr 6** dans la question 3 p.54 (même désignation, deux graphies).

---

##### Activité 2.2 — Graphe de montage et de démontage (p.55)

- **Système / support d'étude** : poupée mobile.
- **Compétences affichées** : **CD 3.2**.
- **Pictogrammes de compétences transversales** : **DECI**, **CREA**.
- **Ressources fournies** : un **graphe de démontage « filogramme » partiel** avec tableau
  Outillages / Observations ; un **graphe de montage « râteau »** partiel sur trame quadrillée.
- **Données numériques de l'énoncé** : « Déposer les **4** vis (12) ».

- **Encadré officiel (verbatim)** :

  > **I. Situation Problème**
  > Dans le cadre d'une maintenance préventive, l'équipe chargée d'entretien a décidé de changer
  > l'écrou (11), vu l'augmentation du jeu de fonctionnement entre ce dernier et la vis de
  > manœuvre (10).
  > **Comment doit-on procéder pour le changer ?**

- **Travail demandé** :

  **A. Graphe de montage et de démontage**

  1. Compléter le graphe de démontage "filogramme" partiel ci-dessous relatif à la poupée mobile,
     permettant l'intervention pour remplacer l'écrou (11).

     Structure du filogramme imprimé (axe vertical « **Repère d'ordre** ») : boîte de tête
     « **Poupée mobile** » ; sorties **1 → « 8, 9 »**, **2 → « 17 »**,
     **3 → « ........................... »** (à compléter), puis **3.1 → « ... »** (à compléter)
     et **3.2 → « 11 »** ; boîte « **6, 7** » ; boîte de pied « **Sous- ensemble restant** ».

     Tableau associé :

     | Outillages | Observations |
     | --- | --- |
     | Manuelle | Liberer [sic] le forreau [sic] (7) |
     | Manuelle | Manoeuvrer le volant (17) |
     | Manuelle | Déposer (6 ;7 ;11 ;12) |
     | Clé à pipe | Déposer les 4 vis (12) |
     | Extracteur | Déposer l'écrou (11) à changer |

  2. Compléter le graphe de montage "râteau" ci-dessous relatif à la poupée mobile assurant le
     remplacement de l'écrou (11).

     Trame quadrillée pré-remplie : colonne de boîtes **12**, **11**, **6, 7** ; boîte
     « **Sous- ensemble restant "Fourreau"** » ; flèche vers « **Ensemble poupée mobile** ».

- **Vocabulaire & terminologie officielle** : maintenance préventive, jeu de fonctionnement,
  filogramme, graphe de montage « râteau », repère d'ordre, sous-ensemble restant, clé à pipe,
  extracteur.

---

##### Activité 2.3 (p.56–57)

*(Intitulé porté par le sommaire p.4 : « Cotation fonctionnelle ». La page n'imprime que
« Activité 2.3 ».)*

- **Système / support d'étude** : poupée mobile.
- **Compétences affichées** : **CD 3.5** et **CD 3.7** (p.56 et p.57).
- **Pictogrammes de compétences transversales (p.56)** : **COOP**, **R. PRO**.
- **Ressources fournies** : figure p.56 — coupe partielle du corps/palier/volant portant les
  conditions **JA<sub>Maxi</sub>**, **JB** et un **Jeu** ; deux dessins de définition partiels
  (pièces **10** et **15**) ; figure p.57 — coupe partielle banc/semelle/corps/bride portant les
  conditions **JC** et **JD** ; dessin de définition partiel du **corps (4)**.
- **Données numériques de l'énoncé (p.57, question 6)** :
  **D4 = 43,25 ±0,04 ; D23 = 45 ; D22 = 1,75h11**.

- **Encadré officiel (verbatim, p.56)** :

  > **I. Situation Problème**
  > La détermination des côtes [sic] d'une pièce, nécessite le respect d'une (ou des) condition
  > (s) (Serrage ; Jeu …), assurant le bon fonctionnement du mécanisme.
  > **Comment doit-on procéder pour justifier ces conditions et tracer leurs chaînes de côtes [sic] ?**

- **Travail demandé** :

  1. Justifier la présence des conditions :
     - J<sub>A</sub> : ……
     - J<sub>B</sub> : ……
  2. Tracer les chaînes de cotes relatives aux deux conditions J<sub>A</sub> et J<sub>B</sub>.

     Figure (p.56) : coupe partielle de l'assemblage corps / palier / volant. Repères portés en
     haut, de gauche à droite : **4, 10, 15, 21, 17** ; repère **24** à droite (manette).
     Trois repérages de conditions : **Jeu** (au centre), **JA<sub>Maxi</sub>** et **JB** (en
     bas) ; une cote encadrée **17** est amorcée sous la chaîne JA<sub>Maxi</sub>.
  3. Reporter les cotes fonctionnelles sur les dessins de définition des pièces suivantes:

     Deux dessins de définition partiels, dessinés sans cotes : la **vis de manœuvre (10)** (à
     gauche, arbre avec tête et perçage transversal) et le **palier (15)** (à droite, pièce en
     coupe, alésage central).
  4. Justifier la présence des deux conditions J<sub>C</sub> et J<sub>D</sub> :
     - J<sub>C</sub> : ……
     - J<sub>D</sub> : ……
  5. Tracer les chaines de cotes installant les conditions J<sub>C</sub> et J<sub>D</sub>.

     Figure (p.57) : coupe partielle banc / semelle / corps / bride avec l'axe-excentrique.
     Repères portés à gauche, de haut en bas : **22, 23, 4, 2, 1, 28, 27** ; repère **26** en bas.
     Condition **J<sub>D</sub>** repérée en haut (verticale), condition **J<sub>C</sub>** repérée
     à droite.
  6. A partir de la chaîne de cotes relative à J<sub>D</sub>, calculer J<sub>DMaxi</sub> ;
     J<sub>Dmin</sub> et ITJ<sub>D</sub>
     On donne : D4 = 43,25 ±0,04 ; D23 = 45 ; D22 = 1,75h11.
     J<sub>DMaxi</sub> = ………… ; J<sub>Dmin</sub> = ………… ; ITJ<sub>D</sub> = …………
  7. Reporter les cotes fonctionnelles relatives aux corps [sic] (4) sur son dessin de définition
     ci-dessous :

     Dessin de définition partiel du **corps (4)** en coupe, sans cotes.

- **Vocabulaire & terminologie officielle** : condition de serrage, condition de jeu, chaîne de
  cotes, cote fonctionnelle, J<sub>Maxi</sub> / J<sub>min</sub>, IT (intervalle de tolérance),
  tolérance ISO (h11), dessin de définition.

---

##### Activité 2.4 (p.58–59)

*(Intitulé porté par le sommaire p.4 : « Dessin de définition ». La page n'imprime que
« Activité 2.4 ».)*

- **Système / support d'étude** : poupée mobile — pièces **fourreau (7)** et **palier (15)**.
- **Compétences affichées** : **CD 3.5** et **CD 3.7** (p.58 et p.59).
- **Pictogrammes de compétences transversales (p.58)** : **COOP**, **CREA**.
- **Ressources fournies** : amorces de dessin de définition à compléter — fourreau (7) (p.58,
  vue en long amorcée + vue de gauche circulaire amorcée) ; palier (15) (p.59, vue **A-A**,
  vue **A**, vue de dessus, cadres de spécifications géométriques vides).
- **Données numériques de l'énoncé** : **Echelle: 3:4** (p.58 et p.59).

- **Encadré officiel (verbatim, p.58)** :

  > **I. Situation Problème**
  > Certaines pièces présentent des formes situées dans des plans parallèles ou sécants. Une coupe
  > particulière est nécessaire pour montrer ces formes sur une même vue.
  > **Quelle méthode peut-on utiliser pour réaliser cette coupe ?**

- **Travail demandé** :

  **A. Fourreau (7)**

  1. Compléter le dessin de définition du fourreau (7) par :
     - La vue de face en coupe A-A ;
     - La vue de gauche.
  2. Inscrire la rugosité que vous attribuez à la surface A.

     Figure (p.58) : vue en long du fourreau, cassure conventionnelle, repère de surface **A** et
     symbole de rugosité vide ; à droite, vue de gauche amorcée (cercle avec plans de coupe **A**
     repérés et un logement de clavette esquissé). Mention **Echelle: 3:4**.
  3. Modéliser (en 3D) le fourreau (7) en utilisant des logiciels appropriés.

  **B. Palier (15)**

  1. Compléter la vue de face ;
  2. Compléter la vue de droite en coupe A-A (sans détails cachés) ;
  3. Compléter la vue de dessus ;
  4. Inscrire dans les cadres prévus les spécifications géométriques ;
  5. Inscrire les rugosités des surfaces fonctionnelles ;
  6. *(p.59)* Modéliser (en 2D) le palier (15) en utilisant des logiciels appropriés.

     Figures (p.59) : vue **A-A** amorcée avec repère de surface **A** et deux symboles de
     rugosité ; vue **A** carrée à angles arrondis avec quatre trous de fixation et plans de
     coupe **A** repérés ; vue de dessus du palier avec deux cadres de tolérance géométrique
     vides. Mention **Echelle: 3:4**.

- **Vocabulaire & terminologie officielle** : coupe particulière, vue de face / de gauche / de
  droite / de dessus, détails cachés, rugosité, surfaces fonctionnelles, spécifications
  géométriques, modélisation 2D / 3D.

---

##### Activité 3 — Pince de soudage : Présentation du support d'activité (p.60–64, début)

*(Le travail demandé de cette activité est transcrit plus bas, aux sous-activités 3.1
« Lecture d'un dessin d'ensemble » (p.65–68) et 3.2 « Cotation fonctionnelle » (p.69–74) : la
présentation du support et son travail demandé sont donc décrits en deux endroits.)*

- **Système / support d'étude** : **pince de soudage par point** (soudage de tôles de châssis et
  carrosseries automobiles), actionnée par un **vérin pneumatique**.
- **Compétences affichées** : aucune pastille CD sur p.60, p.61, p.62, p.63 et p.64.
- **Mise en situation (p.60, verbatim)** :

  > **1. Mise en situation**
  > Le système étudié est une pince de soudage qui supporte les deux électrodes E1 et E2 et permet
  > leur déplacement fonctionnel. Ce procédé est plus particulièrement utilisé dans la réalisation
  > des châssis et carrosseries des voitures.

  Perspective couleur légendée : « **Tôles à souder** », « **Eléctrode E1** » [sic],
  « **Eléctrode E2** » [sic], « **Vérin** ».

- **Ressources numériques (p.60)** : trois QR codes étiquetés « **Animation pince** »,
  « **Animation vérin** », « **Réalité augmentée** ». Un quatrième QR code étiqueté **PDF** figure
  sur le dessin d'ensemble p.61 et un autre p.62.

- **Description de fonctionnement (p.60, verbatim)** :

  > **2. Description de fonctionnement de la pince de soudage par point**
  > Ce système permet le soudage des pièces en tôle à assembler sans métal d'apport. Les pièces
  > sont maintenues en contact sous un effort d'accostage exercé par les deux électrodes. Un
  > courant de basse tension et de forte intensité passe alors dans une zone très localisée.
  > Ce courant induit un chauffage par effet Joule provoquant la fusion des pièces dans la zone de
  > leur contact (noyau). Après coupure du courant, l'effort, toujours appliqué, forge la soudure.
  > Une succession de points de soudage permet de réaliser des liaisons complètes indémontables
  > entre deux tôles.

  Schéma de principe associé (p.60), annoté : « **Effort** » (**F**), « **Electrode** » (deux
  fois, haut et bas), « **Noyau** », « **Alimentation électrique** » (transformateur figuré par
  deux enroulements), et deux flèches **F** opposées.

- **Dessins d'ensembles (p.61)** — cartouche : **« Pince de soudage »**, **Echelle : 1:5**,
  symbole de disposition des vues. Dessin imprimé en rotation (à lire page tournée) ; il comporte :
  - la vue principale **A-A**, annotée « **Tôles à souder** », « **Electrode E1** »,
    « **Electrode E2** », repère du trièdre **x / y / z** (origine **O**) ; repères visibles :
    **17, 46, 5, 7, 40, 41, 42, 16, 6, 43, 45, 21, 1, 2** ; plans de coupe **B**, **C**, **D**,
    **E**, **F**, **G** repérés ;
  - une **coupe F-F** — repère **39** ;
  - une **coupe B-B** — repères **22, 30, 29, 11, 12, 14, 13, 44** ;
  - une **coupe C-C** — repères **5, 23, 24, 25, 31, 32** ;
  - une **coupe G-G (sans les pièces 20)** — repères **27, 28, 5, 3** ;
  - une **coupe E-E** — repères **7, 36, 15, 19, 9, 10** ;
  - une **coupe D-D (sans 1, 2, 9,19,21 et 70)** — repères **4, 26, 18, 3, 20, 37, 38** ;
  - une pièce plate repérée **33, 34, 35** (empilage d'isolants) et les repères **8**, **9** ;
  - deux vues de **Détail - Echelle 1:3**.

- **Dessin d'ensemble du vérin (p.62)** — cartouche : **« VERIN PNEUMATIQUE (Pince de soudage) »**,
  **Echelle : 7:12**. Dessin imprimé en rotation ; il comporte :
  - une **coupe B-B** (vérin en travers, du bloc arrière au tourillon avant) — repères
    **70, 71, 72, 6, 21** à gauche et **69, 2** à droite ; plan de coupe **A** repéré ;
  - une **coupe A-A** (vérin complet en long) — repères portés en haut, de gauche à droite :
    **55, 58, 51, 53, 52, 49, 65, 63, 64, 68, 67, 61**, puis **59, 62, 60** et **6** ; repères
    portés en bas : **48, 56, 57, 66, 50, 47, 54, 1** ; deux repères de chambre
    **R1** et **R2** ; plan de coupe **B** repéré ;
  - une **vue extérieure** (non coupée) du vérin, en bas à droite ;
  - l'annotation fléchée « **Alimentation en air comprimé (sortie de tige)** » ;
  - un QR code étiqueté **PDF**.

- **Nomenclature (p.63–64)** — 72 repères. En haut de la p.63 le manuel imprime le titre
  « **4. Description de fonctionnement de la pince de soudage par point** » alors que la page ne
  contient que le tableau de nomenclature (voir § Incertitudes). Le tableau se poursuit p.64 sans
  titre, avec seulement sa ligne d'en-tête.

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Tige avant | C18 | chromée |
| 2 | 1 | Tourillon avant du vérin | A-S5U3 | |
| 3 | 1 | Guide droit | 25CrMo4 | bruni et traité |
| 4 | 1 | Guide gauche | 25CrMo4 | bruni et traité |
| 5 | 1 | Bras | | |
| 6 | 1 | Bras | | |
| 7 | 1 | Biellette | 35CrMo4 | |
| 8 | 1 | Suspension | S235 | |
| 9 | 1 | Chape M20 L=60 | S235 | |
| 10 | 6 | Rondelle d'arrêt d'axe | S235 | |
| 11 | 4 | Rondelle isolante Ø20xØ75x2 | Nylatron | |
| 12 | 1 | Bague isolante Ø24xØ30x20 | Nylatron | |
| 13 | 1 | Bague isolante Ø24xØ30x12 | Nylatron | |
| 14 | 1 | Axe Ø20x80 | Acier STUB | |
| 15 | 1 | Axe Ø16x43 | Acier STUB | |
| 16 | 1 | Bride taraudée Ø20 | S235 | |
| 17 | 1 | Bride lamée Ø20 | S235 | |
| 18 | 1 | Entretoise | | |
| 19 | 1 | Tige filetée M20x150 | | NF E 22.163 |
| 20 | 2 | Tôle de protection | S235 | |
| 21 | 1 | Palier arrière | S235 | |
| 22 | 1 | Axe Ø20x50 | Acier STUB | |
| 23 | 4 | Coussinet | Cu Sn 8 Pb 2 | |
| 24 | 1 | Axe Ø16x59 | Acier STUB | |
| 25 | 6 | Vis CHC M5x6 | | NF E 25.125 |
| 26 | 2 | Vis CHC M5x16 | | NF E 25.125 |
| 27 | 1 | Écrou HM M4 | | NF E 25.405 |
| 28 | 1 | Vis HC M4x20 bout tronconique (TR) | | NF E 27.182 |
| 29 | 6 | Vis FHC M6x10 | | NF E 27.160 |
| 30 | 1 | Bague frittée 20x24x20 | FP15 | |
| 31 | 2 | Isolant | Nylatron | |
| 32 | 2 | Bague frittée 20x24x12 | FP15 | |
| 33 | 4 | Isolant | Nylatron | |
| 34 | 4 | Tube | Bakélite | |
| 35 | 1 | Isolant | Nylatron | |
| 36 | 1 | Bague frittée 16x22x20 | FP15 | |
| 37 | 4 | Goupille de positionnement 8x16 à trou fileté | | NF E 27.475 |
| 38 | 4 | Vis CHC M8x25 | | NF E 25.125 |
| 39 | 4 | Vis CHC M6x25 | | NF E 25.125 |
| 40 | 1 | Pastille de butée | Acier STUB | Montée serrée |
| 41 | 1 | Vis H M 10x60 | | NF E 25.112 |
| 42 | 2 | Écrou HM M10 | | NF E 25.405 |
| 43 | 1 | Vis HC M10x70 bout bombé (BB) | | NF E 27.180 |
| 44 | 1 | Bague frittée 20x24x20 | FP15 | |
| 45 | 1 | Pastille de butée | Acier STUB | Montée serrée |
| 46 | 1 | Joint torique 19,6x2,4 | | NF E 27.180 |
| 47 | 1 | Tube | S275 | |
| 48 | 1 | Fond | A-S5U3 | |
| 49 | 1 | Tige intermédiaire | C18 | chromé |
| 50 | 1 | Palier intermédiaire | A-S5U3 | |
| 51 | 2 | Piston | EN AW 2017 A | |
| 52 | 1 | Flasque | EN AW 2017 A | |
| 53 | 1 | Bague d'amortissement avant | | |
| 54 | 4 | Tirant M6 | | |
| 55 | 1 | Écrou de tige M 12 | | |
| 56 | 4 | Écrou H M6 | | NF E 25.401 |
| 57 | 4 | Rondelle L6 | | NF E 25.513 |
| 58 | 1 | Bague d'amortissement arrière | | |
| 59 | 1 | Bague de guidage avant | Cu Sn 8 Pb 2 | |
| 60 | 1 | Joint racleur | | |
| 61 | 1 | Joint de tige avant | | |
| 62 | 1 | Anneau élastique d'arrêt | | |
| 63 | 1 | Joint de tige arrière | | |
| 64 | 2 | Joint de piston | | |
| 65 | 1 | Bague de guidage intermédiaire | Cu Sn 8 Pb 2 | |
| 66 | 1 | Joint torique 20x3 | | |
| 67 | 4 | Joint torique 56x1 | | |
| 68 | 1 | Joint torique | | |
| 69 | 2 | Bague de guidage | Cu Sn 8 Pb 2 | |
| 70 | 1 | Palier avant | S235 | |
| 71 | 2 | Vis CHC M8x75 | | |
| 72 | 2 | Goupille de positionnement 8x90 | | |

- **Vocabulaire & terminologie officielle** : soudage par point, électrode, effort d'accostage,
  métal d'apport, effet Joule, noyau, forgeage de la soudure, liaison complète indémontable,
  vérin pneumatique, tige, piston, flasque, bague d'amortissement, bague de guidage, joint
  torique / racleur / de tige / de piston, tirant, tourillon, biellette, chape, coussinet, bague
  frittée, rondelle isolante, bague isolante, goupille de positionnement, bride taraudée / lamée,
  pastille de butée ; désignations normalisées **Vis CHC / FHC / HC / H**, **Écrou HM / H**,
  normes **NF E**.

##### Bornes de scope observées — p.41–64

- ✅ INCLUS : ouverture de la séquence « Définition des éléments d'un produit » (p.41, avec ses
  5 composantes de compétences CD 3.2 / 3.5 / 3.7 / 2.5 / 3.3 et sa grille de critères) ;
  **lecture / décodage d'un dessin d'ensemble** (repérage des pièces, fonctions des pièces,
  liaisons mécaniques et leurs symboles, désignation normalisée des composants, déchiffrage des
  désignations de matériaux, obstacle vs adhérence) ; **analyse fonctionnelle** (fonction globale,
  matière d'œuvre entrante/sortante, tableau fonction ↔ processeur, diagramme **FAST** avec FP /
  FT / sous-FT et colonne composants) ; **analyse du fonctionnement** (classes d'équivalence
  cinématique, schéma cinématique, solution constructive, rattrapage de jeu) ; **graphes de
  montage et de démontage** (filogramme avec repère d'ordre, tableau outillages/observations,
  graphe « râteau », sous-ensemble restant) en contexte de maintenance **corrective** (p.47) et
  **préventive** (p.55) ; **cotation fonctionnelle** (justification d'une condition, tracé de
  chaîne de cotes, équations J / J<sub>Maxi</sub> / J<sub>min</sub> / IT, calcul d'une cote
  tolérancée, report de la cote fonctionnelle sur un dessin de définition, notion de plan de
  jauge, condition mini/maxi) ; **dessin de définition** (vue de face/droite/gauche/dessus, coupe,
  demi-coupe, coupe particulière pour formes en plans parallèles ou sécants, spécifications
  géométriques, états de surface / rugosité) ; **modélisation 2D et 3D** sur logiciel ;
  **manipulation réelle** sur perceuse sensitive et poupée mobile avec consignes de sécurité.
- ⛔ EXCLU / seulement mentionné dans cette tranche :
  - Les **sections** annoncées dans la colonne « Savoirs et savoir-faire » p.41 ne sont travaillées
    dans aucune des activités 1.x / 2.x de la tranche (seules les coupes le sont) — elles doivent
    l'être plus loin dans le thème (p.65–86, voir plus bas).
  - La **désignation des matériaux (Rappel)** annoncée p.41 n'est jamais exposée comme cours : elle
    n'apparaît que par des questions de déchiffrage (p.46 q.7, p.54 q.3).
  - La **CD 2.5** (modélisation 3D/2D) est annoncée p.41 mais n'apparaît **jamais en pastille de
    page** dans la tranche, alors que trois questions demandent explicitement de modéliser
    (p.50 q.3, p.58 A.3, p.59 q.6).
  - Le **logiciel de modélisation n'est jamais nommé** : le manuel écrit seulement « des logiciels
    appropriés ».
  - Le **calcul du vérin pneumatique** (efforts, pressions, débits) n'est pas abordé : le vérin
    n'est présent que comme dessin d'ensemble (p.62) et nomenclature.
  - **Aucun encadré de cours, de synthèse ou de « Je retiens »** dans toute la tranche : les seuls
    encadrés sont les « Situation déclenchante » / « Situation problème » de chaque sous-activité.
    Le manuel est un **manuel d'activités**, il pose des questions et ne donne aucun corrigé —
    toutes les réponses sont laissées en pointillés.
  - L'**activité 3 (Pince de soudage)** se poursuit au-delà de sa présentation : ses
    sous-activités **3.1** (p.65–68) et **3.2** (p.69–74) sont transcrites plus bas dans
    cette même section. Les p.60–64 ne portent, elles, que le dossier technique (mise en
    situation, dessins d'ensemble, nomenclature) — aucune question n'y est imprimée.

##### Activité 3 (suite) — Pince de soudage (p.65–74)

> Cette tranche reprend l'Activité 3 en cours de route : elle ouvre à la page 65, sur la
> sous-activité « Activité 3.1 ». La présentation du support (mise en situation, dessin
> d'ensemble, nomenclature de la pince de soudage) est imprimée p.60–64 et transcrite ci-dessus.
> Bandeau de page commun à toute la tranche : **« DÉFINITION DES ELEMENTS D'UN PRODUIT »**
> (« ELEMENTS » sans accent, tel qu'imprimé) — c'est le titre courant du thème
> « Communication technique ».

---

###### Activité 3.1 (p.65–68)

- **Système / support d'étude** : pince de soudage (par points) à commande pneumatique — pièces
  citées : tourillon (2), guides (3) et (4), bras mâle (5), bras (6), biellette (7) — aussi
  appelée « levier (7) » p.67, chape (9), palier arrière (21), palier avant (70), bagues de
  guidage (69) et (69'), vis (71), goupilles (72), tige avant du vérin (1), vis (41) et (43),
  écrou (42), pastilles (40) et (45), électrodes E1 et E2.
- **Compétences affichées** : `CD 3.2` (bandeau de p.65 à p.68).
- **Pictogrammes de compétence transversale** (têtes de couleur, en tête d'activité p.65) :
  `R.PRO` (vert) et `CRITI` (bleu).
- **Titre imprimé** : la page ne porte que « **Activité 3.1** » — aucun sous-titre imprimé
  (le sommaire p.4 l'appelle « 3.1 Lecture d'un dessin d'ensemble »).

**I. Situation problème** (encadré bleu, p.65) :

> Une défectuosité de fonctionnement de la pince de soudage déclenche une intervention de
> changement des deux bagues de guidage (69) du tourillon (2) avec le bras (6). Avant de passer
> à l'action de démontage et de montage nous devons poser la question suivante :
> **Comment décoder le dessin d'ensemble de la pince de soudage ?**

- **Ressources fournies** : dossier technique de la pince de soudage ; dessins d'ensemble de la
  pince et du vérin pneumatique + nomenclature (imprimés hors tranche, p.60–64) ; schéma
  cinématique à compléter (p.66) ; séquences de montage/démontage des bagues (renvoi p.68) ;
  **QR-code « Vid »** (vidéo) en bas de p.68.
- **Données numériques de l'énoncé** : aucune valeur chiffrée dans cette sous-activité (les
  seuls nombres sont des repères de nomenclature).

**II. Travail demandé**

**A. Analyse fonctionnelle** (p.65–66) — « En se référant au dossier technique de la pince de soudage. »

1. « Rechercher les matières d'œuvre d'entrée et de sortie et la fonction globale de la pince. »
   Trois lignes à compléter : « Matière d'œuvre d'entrée : … », « Matière d'œuvre de sortie : … »,
   « Fonction globale : … ».
2. « L'alimentation du vérin pneumatique permet la fermeture de la pince et le soudage des tôles,
   compléter le diagramme FAST descriptif relatif à la fonction principale «Permettre à
   l'utilisateur de souder les tôles». »
   Diagramme FAST imprimé (colonne de droite intitulée « **Fonction associée ou solutions
   constructives** », 6 cases vides) :
   - **FP** : « Permettre à l'utilisateur de souder les tôles »
   - **FT1** : « Convertir l'énergie pneumatique en énergie mécanique » → **1** case vide
   - **FT2** : « Assurer le contact de l'électrode E1 liée au bras (6) avec les éléments à souder »
     → **2** cases vides
   - **FT3** : « Positionner l'électrode E2 face à l'électrode E1 en contact avec les éléments à
     souder » → **2** cases vides
   - **FT4** : « Créer l'effort d'accostage et convertir l'énergie électrique en chauffage par
     effet joule » → **1** case vide
3. « Citer les fonctions des pièces suivantes : » — « Les vis (41) et (43) : … » ; « L'écrou (42) : … » ;
   « Les pastilles (40) et (45) : … »
4. « Que se passe-t-il à l'arrêt d'alimentation du vérin ? » (2 lignes)
5. « Expliquer comment agit l'opérateur pour régler l'angle d'écartement entre les deux électrodes
   E1 et E2 de la pince de soudage ? » (3 lignes)

**B. Analyse du fonctionnement** (p.66) — « En se référant aux dessins d'ensembles et à la nomenclature. »

1. « Compléter le schéma cinématique de la pince de soudage en plaçant les repères des pièces
   principales. »
   *Schéma cinématique imprimé (p.66)* : mécanisme plan tracé en couleurs dans le repère
   `(O ; x, y, z)` (z sortant, symbole ⊙). Liaisons pivot figurées par des cercles aux points
   **A, B, C, D, E** ; deux points repérés **F** et **G** sur les extrémités actives ; une liaison
   glissière figurée par un rectangle (pivot glissant) entre B et A. Le point **C** porte
   directement le symbole de bâti (trait + hachures) ; le point **D** est un pivot relié au bloc
   « **Bâti** », hachuré en bas à droite, par le membre repéré **S3**.
   Annotations imprimées : « Tôles à souder (fixes par rapport au bâti) », « Electrode E1 »,
   « Electrode E2 », « **S1** », « **S2** », « **S3** » — toutes posées sur un trait de rappel
   **plein**. **Trois** lignes de rappel **pointillées** (leaders vides) attendent les repères des
   pièces à placer par l'élève : une sur le membre vert au-dessus de **E**, une sur le membre cyan,
   une sur le membre magenta.
2. « Chercher les classes d'équivalences des pièces cinématiquement liées suivantes : »
   Tableau à trois lignes à compléter :
   | Classe | Amorce imprimée |
   | --- | --- |
   | S1 | `1 ; …` (3 lignes vides) |
   | S2 | `2 ; …` (3 lignes vides) |
   | S3 | `3 ; …` (3 lignes vides) |
3. « Colorier sur toutes les vues du dessin d'ensemble du vérin pneumatique les sous-ensembles
   S1 et S2 avec deux couleurs différentes. »

**C. Analyse des solutions constructives** (p.67)

1. « Décrire la solution constructive réalisant la liaison encastrement entre le bras (6) et les
   pièces rapportées (palier arrière (21) et palier avant (70)). » (2 lignes)
2. « Donner les repères et les désignations des pièces assurant la liaison pivot entre le corps du
   vérin (2) et le bras (6). » (2 lignes)
3. « Justifier le choix du matériau de ces pièces. » (2 lignes)
4. « Compléter le tableau ci-dessous en indiquant les composants associés aux diverses fonctions. »

   | Fonction | Composants |
   | --- | --- |
   | Lier la tige avant du vérin (1) à la chape (9). | (à compléter) |
   | Guider la biellette (7) en rotation par rapport à la chape (9). | (à compléter, 2 lignes) |
   | Guider le bras (6) en rotation. | (à compléter) |
   | Réaliser la liaison pivot entre le levier (7) et le bras mâle (5). | (à compléter) |
   | Lier l'électrode E1 au bras (6). | (à compléter) |
   | Lier l'électrode E2 au bras (5). | (à compléter) |
   | Lier les deux guides (3) et (4). | (à compléter) |

5. « Compléter le tableau ci- dessous en indiquant à chaque composant la désignation normalisée du
   matériau correspondant et sa signification. »

   | Nom et repère du composant | Désignation normalisée | Signification de la désignation normalisée du matériau |
   | --- | --- | --- |
   | Tige avant (1) | … | … |
   | Biellette (7) | … | … |
   | Bague de guidage (69) | … | … |

**D. Graphe de montage et démontage** (p.68) — « Consulter les sequences [sic] de montage et de
démontage des bagues. »

1. « Compléter le graphe de démontage "filogramme" partiel ci-dessous relatif à la pince de
   soudage, permettant l'intervention pour remplacer les bagues de guidage défectueuses (69) et
   (69'). »
   *Filogramme imprimé* : tête « **Pince de soudage** », colonne verticale « **Repère d'ordre** »,
   pied « **Sous- ensemble restant** ». Branches :
   - `1` → boîte **71**
   - `2` → boîte **72**, d'où part une sous-branche :
     - `2.1` → boîte **vide** (à compléter)
     - `2.2` → boîte **69**
     - `2.3` → boîte **vide** (à compléter)
     - `2.4` → boîte **69'**
     - fin de sous-branche : boîtes **21** et **70** côte à côte
   *Tableau « Outillages / Observations » associé (6 lignes, entièrement imprimé)* :

   | Outillages | Observations |
   | --- | --- |
   | Clé à six pans | Déposer les deux vis (71) |
   | Chasse goupille | Déposer les deux goupilles (72) |
   | Manuelle | Déposer le palier (70) avec la bague (69) |
   | Extracteur de coussinet | Déposer la bague de guidage (69) à changer |
   | Manuelle | Déposer le palier (21) avec la bague (69') |
   | Extracteur de coussinet | Déposer la bague de guidage (69') à changer |

2. « Compléter le graphe de montage "râteau" ci-dessous relatif à la pince de soudage pour le
   changement des bagues (69) et (69'). »
   *Râteau imprimé sur papier quadrillé* : colonne de boîtes, de haut en bas — **71**, **72**,
   **21**, **69'**, **70**, **69** ; puis boîte « **Sous- ensemble restant "Vérin"** » → flèche →
   « **Ensemble pince de soudage** ». Tout le reste du quadrillage est vierge (le graphe est à
   achever par l'élève).
   En bas de page : **QR-code encadré, étiquette jaune « Vid »**.

- **Vocabulaire & terminologie officielle (p.65–68)** : matière d'œuvre d'entrée / de sortie,
  fonction globale, diagramme FAST descriptif, fonction principale (FP), fonction technique (FT),
  fonction associée, solution constructive, schéma cinématique, classe d'équivalence, pièces
  cinématiquement liées, sous-ensemble, liaison encastrement, liaison pivot, désignation normalisée
  du matériau, graphe de démontage « filogramme », graphe de montage « râteau », repère d'ordre,
  sous-ensemble restant, outillages, chasse goupille, extracteur de coussinet, clé à six pans,
  bague de guidage, palier avant / palier arrière, tourillon, biellette, chape, effet joule,
  effort d'accostage.

---

###### Activité 3.2 (p.69–74)

- **Système / support d'étude** : la même pince de soudage — sous-ensembles étudiés : liaison
  bras (6) / tourillon (2) par bagues (69) et paliers (21) et (70) ; guidage du bras mâle (5) dans
  l'ensemble solidaire (3 ; 4) par coussinets (23).
- **Compétences affichées** : `CD 3.5` et `CD 3.7` (bandeau de p.69 à p.74).
- **Pictogrammes** (p.69) : `R.PRO`, `CRITI`, `CREA`.
- **Titre imprimé** : « **Activité 3.2** » seul (le sommaire p.4 l'appelle « 3.2 Cotation
  fonctionnelle »).

**I. Situation problème** (encadré bleu, p.69) :

> Le montage et le bon fonctionnement de la pince de soudage exigent un ensemble de conditions et
> un dimensionnement précis des différentes pièces qui le constituent.
> **Comment doit-on procéder ?**

- **Ressources fournies** : dessin d'ensemble du vérin pneumatique ; dessin d'ensemble de la pince
  de soudage ; dessins partiels en coupe (p.69 et p.70) ; dessins 3D des pièces (tourillon (2)
  p.71, palier avant (70) p.72, biellette (7) p.73, palier arrière (21) p.74) ; vues incomplètes à
  compléter ; dessin de définition amorcé de la bague (69) (p.69).

**II. Travail demandé**

**A. « Comment déterminer une condition fonctionnelle et chercher une cote fonctionnelle ? »** (p.69)

Énoncé imprimé : « Pour réduire le temps d'interchangeabilité des deux bagues (69) de guidage du
tourillon (2) avec le bras (6), on est amené à chercher les cotes fonctionnelles intervenantes
sachant que 0≤Ja≤0,2. »

- **Données numériques (p.69)** :
  - `0 ≤ Ja ≤ 0,2`
  - `a₂ = 54±0.02`
  - `a₆ = 27±0.02`
  - `a₂₁ = a₇₀ = 15±0.02`
  - Dessin de définition de la bague (69) : longueur totale **`16,5±0,2`**
  *(le manuel mélange les séparateurs décimaux : « 0,2 » à la virgule et « 0.02 » au point)*

1. « Traçage d'une chaîne de cotes — Sur le dessin ci-dessous, tracer la chaîne de cotes relative
   à la condition Ja. »
   *Dessin partiel imprimé (haut-droite p.69)* : coupe de l'assemblage bras (6) / tourillon (2),
   repères pointés **71** (vis à six pans creux), **72** (goupille), **70** (palier avant), **69**
   (bague), à gauche ; **6** (bras), **21** (palier arrière), **2** (tourillon), à droite. Deux
   cotes de diamètre `Ø …` vides sur la bague. La condition **Ja** est portée en bas à droite du
   dessin (point + flèche).
2. « Calcul de la cote fonctionnelle a₆₉ — Sachant que a₂ = 54±0.02 ; a₆ = 27±0.02 ; a₂₁ = a₇₀ = 15±0.02 »
   - a. « Déterminer les équations de : » `J_aMaxi = …` ; `J_amini = …` ; `a₆₉Maxi = …` ; `a₆₉mini = …`
   - b. « Calculer a₆₉ » (7 lignes)
   - c. « Inscrire dans les cadres prévues les spécifications géométriques. »
   - d. « Inscrire les ajustements. »
   - e. « Reporter les cotes fonctionnelles sur le dessin de définition de la bague (69). »
   *Dessin de définition amorcé de la bague (69) (bas-droite p.69)* : bague à collerette en coupe,
   deux cadres de tolérance géométrique vides référencés au **datum A** (`|__|…….| A |`, deux
   occurrences), le repère de référence **A** posé sur le cylindre extérieur, deux cotes `Ø …`
   vides et la cote de longueur **16,5±0,2**.
3. « Mise en place d'une cote condition : Représenter et tracer sur le dessin partiel la condition
   **Jb** permettant la détermination de la longueur de la vis (71). »

**B. « Comment vérifier une condition fonctionnelle ? »** (p.70)

Énoncé imprimé : « Le sous ensemble (5 ; B1 ; B1' ; 24 ; 27 ; 28) est en liaison pivot avec les
coussinets (23), qui sont logés dans une rainure de l'ensemble solidaire (3 ; 4) de manière à
provoquer le coulissement du bras. »

1. « Justifier la présence de la cote condition Jc » (5 lignes)
2. « La condition Jc est-elle maximale ou minimale? Justifier : … » (6 lignes)
3. « Tracer la chaîne de cote relative à la condition Jc... »
4. « La condition Jc est-elle maximale ou minimale ? Justifier : … » (6 lignes)
5. « Tracer la chaîne de cotes relative à la condition Jc... »
6. « Conclure: » (5 lignes)

*Deux dessins partiels en coupe, l'un pour les questions 1–3, l'autre pour les questions 4–6*, qui
représentent le même sous-ensemble **dans deux positions extrêmes du coulissement** (le jeu `j`
noté en haut change de côté d'un dessin à l'autre) ; la cote condition **`Jc...`** est amorcée en
bas de chacun. Repères pointés, dessin 1 : à gauche **5, 4, B1', 23', 20, 18, 26** ; à droite
**3, B1, 23, 24, 25**. Dessin 2 : à gauche **4, B1', 23', 20, 18, 26** ; à droite **5, 3, B1, 23,
24, 25**.

**C. Représentation d'un produit fini** (p.71–74)

**1. Dessin de définition du tourillon (2)** (p.71) — *Échelle imprimée : `Echelle:2:3`*
- Données : « Le dessin d'ensemble du vérin pneumatique. » ; « Le dessin en 3D du tourillon (2). » ;
  « La vue de face, la vue de gauche et la vue de dessus incomplètes. »
- Travail demandé :
  a. « Compléter la vue de face en coupe A-A. »
  b. « La vue de gauche. »
  c. « La vue de dessus. »
  d. « Inscrire les spécifications géométriques et l'état de surface demandé. »
  e. « Reporter la cote fonctionnelle issue de la chaine de cotes. »
- Figure : photo 3D du tourillon (corps prismatique percé, avec téton cylindrique latéral et
  trous taraudés) ; vue en coupe **A-A** partielle ; vue avec traces du plan de coupe **A-A** ;
  troisième vue partielle. Deux cotes `Ø …` vides, un symbole d'état de surface vide, **deux** cadres
  de tolérance géométrique vides référencés **A**, et le repère de référence **A**.

**2. Dessin de définition du palier avant (70)** (p.72) — *Échelle imprimée : `Echelle:1:2`*
- Données : « Le dessin d'ensemble du vérin pneumatique. » ; « Le dessin en 3D du palier avant (70). » ;
  « La vue de face et la vue de droite incomplètes. »
- Travail demandé :
  a. « Compléter la vue de face. »
  b. « Compléter la vue de droite en coupe B-B »
  c. « Représenter la section sortie C-C. »
  d. « Inscrire les spécifications géométriques et les états de surface demandés. »
  e. « Reporter la cote fonctionnelle issue de la chaine de cotes. »
- Figure : photo 3D du palier (plaque à quatre trous et un grand alésage) ; vue **B-B** partielle ;
  vue de face avec traces des plans de coupe **B-B** et **C-C** ; libellé **C-C** posé sans dessin
  (la section sortie est à produire par l'élève). Quatre cadres de tolérance géométrique vides —
  **deux à trois cases référencés A** (haut-droite et bas), **deux à deux cases sans lettre de
  référence** (haut-gauche et milieu) —, repère de référence **A**, un symbole d'état de surface
  vide.

**3. Dessin de définition de la biellette (7)** (p.73) — *Échelle imprimée : `Echelle:1:3`*
- Données : « Le dessin d'ensemble de la pince de soudage. » ; « Le dessin en 3D de la biellette (7). » ;
  « La vue de face, la vue de gauche et la vue de droite incomplètes. »
- Travail demandé :
  a. « Compléter la vue de droite en coupe D-D sans details [sic] cachés. »
  b. « La section sortie E-E. »
  c. « La vue de gauche. »
- Figure : photo 3D de la biellette (bras coudé chapé à une extrémité, deux alésages à l'autre) ;
  vue **D-D** partielle à gauche ; vue de face complète avec traces des plans de coupe **D-D** et
  **E-E** ; troisième vue partielle à droite ; libellé **E-E** posé sans dessin.

**4. Modélisation numérique (3D et 2D)** (p.74) — *Échelle imprimée : `Echelle: 5:6`*
- Données : « Le dessin d'ensemble du vérin pneumatique. » ; « Le dessin en 3D du palier arrière (21). » ;
  « La vue de face et la vue de droite en coupe A-A. »
- Travail demandé : « Modéliser le palier arrière (21) en utilisant des logiciels appropriés. »
- **Dessin de définition COMPLET du palier arrière (21), coté** (seule pièce entièrement cotée de
  la tranche) — valeurs imprimées :
  - *Vue en coupe A-A* : `32±0,05` (largeur) ; `86±0,2` (hauteur totale partielle) ;
    `23±0,02` ; `10±0,04` ; `35±0,02` ; `15±0,02` ; chanfrein `1,5x45°` ; taraudage **`M8`** ;
    état de surface **`Ra1,6`** ; référence **A** ; tolérance de perpendicularité **`⊥ 0,1 A`**.
  - *Vue de face* : `34±0,05` ; `14±0,02` ; `10±0,02` ; `105±0,2` ; `45±0,2` ; chanfreins `5x45°` ;
    alésages **`Ø8 H7`** et **`Ø28 H7`** ; traces du plan de coupe **A-A**.
  - Photo 3D du palier arrière (plaque à quatre trous, puis embase percée d'un grand alésage).

- **Vocabulaire & terminologie officielle (p.69–74)** : condition fonctionnelle, cote condition,
  cote fonctionnelle, chaîne de cotes, interchangeabilité, jeu, ajustement, spécification
  géométrique, état de surface (Ra), dessin de définition, vue de face / de gauche / de droite /
  de dessus, coupe A-A, section sortie, produit fini, modélisation numérique (3D et 2D),
  coussinet, rainure, coulissement, ensemble solidaire, classe d'équivalence.

---

##### Activité 4 — Machine d'essai de traction (p.75–84)

###### Présentation du support d'activité (p.75–77)

- **Système / support d'étude** : **machine d'essai de traction** (essais de résistance des
  matériaux sur éprouvettes cylindriques).
- **Compétences affichées** : **aucune** — le médaillon bleu du bandeau est vide sur p.75, p.76 et
  p.77 (les CD reprennent p.78).
- **Bandeau titre** (p.75) : onglet « **Activité 4** » + cartouche « **Machine d'essai de traction** ».

**1. Mise en situation** (p.75) — texte imprimé :

> La machine d'essai de traction est prévue pour la réalisation des essais de résistance de
> matériaux sur des éprouvettes cylindriques. La force de traction est obtenue à l'aide d'un
> cylindre de commande à vis (pompe) qui transmet la force à un vérin hydraulique (vérin
> vertical).
> La force exercée sur l'éprouvette est mesurée par un manomètre gradué en KN.
> Les déformations des éprouvettes sont mesurées à l'aide d'un comparateur à cadran gradué en
> centième de mm (Un tour complet de l'aiguille correspond à un déplacement vertical de 1 mm).

- **Données numériques (p.75)** : manomètre gradué en **KN** [sic, majuscules] ; comparateur à
  cadran gradué au **centième de mm** ; **1 tour d'aiguille = 1 mm** de déplacement vertical.
- **Photo annotée de la machine** (p.75), légendes imprimées : « Traverse mobile supérieure »,
  « Comparateur à cadran », « Traverse fixe supérieure », « Noix », « Pompe hydraulique »,
  « Manivelle », « Manette » (colonne de gauche) ; « Indicateur de charge », « Traverse mobile
  inférieure », « Vérin vertical », « Traverse fixe inférieure » (colonne de droite).
  *(« Noix » ne figure pas à la nomenclature p.77.)*

**2. Dessin d'ensemble** (p.76)

- Dessin d'ensemble unique, en coupe partielle, du bâti complet de la machine : de bas en haut,
  plaque d'appui / support (19, 20) et traverse fixe inférieure (1), pompe hydraulique (4) avec
  manivelle (3) et manette, vérin vertical (2), traverse mobile inférieure (7), colonnes fixes (5)
  et mobiles (17), traverse fixe supérieure (8) portant le mors fixe (9), traverse mobile
  supérieure (14) portant la butée (10), mors mobile (16) et arbres (15), écrous (6, 12) et
  rondelles (13), coussinets (18), vis de fixation (21) et vis (11).
- **Repères pointés sur le dessin** : 1 à 21 (les 21 repères de la nomenclature).
- **Vues et annotations** : « **Vue suivant F de (14)** » (petite vue à trois trous, en haut) ;
  flèche de sens d'observation « **F** » ; légendes « **Comparateur à cadran** » et
  « **Indicateur de charge** » (les deux appareils sont dessinés, non repérés).
- **Cartouche imprimé** : symbole de projection (méthode européenne : cône tronqué + cercles
  concentriques) | « **Echelle 3:10** » | « **Machine d'essai de traction** ».

**3. Nomenclature** (p.77) — transcrite intégralement telle qu'imprimée :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Traverse fixe inférieure | S 185 | |
| 2 | 1 | Vérin hydraulique | | |
| 3 | 1 | Manivelle | Al Cu 4 Mg | |
| 4 | 1 | Pompe hydraulique | | |
| 5 | 2 | Colonne fixe | 35 Cr Mo 4 | Chromée |
| 6 | 2 | Ecrou hexagonal, M18 | | |
| 7 | 1 | Traverse mobile inférieure | S185 | |
| 8 | 1 | Traverse fixe supérieure | S185 | |
| 9 | 1 | Mors fixe | 35 Cr Mo 4 | Chromée |
| 10 | 1 | Butée | C 30 | |
| 11 | 2 | Vis à tête cylindrique à six pans creux M4-6 | | |
| 12 | 9 | Ecrou hexagonal, M16 | | |
| 13 | 9 | Rondelle plate M16 | S 185 | |
| 14 | 1 | Traverse mobile supérieure | S 185 | |
| 15 | 2 | Arbre | C 30 | |
| 16 | 1 | Mors mobile | 35 Cr Mo 4 | Chromée |
| 17 | 2 | Colonne mobile | 35 Cr Mo 4 | Chromée |
| 18 | 2 | Coussinet | Cu sn 8 | |
| 19 | 1 | Plaque d'appui | S 185 | |
| 20 | 1 | Support | S 185 | |
| 21 | 1 | Vis de fixation | | |

*(Orthographe de la source conservée : « Ecrou » sans accent ; « S 185 » aux repères 1, 13, 14, 19,
20 mais « S185 » aux repères 7 et 8 ; « Cu sn 8 » avec un s minuscule.)*

---

###### Activité 4.1 (p.78–81)

- **Compétences affichées** : `CD 3.2` (bandeau de p.78 à p.81).
- **Pictogrammes** (p.78) : `COOP` (jaune) et `CRITI` (bleu).
- **Titre imprimé** : « **Activité 4.1** » seul (sommaire p.4 : « 4.1 Lecture d'un dessin d'ensemble »).

**I. Situation déclenchante** (encadré bleu, p.78) :

> Une défectuosité de fonctionnement de la machine d'essai de traction déclenche une intervention
> de changement des deux bagues de guidage de la traverse mobile.
> **Avant de passer à l'action de démontage et de remontage nous devons décoder le dessin
> d'ensemble de la machine d'essai de traction.**

- **Ressources fournies** : la machine d'essai de traction et son dossier technique ; le dessin
  d'ensemble p.76 et sa nomenclature p.77 ; un dessin partiel en coupe du guidage colonne mobile /
  coussinet (p.79) ; un pied à coulisse au 1/50 (mesure réelle demandée).
- **Données numériques de l'énoncé (p.79)** : pied à coulisse **au 1/50** ; diamètre nominal
  **extérieur** du coussinet **`D = 24mm`** ; `dmesuré = ……… mm` (à relever par l'élève).

**II. Travail demandé**

**A. Analyse fonctionnelle** (p.78–79) — « En se référant à la machine d'essai de traction et à son
dossier technique. »

1. « Rechercher les matières d'œuvres d'entrée et de sortie et la fonction globale du système. »
   Trois lignes : « Matière d'œuvre d'entrée : … », « Matière d'œuvre de sortie : … »,
   « Fonction globale : … ».
2. « Compléter le diagramme FAST descriptif relatif à la fonction principale. »
   *FAST imprimé (colonne de droite : « **Processeur ou solutions constructives** », 5 cases vides
   de 2 lignes chacune)* :
   - **FP** : « Réaliser l'essai de traction sur une éprouvette »
   - « Alimenter en énergie hydraulique » → 1 case vide
   - « Convertir l'énergie hydraulique en énergie mécanique » → 1 case vide
   - « Maintenir et créer l'effort de traction sur l'éprouvette » → 1 case vide
   - « Indiquer la valeur de l'effort de traction » → 1 case vide
   - « Indiquer la valeur de déformation » → 1 case vide
   *(les fonctions techniques ne sont pas numérotées FT1…FT5 ici, contrairement à p.65)*
3. « Justifier la présence des stries (moletage) sur le mors mobile (16). » (1 ligne)
4. « Expliquer comment agit l'opérateur pour fixer l'éprouvette sur la machine. » (3 lignes)

**B. Analyse de fonctionnement** (p.79) — « En se référant au dessin d'ensemble et à sa nomenclature. »

1. « Compléter les classes d'équivalences des pièces cinématiquement liées suivantes : »
   - `S1 = {14 ; ……………}`
   - `S2 = {8 ; ……………}`
2. « Colorier sur le dessin d'ensemble S1 et S2 avec deux couleurs différentes. »
3. « Déduire la liaison de S1 avec S2: … »
4. « Mettre une croix devant la solution adaptée par le constructeur. »
   *Arbre imprimé* : « Guider en translation S1 par rapport au bâti S2 » → « **Liaison glissière** »
   → quatre solutions, chacune suivie d'une case à cocher vide, dans cet ordre imprimé :
   1. « Arbre cannelé »
   2. « Clavette + forme cylindrique »
   3. « Par colonnes »
   4. « Vis à téton + forme cylindrique »

**C. Analyse des solutions constructives** (p.79–80)

1. « Justifier la présence des pièces (18) » (1 ligne)
2. « Justifier le choix du matériau pour ces pièces. » (2 lignes)
3. « Mesurer à l'aide d'un pied à coulisse au 1/50 le diamètre de la colonne (17) :
   dmesuré = ……… mm »
4. « Placer sur le dessin ci-contre l'ajustement relatif au montage des coussinets sachant que le
   diamètre nominal extérieur du coussinet est D = 24mm. »
   *Dessin partiel imprimé (droite p.79)* : coupe du guidage — colonne mobile **17** au centre,
   coussinet **18** en manchon, logé dans la traverse **8** ; deux lignes de cote vides en bas
   (l'une pour l'alésage du coussinet, l'autre pour l'alésage de logement).
5. « Compléter le tableau ci-dessous en indiquant les composants assurant chaque fonction. » (p.80)

   | Fonction | Composants / Solutions |
   | --- | --- |
   | Lier la traverse mobile supérieure (14) à la colonne mobile (17) | (à compléter) |
   | Guider la traverse mobile supérieure (14) en translation par rapport au bâti | (à compléter) |
   | Guider le mors mobile (16) en rotation | (à compléter) |
   | Lier le mors mobile (16) à l'arbre (15) | (à compléter) |
   | Lier le mors fixe (9) à la traverse fixe supérieure (8) | (à compléter) |
   | Lier la butée (10) à la traverse mobile supérieure (14) | (à compléter) |
   | Lier les colonnes fixes à la traverse fixe inférieure (1) et les supports (19) et (20) | (à compléter) |

6. « Compléter le tableau ci-dessous, par la désignation normalisée du matériau de chaque composant
   et sa signification. » (p.80)

   | Nom et repère du composant | Désignation normalisée | Signification de la désignation normalisée du matériau |
   | --- | --- | --- |
   | Manivelle (3) | … | … |
   | Colonne fixe (5) | … | … |
   | Traverse mobile supérieure (14) | … | … |
   | Butée (10) | … | … |
   | coussinet (18) | … | … |

**D. Graphe de montage et démontage** (p.80–81)

1. « Compléter le graphe de démontage partiel ci-après relatif à la machine de traction, permettant
   l'intervention pour remplacer les bagues de guidage défectueuses (18). »
   *Filogramme imprimé (p.81)* : tête « **Machine de traction** », colonne « **Repère d'ordre** »,
   pied « **Sous- ensemble restant** ». Branches et tableau associé :

   | Repère d'ordre | Machine de traction | Outillages | Observations |
   | --- | --- | --- | --- |
   | 1 | 12 | Clé plate 24 | Déposer les 4 écrous (12) de maintien de (8) et (14) |
   | 2 | 13 | ………… (à compléter) | Déposer les 4 rondelles (13) de maintien de (8) et (14) |
   | 3 | 14; ………… (à compléter) | ………… (à compléter) | Déposer le sous-ensemble traverse mobile supérieure |
   | 4 | 21 | Clé à six pans | ………… (à compléter) |
   | 5 | 8; ………… (à compléter) | Manuelle | ………… (à compléter) |
   | 5.1 | 18, ……. (à compléter) | Extracteur de coussinet | Déposer les 2 bagues (18) et (18') à changer |

   Fin de branche : boîte « **8; 9** », puis « Sous- ensemble restant ».
2. « Compléter le graphe de montage ci-dessous de la machine d'essai de traction après le
   changement des bagues (18). »
   *Râteau imprimé sur papier quadrillé*, colonne de boîtes de haut en bas : **12** ; **13** ;
   **10; …………** ; **21** ; **……** (boîte vide) ; **69** ; **8; 9** ; puis
   « **Sous- ensemble "Coulisseau"** » → flèche → « **Ensemble** » (une photo de la machine
   accompagne le mot « Ensemble »).
   ⚠ Le repère **69** n'existe pas dans la nomenclature de la machine (1→21) : c'est un repère de la
   pince de soudage — report manifeste du graphe de la p.68.

- **Vocabulaire & terminologie officielle (p.78–81)** : situation déclenchante, matière d'œuvre,
  fonction globale, diagramme FAST descriptif, processeur, solution constructive, stries /
  moletage, classe d'équivalence, liaison glissière, arbre cannelé, clavette, vis à téton, guidage
  par colonnes, coussinet / bague de guidage, ajustement, diamètre nominal, pied à coulisse au
  1/50, graphe de démontage, graphe de montage, sous-ensemble « Coulisseau », clé plate,
  extracteur de coussinet, éprouvette, bâti.

---

###### Activité 4.2 (p.82–84)

- **Compétences affichées** : `CD 3.5` et `CD 3.7` (bandeau de p.82 à p.84).
- **Pictogrammes** (p.82) : `COOP` (jaune) et `CREA` (bordeaux).
- **Titre imprimé** : « **Activité 4.2** » seul (sommaire p.4 : « 4.2 Cotation fonctionnelle »).

**I. Situation déclenchante** (encadré bleu, p.82) :

> Le montage et le bon fonctionnement de la machine de traction exigent un ensemble de conditions
> et un dimensionnement précis des différentes pièces qui le constituent.
> **Comment doit-on procéder pour vérifier ces conditions?**

- **Ressources fournies** : dessin d'ensemble de la machine et sa nomenclature ; dessin partiel en
  coupe portant les conditions Ja et Jb (p.82) ; dessins 3D de la traverse mobile supérieure (14)
  (p.83) et du mors mobile (16) en coupe (p.84) ; vues incomplètes à compléter.
- **Données numériques de l'énoncé (p.82)** :
  - `4 ≤ Jb ≤ 6`
  - `b₁₅ = 18±0,5`
  - Ajustement porté sur le dessin : **`Ø18H7/g6`**

**II. Travail demandé**

**A. Traçage des chaînes de cotes** (p.82)

1. « Justifier la présence des conditions fonctionnelles: » — `Ja : …` (2 lignes) ; `Jb : …` (2 lignes)
2. « Sur le dessin ci-contre, tracer les chaînes de cotes relatives à Ja et Jb »
3. « Déterminer les équations de : » `Ja = …` ; `Jamaxi = …` ; `Jamini = …` (2 lignes chacune)

*Dessin partiel imprimé (droite p.82)* : coupe verticale du haut de la machine — arbre **15** serré
par deux écrous superposés, écrou **12** et rondelle **13** sur la colonne mobile **17**, traverse
**14** en coupe, mors mobile **16** conique et moleté en bas. L'ajustement **`Ø18H7/g6`** est porté
sur la colonne (17) ; la condition **Ja** est amorcée en haut à droite, la condition **Jb** en bas
à gauche.

**B. Calcul de la cote fonctionnelle b₁₆** (p.82) — « Sachant que 4 ≤ Jb ≤ 6 ; b₁₅ = 18±0,5 ; »

1. « Déterminer les équations de : » `Jbmaxi = …` ; `Jbmini = …` ; `b₁₆maxi = …` ; `b₁₆mini = …`
2. « Calculer b₁₆ » (2 lignes)

**C. Dessin de définition de la traverse mobile supérieure (14)** (p.83)
- Données : « Le dessin d'ensemble de la machine d'essai de traction. » ; « Le dessin en 3D de la
  traverse mobile supérieure (14). » ; « La vue de face, la vue de gauche et la vue de dessous
  incomplètes. »
- Travail demandé :
  1. « Compléter la vue de face en coupe A-A. »
  2. « La vue de dessous. »
  3. « La section sortie B-B. »
  4. « Inscrire les spécifications géométriques demandées. »
  5. « Reporter la cote fonctionnelle issue de la chaine de cotes. »
- Figure : vue 3D orange de la traverse (bloc rectangulaire à deux gorges cylindriques et un
  alésage) ; vue de dessous partielle avec traces du plan **A-A** et une cote encadrée vide ; vue
  de face partielle avec traces du plan **B-B**, deux cadres de tolérance géométrique vides
  référencés **A** et le repère de référence **A** ; libellé **B-B** posé sans dessin. Aucune
  échelle imprimée sur cette page.

**D. Dessin de définition du mors mobile (16)** (p.84)
- Données : « Le dessin d'ensemble de la machine d'essai de traction. » ; « Le dessin en 3D en
  coupe du mors mobile (16). » ; « La vue de face et la vue de gauche incomplètes. »
- Travail demandé :
  1. « Compléter la vue de face. »
  2. « La vue de gauche ½ coupe B-B. »
  3. « Inscrire la spécification géométrique demandée. »
  4. « Reporter la cote fonctionnelle issue de la chaine de cotes. »
- Figure : vue 3D en coupe du mors mobile (pièce tronconique taraudée intérieurement, surface
  extérieure moletée) ; vue de face (cercle) avec traces du plan de coupe **B-B** ; vue de gauche
  partielle (silhouette tronconique) avec un cadre de tolérance géométrique vide référencé **A** et
  le repère de référence **A**. Aucune échelle imprimée.

**E. Modélisation numérique (3D et 2D).** (p.84)
- Données : « Le dessin d'ensemble de la machine d'essai de traction. »
- Travail demandé : « Démonter l'arbre (15) support du mors mobile (14) [sic — le mors mobile porte
  le repère (16) à la nomenclature ; (14) est la traverse mobile supérieure], en tenant compte des
  dimensions réelles, modéliser l'arbre (15) en utilisant les logiciels appropriés. »

- **Vocabulaire & terminologie officielle (p.82–84)** : condition fonctionnelle, chaîne de cotes,
  cote fonctionnelle, ajustement `H7/g6`, spécification géométrique, dessin de définition, coupe
  A-A, demi-coupe (½ coupe B-B), section sortie, vue de dessous, moletage, modélisation numérique.

---

##### Synthèse (p.85–86)

- **Compétences affichées** : `CD 3.2`, `CD 3.5`, `CD 3.7` (bandeau des deux pages).
- **Titre imprimé** : onglet « **Synthèse** » seul — le sous-titre « Communication technique » du
  sommaire n'est pas repris sur la page.

**1. Auto-évaluation** (p.85) — « Tester vos connaissances avant de passer à la synthèse avec les Quiz. »
Trois QR-codes encadrés, étiquetés en jaune :
- « **QUIZ lecture dessin d'ensemble** »
- « **QUIZ cotation fonctionnelle** »
- « **QUIZ dessin de définition** »

**2. Synthèse** (encadré vert, p.85–86) — transcription VERBATIM :

> **1. Lecture d'un dessin d'ensemble**
> La lecture d'un dessin d'ensemble se base sur deux étapes :
> - Lecture du dessin d'une manière synthétique : Observation globale des vues et leurs
>   correspondances et acquisition d'une idée sur la nomenclature.
> - Lecture du dessin d'une manière analytique :
>   **Analyse fonctionnelle :** identifier les matières d'œuvres entrante et sortante et la
>   fonction globale,
>   **Analyse du fonctionnement :** Chaîne cinématique ; les liaisons ; les composants…
>   **Analyse des solutions constructives :** avoir une idée sur l'approche techno-économique des
>   choix des solutions.
>
> **2. Graphe de montage et démontage**
> Le graphe de montage et celui de démontage sont des outils donnant un ordre chronologique pour
> le :
> - Montage d'un ensemble neuf
> - Démontage et le remontage d'un mécanisme dans les interventions de maintenance.
>
> **3. Cotation fonctionnelle**
> Un mécanisme est constitué de nombreuses pièces. Pour qu'il puisse fonctionner correctement,
> certaines conditions doivent être respectées (jeux, dépassements, serrages…). C'est le rôle de la
> cotation fonctionnelle qui a pour but :
> - De définir les cotes nominales et les IT de chaque pièce, afin que les conditions soient
>   respectées, et donc d'assurer l'interchangeabilité des pièces d'un mécanisme.
> - De minimiser les coûts de fabrication en donnant les plus larges tolérances possibles des cotes
>   à fabriquer.
>
> **4. Représentation d'un produit fini**
> **a. Dessin de définition**
> Ce dessin représente une seule pièce d'un ensemble ou d'un sous-ensemble. Il définit complètement
> et sans ambiguïté les exigences auxquelles doit satisfaire le produit. Il prépare à la fabrication
> de la pièce par les informations suivantes : matière, forme, cotation dimensionnelle,
> spécifications géométriques, qualité de l'état des surfaces à obtenir. Pour cela on est obligé
> parfois à utiliser les coupes et les sections afin de montrer les parties intérieures d'une pièce.
> **b. Demi-coupes**
> Les demi-coupes sont surtout employées pour les pièces symétriques, ils permettent de voir à la
> fois l'intérieur et l'extérieur de la pièce dans une même vue et par suite d'éviter la
> représentation des détails cachés.
> **c. Coupe brisée à plans sécants**
> La coupe par deux plans concourants permet de montrer, sur la même vue, des formes situées dans
> des plans de coupe sécants. Son emploi évite :
> - Une vue supplémentaire en coupe, suivant une direction oblique.
> - La représentation déformée de certains détails.
> **Remarque :** On ne dessine pas les parties cachées dans le plan rabattu, ces coupes ont la
> particularité de faire pivoter la partie non alignée dans la vue de coupe et de la présenter en
> vraie grandeur.
> **d. Coupe à plans parallèles**
> Cette coupe permet de montrer, sur la même vue, des formes situées dans des plans de coupe
> parallèles. Son emploi évite :
> - Soit une vue supplémentaire en coupe ;
> - Soit la représentation de détails cachés.
> **Méthode d'exécution** :
> - Couper différentes parties de la pièce par des plans parallèles.
> - Supposer ces plans ramenés, sur un seul plan de projection.
> - Repérage des changements de plan en traits forts.
> - Un trait d'axe indique le changement de plan.
> - Hachurage des surfaces avec décalage au changement de plan si cela améliore la clarté du dessin
>   ou comme une coupe simple.
> **e. Sections**
> La section permet la représentation de la section coupée seulement, sans représenter les détails
> derrière le plan de coupe.
> - **Section sortie**
> Elle est dessinée à l'extérieur de l'objet représenté, elle est placée le plus souvent soit dans
> le prolongement du plan de coupe, soit dans le prolongement de l'axe de pièce.
> - **Une section rabattue**
> Elle est rabattue directement sur la vue, dans ce cas elle se trace en trait fin. Le plan de coupe
> et les flèches du sens d'observation sont facultatifs.
>
> **5. Modélisation numérique (3D et 2D)**
> La modélisation tridimensionnelle, consiste à créer, par un logiciel de modélisation 3D, un objet
> en trois dimensions (objet 3D), par ajout, soustraction et modifications de ses constituants pour
> arriver ensuite à la représentation de cet objet en 2D.

**Savoirs plus** (p.86, hors encadré vert) :

> **Savoirs plus** (espace réservé pour les remarques, astuces, conseils… à rédiger par
> l'apprenant)

7 lignes pointillées vierges, puis, en pied de page : « **Grille d'évaluation des savoirs et
savoir-faire de l'apprenant** » suivi d'un **QR-code encadré, étiquette rouge « PDF »**.

- **Vocabulaire & terminologie officielle (p.85–86)** : lecture synthétique / analytique d'un
  dessin d'ensemble, analyse fonctionnelle, analyse du fonctionnement, analyse des solutions
  constructives, approche techno-économique, graphe de montage / de démontage, ordre chronologique,
  maintenance, cotation fonctionnelle, jeu, dépassement, serrage, cote nominale, **IT** (intervalle
  de tolérance), interchangeabilité, tolérance, dessin de définition, cotation dimensionnelle,
  spécification géométrique, état des surfaces, coupe, section, demi-coupe, coupe brisée à plans
  sécants, plans concourants, plan rabattu, vraie grandeur, coupe à plans parallèles, plan de
  projection, trait fort / trait d'axe / trait fin, hachurage, section sortie, section rabattue,
  sens d'observation, modélisation tridimensionnelle.

##### Bornes de scope observées — p.65–86

- ✅ **INCLUS** — traité explicitement à ce niveau :
  - **Lecture d'un dessin d'ensemble** en trois temps normés : analyse fonctionnelle (matières
    d'œuvre, fonction globale, FAST descriptif), analyse du fonctionnement (schéma cinématique,
    classes d'équivalence, liaisons), analyse des solutions constructives (fonction → composant,
    justification des matériaux).
  - **Diagramme FAST descriptif** à compléter (2 occurrences : p.65 avec FT numérotées, p.78 sans).
  - **Schéma cinématique** à compléter par les repères (p.66).
  - **Classes d'équivalence** de pièces cinématiquement liées (p.66, p.79).
  - **Désignation normalisée des matériaux** et sa signification (aciers `S 185`, `C 30`,
    `35 Cr Mo 4` ; alliage d'aluminium `Al Cu 4 Mg` ; bronze `Cu sn 8`).
  - **Graphes de montage / démontage** : filogramme (démontage, avec repère d'ordre, outillages,
    observations) et râteau (montage) — 2 exemples complets à compléter (p.68, p.80–81).
  - **Cotation fonctionnelle** : condition fonctionnelle, cote condition, traçage de chaîne de
    cotes, équations `Jmaxi` / `Jmini`, calcul d'une cote fonctionnelle (`a₆₉` p.69, `b₁₆` p.82),
    vérification d'une condition dans deux positions extrêmes (`Jc`, p.70), caractère maximal /
    minimal d'une condition.
  - **Ajustements** normalisés notés `H7/g6` (p.82) et `H7` seul (p.74) ; ajustement à placer par
    l'élève (p.79).
  - **Dessin de définition** : compléter vues de face / gauche / droite / dessus / dessous,
    coupe A-A, demi-coupe (½ coupe B-B), section sortie (B-B, C-C, E-E), spécifications
    géométriques encadrées avec référence (datum A), tolérance de perpendicularité `⊥ 0,1 A`,
    états de surface `Ra1,6`, chanfreins `1,5x45°` / `5x45°`, échelles (`2:3`, `1:2`, `1:3`, `5:6`,
    `3:10`), symbole de projection au cartouche.
  - **Modélisation numérique 3D et 2D** — énoncée comme travail à réaliser « en utilisant des
    logiciels appropriés » (p.74, p.84), sans nommer de logiciel.
  - **Mesure réelle** au pied à coulisse au 1/50 sur la machine (p.79) — le manuel demande une
    manipulation, pas seulement une lecture de plan.
- ⛔ **EXCLU / seulement mentionné** :
  - Aucun **calcul de résistance des matériaux** : la machine d'essai de traction sert de support de
    lecture de dessin ; l'essai de traction lui-même (courbe, Re, Rm) n'est pas traité ici — le
    thème « Comportement du solide déformable » est annoncé p.216–251.
  - Aucune **cotation de fabrication** ni gamme d'usinage : renvoyées à l'axe 3 (« Obtention des
    pièces », p.252–288).
  - **Aucun corrigé** : toutes les réponses sont des pointillés à remplir ; le manuel est un manuel
    d'activités.
  - Le **contenu des ressources numériques** n'est pas imprimé : QR « Vid » (p.68), 3 QR de quiz
    (p.85), QR « PDF » de la grille d'évaluation (p.86) — hors du livre.
  - Les **tables de tolérances / ajustements ISO** ne sont pas reproduites dans la tranche : elles
    sont supposées disponibles ailleurs (dossier technique / mémento).
  - **Aucune valeur numérique** n'est fournie pour les dessins de définition à compléter (p.71–73,
    p.83–84) : seul le palier arrière (21) p.74 est entièrement coté, parce qu'il sert de modèle.
  - Le sous-ensemble « Noix » figure sur la photo p.75 mais n'a **pas de repère** ni de ligne de
    nomenclature.

#### Thème : Typologie des assemblages (p.87–128)

**Page d'ouverture du thème (p.87)** — bandeaux imprimés, de haut en bas :

- **AXE 2 : ANALYSE STRUCTURELLE ET CONCEPTION**
- **THÈME : TYPOLOGIE DES ASSEMBLAGES**
- **SÉQUENCE :**
  - Les liaisons mécaniques.
  - Conception assistée par ordinateur (CAO).
- **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES :**

> CD 2.2: Concevoir une solution constructive en justifiant ses choix.
>
> CD 3.8: Établir ou compléter un schéma cinématique.

**Tableau « Typologie des assemblages » (p.87, encadré officiel, verbatim)** :

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 2.2 | **Les liaisons mécaniques** — Fonction assemblage. — Fonction guidage en rotation : • Guidage en rotation par roulements à une rangée de billes à contact radial (rappel). • Guidage par roulements à contact oblique. | - Analyse et modélisation correctes des différentes liaisons mécaniques d'un système. - Conception pertinente d'une solution. - Argumentation correcte des solutions choisies. - Respect total des normes de représentation en vigueur. - Prise de décision et choix pertinents des solutions constructives. - Création d'idées nouvelles et réalisables. |
| CD 3.8 | - Conception assistée par ordinateur (CAO): Modélisation en 3D d'un assemblage. - Schéma cinématique. | - Établissement correct d'un schéma cinématique. |

*(La ligne « - Conception assistée par ordinateur (CAO): Modélisation en 3D d'un assemblage. » est imprimée à cheval sur la frontière des deux lignes CD 2.2 / CD 3.8 ; elle est rattachée ici à CD 3.8 avec « - Schéma cinématique. » — voir § Incertitudes.)*

Un QR code étiqueté **PDF** figure en bas à droite de la page.

---

##### Activité 1 — Tête universelle de la fraiseuse (p.88–103)

- **Système / support d'étude** : tête universelle de la fraiseuse « MILKO 14 » (machine-outil d'usinage par fraise).
- **Compétences affichées** : aucune pastille CD sur les pages de présentation (p.88–91) ; **CD 2.2 / CD 3.8** imprimées en tête des pages d'activités 1.1 à 1.5 (p.92–103). Bandeau de page : « TYPOLOGIE DES ASSEMBLAGES » (p.88–91), puis « TYPOLOGIE DES ASSEMBLAGES - ASSEMBLAGE » (p.92–103).
- **Mise en situation (p.88, § 1, verbatim)** :

> La fraiseuse est une machine-outil, permettant de réaliser différentes opérations d'usinage par un outil tournant appelé fraise sur une pièce fixée à la table. Le mouvement de coupe est donné à l'outil et celui d'avance est donné à la pièce.
>
> La tête de la fraiseuse universelle « **MILKO 14** », se compose de deux parties qui peuvent pivoter soit simultanément par rapport au bâti fixe, soit l'une par rapport à l'autre. La combinaison des deux rotations permet de donner à la broche toutes les orientations possibles.

- **Description de fonctionnement (p.88, § 2, verbatim)** :

> Le mouvement de rotation est transmis de l'arbre d'entrée horizontal, lié à la roue dentée (28), à la broche porte outil (36), par un engrenage cylindrique à denture droite (28,9) et deux renvois d'angle à 45° (14,26) et (22,42).

- **Ressources fournies** :
  - **p.88** — vue 3D en coupe de la tête universelle, repérée par étiquettes de texte (non par numéros) : *Bâti fixe*, *Arbre d'entrée*, *Carter*, *Arbre intermédiaire*, *Broche*, *Corps porte broche*. Trois QR codes : *Animation*, *Fichier source réalité augmentée*, *Démonstration réalité augmentée*.
  - **p.89** — § 3 **Dessin d'ensemble** : dessin technique en coupe, cartouche « **Tête universelle de fraiseuse** », **Echelle: 2:5**, symbole de projection (méthode européenne). Repères portés sur le dessin : rangée supérieure **35, 4, 16, 15, 14, 13, 29, 12, 2, 11, 10, 9, 8, 1, 7, 6, 5** ; colonne de gauche **47, 46, 45, 44, 43, 42, 41, 3** puis **34, 39, 40, E, 36, 37, 38, 49, 50** ; repère intérieur **48** ; côté droit **33**, **28**, **32, 31, 30** ; rangée inférieure **21, 17, 18, 19, 20, 22, 23, 24, 25, 26, 27** ; une flèche légendée « **Arbre d'entrée horizontal** ». QR code étiqueté **PDF**. Noter le repère **E** (lettre, non numéro) : c'est l'anneau dont la fonction est demandée en p.103 (question j).
  - **p.90–91** — § 4 **Nomenclature** (50 repères), reproduite ci-dessous.
- **Données numériques de l'énoncé** : engrenage cylindrique à denture droite (28,9) ; deux renvois d'angle à **45°** (14,26) et (22,42) ; échelle du dessin d'ensemble **2:5**.

**Nomenclature de la tête universelle de fraiseuse (p.90–91, verbatim)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Bâti fixe | EN-GJL-200 | |
| 2 | 1 | Carter | EN-GJL-200 | |
| 3 | 1 | Corps porte-broche | EN-GJL-200 | |
| 4 | 1 | Flasque | EN-GJL-200 | |
| 5 | 1 | Vis à tête hexagonale M8x25 | | ISO 4018 |
| 6 | 1 | Rondelle Grower | | |
| 7 | 1 | Rondelle d'appui | | |
| 8 | 1 | Clavette parallèle forme A 8x7x20 | | |
| 9 | 1 | Roue dentée : Z9=50 dents | C35 | |
| 10 | 1 | Écrou à encoches type KM-M30 | | |
| 11 | 1 | Rondelle frein type MB | | |
| 12 | 2 | Roulement………………... | | |
| 13 | 1 | Cales de réglage | | |
| 14 | 1 | Pignon arbré conique Z14=23 dents | C35 | |
| 15 | 1 | Vis à tête cylindrique à six pans creux M8x80 | | DIN 912 |
| 16 | 1 | Rondelle Grower | | |
| 17 | 1 | Arbre creux | C35 | |
| 18 | 1 | Cales de réglage | | |
| 19 | 2 | Butée à aiguilles | | |
| 20 | 2 | Douille à aiguilles | | |
| 21 | 3 | Vis à tête cylindrique à six pans creux M5x25 | | DIN 912 |
| 22 | 1 | Roue conique Z22=23 dents | C35 | |
| 23 | 1 | Vis à tête cylindrique à six pans creux M4x16 | | DIN 912 |
| 24 | 1 | Lardon | | |
| 25 | 1 | Bague de centrage | S275 | |
| 26 | 1 | Roue conique Z26=23 dents | C35 | |
| 27 | 1 | Écrou à encoches type KM-M25 | | |
| 28 | 1 | Roue dentée Z28=51 dents | C35 | |
| 29 | 1 | Anneau de levage mâle M10 | | |
| 30 | 2 | Goupille conique M6x60 | | ISO 8737 |
| 31 | 2 | Écrou hexagonal M6 | | ISO 4032 |
| 32 | 2 | Rondelle plate M6 | | DIN 126 |
| 33 | 2 | Tambour gradué | C35 | |
| 34 | 7 | Graisseur droit hexagonal M8 | | |
| 35 | 1 | Tirant (Vis CHC M16X100) | | DIN 912 |
| 36 | 1 | Broche | C35 | |
| 37 | 4 | Tenon d'entraînement | | |
| 38 | 6 | Vis à tête cylindrique à six pans creux M6x16 | | DIN 912 |
| 39 | 6 | Couvercle | S275 | |
| 40 | 1 | Roulement ……………………… | | |
| 41 | 1 | Cales de réglage | | |
| 42 | 1 | Roue conique Z42=23 dents | C35 | |
| 43 | 1 | Rondelle frein type MB | | |
| 44 | 1 | Écrou à encoches type KM-M40 | | |
| 45 | 1 | Roulement……………………….. | | |
| 46 | 1 | Joint | | |
| 47 | 1 | Écrou spécial | | |
| 48 | 1 | Boitier | EN-GJL-200 | |
| 49 | 1 | Mandrin porte-outil | | |
| 50 | 1 | Fraise à deux tailles | ARS | |

*(Les désignations des repères 12, 40 et 45 sont imprimées en pointillés — « Roulement…… » — : le type de roulement est volontairement laissé à compléter par l'élève.)*

- **Vocabulaire & terminologie officielle (p.88–91)** : machine-outil, opération d'usinage, outil tournant (fraise), mouvement de coupe / mouvement d'avance, bâti fixe, carter, corps porte-broche, broche porte outil, arbre d'entrée horizontal, arbre intermédiaire, engrenage cylindrique à denture droite, renvoi d'angle à 45°, dessin d'ensemble, nomenclature, flasque, clavette parallèle forme A, roue dentée, pignon arbré conique, roue conique, écrou à encoches type KM, rondelle frein type MB, rondelle Grower, butée à aiguilles, douille à aiguilles, lardon, bague de centrage, tambour gradué, graisseur droit hexagonal, tirant (vis CHC), tenon d'entraînement, cales de réglage, mandrin porte-outil, fraise à deux tailles, anneau de levage mâle, goupille conique.

---

###### Activité 1.1 (p.92–94)

- **Système / support d'étude** : assemblage de l'outil sur la broche verticale de la tête universelle (mandrin porte-outil 49 / broche 36).
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles de compétences transversales imprimées en tête : **COMM**, **COOP**, **CRITI**.
- **Mise en situation — « I. Situation déclenchante » (p.92, encadré, verbatim)** :

> Une opération d'usinage d'une rainure de clavette avec une fraise cylindrique à deux lèvres, impose le changement du mandrin porte-fraise à deux tailles diamètre 50 mm par un mandrin à pince.
>
> **Comment doit-on procéder pour changer l'outil sur la broche verticale ?**

- **Consignes de sécurité (p.92, imprimées en rouge, verbatim)** :

> Durant le déroulement de l'activité :
> Enclencher le bouton d'arrêt d'urgence et vérifier l'arrêt total de la broche avant de démonter la fraise.
> Effectuer les manipulations avec des gants résistants aux coupures.
> Ranger immédiatement les outils à la fin de l'activité.

- **Ressources fournies** : dessin d'ensemble et nomenclature p.89–91 ; **p.92** vue en perspective éclatée de l'ensemble outil/broche avec étiquettes *Tirant*, *Broche*, *Lardon*, *Porte-outil*, *Rainure*, accompagnée d'un trièdre repéré **Tx, Ty, Tz, Rx, Ry, Rz** ; **p.94** schéma cinématique partiel à compléter (voir plus bas).
- **Données numériques de l'énoncé** : fraise à deux tailles de **diamètre 50 mm** (répétée « diamètre 50mm » à la question 1) ; fraise cylindrique à deux lèvres ; repères (36) broche, (49) mandrin porte-outil, (9), (14), (42), (28), (22), (26), (17), (3).
- **Travail demandé** (titre imprimé : « **Analyse de l'assemblage d'outil sur la broche verticale.** ») :
  1. **(p.92)** « Enclencher la plus faible vitesse de la broche puis, citer dans l'ordre les étapes à entreprendre pour démonter l'outil de diamètre 50mm. » (3 lignes de pointillés)
  2. **(p.92)** « Après l'opération de démontage de l'outil, entourer sur le graphe suivant les éléments qui caractérisent la liaison entre la broche (36) et le mandrin porte outil (49). » — graphe imprimé entre deux cases **49** et **36** :

     | Ligne du graphe | Éléments proposés |
     | --- | --- |
     | Ligne du haut | c \| r \| dé \| a \| di |
     | Ligne du bas (chaque terme surmonté d'une barre = complément) | c \| r \| dé \| a \| di |

  3. **(p.92)** « Identification des surfaces fonctionnelles. »
     - a. « Sur la vue en perspective éclatée, colorier en rouge les surfaces de contact entre le cône porte-outil et la broche. »
     - b. **(p.93)** « Mettre en place le mandrin à pince, puis compléter le tableau suivant : » — tableau vierge à trois entrées :

       | Détail de l'assemblage | Mobilité supprimée : TX | TY | TZ | RX | RY | RZ | Nature des surfaces |
       | --- | --- | --- | --- | --- | --- | --- | --- |
       | Mandrin/Broche | | | | | | | |
       | Lardon/Rainure | | | | | | | |
       | Total | *(cellule unique fusionnée sur les six colonnes)* | | | | | | |

     - c. **(p.93)** « Donner le rôle des lardons ? » (2 lignes)
     - d. **(p.93)** « Déduire le rôle du tirant » (1 ligne)
     - e. **(p.93)** « Compléter le tableau suivant en indiquant les éléments et les surfaces participant aux assemblages : »

       | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
       | --- | --- | --- |
       | Roue dentée (9) /pignon arbré (14) | *(3 lignes vierges)* | *(3 lignes vierges)* |
       | Roue conique (42) /broche (36) | *(3 lignes vierges)* | *(3 lignes vierges)* |

     - f. **(p.93–94)** « Compléter le tableau suivant par les solutions constructives qui assurent les fonctions techniques permettant la transmission du mouvement de l'arbre d'entrée horizontal à la broche (36) : »

       | Fonction technique | Solution constructive |
       | --- | --- |
       | Entrainer la roue dentée (28) en rotation | Arbre d'entrée horizontal *(seule case pré-remplie)* |
       | Transmettre le mouvement de rotation de l'arbre d'entrée horizontal au pignon arbré (14). | *(à compléter)* |
       | Guider en rotation le pignon arbré (14). | *(à compléter)* |
       | Transmettre le mouvement de rotation du pignon arbré (14) à la broche (36). | *(à compléter)* |
       | Guider en rotation les pignons (22) et (26) / l'arbre creux (17). | *(à compléter)* |
       | Fixer l'arbre creux (17) sur le corps porte-broche (3). | *(à compléter)* |
       | Guider en rotation la broche (36). | *(à compléter)* |

     - g. **(p.94)** « En se référant au dossier technique de la tête de la fraiseuse universelle, compléter le schéma cinématique par les symboles normalisés des liaisons et les repères des pièces. » — schéma cinématique partiel imprimé : seul le repère **26** est donné ; cinq emplacements en pointillés sont à renseigner ; étiquettes déjà présentes : *Broche (Porte outil)*, *Fraise à deux tailles*, *Arbre d'entrée horizontal*, *Moteur électrique + Boite des vitesses*, avec deux liaisons au bâti (hachures de bâti).
- **Vocabulaire & terminologie officielle** : situation déclenchante, mandrin porte-fraise, mandrin à pince, cône porte-outil, surfaces fonctionnelles, surfaces de contact, mobilité supprimée, nature des surfaces, mise en position (MIP), maintien en position (MAP), fonction technique, solution constructive, schéma cinématique, symboles normalisés des liaisons, dossier technique, lardon, tirant, rainure de clavette.

---

###### Activité 1.2 (p.95–96)

- **Système / support d'étude** : assemblage du carter (2) sur le bâti fixe (1) — orientation de la broche ; puis assemblage des roues coniques (22) et (26).
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **COMM**, **COOP**, **CRITI**.
- **Mise en situation — « I. Situation déclenchante » (p.95, encadré, verbatim)** :

> L'usinage d'une rainure en Vé exige l'orientation de l'axe de la broche de 45°par rapport à la position verticale.
>
> **Quels sont les éléments à manœuvrer pour effectuer cette opération ?**

- **Consigne de sécurité (p.95, en rouge, verbatim)** : « Respecter les règles de sécurité durant le déroulement de l'activité. »
- **Ressources fournies** : « En manipulant la machine et par référence aux dessins 3D ci-dessous. » — **p.95** : vue 3D éclatée du bâti fixe (1), du carter (2) et de sa visserie, portant les lettres de zone **A**, **B**, **C**, avec repères **1**, **51**, **2**, et trois agrandissements **DÉTAIL A** (repères **53**, **52** et un repère en pointillés à trouver), **DÉTAIL B**, **DÉTAIL C**, plus une vue « **Perspective de (51)** » (vis à deux méplats) ; plusieurs bulles de repère sont laissées vides (« …. ») ; **p.96** : vue en perspective éclatée des roues coniques (3 vis, roue dentée, entretoise, couronne, tenon parallélépipédique — c'est lui qui porte deux des six bulles vides) et perspective en 1/4 de coupe des mêmes pièces, toutes bulles vides ; QR code **3D**.
- **Données numériques de l'énoncé** : orientation de l'axe de la broche à **45°** par rapport à la position verticale ; « les quatre écrous (53) » ; nomenclature partielle : M12x47 (6 vis), M12 (14 rondelles), M12 (8 écrous).

**Nomenclature partielle (p.95, verbatim)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 51 | 6 | Vis à deux méplats M12x47 | | |
| 52 | 14 | Rondelle plate M12 | | DIN 125 |
| 53 | 8 | Écrou hexagonal M12 | | DIN 6915 |

- **Travail demandé** (titre imprimé : « **Analyse de l'assemblage du carter (2) sur le bâti fixe (1).** ») :
  1. **(p.95)** « Desserrer légèrement les quatre écrous (53), puis essayer d'orienter le corps. » — « Constatation : …… »
  2. **(p.95)** « Donner le nom et le rôle de l'élément assurant le positionnement. »
  3. **(p.95)** « Comment procède-t-on pour le démonter ? »
  4. **(p.95–96)** « En se référant au dessin d'ensemble et la vue d'ensemble en perspective : »
     - a. « Indiquer sur la figure ci-dessus les repères des pièces manquants. »
     - b. « Pour une orientation quelconque de la broche, compléter le tableau suivant: »

       | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
       | --- | --- | --- |
       | Carter (2)/ bâti fixe(1) | *(2 lignes vierges)* | *(2 lignes vierges)* |
       | Nombre des mobilités supprimées | *(2 lignes vierges)* | *(2 lignes vierges)* |

  Puis, second bloc **(p.96)**, titre imprimé « **Analyse de l'assemblage des roues coniques.** » :
  1. « En se référant au dessin d'ensemble et la perspective en 1/4 de coupe ci-dessous: »
     - a. « Indiquer les repères manquants des pièces : » *(6 bulles vides sur la vue éclatée)*
     - b. « Compléter le tableau suivant en indiquant les éléments et les surfaces participant aux assemblages: »

       | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
       | --- | --- | --- |
       | Roue conique (22)/ Roue conique (26) | *(2 lignes vierges)* | *(2 lignes vierges)* |
       | Nombre des mobilités supprimées | *(2 lignes vierges)* | *(2 lignes vierges)* |

     - c. « Justifier l'utilisation des lardons (24) : » (2 lignes)
  2. « A l'aide de modeleur 3D SolidWorks, réaliser l'assemblage entre les roues coniques (22) et (26) : Emplacement du dossier contenant les pièces et les éléments standards » *(QR code étiqueté **3D**)*.
- **Vocabulaire & terminologie officielle** : rainure en Vé, orientation de l'axe de la broche, élément assurant le positionnement, perspective en 1/4 de coupe, vue d'ensemble en perspective, vis à deux méplats, rondelle plate, écrou hexagonal, nombre des mobilités supprimées, modeleur 3D SolidWorks, éléments standards, lardon.

---

###### Activité 1.3 (p.97–99)

- **Système / support d'étude** : assemblage de la tête universelle sur le bâti fraiseuse (62) ; puis assemblage de la roue dentée (28) avec l'arbre d'entrée horizontal (64).
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles imprimées p.98 : **COMM**, **COOP**, **CRITI**.
- **Ressources fournies** :
  - **p.97, § 1 « Vue d'ensemble en perspective éclatée »** : éclaté 3D de la tête, du coulisseau (61) et du bâti fraiseuse (62), avec les repères **55, 52, 56, 57, 60, 59, 58** (portés sur les agrandissements **DÉTAIL D**, **DÉTAIL E**, **DÉTAIL F**), **61**, **62**, **54**, **51**, **28**, plus une vue « **Perspective de (54)** » (vis à deux méplats longue) et les repères de zones **D**, **E**, **F**.
  - **p.97, § 2 « Nomenclature partielle »** (ci-dessous) ; mention « Voir également l'animation de démontage » + QR code **Vid**.
  - **p.99** : vue d'ensemble partielle 3D de la liaison roue dentée (28) / arbre d'entrée horizontal (64) avec repères **62**, **63**, **37**, **28**, **38**, **64** et trois agrandissements **DÉTAIL G**, **DÉTAIL H**, **DÉTAIL I** (zones repérées **G**, **H**, **I**), + nomenclature partielle 63–64.
- **Données numériques de l'énoncé** : fraise disque à **3 tailles** ; visserie M12x120, M12x50, M12x40, M12, M8x60, M8, M12x20.

**Nomenclature partielle (p.97, verbatim)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 54 | 2 | Vis à deux méplats M12x120 | | |
| 55 | 4 | Vis à tête hexagonale M12x50 | | |
| 56 | 2 | Vis à tête hexagonale M12x40 | | |
| 57 | 6 | Rondelle Grower M12 | | |
| 58 | 2 | Goupille conique M8x60 | | ISO 8737 |
| 59 | 2 | Rondelle plate M8 | | ISO 4032 [sic] |
| 60 | 2 | Écrou hexagonal M8 | | DIN 126 [sic] |
| 61 | 1 | Coulisseau | EN-GJL-200 | |
| 62 | 1 | Bâti fraiseuse | EN-GJL-200 | |

**Nomenclature partielle (p.99, verbatim)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 63 | 2 | Vis à tête cylindrique à six pans creux M12x20 | | DIN 912 |
| 64 | 1 | Arbre d'entrée horizontal | C35 | |

- **Mise en situation — « I. Situation déclenchante » (p.98, encadré, verbatim)** :

> Afin de réaliser une opération d'usinage par une fraise disque à 3 tailles, la fraiseuse doit être configurée à broche horizontale ceci débute par le démontage de la tête.
>
> **Comment entreprendre pour démonter la tête universelle ?**

- **Consignes de sécurité (p.98, en rouge, verbatim)** :

> Enclencher le bouton d'arrêt d'urgence de la machine.
> Utiliser les clés appropriées.
> Effectuer les manipulations avec des gants résistants aux coupures.

- **Travail demandé** (titre imprimé : « **Analyse de l'assemblage de la tête sur le bâti fraiseuse (62).** ») :
  1. **(p.98)** « Citer dans l'ordre les étapes à entreprendre pour démonter la tête ? » (3 lignes)
  2. **(p.98)** « Quelle [sic] est le rôle des rondelles (57) ? » (1 ligne)
  3. **(p.98)** « Donner le rôle de l'anneau de levage (29). » (2 lignes)
  4. **(p.98)** « Compléter le tableau d'assemblage suivant : »

     | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
     | --- | --- | --- |
     | Tête universelle/ bâti fraiseuse (62) | *(2 lignes vierges)* | *(2 lignes vierges)* |
     | Nombre des mobilités supprimées | *(2 lignes vierges)* | *(2 lignes vierges)* |

  5. **(p.98)** « Après le démontage et dégagement de la tête universelle, peu-t-on [sic] monter l'arbre porte fraise horizontal ? Justifier » (2 lignes)
  6. **(p.99)** Second bloc, titre imprimé « **Analyse de l'assemblage de la roue dentée (28) avec l'arbre d'entrée horizontal (64)** » — « A partir de la vue d'ensemble partiel, compléter le tableau suivant en indiquant les éléments, les formes et les surfaces participants aux assemblages: »

     | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
     | --- | --- | --- |
     | Roue dentée (28)/ arbre d'entrée horizontal (64) | *(2 lignes vierges)* | *(2 lignes vierges)* |
     | Nombre des mobilités supprimées | *(2 lignes vierges)* | *(2 lignes vierges)* |

- **Vocabulaire & terminologie officielle** : fraise disque à 3 tailles, configuration à broche horizontale, démontage de la tête, anneau de levage, coulisseau, bâti fraiseuse, arbre porte fraise horizontal, tenon d'entraînement, vue d'ensemble partielle, goupille conique, rondelle Grower.

---

###### Activité 1.4 (p.100–101)

- **Système / support d'étude** : solution constructive d'assemblage démontable entre le pignon arbré (14) et la roue conique (tête universelle).
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **COMM**, **COOP**, **CRITI**.
- **Mise en situation — « I. Situation problème » (p.100, encadré, verbatim)** :

> La détérioration d'une ou plusieurs dents au niveau du pignon arbré (14), exige le changement de ce dernier, donc un coût de réparation élevé.
>
> **Quelle solution d'assemblage peut-on adopter pour minimiser le coût et le temps de réparation à la fois ?**

- **Ressources fournies** : « **II. Travail demandé** (voir dessin d'ensemble) » (dessin d'ensemble p.89) ; diagramme F.A.S.T. des deux solutions S1/S2 (p.100) ; **p.101** vue en coupe partielle à compléter représentant la roue conique montée sur l'arbre : le repère **65** désigne la **roue conique elle-même**, dessinée en coupe (repère absent de toute nomenclature de la tranche, qui s'arrête à 64), et le repère **14** l'arbre (pignon arbré) ; ce qui reste à tracer est la solution constructive choisie, pas la pièce (65) ; deux vues 3D de l'assemblage roue conique/arbre avec clavette (en rouge) et deux QR codes **3D**.
- **Données numériques de l'énoncé** : barème de pondération **0 : Mauvais ; 1 : Moyen ; 2 : Bien ; 3 : Très bien** ; repères (14), (9), (65).
- **Travail demandé** :
  1. **(p.100)** « On désire chercher la solution constructive optimale assurant l'assemblage démontable entre l'arbre (9) et la roue conique par les solutions S1 et S2 ci-dessous : » — diagramme imprimé, fonction principale encadrée : « **Assurer une liaison encastrement entre l'arbre (14) et la roue conique.** »

     | Solution | Fonction technique | Solution constructive imprimée |
     | --- | --- | --- |
     | S1 | Lier en rotation | Clavette parallèle + rainures |
     | S1 | Lier en translation | Epaulement + Anneau élastique pour arbre |
     | S2 | Lier en rotation | Cannelures |
     | S2 | Lier en translation | Epaulement + Anneau élastique pour arbre |

  2. **(p.100)** « Critiquer et pondérer les deux solutions S1 et S2. » — tableau vierge à deux colonnes de notation :

     | Critères du choix d'une solution constructive associée à un assemblage | S1 | S2 |
     | --- | --- | --- |
     | Degré de précision de la mise en position | | |
     | Intensité des actions mécaniques transmissibles | | |
     | Fiabilité | | |
     | Maintenabilité | | |
     | Encombrement | | |
     | Esthétique | | |
     | Coût | | |

     Sous le tableau : « Attribuer : 0 : Mauvais ; 1 : Moyen ; 2 : Bien ; 3 : Très bien »
  3. **(p.101)** « Quelle solution doit-on choisir ? Justifier votre choix. » (2 lignes)
  4. **(p.101)** « On demande de compléter à l'échelle de dessin la représentation de la solution choisie. » — « **NB : Utiliser des composants normalisés.** »
  5. **(p.101)** « Réaliser l'assemblage des composants choisis en utilisant le modeleur 3D approprié. » *(deux QR codes **3D**)*
- **Vocabulaire & terminologie officielle** : situation problème, liaison encastrement, assemblage démontable, solution constructive optimale, F.A.S.T. (diagramme fonction technique → solution), lier en rotation / lier en translation, clavette parallèle + rainures, cannelures, épaulement, anneau élastique pour arbre, critères de choix (degré de précision de la mise en position, intensité des actions mécaniques transmissibles, fiabilité, maintenabilité, encombrement, esthétique, coût), pondération, composants normalisés, échelle de dessin, modeleur 3D.

---

###### Activité 1.5 (p.102–103)

- **Système / support d'étude** : guidages en rotation de la tête universelle — broche (36), puis roues coniques (22) et (26).
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **DECI**, **CRITI**.
- **Mise en situation — « I. Situation déclenchante » (p.102, encadré, verbatim)** :

> La tête universelle comporte plusieurs solutions constructives assurant la liaison pivot entre les différents organes de transmission.
>
> **Comment analyser et interpréter les guidages en rotation ?**

- **Ressources fournies** : dessin d'ensemble p.89 ; **p.102** schéma d'un arbre entre deux paliers, à compléter par les symboles des roulements et les arrêts en translation ; **p.103** vue éclatée 3D de la chaîne roues coniques / arbre creux, où seuls **22**, **25** et **26** sont donnés, sept bulles restant vides.
- **Données numériques de l'énoncé** : repères (36), (40), (45), (46), (E), (22), (25), (26) ; deux roulements pour le guidage de la broche.
- **Travail demandé** :
  1. **(p.102)** Titre imprimé : « **Étude de guidage de la broche (36).** » — « Le guidage en rotation de la broche (36) est assuré par deux roulements. »
     - a. « De quel type de roulements s'agit-il ? » (1 ligne)
     - b. « Justifier le choix de ce type de roulement. » (2 lignes)
     - c. « Compléter le schéma ci-dessous par les symboles des roulements et les arrêts en translation des bagues intérieures et extérieures. » *(schéma vierge : arbre + deux paliers hachurés)*
     - d. « Quel type de montage s'agit-il ? (Montage en « X » ; Montage en « O ») Justifier. » (2 lignes)
     - e. « Justifier la différence de dimensions des roulements (40) et (45). » (2 lignes)
     - f. « Par quoi est assuré le réglage du jeu de fonctionnement des roulements (40) et (45) ? » (2 lignes)
     - g. « Quel type de lubrifiant a-t-on utilisé ? Justifier. » (1 ligne)
     - h. **(p.103)** « Par quel élément est assurée cette lubrification ? » (1 ligne)
     - i. **(p.103)** « Quel est le rôle de l'élément (46) ? » (1 ligne)
     - j. **(p.103)** « Donner la fonction de l'anneau (E). » (1 ligne)
  2. **(p.103)** Titre imprimé : « **Étude de guidage des roues coniques (22) et (26).** »
     - a. « En se référant au dessin d'ensemble de la tête de la fraiseuse, compléter les repères manquants des pièces sur la vue éclatée ci-dessous : »
     - b. « Identifier les éléments de guidage en rotation des roues coniques (22) et (26). » (2 lignes)
     - c. « Quels sont les types des charges supportées par ces éléments ? » (2 lignes)
     - d. « Justifier le choix du constructeur de cette solution constructive. » (4 lignes)
- **Vocabulaire & terminologie officielle** : liaison pivot, organes de transmission, guidage en rotation, roulement, bagues intérieures et extérieures, arrêts en translation, montage en « X » / montage en « O », jeu de fonctionnement, lubrifiant, lubrification, charges supportées, symboles des roulements, vue éclatée.

---

##### Activité 2 — Extrudeuse de pâte à savon (p.104–112)

- **Système / support d'étude** : extrudeuse de pâte à savon (« Boudineuse ») — plus précisément son **réducteur à roue et vis sans fin**.
- **Compétences affichées** : aucune pastille CD sur les pages de présentation (p.104–106) ; **CD 2.2 / CD 3.8** en tête des activités 2.1 à 2.3 (p.107–112). Bandeau de page : « TYPOLOGIE DES ASSEMBLAGES - ASSEMBLAGE ».
- **Mise en situation (p.104, § 1, verbatim)** :

> L'extrudeuse de pâte à savon, appelée aussi « Boudineuse », permet de réaliser des barres de savon. Elle est constituée de différents modules dont le réducteur à roue et vis sans fin, qui fait l'objet d'étude dans cette activité.

- **Description du réducteur à roue et vis sans fin (p.104, § 2, verbatim)** :

> Le corps du réducteur est constitué par deux demi-carters fixés par des boulons. Il renferme un engrenage gauche constitué par une vis sans fin et une roue creuse. Le guidage des arbres est assuré par des roulements.

- **Ressources fournies** :
  - **p.104** — vue 3D de l'extrudeuse complète, étiquetée : *Moteur électrique*, *Grille de protection*, *Réducteur à roue et vis sans fin*, *Fourreau*, *Bâti*, *Cône d'extrusion*, *Vis d'extrusion*, *Trémie d'alimentation*, *Nez de sortie (filière)* ; photo 3D du réducteur en coupe ; QR code **Vid**.
  - **p.105** — § 3 **Dessin d'ensemble** : deux vues en coupe **A-A** et **B-B** (planche imprimée en rotation de 90°), cartouche « **REDUCTEUR A ROUE ET VIS SANS FIN** », **Echelle: 2:5**, symbole de projection ; note portée sur la planche : « **(le pied de positionnement (5) ramené dans le plan de coupe)** » ; axes **x**, **y**, **z** matérialisés ; repères : **21, 22, 23, 24, 25, 27** et **26** sur la vue A-A ; **11, 12, 13, 14, 28, 15, 16, 17, 18, 19, 20** en bandeau médian ; **10, 9, 8, 7, 6, 5, 4, 3, 2, 1** sur la vue B-B.
  - **p.106** — § 4 **Nomenclature** (28 repères), ci-dessous.
- **Données numériques de l'énoncé** : Z1 = 1 filet (vis sans fin) ; Z9 = 40 dents (roue creuse) ; échelle du dessin d'ensemble **2:5**.

**Nomenclature du réducteur à roue et vis sans fin (p.106, verbatim)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Vis sans fin | 20 Ni Cr Mo 2 | Z1 = 1 filet |
| 2 | 1 | Joint | | Standard |
| 3 | 1 | Couvercle creux | EN AW-2017 | Corroyé |
| 4 | 1 | Carter inférieur | EN AB-43 000 | |
| 5 | 2 | Pied de positionnement | S 275 | |
| 6 | 1 | Arbre | 42 Cr Mo 4 | |
| 7 | 1 | Clavette parallèle forme A | C 45 | |
| 8 | 1 | Carter supérieur | EN AB-43 000 | |
| 9 | 1 | Roue creuse | Cu Sn 12 | Z9 = 40 dents |
| 10 | 1 | Plaquette | | |
| 11 | 4 | Vis à tête cylindrique fendue | | Standard |
| 12 | 2 | Roulement à rouleaux coniques | | Standard |
| 13 | 1 | Couvercle | EN AB-43 000 | |
| 14 | 6 | Vis à tête hexagonale | | Standard |
| 15 | 6 | Écrou | | Standard |
| 16 | 1 | Anneau élastique pour arbre | | Standard |
| 17 | 1 | Voyant niveau d'huile | | |
| 18 | 1 | Couvercle | EN AB-43 000 | |
| 19 | 2 | Roulement à une rangée de billes à contact radial | 100 Cr 6 | Standard |
| 20 | 1 | Bouchon de vidange | | Standard |
| 21 | 1 | Axe moleté | | |
| 22 | 1 | Écrou | | Standard |
| 23 | 1 | Couvercle | EN AB-43 000 | |
| 24 | 1 | Joint feutre | | Standard |
| 25 | 16 | Vis à tête hexagonale | | Standard |
| 26 | 1 | Bague entretoise | E 295 | |
| 27 | 2 | Cales | | |
| 28 | 6 | Rondelle | | |

- **Vocabulaire & terminologie officielle (p.104–106)** : extrudeuse, boudineuse, barres de savon, module, réducteur à roue et vis sans fin, demi-carters, boulons, engrenage gauche, vis sans fin, roue creuse, guidage des arbres, roulements, fourreau, cône d'extrusion, vis d'extrusion, trémie d'alimentation, nez de sortie (filière), grille de protection, pied de positionnement, plan de coupe, plaquette, axe moleté, bague entretoise, joint feutre, voyant niveau d'huile, bouchon de vidange, cales, anneau élastique pour arbre.

---

###### Activité 2.1 (p.107–108)

- **Système / support d'étude** : assemblage du carter inférieur (4) et du carter supérieur (8) du réducteur.
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **R.PRO**, **CREA**.
- **Mise en situation — « I. Situation déclenchante » (p.107, encadré, verbatim)** :

> Pour s'adapter aux conditions d'utilisation, les réducteurs à engrenages doivent être robustes afin de résister aux conditions extrêmes (Corrosion, fonctionnement en permanence, poussière, etc…)
>
> **Comment peut-on mener une étude des liaisons qui répond à ces conditions ?**

- **Consigne de sécurité (p.107, en rouge, verbatim)** : « Le réducteur à roue et vis sans fin étant fourni, respecter les règles de sécurité durant le déroulement de l'activité. »
- **Ressources fournies** : « Après observation et manipulation du réducteur et par référence à son dossier technique. » ; dessin d'ensemble p.105 et nomenclature p.106 ; **p.108** deux vues du dessin (coupe **C-C** vue de dessus, et vue de face avec les traces de coupe **C**–**C**) portant les repères **15**, **28**, **14**, **4**, **5**, **8** et le repère d'axes **o, x, y, z**.
- **Données numériques de l'énoncé** : repères (4), (8), (5), (10), (21), (23) ; six degrés de liberté Tx, TY, Tz, Rx, Ry, Rz.
- **Travail demandé** :
  1. **(p.107)** « Donner la fonction globale du réducteur. » (1 ligne)
  2. **(p.107)** « Étude de l'assemblage du carter inférieur (4) par rapport au carter supérieur (8) » — graphe imprimé entre deux cases **4** et **8** :

     | Ligne du graphe | Éléments proposés |
     | --- | --- |
     | Ligne du haut | c \| r \| dé \| a \| di |
     | Ligne du bas (chaque terme surmonté d'une barre = complément) | c \| r \| dé \| a \| di |

     - a. « Entourer sur le graphe les éléments qui caractérisent cette liaison. »
     - b. « Démonter doucement le carter supérieur (8), puis identifier la nature des surfaces de contact entre les deux carters (4) et (8). Cocher la bonne réponse. » — deux cases à cocher : **Cylindrique** / **Plane**.
     - c. « Les pieds de positionnement (5) étant enlevés. Indiquer les mouvements supprimés entre les deux carters (4) et (8). » — tableau vierge à six colonnes : **Tx | TY | Tz | Rx | Ry | Rz**.
     - d. « En présence des pieds de positionnement (5) entre (4) et (8). Indiquer les mouvements supprimés entre les deux carters. » — second tableau vierge identique : **Tx | TY | Tz | Rx | Ry | Rz**.
     - e. « Donner le rôle de l'élément (5). » (2 lignes)
     - f. **(p.108)** « Sur les deux vues du dessin ci-dessous, colorier par différentes couleurs les éléments de fixation (Maintien), les éléments de position et les surfaces de contact. »
     - g. **(p.108)** « Compléter le tableau suivant en indiquant les éléments et les surfaces participant aux assemblages: »

       | Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
       | --- | --- | --- |
       | Couvercle (23) / carters (4,8) | *(2 lignes vierges)* | *(2 lignes vierges)* |
       | Axe moleté (21) / plaquette (10) | *(2 lignes vierges)* | *(2 lignes vierges)* |

     - h. **(p.108)** « Remonter le carter supérieur (8) et ranger le matériel. »
- **Vocabulaire & terminologie officielle** : réducteurs à engrenages, conditions extrêmes (corrosion, fonctionnement en permanence, poussière), étude des liaisons, fonction globale, dossier technique, nature des surfaces de contact (cylindrique / plane), pieds de positionnement, mouvements supprimés, éléments de fixation (Maintien), éléments de position, mise en position (MIP), maintien en position (MAP).

---

###### Activité 2.2 (p.109–110)

- **Système / support d'étude** : liaison encastrement entre la roue creuse (9) et l'arbre (6) du réducteur, et son réglage axial.
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **R.PRO**, **CREA**.
- **Mise en situation — « I. Situation problème » (p.109, encadré, verbatim)** :

> La roue creuse nécessite un réglage axial pour assurer la portée correcte des dents
>
> **Quelle solution peut-on choisir pour réaliser ce réglage ?**

- **Ressources fournies** :
  - **p.109** — texte de cadrage : « Analyse de la solution constructive relative à la liaison encastrement entre la roue creuse (9) et l'arbre (6). Solution technologique : » suivi d'un **dessin en coupe de l'arbre (6) équipé**, repéré : **13, 27', 8, 12, 26, 9, 7, 6, 12', 27, 23** (noter les repères primés 27' et 12', qui désignent la seconde occurrence des cales (27) et du roulement à rouleaux coniques (12)).
  - **p.110** — dessin de la nouvelle solution à compléter, **Echelle:1:1**, repères **13, 27, 8, 12, 9, 7, 6, 12', 23** + une flèche légendée « **Cales** » ; QR code **DWG**.
- **Données numériques de l'énoncé** : repères (9), (6), (1), (12), (12'), (27), (27'), (7), (8), (13), (23), (26) ; échelle **1:1** du dessin p.110.
- **Travail demandé** :
  1. **(p.109)** « Compléter le F.A.S.T partiel suivant en indiquant les solutions constructives relatives aux fonctions techniques: » — diagramme imprimé, fonction encadrée « **Assemblage Roue creuse (9) / Arbre (6)** » :

     | Fonction technique | Solution constructive |
     | --- | --- |
     | Lier en rotation | *(2 lignes vierges)* |
     | Lier en translation | *(2 lignes vierges)* |

  2. **(p.110)** « Par quoi est assuré le réglage : »
     - a. « du jeu interne des roulements (12) et (12')? » (1 ligne)
     - b. « de la position axiale de la roue creuse (9) par rapport à la vis sans fin (1)? » (1 ligne)
  3. **(p.110)** « Pour donner plus de performance au réducteur, en évitant le réglage simultané , on propose de modifier partiellement la solution existante par une autre qui assure l'encastrement de la roue creuse (9) avec l'arbre (6) et son réglage axial.  Compléter le F.A.S.T partiel de la nouvelle solution. » — diagramme imprimé, fonction encadrée « **Assemblage Roue creuse (9) / Arbre (6)** » :

     | Fonction technique | Solution constructive |
     | --- | --- |
     | Lier en rotation | Clavette // + rainure *(case pré-remplie)* |
     | Lier en translation | *(2 lignes vierges)* |

  4. **(p.110)** « Compléter à l'échelle de dessin la nouvelle solution. » — « **NB : Utiliser des composants normalisés.** » *(dessin à l'échelle 1:1)*
  5. **(p.110)** [le manuel imprime « **5-** », seul cas de la tranche] « Refaire le même travail en utilisant le logiciel 2D approprié. » *(QR code **DWG**)*
- **Vocabulaire & terminologie officielle** : réglage axial, portée (correcte) des dents, liaison encastrement, solution technologique, F.A.S.T partiel, lier en rotation / lier en translation, clavette // (parallèle) + rainure, jeu interne des roulements, position axiale, réglage simultané, cales, composants normalisés, logiciel 2D.

---

###### Activité 2.3 (p.111–112)

- **Système / support d'étude** : guidage en rotation de la vis sans fin (1) du réducteur, et son remplacement par des roulements à billes à contact oblique.
- **Compétences affichées** : CD 2.2, CD 3.8. Pastilles : **COOP**, **R.PRO**, **CREA**.
- **Mise en situation — « I. Situation problème » (p.111, encadré, verbatim)** :

> Une inspection des roulements (19) avec la technologie des ultrasons, permet de détecter une défaillance précoce.
>
> Cette défaillance est une usure repérée au niveau du chemin des éléments roulants.
>
> **Comment peut-on remédier à ce problème ?**

- **Consigne de sécurité (p.111, en rouge, verbatim)** : « Respecter les règles de sécurité durant le déroulement de l'activité. »
- **Ressources fournies** : « Après observation et manipulation du réducteur et par référence à son dossier technique. » ; **p.112** schéma vierge arbre + deux paliers à compléter ; dessin en coupe du réducteur à compléter (**Echelle:3:4**) portant les repères **9**, **3**, **1**, **4**, **18** et les deux roulements repérés **R₁** et **R₂**, déjà tracés en coupe ; QR code **DWG**.
- **Données numériques de l'énoncé** : repères (19), (1), (4), (3), (9), (18), R1, R2 ; échelle **3:4** du dessin p.112.
- **Travail demandé** (titre imprimé : « **Étude du guidage en rotation de la vis sans fin (1)** ») :
  1. **(p.111)** « Démonter le couvercle (4) puis la vis sans fin (1) et identifier le type de roulements choisi par le constructeur ? » (2 lignes)
  2. **(p.111)** « Critiquer le choix et le montage de ces roulements. » (7 lignes)
  3. **(p.111)** « L'étude faite sur l'usure des chemins des éléments roulants, exige le remplacement de ces roulements par une autre paire à billes à contact oblique. Quel type de montage faut-il adopter ? Justifier votre choix. » (8 lignes)
  4. **(p.112)** « Compléter le schéma ci-dessous par les symboles des roulements et les arrêts en translation des bagues intérieures et extérieures. » *(schéma vierge : arbre + deux paliers hachurés)*
  5. **(p.112)** « Compléter à l'échelle du dessin ci-dessous : »
     - « La représentation de la nouvelle solution de guidage de la vis sans fin (1) par les roulements R1 et R2 ; »
     - « L'étanchéité du réducteur ; »
     - « Les tolérances des portées des roulements et du joint. »
     - « **NB :** Utiliser des composants normalisés. »
  6. **(p.112)** « Refaire le même travail en utilisant le logiciel 2D approprié. » *(QR code **DWG**)*
- **Vocabulaire & terminologie officielle** : inspection par ultrasons, défaillance précoce, usure, chemin des éléments roulants, guidage en rotation, roulements à billes à contact oblique, type de montage, symboles des roulements, arrêts en translation des bagues intérieures et extérieures, étanchéité, tolérances des portées (des roulements et du joint), composants normalisés, logiciel 2D.

##### Bornes de scope observées — p.87–112

- ✅ **INCLUS** — traité explicitement, sur deux supports réels (tête universelle de fraiseuse MILKO 14 ; réducteur à roue et vis sans fin d'une extrudeuse de savon) :
  - Lecture d'un **dessin d'ensemble** coté et **échelonné** (2:5, 1:1, 3:4) avec **nomenclature** complète (50 puis 28 repères) et nomenclatures partielles (51–53, 54–62, 63–64).
  - **Caractérisation d'une liaison** par le graphe imprimé **c / r / dé / a / di** et leurs compléments barrés (p.92 entre 49 et 36 ; p.107 entre 4 et 8).
  - **Analyse d'assemblages** : mise en position (MIP) / maintien en position (MAP) ; **mobilités supprimées** exprimées en **Tx, Ty, Tz, Rx, Ry, Rz** ; nature des surfaces de contact (plane/cylindrique) ; nombre de mobilités supprimées.
  - **Solutions constructives d'encastrement** rencontrées ou proposées : clavette parallèle + rainures, cannelures, épaulement + anneau élastique pour arbre, lardons + rainures, tirant, tenons d'entraînement, goupilles coniques, pieds de positionnement, vis/écrous/rondelles (Grower, plate, frein MB), écrous à encoches type KM, cales de réglage.
  - **Choix argumenté d'une solution** : diagramme **F.A.S.T. partiel** (fonction → solution) et **grille de critères pondérée 0-3** (précision de MIP, actions transmissibles, fiabilité, maintenabilité, encombrement, esthétique, coût).
  - **Guidage en rotation par roulements** : identification du type (billes à contact radial, rouleaux coniques, butée/douille à aiguilles), **montage en « X » / en « O »**, réglage du jeu de fonctionnement et du jeu interne, différence de dimensions entre deux roulements, arrêts en translation des bagues, lubrification (type de lubrifiant, graisseur, joint feutre, voyant de niveau d'huile), étanchéité et **tolérances des portées**.
  - **Schéma cinématique** à compléter par les **symboles normalisés** des liaisons et les repères des pièces (p.94).
  - **CAO** : assemblage 3D sous **SolidWorks** (nommé p.96 seulement ; la p.101 dit « le modeleur 3D **approprié** »), reprise en **2D / DWG** (p.110, p.112) ; ressources numériques par QR codes (PDF, animation, réalité augmentée, 3D, vidéo, DWG).
- ⛔ **EXCLU / seulement mentionné dans p.87–112** :
  - **Aucun encadré de cours, de synthèse, de « Retenir » ou de définition** : c'est un **manuel d'activités**. Tous les tableaux, graphes, F.A.S.T. et schémas sont imprimés **vierges**, à remplir par l'élève ; aucun corrigé n'est donné.
  - **Aucun tableau normalisé des liaisons mécaniques** (nom de la liaison / degrés de liberté / symbole / exemple) ni **aucune classe d'équivalence** dans cette tranche : les degrés de liberté n'apparaissent que sous forme de colonnes vides Tx…Rz à cocher (p.93, p.107). *(Le manuel en porte bien une : la **Synthèse du thème, p.127–128**, transcrite plus bas — elle donne les définitions de liaison, d'assemblage et de guidage en rotation que ces pages font seulement manipuler.)*
  - **Aucun calcul** : pas de dimensionnement, pas de durée de vie de roulement, pas de charge chiffrée, pas de rapport de transmission calculé (les nombres de dents sont donnés en nomenclature, jamais exploités numériquement ici).
  - Le repère **65** (p.101) n'est nomenclaturé nulle part (la nomenclature de la tête s'arrête à 64) ; les bulles laissées vides des vues éclatées (p.95, p.96, p.103) sont, elles, à renseigner par l'élève. *(La vue éclatée de la p.99 est, à l'inverse, entièrement repérée : 62, 63, 37, 28, 38, 64.)*
  - Les désignations des roulements **12, 40 et 45** de la tête universelle sont imprimées en pointillés (à identifier par l'élève), donc **non renseignées par la source**.
  - La séquence annoncée p.87 (« Conception assistée par ordinateur (CAO) ») n'est pas traitée comme une leçon : elle n'apparaît que par consignes ponctuelles d'usage d'un modeleur 3D / d'un logiciel 2D.
  - Le contenu des ressources derrière les QR codes (animations, réalité augmentée, fichiers 3D/DWG/PDF) n'est pas transcriptible depuis la page.

##### Activité 3 — Chariot élévateur à trois roues · Présentation du support d'activité (p.113–116)

- **Système / support d'étude** : chariot élévateur à trois roues (chariot de manutention
  électrique), et plus précisément son **mécanisme de traction** (dessin d'ensemble p.114,
  échelle 1:2). Le même chariot sert de support aux quatre sous-activités 3.1 à 3.4 (p.117–126).
- **Compétences affichées** : **aucune** — les pages 113 à 116 ne portent pas de badge CD ;
  les badges « CD 2.2 / CD 3.8 » n'apparaissent qu'à partir de la p.117.
- **Bandeau de page** : « TYPOLOGIE DES ASSEMBLAGES - ASSEMBLAGE » (p.113, 114, 115, 116).
- **Titre imprimé** : pastille orange « Activité 3 » (p.113) + cartouche rouge
  « *Chariot élévateur à trois roues* » ; sous-titre bleu « Présentation du support d'activité ».
- **Structure imprimée de l'activité** : 1. Mise en situation (p.113) · 2. Dessin d'ensemble
  (p.114) · 3. Nomenclature (p.115–116).

- **Mise en situation** (texte intégral, p.113) :

  > Le chariot de manutention ci-contre est destiné au chargement-déchargement des palettes.
  > Ce chariot élévateur à trois roues est actionné par trois moteurs électriques alimentés par
  > une batterie 48v [sic] :
  > - Un moteur de traction qui entraîne la roue arrière motrice (44), pour déplacer le chariot,
  >   grâce au mécanisme de traction ;
  > - Un moteur de levée qui actionne un système hydraulique pour soulever ou déposer une charge ;
  > - Un moteur de direction de puissance 0,85 kW (voir schéma cinématique incomplet).

- **Ressources fournies** :
  - **Photographie légendée du chariot** (p.113) — repères textuels portés par flèches :
    « Rails de guidage de la charge », « Poste du conducteur », « Fourches »,
    « Roue arrière motrice ». Chariot à mât de levage avec fourches à l'avant, poste de conduite
    assis à l'arrière, roue arrière unique sous le contrepoids.
  - **Vue 3D écorchée du mécanisme de traction** (p.113) — le carter cylindrique est coupé pour
    montrer le train d'engrenages ; pièces repérées sur la vue :
    « Pignon conique (29) », « Roue conique (37) », « Pignon arbré (5) », « Bâti (46) »,
    « Roue dentée (12) », « Roue dentée (22) », « Roue arrière motrice (44) ».
  - **QR code « Vid »** (ressource vidéo) en bas de p.113.
  - **Dessin d'ensemble p.114** — coupe du mécanisme de traction. Cartouche :
    « Echelle: 1:2 » [sic, sans accent] + symbole de projection européenne ;
    désignations « Mécanisme de traction » / « Chariot élévateur à trois roues ».
    Annotations portées hors cadre : « Côté moteur de traction » (en haut, vers 50/49),
    « Poulie de freinage » (→ 31), « Partie fixée sur le châssis du chariot » (→ zone du 38),
    « Roue arrière motrice » (→ 44). **QR code « PDF »** (dossier technique).
    Repères débités sur le dessin : en haut 51, 50, 49, 27, 28, 29 ; colonne de gauche
    (haut → bas) 52, 26, 25, 24, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18,
    48, 19 ; en bas 20, 21, 22, 23, 46 ; colonne de droite (haut → bas) 30, 53, 54, 31, 47, 32,
    33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45. Les 54 repères de la nomenclature sont
    tous présents sur le dessin.
  - **Nomenclature p.115–116** (54 repères), reproduite ci-dessous.

- **Données numériques de l'énoncé** (p.113 à p.116) :
  - batterie 48v [sic] ; moteur de direction : puissance **0,85 kW** ;
  - arbre d'entrée (27) : **N27 = 3000 tr/min** ; arbre moteur (51) : **Nm = 3000 tr/min** ;
  - dentures : pignon arbré (5) **Z5 = 17 dents** ; roue dentée (12) **Z12 = 60 dents** ;
    roue dentée (22) **Z22 = 85 dents** ; pignon conique (29) **Z29 = 16 dents** ;
    roue conique (37) **Z37 = 64 dents** ;
  - roue arrière motrice (44) : **diamètre d = 180 mm** ;
  - entretoises : (23) **L = 25**, (42) **L = 12** ;
  - anneaux élastiques pour alésage : **45 x 1,75** (rep. 6), **55 x 2** (rep. 20) ;
  - joint torique **21,89 x 2,62** (rep. 9) ; joints à lèvres type AS **35 x 47 x 7** (rep. 43)
    et **28 x 47 x 7** (rep. 47) ;
  - clavettes forme A : **8 x 7 x 18** (rep. 17 et 50), **6 x 6 x 20** (rep. 32),
    **6 x 6 x 21** (rep. 33) ;
  - visserie : ISO 4017 M8 x 20 (rep. 2, ×5) et M6 x 20 (rep. 14, ×5) ; ISO 4762 M5 x 10
    (rep. 24 ×4 et rep. 36 ×4), M8 x 22 (rep. 38, ×7), M8 x 16 (rep. 39, ×6), M10 x 20
    (rep. 52, ×6) ; ISO 4026 M4-6 (rep. 8) ; écrous ISO 4032 M12-08 (rep. 30) et M16-08
    (rep. 34) ; écrou à encoches ISO 2982-24 (rep. 18) ; rondelles W 8 (rep. 41, ×6) ;
  - échelle du dessin d'ensemble : **1:2**.

**Nomenclature — « Mécanisme de traction », repères 1 à 27 (p.115)**

En-têtes imprimés : `Rep. | Nbr. | Désignation | Matière | Observation`.
La colonne **Observation est vide sur la totalité de la nomenclature** (p.115 et p.116).
Convention de transcription : `—` = case vide dans la source.

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Bâti partie supérieure | EN-GJL-200 | — |
| 2 | 5 | Vis à tête hexagonale ISO 4017 – M8 x 20 | 25 Cr Mo 4 | — |
| 3 | 1 | Roulement à une rangée de billes à contact radial | — | — |
| 4 | 1 | Bouchon de protection | — | — |
| 5 | 1 | Pignon arbré : Z5 = 17 dents | — | — |
| 6 | 1 | Anneau élastique pour alésage, 45 x 1,75 | C 60 | — |
| 7 | 1 | Roulement à une rangée de billes à contact radial | — | — |
| 8 | 1 | Vis sans tête à six pans creux à bout plat ISO 4026, M4-6 | 25 Cr Mo 4 | — |
| 9 | 1 | Joint torique 21,89 x 2,62. | — | — |
| 10 | 1 | Axe intermédiaire | C 35 | — |
| 11 | 1 | Couvercle de protection | — | — |
| 12 | 1 | Roue dentée : Z12 = 60 dents | — | — |
| 13 | 1 | Bague extérieure | — | — |
| 14 | 5 | Vis à tête hexagonale ISO 4017 – M6 x 20 | 25 Cr Mo 4 | — |
| 15 | 1 | Couvercle | E 360 | — |
| 16 | 1 | Bouchon de remplissage | Acier | — |
| 17 | 1 | Clavette forme A, 8 x 7 x 18 | C 35 | — |
| 18 | 1 | Écrou à encoches ISO 2982-24 | — | — |
| 19 | 1 | Roulement à une rangée de billes à contact radial | — | — |
| 20 | 1 | Anneau élastique pour alésage, 55 x 2 | C 60 | — |
| 21 | 1 | Bouchon de vidange | Acier | — |
| 22 | 1 | Roue dentée : Z22 = 85 dents | — | — |
| 23 | 1 | Entretoise : L = 25 | C 60 | — |
| 24 | 4 | Vis à tête cylindrique à six pans creux ISO 4762 – M5 x 10 | 25 Cr Mo 4 | — |
| 25 | 1 | Boîtier | EN-GJL-200 | — |
| 26 | 1 | Bague entretoise | E 360 | — |
| 27 | 1 | Arbre d'entrée N27 = 3000 tr/min | — | — |

**Nomenclature (suite) — repères 27 à 54 (p.116)**

La p.116 **répète la ligne 27** en tête de tableau (dernière ligne de la p.115 = première ligne
de la p.116), puis enchaîne sur 28 → 54.

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 27 | 1 | Arbre d'entrée N27 = 3000 tr/min | — | — |
| 28 | 1 | Couvercle | E 360 | — |
| 29 | 1 | Pignon conique :Z29 = 16 dents [sic] | — | — |
| 30 | 1 | Écrou hexagonal ISO 4032 – M12 - 08 | — | — |
| 31 | 1 | Poulie de freinage | — | — |
| 32 | 1 | Clavette forme A, 6 x 6 x 20 | C 35 | — |
| 33 | 1 | Clavette forme A, 6 x 6 x 21 | C 35 | — |
| 34 | 1 | Ecrou hexagonal ISO 4032 – M16 - 08 [sic] | — | — |
| 35 | 1 | Roulement à une rangée de billes à contact radial | — | — |
| 36 | 4 | Vis à tête cylindrique à six pans creux ISO 4762 – M5 x 10 | 25 Cr Mo 4 | — |
| 37 | 1 | Roue conique : Z37 = 64 dents | — | — |
| 38 | 7 | Vis à tête cylindrique à six pans creux ISO 4762 – M8 x 22 | 25 Cr Mo 4 | — |
| 39 | 6 | Vis à tête cylindrique à six pans creux ISO 4762 – M8 x 16 | 25 Cr Mo 4 | — |
| 40 | 1 | Axe (porte roue) | Acier | — |
| 41 | 6 | Rondelle – W 8 | — | — |
| 42 | 1 | Entretoise : L = 12 | C 60 | — |
| 43 | 1 | Joint à lèvres, type AS, 35 x 47 x 7 | — | — |
| 44 | 1 | Roue arrière motrice : diamètre d=180mm | — | — |
| 45 | 1 | Roulement à aiguilles | — | — |
| 46 | 1 | Bâti partie inférieure | EN-GJL-200 | — |
| 47 | 1 | Joint à lèvres, type AS, 28 x 47 x 7 | — | — |
| 48 | 1 | Rondelle frein à longuettes | — | — |
| 49 | 1 | Roulement à une rangée de billes à contact radial | — | — |
| 50 | 1 | Clavette forme A, 8 x 7 x 18 | C 35 | — |
| 51 | [?] | Arbre moteur Nm = 3000 tr/min | — | — |
| 52 | 6 | Vis à tête cylindrique à six pans creux ISO 4762 – M10 x 20 | — | — |
| 53 | 1 | Cale | — | — |
| 54 | 1 | Couvercle | E 360 | — |

- **Travail demandé** : aucun sur p.113–116 — ces quatre pages sont le **dossier technique**
  (support) commun aux activités 3.1 à 3.4.
- **Vocabulaire & terminologie officielle** : chariot de manutention ; chariot élévateur à trois
  roues ; palette ; fourches ; rails de guidage de la charge ; poste du conducteur ; roue arrière
  motrice ; moteur de traction / de levée / de direction ; mécanisme de traction ; système
  hydraulique ; batterie ; schéma cinématique ; dessin d'ensemble ; nomenclature ; repère ;
  pignon arbré ; pignon conique ; roue conique ; roue dentée ; bâti (partie supérieure /
  inférieure) ; boîtier ; couvercle ; poulie de freinage ; axe (porte roue) ; arbre d'entrée ;
  arbre moteur ; entretoise ; bague entretoise ; bague extérieure ; anneau élastique pour
  alésage ; rondelle frein à longuettes ; écrou à encoches ; joint torique ; joint à lèvres type
  AS ; roulement à une rangée de billes à contact radial ; roulement à aiguilles ; clavette
  forme A ; bouchon de remplissage / de vidange / de protection ; cale ; échelle.

##### Activité 3.1 — Les assemblages (p.117–119)

- **Titre imprimé** : pastille « *Activité 3.1* » seule. Le bandeau des p.117–119 porte
  « TYPOLOGIE DES ASSEMBLAGES » **sans sous-titre** ; le titre « Les assemblages » est celui du
  sommaire (p.5).
- **Système / support d'étude** : chariot élévateur à trois roues — dossier technique p.113–116
  (dessin d'ensemble du mécanisme de traction + nomenclature).
- **Compétences affichées** : **CD 2.2** et **CD 3.8** (badges en tête de p.117, p.118, p.119).
  Pictogrammes de démarche imprimés en tête de p.117 : « **R. PRO** » (tête verte) et
  « **DECI** » (tête violette).
- **Mise en situation** — encadré « I. Situation déclenchante » (p.117), verbatim :

  > La résistance, la stabilité et la durée de vie d'un tel système, sont le résultat d'une
  > analyse minutieuse et critique de ses différentes liaisons et en particulier ses assemblages.
  > Elles sont les critères de mesure du niveau de sa performance.
  > **Examinons le fonctionnement du chariot élévateur et faisons une analyse critique qui
  > dévoile le niveau de sa performance.**

- **Ressources fournies** :
  - Dossier technique du chariot élévateur à trois roues (dessin d'ensemble p.114 + nomenclature
    p.115–116).
  - **Actigramme A-0 partiellement imprimé** (p.117) : boîte centrale **vide** (à compléter) ;
    deux entrées fléchées par le haut, imprimées — « Energie électrique et hydraulique » [sic,
    sans accent] et « Consigne du conducteur » ; à gauche, deux lignes de pointillés (entrée à
    compléter) ; à droite, « Signalisation », puis deux lignes de pointillés (sortie à compléter),
    puis « Bruit » ; sous la boîte, la mention **« Chariot élévateur »** reliée par une flèche
    montante.
  - **Dessin partiel en coupe** (p.117, à droite) de la liaison axe (40) / roue arrière motrice
    (44) : repères **39, 40, 41, 44** ; repère d'axes tracé au-dessous — **y** vers le haut,
    **x** vers la droite, **Oz** sortant (cercle pointé).
  - **Schéma cinématique minimal incomplet** du mécanisme de traction (p.119, question i.) :
    blocs rectangulaires « Moteur de traction » et « Moteur de direction » ; à gauche
    « **Courronne** de direction du chariot » [sic] ; deux blocs hachurés « Châssis du chariot »
    (gauche et droite) ; cadre en trait interrompu portant l'annotation « **Zone d'étude** » ;
    en bas, hachurage « **Sol** ». Repères annotés sur le schéma : **51, 27, 29, 31, 37, 5, 12,
    22, 40, 44**.
- **Données numériques de l'énoncé** : repères du dossier technique convoqués — arbre moteur
  (51), arbre d'entrée (27), pignon conique (29), pignon arbré (5), roue conique (37), roue
  dentée (22), roue dentée (12), axe (40), roue arrière motrice (44), poulie de freinage (31),
  vis (39) ×6, rondelle (41). Tableaux de degrés de liberté à 6 colonnes : **Tx | TY | Tz | Rx |
  Ry | Rz** (notation exacte du manuel, « TY » avec Y majuscule).
- **Travail demandé** (chapeau imprimé : « En se référant au dossier technique du chariot
  élévateur à trois roues. ») :
  1. **Compléter l'actigramme de niveau A-0 du chariot.** (p.117)
  2. **Étude de l'assemblage de l'axe (40) et la roue arrière motrice (44).** (p.117–118) :
     - a. **Colorier sur le dessin partiel ci-contre les surfaces de contacts entre (40) et
       (44).** (p.117)
     - b. **Identifier la nature des surfaces de contacts (Cocher les cases correspondantes).**
       (p.117) — quatre libellés encadrés, chacun suivi d'une case à cocher :
       « Surface cylindrique » · « Surface conique » · « Surface plane » · « Méplat ».
     - c. **Indiquer les mouvements supprimés par la surface de contact plane.** (p.118) —
       tableau vide à remplir : `Tx | TY | Tz | Rx | Ry | Rz`.
     - d. **Indiquer les mouvements supprimés par les surfaces de contact plane et cylindrique.**
       (p.118) — second tableau vide identique : `Tx | TY | Tz | Rx | Ry | Rz`.
     - e. **Combien reste de degrés de liberté à éliminer, pour avoir une liaison encastrement?
       Par quel composant(s) est (sont) éliminé(s) ?** (p.118, deux lignes de pointillés)
     - f. **Mettre une croix devant la ou les bonnes réponses.** (p.118) — quatre propositions,
       chacune suivie d'une case :
       - « La vis (39) assure le maintien en position »
       - « Les surfaces de contact assurent la mise en position »
       - « Les vis (39) éliminent les 6 degrés de libertés » [sic]
       - « Les vis (39) éliminent 1 seul degré de liberté »
     - g. **Compléter le tableau ci-dessous par les solutions constructives qui assurent les
       fonctions techniques permettant la transmission du mouvement de l'arbre (27) à la roue
       arrière motrice (44).** (p.118) — tableau à deux colonnes,
       `Fonction technique | Processeurs/Solution constructive`, colonne de droite entièrement
       en pointillés à remplir ; les 11 fonctions techniques imprimées sont, dans l'ordre :

       | # | Fonction technique (imprimée) | Processeurs/Solution constructive |
       | --- | --- | --- |
       | 1 | Convertir l'énergie électrique en énergie mécanique | (à compléter) |
       | 2 | Lier l'arbre moteur (51) à l'arbre d'entrée (27) | (à compléter) |
       | 3 | Guider en rotation l'arbre (27) | (à compléter) |
       | 4 | Lier le pignon conique (29) à l'arbre d'entrée (27) | (à compléter) |
       | 5 | Transmettre le mouvement de rotation de l'arbre (27) au pignon arbré (5) | (à compléter) |
       | 6 | Guider en rotation le pignon arbré (5) | (à compléter) |
       | 7 | Encastrer la roue conique (37) au pignon arbré (5) | (à compléter) |
       | 8 | Transmettre le mouvement de rotation du pignon arbré (5) à l'axe (40) | (à compléter) |
       | 9 | Encastrer la roue dentée (22) à l'axe (40) | (à compléter) |
       | 10 | Guider en rotation l'axe (40) | (à compléter) |
       | 11 | Lier l'axe (40) à la roue arrière motrice (44) | (à compléter) |

     - h. **Compléter le tableau suivant en indiquant les éléments, les formes et les surfaces
       participant aux assemblages:** (p.119) — tableau
       `Assemblage | Mise en position (MIP) | Maintien en position (MAP)`, trois lignes
       imprimées, colonnes MIP et MAP en pointillés (deux lignes chacune) :

       | Assemblage (imprimé) | Mise en position (MIP) | Maintien en position (MAP) |
       | --- | --- | --- |
       | Pignon conique (29) / arbre d'entrée (27) | (à compléter) | (à compléter) |
       | Pignon conique (37) / pignon arbré (5) [sic — la nomenclature p.116 désigne le rep. 37 « Roue conique »] | (à compléter) | (à compléter) |
       | Pignon arbré (5) / poulie de freinage (31) | (à compléter) | (à compléter) |

     - i. **Compléter le schéma cinématique minimal du mécanisme de traction.** (p.119)
- **Encadrés officiels (verbatim)** : l'unique encadré de l'activité 3.1 est la
  « I. Situation déclenchante » ci-dessus (p.117). Aucun encadré « Retenir » sur p.117–119.
- **Vocabulaire & terminologie officielle** : liaison ; assemblage ; actigramme de niveau A-0 ;
  matière d'œuvre / consigne / énergie électrique et hydraulique / signalisation / bruit ;
  surface de contact (cylindrique, conique, plane, méplat) ; degré de liberté ; mouvements
  supprimés ; Tx, TY, Tz, Rx, Ry, Rz ; liaison encastrement ; mise en position (MIP) ; maintien
  en position (MAP) ; fonction technique ; processeur / solution constructive ; encastrer ;
  guider en rotation ; lier ; transmettre le mouvement de rotation ; schéma cinématique
  minimal ; châssis ; couronne de direction ; zone d'étude.

##### Activité 3.2 — Guidage en rotation [de la roue avant] (p.120–122)

- **Titre imprimé** : pastille « *Activité 3.2* » (p.120 puis rappelée p.121). Les bandeaux des
  p.120, 121, 122 portent « TYPOLOGIE DES ASSEMBLAGES » **sans sous-titre** ; le titre
  « Guidage en rotation » est celui du sommaire (p.5). Le titre de travail imprimé en gras sur
  p.121 est : « **Étude du guidage en rotation de la roue avant du chariot élévateur à trois
  roues** ».
- **Système / support d'étude** : **mécanisme de roue avant** du chariot élévateur à trois roues
  (dessin d'ensemble propre, p.120, échelle 1:2) — support **distinct** du mécanisme de traction
  de l'activité 3.1, avec sa **propre nomenclature (repères 55 à 68)**.
- **Compétences affichées** : **CD 2.2** et **CD 3.8** (p.120, 121, 122). Pictogrammes en tête de
  p.121 : « **R. PRO** » et « **CREA** ».
- **Mise en situation** — encadré « I. Situation déclenchante » (p.121), verbatim :

  > Le constructeur a utilisé les roulements (63) pour le guidage en rotation des deux roues
  > avant (56).
  > **Comment analyser et interpréter le guidage en rotation des roues avant ?**

- **Ressources fournies** :
  - **1. Dessin d'ensemble** (p.120) : coupe du mécanisme de roue avant, repères débités
    68, 67, 66, 65, 64, 63, 62 (côté gauche/bas) et 55, 56, 57, 58, 59, 60, 61 (côté droit).
    Cartouche imprimé sous la nomenclature : « Echelle: 1:2 » + symbole de projection
    européenne ; désignations « **Mécanisme roue avant** » / « Chariot élévateur à trois roues ».
    En-têtes de la nomenclature imprimés **en bas du tableau** (convention dessin) :
    `Rep. | Nb. | DESIGNATION | MATIERE | Observation` [sic, DESIGNATION et MATIERE sans
    accents, « Nb. » au lieu de « Nbr. »], et les lignes se lisent **de bas en haut** (55 → 68).
  - **Schéma d'arbre/moyeu vierge** (p.121, question d.) : représentation en coupe d'un arbre
    plein entre deux portées de moyeu hachurées, sans symbole de roulement — à compléter.
  - **Logiciel « PyVot0.6 »** + copie d'écran du logiciel (p.122) : barre de menus
    « Fichier / Affichage / Insertion / Action / Aide », palettes « Éléments / Analyse »,
    « Roulements », « Arrêts », « Joints », sélecteur « Taille de roulement : petit / grand »,
    onglets « à billes / à rouleaux », vignettes de roulements, et un cadre
    « Cahier des Charges Fonctionnel » avec « Efforts sur l'arbre » (intensité et répartition,
    graduations « très faible »), « Coût admissible », « Lubrification - Etanchéité »,
    « Mobilité bagues/charge radiale » (« Bague tournante par rapport à la charge Radiale » :
    boutons « Intérieure » / « Extérieure »).
  - **QR code « ZIP »** en bas de p.122 (ressource logicielle à télécharger).
- **Données numériques de l'énoncé** : roue avant (56) **diamètre d = 180 mm** ; roulements (63)
  au nombre de **2** ; vis ISO 4017 M10x30 (rep. 66, ×4) ; vis ISO 4762 M8x25 (rep. 57, ×5) ;
  rondelles W10 (rep. 67, ×4), W8 (rep. 58, ×5), W12 (rep. 60) ; écrou hexagonal M12 (rep. 59) ;
  anneau élastique pour alésage **55 x 2** (rep. 64) ; échelle du dessin **1:2**.

**Nomenclature — « Mécanisme roue avant », repères 55 à 68 (p.120)**

Transcrite ici de 55 à 68 (le manuel l'imprime dans l'ordre inverse, 68 en haut).
Colonne **Observation vide** sur toutes les lignes ; `—` = case vide dans la source.

| Rep. | Nb. | DESIGNATION | MATIERE | Observation |
| --- | --- | --- | --- | --- |
| 55 | 1 | Châssis | EN-GJL-200 | — |
| 56 | 1 | Roue avant : diamètre d=180mm | — | — |
| 57 | 5 | Vis à tête cylindrique à six pans creux ISO 4762 - M8x25 | 25 Cr Mo 4 | — |
| 58 | 5 | Rondelle - W8 | — | — |
| 59 | 1 | Ecrou hexagonal M12 [sic] | — | — |
| 60 | 1 | Rondelle - W12 | — | — |
| 61 | 1 | Bague d'appui | S 275 | — |
| 62 | 1 | Bague entretoise | S 275 | — |
| 63 | 2 | Roulement à une rangée de billes à contact radial | — | — |
| 64 | 1 | Anneau élastique pour alésage, 55 x 2 | C 60 | — |
| 65 | 1 | Arbre support | C 35 | — |
| 66 | 4 | Vis à tête hexagonale ISO 4017 - M10x30 | 25 Cr Mo 4 | — |
| 67 | 4 | Rondelle - W10 | — | — |
| 68 | 1 | Moyeu | C 35 | — |

- **Travail demandé** :
  - Chapeau imprimé (p.121) : « **Étude du guidage en rotation de la roue avant du chariot
    élévateur à trois roues** ».
  1. **En se référant au dessin d'ensemble.** (p.121)
     - a. **Colorier l'ensemble des pièces en rotation.**
     - b. **De quel type de roulement s'agit-il ?** (une ligne de pointillés)
     - c. **Quelles sont les bagues montées serrées (extérieures ou intérieures) ?**
       (deux lignes de pointillés)
     - d. **Compléter le schéma ci-dessous en indiquant le symbole des roulements et
       l'emplacement des arrêts en translation des bagues intérieures et extérieurs.** [sic,
       « extérieurs » au masculin] — schéma arbre/moyeu vierge imprimé au-dessous.
     - e. **Le montage est-il à arbre tournant ou moyeu tournant, cocher la bonne réponse:** —
       deux propositions à cocher : « Arbre tournant » · « Moyeu tournant ».
       Puis, en ligne séparée : « **Inscrire sur le schéma ci-dessus les tolérances des portées
       des roulements.** »
     - f. **Justifier le choix de ce type de roulements.** (trois lignes de pointillés)
     - g. **Expliquer comment est réalisée la lubrification des roulements ?** (quatre lignes de
       pointillés)
  2. **Préciser dans le tableau ci-dessous les noms de tous les éléments et formes qui
     participent à l'arrêt des bagues extérieures et intérieures.** (p.122) — tableau
     `Bagues | Solutions` avec la colonne « Solutions » scindée en
     `Élément standard | Autre` ; deux lignes imprimées, « Intérieures » et « Extérieures »,
     toutes les cases en pointillés :

     | Bagues | Élément standard | Autre |
     | --- | --- | --- |
     | Intérieures | (à compléter) | (à compléter) |
     | Extérieures | (à compléter) | (à compléter) |

  3. **Exploitation du logiciel pivot sur ordinateur** (p.122) :
     « Lancer le logiciel « PyVot0.6 » qui va vous permettre de placer des roulements sur un
     arbre, des arrêts axiaux (épaulements, anneaux élastiques…). » puis les quatre consignes
     imprimées :
     - « Sélectionner les roulements qui conviennent. Puis les placer dans la fenêtre
       d'édition. »
     - « Placer ensuite les arrêts axiaux de la même façon en les sélectionnant. »
     - « Une fois le montage fini, cliquer sur « analyse » pour vérifier l'exactitude de montage
       de la roue avant. »
     - « Remettre le poste de travail à l'état initial. »
- **Encadrés officiels (verbatim)** : l'unique encadré de l'activité 3.2 est la
  « I. Situation déclenchante » ci-dessus (p.121).
- **Vocabulaire & terminologie officielle** : guidage en rotation ; roulement à une rangée de
  billes à contact radial ; bague intérieure / bague extérieure ; bague montée serrée ; arrêt en
  translation ; arrêt axial ; épaulement ; anneau élastique ; arbre tournant / moyeu tournant ;
  tolérance des portées de roulement ; lubrification ; symbole de roulement ; élément standard ;
  moyeu ; arbre support ; bague d'appui ; bague entretoise ; châssis ; roue avant ; cahier des
  charges fonctionnel ; étanchéité.

##### Activité 3.3 — Les assemblages (p.123–124)

- **Titre imprimé** : pastille « *Activité 3.3* ». Bandeau p.123 :
  « TYPOLOGIE DES ASSEMBLAGES / **LES ASSEMBLAGES** » ; bandeau p.124 :
  « TYPOLOGIE DES ASSEMBLAGES - ASSEMBLAGE ».
- **Système / support d'étude** : chariot élévateur à trois roues — **liaison complète entre
  l'axe (40) et la roue arrière motrice (44)** du mécanisme de traction (mêmes dessin d'ensemble
  p.114 et nomenclature p.115–116).
- **Compétences affichées** : **CD 2.2** et **CD 3.8** (p.123 et p.124). Pictogrammes en tête de
  p.123 : « **R. PRO** » et « **CREA** ».
- **Mise en situation** — encadré « I. Situation problème » (p.123), verbatim :

  > Le rôle important du chariot dans l'activité d'une entreprise, exige une interchangeabilité
  > rapide de sa roue arrière (44) après chaque dommage.
  > **Comment rendre ceci réel, fiable et performant ?**

- **Ressources fournies** :
  - **Graphe de liaison imprimé** (p.123, question 1) : deux blocs `40` et `44` reliés par cinq
    couples de caractères superposés — au-dessus de la barre `c`, `r`, `dé`, `a`, `di` ; au-
    dessous, leurs compléments surlignés d'une barre : `c̄`, `r̄`, `dé̄`, `ā`, `dī`.
  - **Graphe FAST des deux solutions S1 / S2** (p.123, question 2) — voir tableau ci-dessous.
  - **Tableau de pondération** vierge (p.124, question 1).
  - **Dessin partiel en coupe à compléter** (p.124, question 3) : coupe de la liaison
    axe/roue arrière motrice, repères débités **23, 46, 17, 18, 48, 19, 20, 22, 40, 43, 44, 45**.
  - **QR code « ZIP »** en bas de p.124 (modeleur 2D / fichiers de travail).
- **Données numériques de l'énoncé** : barème de pondération **0 : Mauvais ; 1 : Moyen ;
  2 : Bien ; 3 : Très bien** ; sept critères de choix ; deux solutions S1 et S2.
- **Travail demandé** :
  - Chapeau imprimé (p.123) : « **Analyse de la solution constructive relative à la liaison
    complète entre l'axe (40) et la roue arrière motrice (44).** »
  1. **Entourer sur le graphe les éléments qui caractérisent cette liaison.** (p.123)
  2. **Après une étude approfondie, l'équipe chargée de trouver une solution constructive fiable
     pour cet assemblage propose deux solutions S1 et S2 :** (p.123) — graphe imprimé, fonction
     racine encadrée « **Assurer une liaison encastrement entre l'axe (40) et la roue arrière
     motrice (44)** », puis :

     | Solution | Fonction technique | Solution constructive (imprimée) |
     | --- | --- | --- |
     | **S₁** | Lier en rotation | Clavette parallèle + rainures |
     | **S₁** | Lier en translation | Epaulement + rondelle d'appui + rondelle frein + écrou à encoches [sic, « Epaulement » sans accent] |
     | **S₂** | Lier en rotation | Cannelures |
     | **S₂** | Lier en translation | Epaulement + rondelle d'appui + écrou et contre écrou [sic] |

  *(la numérotation des questions **repart à 1** en haut de la p.124 — voir § Incertitudes)*
  1. **Critiquer et pondérer les deux solutions S1 et S2.** (p.124) — tableau à trois colonnes
     `Critères du choix d'une solution constructive associée à un assemblage | S1 | S2`, sept
     lignes imprimées, cases S1/S2 vides :

     | Critères du choix d'une solution constructive associée à un assemblage | S1 | S2 |
     | --- | --- | --- |
     | Degré de précision de la mise en position | (à remplir) | (à remplir) |
     | Intensité des actions mécaniques transmissibles | (à remplir) | (à remplir) |
     | Fiabilité | (à remplir) | (à remplir) |
     | Maintenabilité | (à remplir) | (à remplir) |
     | Encombrement | (à remplir) | (à remplir) |
     | Esthétique | (à remplir) | (à remplir) |
     | Coût | (à remplir) | (à remplir) |

     Consigne de barème imprimée sous le tableau, verbatim :
     > Attribuer :
     > 0 : Mauvais ; 1 : Moyen ; 2 : Bien ; 3 : Très bien

  2. **Quelle solution doit-on choisir ? Justifier votre choix.** (p.124, deux lignes de
     pointillés)
  3. **On demande de compléter à l'échelle de dessin la solution choisie.** (p.124)
     — **NB : Utiliser des composants normalisés.**
  4. **Refaire le même travail en utilisant le modeleur 2D approprié.** (p.124)
- **Encadrés officiels (verbatim)** : « I. Situation problème » (p.123) ci-dessus, et la
  consigne de barème de la p.124 ci-dessus. Aucun encadré « Retenir » sur p.123–124.
- **Vocabulaire & terminologie officielle** : interchangeabilité ; liaison complète ; liaison
  encastrement ; solution constructive ; graphe de liaison ; lier en rotation / lier en
  translation ; clavette parallèle + rainures ; cannelures ; épaulement ; rondelle d'appui ;
  rondelle frein ; écrou à encoches ; écrou et contre écrou ; critères de choix ; degré de
  précision de la mise en position ; intensité des actions mécaniques transmissibles ;
  fiabilité ; maintenabilité ; encombrement ; esthétique ; coût ; pondération ; composants
  normalisés ; modeleur 2D ; échelle de dessin.

##### Activité 3.4 — Guidage en rotation [du pignon arbré (5)] (p.125–126)

- **Titre imprimé** : pastille « *Activité 3.4* ». Bandeau des p.125 et p.126 :
  « TYPOLOGIE DES ASSEMBLAGES / **GUIDAGE EN ROTATION** » (le sous-titre est imprimé en petites
  capitales dans une police décorative). Titre de travail imprimé en gras (p.125) :
  « **Étude du guidage en rotation du pignon arbré (5)** ».
- **Système / support d'étude** : chariot élévateur à trois roues — **guidage en rotation du
  pignon arbré (5)** dans le mécanisme de traction (dessin d'ensemble p.114 + nomenclature
  p.115–116), puis **nouvelle conception** proposée p.126.
- **Compétences affichées** : **CD 2.2** et **CD 3.8** (p.125 et p.126). Pictogrammes en tête de
  p.125 : « **R. PRO** » et « **CREA** ».
- **Mise en situation** — encadré « I. Situation problème » (p.125), verbatim :

  > Le constructeur a utilisé pour le guidage en rotation du pignon arbré (5) deux roulements (3)
  > et (35). Ce type de roulements ne peut pas encaisser les efforts axiaux importants engendrés
  > par la forme conique du pignon (29) et la roue (37).
  > **Quelle solution peut-on adopter pour remédier à ce problème ?**

- **Ressources fournies** :
  - Dossier technique du chariot élévateur à trois roues (dessin d'ensemble p.114 + nomenclature
    p.115–116).
  - **Schéma arbre/moyeu vierge** (p.126, question 8) : coupe d'un arbre entre deux portées de
    moyeu hachurées, sans symbole de roulement — à compléter.
  - **Dessin de la nouvelle conception** (p.126, bas de page), **Echelle: 2:5** [sic, sans
    accent] : coupe montrant le pignon arbré guidé par **deux roulements à rouleaux coniques**
    montés en opposition, repérés « **R₁** » (à gauche) et « **R₂** » (à droite) ; autres
    repères portés sur le dessin : **1** (bâti partie supérieure, deux amorces), **5** (pignon
    arbré), **37** (roue conique), **31** (poulie de freinage), **33** (clavette), **34** (écrou
    hexagonal M16).
  - **QR code « ZIP »** en bas de p.126.
- **Données numériques de l'énoncé** : roulements existants **(3)** et **(35)** ; pignon conique
  **(29)** ; roue conique **(37)** ; couvercle **(54)** ; pignon arbré **(5)** ; échelle du
  dessin de la nouvelle conception **2:5**.
- **Travail demandé** (chapeau imprimé : « En se référant au dossier technique du chariot
  élévateur à trois roues. » puis « **Étude du guidage en rotation du pignon arbré (5)** » et
  « Le pignon arbré (5) est guidé en rotation par deux roulements (3) et (35). ») :
  1. **De quel type de roulement s'agit-il ?** (p.125, une ligne de pointillés)
  2. **Le montage de ces roulements est-il à : « Arbre tournant » ou à «Moyeu tournant » ?**
     (p.125, une ligne de pointillés)
  3. **Inscrire sur le dessin d'ensemble les tolérances des portées des roulements.** (p.125)
  4. **Critiquer le choix et le montage de ces roulements.** (p.125, quatre lignes de pointillés)
  5. **Pourquoi retrouve-t-on un réglage au niveau du couvercle (54) ?** (p.125, trois lignes de
     pointillés)
  6. **Pour remédier au problème des charges axiales engendrées par l'engrenage conique. Quel
     type de roulements faut-il choisir ? Justifier votre réponse.** (p.125, trois lignes de
     pointillés)
  7. **Quel type du montage faut-il adopter ?** (p.125) — deux propositions encadrées, chacune
     suivie d'une case à cocher : « **Montage en «O»** » · « **Montage en «X»** ».
  8. **En se référant au dessin de la nouvelle conception, Compléter le schéma ci-dessous en
     indiquant le symbole des roulements et l'emplacement des arrêts en translation des bagues
     intérieures et extérieures.** (p.126)
  9. **Compléter à l'échelle du dessin la représentation de la nouvelle solution de guidage du
     pignon arbré (5) ;** (p.126)
  10. **Assurer l'étanchéité du mécanisme ;** (p.126)
  11. **Inscrire les tolérances des portées des roulements et de la roue conique (37).** (p.126)
      — **NB : Utiliser des composants normalisés.**
  12. **Refaire le même travail en utilisant le logiciel 2D approprié.** (p.126)
- **Encadrés officiels (verbatim)** : « I. Situation problème » (p.125) ci-dessus. Aucun encadré
  « Retenir » sur p.125–126.
- **Vocabulaire & terminologie officielle** : guidage en rotation ; efforts axiaux / charges
  axiales ; engrenage conique ; pignon conique ; roue conique ; roulement à rouleaux coniques ;
  montage en « X » / montage en « O » ; arbre tournant / moyeu tournant ; arrêt en translation
  des bagues ; réglage (cale, couvercle) ; tolérance de portée ; étanchéité ; composants
  normalisés ; logiciel 2D.

##### Synthèse — Typologie des assemblages (p.127–128)

- **Titre imprimé** : pastille orange « *Synthèse* » (p.127 et p.128). Bandeau des deux pages :
  « TYPOLOGIE DES ASSEMBLAGES ».
- **Compétences affichées** : **CD 2.2** et **CD 3.8** (p.127 et p.128).
- **Structure imprimée** : 1. Auto-évaluation (p.127) · 2. Synthèse assemblage (p.127) ·
  3. Synthèse guidage en rotation (p.128) · « Savoirs plus » (p.127 et p.128) ·
  « Grille d'évaluation des savoirs et savoir-faire de l'apprenant » (p.128).

**1. Auto-évaluation (p.127)** — texte imprimé :

> Tester vos connaissances avant de passer à la synthèse avec les Quiz.

Deux bandeaux jaunes avec QR codes, marqués « **EXE** » : « **QUIZ Assemblage** » et
« **QUIZ guidage en rotation** ».

**2. Synthèse assemblage (p.127)** — encadré vert, verbatim :

> Un assemblage est un procédé permettant de lier entre elles plusieurs pièces pour former un
> ensemble. Chaque assemblage est distingué par ses degrés de liaisons, c'est-à-dire les
> mouvements relatifs indépendants interdits ou autorisés entre les pièces assemblées.
> Ceci nous ramène à distinguer deux assemblages appelés aussi liaisons :
> - Une liaison complète (0 degrés de mobilité) ;
> - Une liaison partielle (au moins 1 degré de mobilité).
>
> **1. Liaison complète démontable**
> La liaison est conçue de manière à être démontée sans détérioration importante des pièces liées
> ni les éléments de liaison, qui peuvent être généralement utilisés pour recréer un assemblage.
> En général l'assemblage est caractérisé par deux fonctions :
> - La mise en position (MIP), qui est le positionnement d'une pièce par rapport à une autre, on
>   peut envisager d'utiliser des surfaces : planes, cylindriques, coniques…
> - Le maintien en position (MAP), qui est responsable de la conservation du contact entre les
>   pièces positionnées à l'aide d'un obstacle démontable ou par adhérence.
>
> **2. Liaison partielle**
> La liaison est conçue de manière à autoriser au moins un degré de mobilité pour un
> fonctionnement donné de l'assemblage (pivot, glissière, hélicoïdale…).

Sous l'encadré (p.127), rubrique imprimée en rouge, verbatim :

> **Savoirs plus** (espace réservé pour les remarques, astuces, conseils… à rédiger par
> l'apprenant)

suivie de dix lignes de pointillés vierges.

**3. Synthèse guidage en rotation (p.128)** — encadré vert, verbatim :

> C'est la réalisation concrète d'une liaison pivot par plusieurs moyens de guidage, dont on
> distingue les roulements.
> Les roulements, (généralement montés par paire) sont choisis selon deux principaux critères :
> - Les charges à supporter et leurs directions ;
> - La vitesse à transmettre.
>
> Pour un guidage qui supporte des charges radiales et axiales importantes, on adopte des
> roulements à billes à contact oblique (vitesse importante) ou des roulements à rouleaux
> coniques (vitesse moyenne).
> Généralement pour un arbre tournant le montage est appelé en « X », pour le cas d'un moyeu
> (alésage) tournant le montage est appelé en « O ».
> Les arrêts axiaux des bagues intérieures et extérieures des roulements, sont au nombre de
> quatre, dont un qui fait le réglage comme indiqué sur l'exemple du montage en « X » ci-dessous.

**Figure de la synthèse (p.128, dans l'encadré vert)** : dessin en coupe d'un **montage en
« X »** — un arbre étagé guidé par deux roulements à billes à contact oblique montés en X dans
un logement. Annotations imprimées sur la figure : « **Cales de réglage** » (à gauche, sur les
cales sous le couvercle), « **Logement fixe** », « **Arbre tournant** », « **Joint** » (à
droite). Deux cotes de tolérance sont portées sur les portées de roulement :
**Ø…m6** (portée d'arbre, à gauche) et **Ø…H7** (alésage du logement, à droite) — les valeurs
nominales sont volontairement laissées en pointillés dans la source.

Sous l'encadré (p.128), la même rubrique verbatim :

> **Savoirs plus** (espace réservé pour les remarques, astuces, conseils… à rédiger par
> l'apprenant)

suivie de neuf lignes de pointillés vierges, puis, en bas de page, la mention et son QR code
« **PDF** » :

> Grille d'évaluation des savoirs et savoir-faire de l'apprenant

- **Vocabulaire & terminologie officielle (synthèse)** : assemblage ; degrés de liaisons ;
  mouvements relatifs indépendants ; liaison complète (0 degré de mobilité) ; liaison partielle
  (au moins 1 degré de mobilité) ; liaison complète démontable ; éléments de liaison ; mise en
  position (MIP) ; maintien en position (MAP) ; obstacle démontable ; adhérence ; surfaces
  planes / cylindriques / coniques ; pivot ; glissière ; hélicoïdale ; guidage en rotation ;
  liaison pivot ; roulement ; montés par paire ; charges radiales et axiales ; roulement à billes
  à contact oblique ; roulement à rouleaux coniques ; arbre tournant ; moyeu (alésage) tournant ;
  montage en « X » ; montage en « O » ; arrêts axiaux ; bagues intérieures et extérieures ;
  réglage ; cales de réglage ; logement fixe ; joint ; tolérances m6 / H7.

##### Bornes de scope observées — p.113–128

- ✅ **INCLUS** — ce que le manuel traite explicitement dans cette tranche :
  - **Analyse d'un assemblage réel** : identification des surfaces de contact (cylindrique,
    conique, plane, méplat), mouvements supprimés exprimés dans le repère `Tx TY Tz Rx Ry Rz`,
    décompte des degrés de liberté restants pour obtenir un **encastrement** (p.117–118).
  - **Couple MIP / MAP** : distinguer mise en position et maintien en position sur des
    assemblages concrets (pignon conique/arbre, roue conique/pignon arbré, pignon arbré/poulie)
    (p.119, p.127).
  - **Liaison complète vs liaison partielle**, liaison complète **démontable**, caractérisation
    d'une liaison par le graphe `c / r / dé / a / di` et ses compléments (p.123, p.127).
  - **Solutions constructives d'encastrement arbre-moyeu** : clavette parallèle + rainures,
    cannelures, épaulement + rondelle d'appui + rondelle frein + écrou à encoches, épaulement +
    rondelle d'appui + écrou et contre écrou (p.123).
  - **Choix argumenté entre deux solutions** par tableau de critères pondérés 0-3 (précision de
    MIP, actions transmissibles, fiabilité, maintenabilité, encombrement, esthétique, coût)
    (p.124).
  - **Guidage en rotation par roulements** : type de roulement, bagues montées serrées, arbre
    tournant / moyeu tournant, arrêts en translation des bagues (4 arrêts dont un de réglage),
    tolérances des portées (m6 / H7), lubrification et étanchéité, montages en « X » et en « O »,
    passage des roulements à billes à contact radial aux roulements à billes à contact oblique
    ou à rouleaux coniques quand les charges axiales deviennent importantes (p.121–122, p.125–126,
    p.128).
  - **Chaîne fonctionnelle du mécanisme de traction** : actigramme A-0, tableau
    fonction technique → processeur/solution constructive (11 fonctions), schéma cinématique
    minimal à compléter (p.117–119).
  - **Compléments de dessin à l'échelle** avec composants normalisés, et reprise du même travail
    sur **modeleur / logiciel 2D**, plus l'exploitation du logiciel **PyVot0.6** (p.122, p.124,
    p.126).
- ⛔ **EXCLU / seulement mentionné dans cette tranche** :
  - Les **calculs de dimensionnement** (durée de vie d'un roulement, charge équivalente, calcul
    de clavette ou de cannelure) : aucun n'est demandé — l'analyse reste qualitative et
    graphique.
  - Les **rapports de transmission / vitesses de sortie** : les nombres de dents (Z5, Z12, Z22,
    Z29, Z37) et les 3000 tr/min sont donnés par la nomenclature, mais **aucune question de la
    tranche ne demande de calculer un rapport ou une vitesse** (la transmission de puissance est
    le thème suivant, p.129-215).
  - Le **moteur de levée / système hydraulique** et la **direction** : cités dans la mise en
    situation (p.113) et présents sur le schéma cinématique (p.119), mais jamais étudiés.
  - Les **assemblages indémontables** (soudage, rivetage, collage, frettage) : la synthèse p.127
    ne détaille que la **liaison complète démontable** et la liaison partielle ; aucun paragraphe
    « liaison complète indémontable » n'est imprimé.
  - Les **autres moyens de guidage en rotation** (paliers lisses, coussinets, douilles à billes) :
    la synthèse p.128 dit « plusieurs moyens de guidage, dont on distingue les roulements » puis
    ne traite que les roulements.
  - Les **valeurs numériques des tolérances** : la figure p.128 laisse « Ø…m6 » et « Ø…H7 » avec
    le diamètre en pointillés ; aucun tableau IT n'est donné dans la tranche.
  - Les **corrigés** : toutes les cases, tableaux, pointillés et cases à cocher des p.117 à 126
    sont **vierges** (manuel d'activités) ; le quiz d'auto-évaluation et la grille d'évaluation
    sont renvoyés à des ressources externes par QR code (EXE, PDF).

#### Thème : TRANSMISSION DE PUISSANCE (p.129–215)

**Page d'ouverture du thème (p.129)** — bandeaux colorés empilés, transcrits fidèlement :

> **AXE 2**
> **ANALYSE STRUCTURELLE ET CONCEPTION**

> **THÈME**
> **TRANSMISSION DE PUISSANCE**

> **SÉQUENCE**
> - Transmission de puissance sans transformation de mouvement.
> - Transmission de puissance avec transformation de mouvement.
> - Machines thérmiques [sic]

> **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES**
> CD 1.3: Rechercher les constituants d'une chaine de transmission de puissance.
> CD 2.3: Déterminer les caractéristiques d'une transmission.
> CD 1.9: Décrire le principe de fonctionnement des machines thermiques.

**Tableau « Transmission de puissance » (p.129)** — colonnes : CD | Savoirs et savoir-faire |
Critères d'évaluation. (Dans l'imprimé, la cellule « Savoirs » couvre à la fois la ligne CD 1.3 et
la ligne CD 2.3 ; les critères, eux, sont distincts ligne par ligne.)

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 1.3 | **Transmission de puissance sans transformation de mouvement:**<br>- Transmission sans modification de vitesse angulaire : accouplements, embrayages, limiteurs de couples et freins.<br>- Transmission avec modification de vitesse angulaire : engrenages, Boite de vitesses.<br>- Trains épicycloïdaux simples | - Détermination correcte des constituants d'une chaine de transmission.<br>- Résolution adéquate d'un problème. |
| CD 2.3 | *(même cellule « Savoirs » que CD 1.3, fusionnée dans l'imprimé)* | - Détermination correcte des caractéristiques d'une chaine de transmission.<br>- Résolution adéquate d'un problème. |
| CD 1.9 | **Transmission de puissance avec transformation de mouvement:**<br>Système vis écrou; excentriques; cames; bielle manivelle; pignon – crémaillère; liens flexibles.<br>**Machines thermiques:**<br>Principe de fonctionnement; composition; caractéristiques. | - Description correcte du fonctionnement d'un moteur 2 et 4 temps.<br>- Détermination correcte des caractéristiques d'une machine thermique. |

Un QR code étiqueté **PDF** figure en bas de la cellule « Critères » de CD 1.9 (p.129).

**Bandeau de tête des pages du thème** : « TRANSMISSION DE PUISSANCE » avec un sous-titre qui
change selon la sous-partie traitée — *Embrayage* (p.130–141), *Frein* (p.142–145), *Boîte de
vitesses* (p.146–150 et p.155–161), *Transformation de mouvement* (p.151–154), *Frein* (p.162).
Les pastilles de compétences **CD 1.3 / CD 2.3 / CD 1.9** sont imprimées en haut à gauche des
pages de travail demandé (p.133, 134, 135, 137, 140, 141, 144, 145, 148, 149, 150, 151, 152, 153,
154, 158, 159, 160, 161, 162) ; elles sont absentes des pages de présentation et de dossier
technique (p.130, 131, 132, 136, 138, 139, 142, 143, 146, 147, 155, 156, 157).

---

##### Activité 1 — Maquette d'embrayage à disque (p.130–135)

- **Système / support d'étude** : maquette d'un **embrayage à disque** (embrayage monodisque à
  ressorts hélicoïdaux, socle + bâti, manivelle d'entraînement, système de commande à pédale).
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9 (pastilles imprimées à partir de la p.133).
- **Pictogrammes de compétences transversales (p.133)** : COMM, R. PRO, DECI.
- **Mise en situation (p.130)** :
  « Les figures ci-dessous représentent la maquette d'un embrayage à disque. »
  Deux photos-rendus 3D de la maquette (deux points de vue) : socle gris, deux flasques verts,
  disque transparent avec les ressorts et les leviers, arbres bleus, levier/fourchette gris,
  pédale et ressort de rappel.

  Texte imprimé sous les figures :
  « Ce système est un dispositif d'accouplement temporaire, permettant d'effectuer le changement
  des rapports de la boîte des vitesses. Du fait de sa transmission par adhérence, il offre une
  mise en charge progressive de l'accouplement, ce qui évite les à-coups.
  On distingue deux positions de fonctionnement :
  - **Position embrayée** : l'embrayage transmet intégralement la puissance fournie ;
  - **Position débrayée** : la transmission est interrompue. »

- **Fonctionnement (p.130, § 2)** :
  « L'action sur la pédale (18) entraine la rotation de la fourchette (20) qui pousse la butée
  d'embrayage (14) contre les leviers (32), qui pivotent de manière à faire reculer le plateau de
  pression (27) pour assurer le débrayage. Les ressorts (26) provoquent le retour de la fourchette
  (20) pour assurer l'embrayage. »
  Deux QR codes en bas de page : **Vid** et **PDF**.

- **Ressources fournies** :
  - **Dessin d'ensemble p.131**, cartouche « MAQUETTE D'UN EMBRAYAGE A DISQUE », **Echelle: 3:10**.
    Vue principale en coupe, repères portés : 36, 1, 17, 18, 14, 35, 32, 33, 34, 26, 38, 22 (en
    haut) ; 29, 10, 6 (à gauche) ; 13, 21, 19, 15, 30, 28, 31, 25, 27, 23 (en bas) ; une flèche
    indique « **Colle** » sur l'arbre moteur côté droit. Deux zones de détail repérées par les
    lettres **F** et **E**.
    Sous-dessin « **Système de commande** » : repères 9, 2, 18, 12, 14, 20, 16, 19, 21, 3, 8, 11,
    4, 5, 7 et zone de détail **G**.
    « **Détail E — Echelle: 3:5** » : repères 35, 27, 37, 24, 25.
    « **Détail G — Echelle: 3:5** » : repères 21, 7, 4.
    Un QR code **PDF**.
    ⚠️ Aucune cote chiffrée n'est portée sur ce dessin : les diamètres demandés en p.135 doivent
    être **relevés à la règle puis convertis par l'échelle 3:10**.
  - **Nomenclature p.132** (38 repères, deux demi-tableaux côte à côte) :

| Rep. | Nbr. | Désignation | Rep. | Nbr. | Désignation |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | Palier arbre récepteur | 20 | 1 | Fourchette |
| 2 | 2 | Vis à tête bombée M6 - 40 | 21 | 1 | Levier de fourche |
| 3 | 1 | Tige de poussée | 22 | 1 | Arbre moteur |
| 4 | 2 | Butée de réglage de garde | 23 | 1 | Manivelle |
| 5 | 1 | Ressort de rappel | 24 | 1 | Volant moteur |
| 6 | 1 | Chape | 25 | 1 | Disque d'embrayage |
| 7 | 1 | Rotule | 26 | 16 | Ressort de pression |
| 8 | 1 | Écrou hexagonal ISO 4034 - M6 | 27 | 1 | Plateau de pression |
| 9 | 2 | Écrou fin hexagonal ISO 4035 - M6 | 28 | 4 | Griffe |
| 10 | 1 | Vis à tête bombée M4 - 25 | 29 | 1 | Arbre primaire de la BDV |
| 11 | 1 | Écrou fin hexagonal ISO 4035 - M4 | 30 | 1 | Couvercle |
| 12 | 1 | Support butée | 31 | 8 | Vis à tête bombée M4 -10 |
| 13 | 1 | Semelle | 32 | 4 | Levier de débrayage |
| 14 | 2 | Bague de la butée | 33 | 4 | Axe d'écartement |
| 15 | 6 | Bille | 34 | 4 | Vis à tête bombée M6- 20 |
| 16 | 1 | Cage de la butée | 35 | 4 | Écrou Hm M10 |
| 17 | 1 | Douille de la butée | 36 | 2 | Coussinet |
| 18 | 1 | Pédale d'embrayage | 37 | 2 | Garniture |
| 19 | 1 | Axe de la fourchette | 38 | 1 | Palier arbre moteur |

  - **Deux perspectives 3D p.132** : « Système de commande » (repères 18, 12, 16, 14, 20, 19, 21,
    3, 6, 4, 5, 7, 8) et « Détail E » (repères 28, 33, 35, 16, 14, 15, 30, 24, 31, 27, 25, 26).
  - **Détail F p.134** (vue en coupe agrandie de la butée) : repères 17, 1, 14, 15.

- **Données numériques de l'énoncé (p.135, § C)** :
  - Couple transmissible maximum : **Ct = 3,2 Nm**
  - Effort presseur développé par **un** ressort : **Fr = 3,5 N**
  - Nombre de ressorts de pression (26) : **16** (donné par la nomenclature p.132)
  - Diamètres des surfaces de contact du disque avec les plateaux : **D = ........ mm ;
    d = ............ mm** (Relever les dimensions du dessin d'ensemble) — *le dessin d'ensemble
    de la maquette est p.131, échelle 3:10 ; la p.135 ne le précise pas.*
  - Table des matériaux candidats pour la garniture (37) :

| Matériau | Coefficient de frottement " f " |
| --- | --- |
| Matériau 1 | 0,4 |
| Matériau 2 | 0,35 |
| Matériau 3 | 0,3 |

- **Encadrés officiels (verbatim)** :

  > **I. Situation déclenchante** (p.133)
  > Le système d'embrayage comprend l'ensemble des pièces situées entre le moteur et la boite de
  > vitesses. Sa fonction est de permettre ou rompre la transmission de mouvement de rotation
  > entre le moteur et la boite.
  > **Comment analyser et interpréter cette fonction ?**

- **Formule du couple transmissible (p.135)** — imprimée en ligne de texte courant, hors
  de tout encadré, entre les données et la question a. :

  > Ct = (2/3) . n . f . N . (R³ - r³) / (R² - r²)

  *(imprimée avec la fraction 2/3 empilée et le quotient (R³ - r³)/(R² - r²) empilé. Le
  manuel n'imprime aucune légende des symboles : n, f et N sont identifiables par les
  questions a., b. et c. de la même page ; **R et r ne sont définis nulle part sur la p.135**
  — l'énoncé n'y donne que les diamètres D et d, à relever sur le dessin d'ensemble.)*

- **Travail demandé — II. Travail demandé (p.133–135)** :

  **A. Analyse fonctionnelle (p.133–134)**
  1. (p.133) « Tourner la manivelle (23) (pédale appuyée puis relâchée), observer le fonctionnement
     dans les deux cas et compléter le tableau ci-dessous (cocher la bonne réponse). »
     Tableau à cocher (cases vides) :

     | | Arbre d'entrée (23) — En rotation | Arbre d'entrée (23) — Au repos | Arbre de sortie (29) — En rotation | Arbre de sortie (29) — Au repos |
     | --- | --- | --- | --- | --- |
     | Pédale appuyée | | | | |
     | Pédale relâchée | | | | |

     Puis : « En déduire la fonction du mécanisme : …………… » (deux lignes de pointillés).
  2. (p.133) « Compléter la vue éclatée de la maquette d'embrayage par : Volant moteur – Disque
     embrayage – Support – Dispositif de commande. »
     Vue éclatée 3D de la maquette avec **4 cadres vides** à renseigner (dispositif de commande en
     haut à gauche, volant + disque à droite, disque d'embrayage sur son arbre en bas à gauche,
     support/bâti au centre).
  3. (p.134) « En se référant au mécanisme réel et à son dessin d'ensemble, compléter le
     cheminement de mouvement ci-dessous : »
     Chaîne imprimée : **Manivelle (23)** → ▭ → ▭ → ▭ → **Arbre de sortie (29)**
     (3 cases vides, chacune avec deux lignes de pointillés).
  4. (p.134) « Quelles sont les pièces qui créent l'effort presseur pendant l'embrayage? »
  5. (p.134) « Quel est le type de l'embrayage (instantané ou progressif) ? »
  6. (p.134) « Préciser le type de surface de friction de l'embrayage (Plane, conique, cylindrique) »
  7. (p.134) « Pour chacune des positions suivantes, compléter par : (Embrayée ou Débrayée) »
     Deux schémas cinématiques normalisés d'embrayage (bâti hachuré, arbre d'entrée à gauche,
     disque + ressorts, leviers, butée et commande à droite) diffèrent par la position de la butée
     et des leviers ; sous chacun : « Position ........................... ».

  **B. Étude de l'embrayage (p.134–135)**
  1. (p.134) « Appuyer sur la pédale (18) et observer le fonctionnement du dispositif de commande. »
     - a. « De quel type de commande s'agit-il ? »
     - b. « Colorier sur le dessin ci-contre la butée à billes. » *(dessin = Détail F, repères 17,
       1, 14, 15)*
     - c. (p.135) « En se référant au dessin d'ensemble et au mécanisme réel, compléter par les
       pièces principales le cheminement de commande ci-dessous. »
       Chaîne imprimée : **Pédale (18)** → ▭ → ▭ → ▭ → ▭ → **Plateau (27) + (28)**
       (4 cases vides) ; une flèche montante annotée **(10)** pointe sur la liaison
       Pédale (18) → 1ʳᵉ case, et une flèche montante annotée **(32)** pointe sur la liaison
       4ᵉ case → Plateau (27) + (28).
     - d. (p.135) « Donner le nombre et le rôle des ressorts (26) :
       - Nombre : ............ ;
       - Rôle : ………… »

  **C. Caractéristiques de l'embrayage (p.135)**
  Énoncé : « Choix du matériau de la garniture (37) ; Sachant que : … » *(données ci-dessus)*.
  - a. « A partir de la maquette d'embrayage relever le nombre de surfaces de friction.
    n = ................. »
  - b. « Calculer l'effort presseur N développé par les ressorts (26). »
  - c. « Calculer le coefficient de frottement "f ". »
  - d. « Choisir le type de matériau qui convient pour la garniture (37) afin de produire ce couple
    d'embrayage, justifier votre réponse. » *(tableau des 3 matériaux ci-dessus)*

- **Vocabulaire & terminologie officielle** : accouplement temporaire, transmission par adhérence,
  mise en charge progressive, à-coups, position embrayée / débrayée, effort presseur, surface de
  friction (plane / conique / cylindrique), embrayage instantané / progressif, butée à billes,
  fourchette, levier de débrayage, plateau de pression, disque d'embrayage, volant moteur,
  garniture, griffe, arbre primaire de la BDV, garde (butée de réglage de garde), coefficient de
  frottement, couple transmissible.

---

##### Activité 2 — Tour parallèle (p.136–154)

**Présentation du support d'activité (p.136)**

- **Système / support d'étude** : **tour parallèle** (machine-outil réelle de l'atelier ; la boîte
  de vitesses étudiée en 2.4 est celle d'un tour **« PINACHO »**).
- **Texte de présentation, verbatim (p.136)** :
  « Le tour parallèle est une machine-outil universelle servant à usiner des pièces mécaniques.
  Elle est essentiellement constituée :
  - D'un moteur électrique ;
  - D'une boîte des avances ;
  - D'une boîte de vitesses;
  - D'un système de maintien de la pièce ;
  - D'un traînard équipé par des chariots assurant le mouvement de l'outil ;
  - D'une poupée mobile pour le travail entre pointe et les opérations de perçage et d'alésage ;
  - D'une poupée fixe ;
  - D'un dispositif de transmission de mouvement de la boîte des avances au traînard;
  - D'un dispositif de freinage ;
  - D'un mécanisme de transmission des avances des chariots ;… »
- **Figure (p.136)** : schéma d'ensemble (vue de face) du tour, entièrement légendé. Étiquettes
  imprimées : *Poupée fixe, Mandrin, Tourelle, Chariot porte-outil, Chariot transversal, Poupée
  mobile, Boîte de vitesses, Boîte des avances, Courroie, Banc (glissière), Moteur électrique,
  Dispositif de freinage, Pédale de frein, Embrayage, Traînard, Mécanisme de l'avance.*
  Quatre zones sont cerclées en pointillés rouges (boîte de vitesses, embrayage/traînard,
  mécanisme d'avance, dispositif de freinage/moteur).

###### Activité 2.1 (p.137)

*(Aucun sous-titre n'est imprimé sous la pastille « Activité 2.1 » — voir § Incertitudes. Le
sommaire p.5 la désigne « Transmission de mouvement ». Bandeau de tête : « Embrayage ».)*

- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9. Pictogrammes : COMM, R. PRO, DECI.
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante**
  > On veut réaliser l'embout d'un vérin à partir d'une barre d'aluminium de Ø30, pour cela nous
  > devrons utiliser le tour afin d'obtenir les diamètres demandés.
  > **Faisons les opérations d'usinage afin d'identifier les mouvements possibles des différents
  > organes de la machine.**

- **Consigne permanente (p.137, en rouge, avec pictogramme triangulaire « Sécurité »)** :
  « Vérifier les consignes de sécurité à respecter relativement à cette activité. »
  *(Cette même ligne est réimprimée en tête du « Travail demandé » des activités 2.2 p.140,
  2.3 p.144, 2.4 p.148, 2.5 p.151 et 3 p.158.)*
- **Données numériques de l'énoncé** : barre brute d'aluminium **Ø30**, **L = 42 mm** ; opération
  de chariotage à **Ø28**. Dessin 3D de la pièce à obtenir, coté : **Ø28**, **Ø24**, **20**, **40**
  (mm). QR code **Vid**.
- **Travail demandé (II)** :
  1. **Préparation de la machine pour une opération d'usinage**
     - a. « Monter la pièce brute de Ø30 et L=42mm. »
     - b. « Monter l'outil couteau et l'outil coudé. »
     - c. « Mettre la machine en marche en présence de l'enseignant. »
     - d. « Réaliser une opération de dressage, et chariotage Ø28. »
  2. **Les mouvements possibles sur le tour//**
     - a. « Sur un tour // le mouvement de coupe est donné à : (Cocher la ou (les) bonne(s)
       réponse(s)). » — cases à cocher : *La pièce ☐   l'outil ☐   le porte-outil ☐   le
       porte-pièce (mandrin) ☐*
     - b. « Sur un tour le mouvement d'avance est donné à : (Cocher la ou (les) bonne(s)
       réponse(s)). » — mêmes quatre cases : *La pièce ☐   l'outil ☐   le porte-outil ☐   le
       porte-pièce (mandrin) ☐*
  3. **Sécurité du tour**
     - a. « Citer deux risques majeurs que l'on peut encourir sur cette machine. »
     - b. « Citer deux dispositifs de sécurité sur cette machine. »
- **Vocabulaire & terminologie officielle** : dressage, chariotage, outil couteau, outil coudé,
  mouvement de coupe, mouvement d'avance, porte-pièce (mandrin), porte-outil, tour //.

###### Activité 2.2 — Dispositif d'embrayage du tour (p.138–141)

- **Système / support d'étude** : embrayage à disque du **tablier / boîte des avances** du tour
  parallèle, sur la barre de chariotage (embrayage limiteur de couple à friction).
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9 (p.140–141). Pictogrammes (p.140) : COOP,
  R. PRO.
- **Ressources fournies** :
  - **Vue 3D en 1/4 de coupe (p.138)**, légendée : *Bâti, Barre de chariotage, Roulement à
    aiguilles, Butée, Butée à aiguilles, Arbre de sortie*. Repère de ressource : **QR49**, QR code
    **Vid**.
  - **Nomenclature p.138** (18 repères) :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Bâti | EN-GJL-200 | |
| 2 | 1 | Roulement à aiguilles | | |
| 3 | 1 | Arbre de sortie | C 40 | |
| 4 | 1 | Joint | | |
| 5 | 1 | Guide gauche de ressort | | |
| 6 | 1 | Ressort | | |
| 7 | 1 | Guide droit de ressort | | |
| 8 | 1 | Butée à aiguilles | | |
| 9 | 1 | Anneau élastique | | |
| 10 | 1 | Capot | EN-GJL-200 | |
| 11 | 1 | Ergot | | |
| 12 | 1 | Vis mère | C 40 | |
| 13 | 1 | Flasque | | |
| 14 | 1 | Plaquette de frottement | | |
| 15 | 1 | Barre de chariotage | | |
| 16 | 1 | Goupille | | |
| 17 | 1 | Manchon | | |
| 18 | 3 | Vis à tête fraisée fendue M5-20 | | |

  - **Dessin d'ensemble p.139**, cartouche « **TOUR PARALLELE — Embrayage** », **Echelle: 1:2**.
    Vue en coupe portant les repères 1 à 18 ; une flèche **F**, à l'extrémité droite (côté barre
    de chariotage), est la flèche d'**observation** de la vue légendée juste dessous — le manuel
    n'indique aucun effort sur ce dessin. Sous la coupe : « **Vue suivant F (3 et 13) — Echelle
    reduit** [sic] », vue circulaire portant **3 vis** à tête fendue et 3 logements en trait
    interrompu (conforme à la nomenclature p.138 : `18 | 3 | Vis à tête fraisée fendue M5-20`) —
    **aucun moletage n'y est dessiné** —, surmontée d'un arc à double flèche **C ↔ D** ; puis deux
    vues de ressort en élévation repérées **D** et **C**, que cet arc rattache aux deux positions
    (deux longueurs de ressort différentes, cotées symboliquement D et C).
    ⚠️ Aucune cote chiffrée n'est portée : les rayons R et r demandés en p.141 doivent être
    **relevés à la règle puis convertis par l'échelle 1:2**.
  - **Perspective éclatée de l'embrayage (p.140)** : toutes les pièces alignées, avec des lignes
    de repère **vides** que l'élève doit renseigner.
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante** (p.140)
  > L'avance du traînard peut se réaliser à volonté via la position de la butée liée à la barre de
  > chariotage.
  > **Faisons l'étude du mécanisme de la transmission de mouvement de la boîte des avances au
  > traînard.**

- **Données numériques de l'énoncé (p.141, question i)** :
  - f : coefficient de frottement **f = 0,45**
  - n : nombre des surfaces de contact *(à relever)*
  - N : effort normal **N = 150 N**
  - R et r : rayons de la surface de contact (couronne), à relever sur le dessin d'ensemble p.139
- **Travail demandé (II, p.140–141)** :
  1. **Préparation de la machine pour une opération d'usinage** — « En présence de l'enseignant: »
     - a. « Régler la position de la butée de la barre de chariotage. »
     - b. « Mettre la machine en marche. »
     - c. « Faire le déplacement automatique du traînard. »
     - d. « Que se passe t-il si le traînard touche la butée (s'arrête / en mouvement) »
       - « Le traînard :……………………………….…… »
       - « La barre de chariotage :……………………….. »
       - « L'arbre d'entrée (3) :…………………………… »
  2. **Étude du mouvement de la barre de chariotage** — « En se référant au dessin d'ensemble
     partiel page 139 et sa nomenclature. »
     - a. « Inscrire sur la perspective éclatée de l'embrayage les repères des pièces. »
     - b. « Compléter le cheminement de transmission de puissance ci-dessous de l'arbre (3) à la
       barre de chariotage (15). »
       Chaîne imprimée en bulles : **(3)** → **(…)** → **(…)** → **(…)** → **(15)** ; sous chacune
       des 4 flèches, une flèche montante annotée respectivement **(18)**, **......**, **Adh**,
       **......**
     - c. (p.141) « La transmission de cet embrayage est assurée par (cocher la bonne réponse) :
       Obstacle ☐        Adhérence ☐ »
     - d. « Quel est le rôle du moletage réalisé sur le flasque (13) ? »
     - e. « Quel est le type de cet embrayage (cocher la bonne réponse) ?
       Progressif ☐        Instantanée ☐ » [sic : « Instantanée » accordé au féminin]
     - f. « Par quoi est assuré l'effort presseur ? »
     - g. « Quel est le type de commande de cet embrayage ? »
     - h. « L'embrayage est conçu de façon qu'on puisse régler le couple à transmettre, expliquer
       brièvement comment peut-on faire ce réglage. »
     - i. « **Calcul du couple transmissible** — Calculer le couple transmissible Ct sachant que
       l'embrayage transmet un couple de la boîte des avances à la barre de chariotage (15).
       On donne : … » *(données ci-dessus)*
       Trois cadres de réponse imprimés en bas de page : **R = .......................**,
       **r = .......................**, **C\_t = .......................**
       *(La formule à employer est celle de la p.135 — imprimée là en ligne de texte courant, hors de tout encadré ; elle n'est pas réimprimée ici.)*
- **Vocabulaire & terminologie officielle** : barre de chariotage, vis mère, traînard, butée de
  barre de chariotage, moletage, flasque, plaquette de frottement, butée à aiguilles, roulement à
  aiguilles, anneau élastique, ergot, manchon, transmission par obstacle / par adhérence,
  limiteur de couple (réglage du couple à transmettre), effort normal, surfaces de contact.

###### Activité 2.3 — Dispositif de freinage du tour (p.142–145)

- **Système / support d'étude** : **frein à sabot** (frein de secours) du tour parallèle, agissant
  sur la poulie motrice du moteur, commandé par pédale.
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9 (p.144–145). Pictogrammes (p.144) : COOP,
  R. PRO. Bandeau de tête : « Frein ».
- **Ressources fournies** :
  - **Mécanisme en 3D (p.142)** : rendu vert du groupe moteur basculant sur son support, poulie
    motrice, sabot articulé, tige filetée, levier de commande et pédale. QR code **Vid**.
  - **Nomenclature p.142** (18 repères) :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Vis à tête cylindrique à six pans creux ISO 4762 | | |
| 2 | 1 | Cloche | | |
| 3 | 1 | Bague | S 235 | |
| 4 | 1 | Sabot | | |
| 5 | 1 | Douille | | |
| 6 | 1 | Garniture | Férodo | |
| 7 | 1 | Poulie motrice | | |
| 8 | 1 | Arbre moteur | | |
| 9 | 1 | Clavette parallèle | C 60 | |
| 10 | 1 | Rondelle plate | | |
| 11 | 1 | Vis à tête hexagonale ISO 4014-M8 | | |
| 12 | 1 | Levier de commande | S 275 | |
| 13 | 1 | Rondelle plate | | |
| 14 | 1 | Vis à tête hexagonale ISO 4014-M8 | | |
| 15 | 1 | Axe | | |
| 16 | 1 | Tige filetée | | |
| 17 | 1 | Pédale | | |
| 18 | 1 | Support moteur | | |

  - **Dessin d'ensemble p.143**, cartouche « **TOUR PARALLELE — Dispositif de freinage** »,
    **Echelle: 1:3**. Vue de face : repères *Courroie*, 6, 7, 2, 18, 4, 12, 16, 17 ; le plan de
    coupe **A-A** est repéré par deux flèches A.
    Coupe « **A-A (Echelle :1:1)** » : repères 3, 1, 2 (en haut à gauche), 4, 5, 6, 7, 8, 9, 10, 11
    (en bas à gauche), 12, 13, 14, 15 (en bas à droite).
  - **Épure cinématique (p.145)** : tracé (sans cote) du mécanisme de freinage montrant la
    poulie, le *Sabot (4)* en **1ère position** (noir) et en **2ème position du sabot** (rouge), le
    *Levier de commande (12)*, la *Tige filetée (16)*, la *Pédale (17)*, les points **A**, **B**,
    **C**, **C'**, **D**, **E** et la vitesse angulaire **ω(17/18)** figurée par une flèche courbe.
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante** (p.144)
  > L'arrêt du tour se fait par l'action d'un levier ou bouton d'arrêt d'urgence. Le tour est
  > équipé d'un « frein de secours », qui sert à garantir l'immobilisation du moteur à l'arrêt par
  > l'action d'une pédale.
  > **Réalisons l'étude de ce dispositif de freinage.**

- **Données numériques de l'énoncé (p.144, § 2)** :
  - Vitesse angulaire de la pédale : **ω(17/18) = 5 rd/s**
  - **ED = 90 mm** et **BC = 95 mm**
  - Échelle de tracé du vecteur vitesse (p.145) : **1 mm → 0,01 m/s**
  - Définition des points (tableau imprimé p.144) :

| | |
| --- | --- |
| • A: centre de la liaison pivot (4) – (18) | • D: centre de la liaison pivot (16) – (17) |
| • B: centre de la liaison pivot (12) – (18) | • E: centre de la liaison pivot (17) – (18) |
| • C: centre de la liaison pivot (16) – (12) | • ED = 90mm et BC = 95mm |

- **Travail demandé (II, p.144–145)** :
  1. **Étude du dispositif de freinage (p.144)** — « On désire étudier le dispositif de freinage du
     tour parallèle. En présence de l'enseignant: »
     - a. « Mettre la machine en marche en actionnant le bouton ou le levier de mise en marche puis
       l'arrêter avec le même bouton ou levier. Le mandrin est arrêté (cocher la bonne réponse).
       Lentement ☐        Immédiatement ☐ »
     - b. « Redémarrer la machine puis appuyer fortement sur la pédale de freinage. Le mandrin est
       arrêté (cocher la bonne réponse). Lentement ☐        Immédiatement ☐ »
     - c. « En se référant au dessin d'ensemble du dispositif de freinage du tour parallèle
       page 143. Donner le type de frein et sa commande. »
  2. **Étude cinématique du frein (p.144–145)** — énoncé verbatim :
     « Admettant que le frein à sabot fonctionne de la façon suivante (voir page 145) :
     L'opérateur exerce sur la pédale (17) une force provoquant sa rotation autour de E dans le
     sens indiqué par la flèche avec une vitesse angulaire ω(17/18) = 5 rd/s.
     La pédale agit sur le tirant (16) qui actionne le levier (12) pour le faire tourner autour de
     B. Ce levier entraîne la rotation du sabot (4) autour de A provoquant le freinage de la
     poulie (7). »
     - a. « Tracer et repérer la trajectoire TD(17/18) du point D(17/18) ; »
     - b. « Tracer et repérer la trajectoire TC(12/18) du point C(16/18) ; » [sic : indices
       hétérogènes — trajectoire indicée (12/18) pour un point indicé (16/18)]
     - c. « Calculer en m/s la vitesse instantanée V(D17/18) du point D(17/18). »
     - d. « Tracer et repérer le vecteur vitesse instantanée V(D17/18); Échelle 1mm→0,01m/s »
     - e. « Calculer la vitesse angulaire ω(12/18). »
     - f. « Déterminer graphiquement D' ( la deuxième position du point D) ; »
     - g. « Mesurer l'angle de rotation α(DED') de la pédale. »
- **Vocabulaire & terminologie officielle** : frein à sabot, frein de secours, garniture (Férodo),
  cloche, poulie motrice, tirant, tige filetée, levier de commande, liaison pivot, trajectoire,
  vitesse instantanée, vitesse angulaire (rd/s), échelle de vecteur vitesse, angle de rotation.

###### Activité 2.4 — Boîte de vitesses du tour (p.146–150)

- **Système / support d'étude** : **boîte de vitesses du tour « PINACHO »** (poulie d'entrée
  étagée + trains de baladeurs jusqu'à la broche).
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9 (p.148–150). Pictogramme (p.148) : R. PRO.
- **Ressources fournies** :
  - **Dessin d'ensemble p.146**, cartouche « **TOUR "PINACHO" — Boîte de vitesses** »,
    **Echelle : 1:3**. Coupe longitudinale portant les repères 24, 32, 33, 4, 1, 2, 3, 6, 27, 7,
    28 (haut et droite) ; 34, 35, 20, 5, 8, 13, 14, 21, 22, 30, 31, 16 (gauche) ; 29, 9, 10, 23
    (droite) ; 17, 18, 19, 15, 11, 26, 12, 25 (bas). Deux QR codes **PDF**.
  - **Nomenclature p.147** (35 repères) :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Arbre | C40 | |
| 2 | 1 | Couronne dentée | C60 | |
| 3 | 1 | Baladeur | C40 | |
| 4 | 1 | Roue dentée | C60 | |
| 5 | 1 | Roue dentée | C60 | |
| 6 | 1 | Roue dentée | C60 | |
| 7 | 1 | Pignon arbré | C60 | |
| 8 | 1 | Baladeur | C60 | |
| 9 | 1 | Roue dentée | C60 | |
| 10 | 1 | Axe | C30 | |
| 11 | 1 | Roue dentée | C60 | |
| 12 | 1 | Roue dentée | C60 | |
| 13 | 1 | Pignon | C60 | |
| 14 | 1 | Axe | C30 | |
| 15 | 1 | Roue dentée | C60 | |
| 16 | 1 | Axe | C30 | |
| 17 | 1 | Axe | C30 | |
| 18 | 1 | Pignon | C60 | |
| 19 | 1 | Roue dentée | C60 | |
| 20 | 1 | Boitier | S235 | |
| 21 | 1 | Écrou spécial | S235 | |
| 22 | 1 | Broche | C40 | |
| 23 | 1 | Couvercle | S235 | |
| 24 | 1 | Poulie | Zamak3 | |
| 25 | 1 | Bague | S235 | |
| 26 | 1 | Bague | S235 | |
| 27 | 1 | Hélice | EN-AW 1050 | |
| 28 | 1 | Corps | EN-GJL 250 | |
| 29 | 1 | Boitier | S235 | |
| 30 | 1 | Couvercle | S235 | |
| 31 | 1 | Couvercle | S235 | |
| 32 | 1 | Clavette parallèle | C 60 | |
| 33 | 2 | Roulement à aiguilles | | |
| 34 | 1 | Rondelle | | |
| 35 | 1 | Écrou hexagonal M12 | | |

  - **Schéma cinématique de la boîte pour une vitesse préréglée (p.149)** : **cinq** lignes
    d'arbres étagées face au **Bâti** (vertical, hachuré en pied) — **Poulie (24)** en entrée sur
    l'arbre **1** (baladeur Z₁, Z₂, Z₃), l'arbre **7** (bloc Z₄, Z₅, Z₆ et la roue Z₇), l'arbre
    **10** (bloc Z₈, Z₉, Z₁₀), un **arbre intermédiaire non numéroté** portant le baladeur **Z₁₈**,
    et la **Broche (22)** en sortie (roues Z₁₁, Z₁₂ et Z₁₃). Chaque ligne d'arbre est tracée d'une
    couleur différente ; trois paliers sont figurés sur le bâti (arbres 1, 7 et broche). Roues repérées **Z₁, Z₂, Z₃** (baladeur de l'arbre 1),
    **Z₄, Z₅, Z₆**, **Z₇**, **Z₈, Z₉, Z₁₀**, **Z₁₁, Z₁₂**, **Z₁₃** et **Z₁₈**.
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante** (p.148)
  > Pour pouvoir usiner des pièces de différents matériaux et des dimensions variées, ces tours
  > sont équipés d'une boîte de vitesses permettant la rotation du mandrin porte pièces à
  > différentes vitesses.
  > **Faisons l'étude de la boîte de vitesses du tour parallèle.**

- **Données numériques de l'énoncé** :
  - (p.148) chariotage d'une pièce en aluminium de **Ø24** avec un **outil à charioter en (A.R.S)** ;
    vitesse de coupe **Vc = 60 m/min**.
  - (p.149) vitesse de rotation du moteur en charge : **Nm = 1435 tr/min** ;
    rapport de transmission par poulie courroie : **r = 0,475**.
  - (p.149) nombre de dents des roues :

| Roues (Z\_i) | Z₁ | Z₂ | Z₃ | Z₄ | Z₅ | Z₆ | Z₇ | Z₈ | Z₉ | Z₁₀ | Z₁₁ | Z₁₂ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nombre de dents | 32 | 37 | 25 | 24 | 19 | 31 | 14 | 25 | 42 | 19 | 34 | 57 |

  - (p.150) Puissance du moteur **Pm = 2,95 KW** ; rendement du système poulies-courroies
    **η = 0,8** ; rendement de la boite de vitesse **η = 0,9**.
- **Travail demandé (II, p.148–150)** :
  1. **Préparation de la machine pour une opération d'usinage (p.148)** — « Calcul de la vitesse de
     rotation (ou vitesse de rotation du mandrin) pour le chariotage d'une pièce en aluminium de
     Ø24 avec un outil à charioter en (A.R.S). »
     - a. « Donner la formule : N = ……………… » *(formule à écrire par l'élève ; non imprimée)*
     - b. « On donne : Vc = 60m/min — Calculer la vitesse de rotation N. »
       Cadre de réponse : **N\_calculée = ......................... tr/min**
     - c. « Choisir sur le tour la vitesse la plus proche. »
       Cadre de réponse : **N\_choisie = ......................... tr/min**
     - d. « Comment fait-on pour régler la vitesse de rotation du tour? »
     - e. « Qu'appelle t-on l'organe permettant la modification de vitesses? »
     - f. « Identifier le nombre de vitesses possibles de l'arbre broche. »
     - g. « Pouvons-nous réaliser le réglage de la vitesse si la machine est en marche? justifier : »
  2. **Étude cinématique (p.149–150)** — « La figure ci-dessous représente le schéma de la boîte de
     vitesses pour une vitesse préréglée. »
     - a. (p.150) « Calculer la vitesse de rotation de l'arbre (1). »
     - b. (p.150) « Compléter le tableau suivant en identifiant les couples des roues engrenées qui
       assurent l'entraînement de l'arbre broche (22), le rapport de transmission et la vitesse de
       rotation de la broche. »
       Tableau à 9 lignes, toutes vides :

       | Position | Couples des roues engrenées | Rapport de transmission r\_i | Vitesse de rotation N\_i |
       | --- | --- | --- | --- |
       | 1 | | | |
       | 2 | | | |
       | 3 | | | |
       | 4 | | | |
       | 5 | | | |
       | 6 | | | |
       | 7 | | | |
       | 8 | | | |
       | 9 | | | |

     - c. (p.150) « On donne : • Puissance du moteur Pm = 2,95 KW. • Rendement du système
       poulies-courroies : η = 0,8. • Rendement de la boite de vitesse est η = 0,9. »
       - « Calculer la puissance reçue par la broche. »
       - « Déterminer la valeur du couple maximal appliqué à la broche. »
- **Vocabulaire & terminologie officielle** : broche, mandrin porte pièces, baladeur, pignon arbré,
  couronne dentée, poulie courroie, vitesse de coupe Vc, vitesse de rotation N, A.R.S (acier rapide
  supérieur), rapport de transmission, rendement, puissance, couple maximal, boîtier, corps, hélice.

###### Activité 2.5 — Dispositif d'avance automatique du tour (p.151–154)

- **Système / support d'étude** : mécanisme d'avance (manuelle puis automatique) des chariots du
  tour parallèle — traînard, chariot transversal, chariot porte-outil.
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9. Pictogrammes (p.151) : COMM, R. PRO.
  Bandeau de tête : « Transformation de mouvement ».
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante** (p.151)
  > Le travail de tournage dépend non seulement de la vitesse de coupe (vitesse de rotation) mais
  > aussi de la vitesse d'avance. L'avance peut se réaliser manuellement ou automatiquement via la
  > barre de chariotage.
  > **Faisons l'étude du mécanisme de commande de l'avance.**

- **Ressources fournies** :
  - **Photo du tablier / traînard (p.151)** avec trois cadres d'étiquettes vides reliés par des
    flèches rouges aux trois manivelles.
  - **Schéma cinématique 3D des chariots (p.152)**, légendé *Outil, Roue dentée, crémaillère,
    Banc*, avec le trièdre **x, y, z**. QR code **PDF**.
  - **Deux schémas cinématiques 3D de l'avance automatique (p.153)** :
    – à gauche (avance longitudinale) : *Crémaillère, Chariot longitudinal, Barre de chariotage,
    Roue, Vis sans fin*, roues **Z₄, Z₂, Z₃, Z₁** ;
    – à droite (avance transversale) : *Vis de commande, Chariot transversal, Barre de chariotage,
    Roue, Vis sans fin*, roues **Z₅, Z₂, Z₁**.
- **Données numériques de l'énoncé (p.153–154)** :
  - Système vis-écrou de pas : **P = 5 mm**
  - Rapport de transmission roue et vis sans fin : **r = 1/40**
  - Nombre de dents des roues :

| Roues (Zi) | Z1 | Z2 | Z3 | Z4 | Z5 |
| --- | --- | --- | --- | --- | --- |
| Nombre de dents | 32 | 16 | 18 | 9 | 10 |

  - Vitesse de rotation de la barre de chariotage : **Nb = 210 trs/min** (question d) et
    **Nbmax = 210 trs/min** (question h).
- **Travail demandé (II, p.151–154)** :
  1. (p.151) « Sur la figure ci-dessous mettre en place les étiquettes suivantes:
     - Manivelle du traînard;
     - Manivelle du chariot transversal;
     - Manivelle du chariot porte outil. »
  2. (p.151) « Compléter le tableau ci-dessous en identifiant les graduations des tambours gradués
     des différents chariots du tour.
     - a. Mettre les tambours à 0.
     - b. Tourner les trois manivelles de un tour en mesurant le déplacement de chaque chariot avec
       un réglet.
     - c. Compter le nombre de divisions du tambour gradué.
     - d. Calculer la valeur du déplacement pour une division.
     - e. Calculer la valeur de la première graduation chiffrée. »
     Tableau (toutes cellules vides) :

     | Nom du chariot | Déplacement en mm pour 1 tour | Nombre de divisions du tambour gradué | Valeur pour une division | Valeur de la 1ère graduation chiffrée |
     | --- | --- | --- | --- | --- |
     | Traînard | | | | |
     | chariot transversal | | | | |
     | chariot porte outil | | | | |

  3. (p.152) **Etude de la commande manuelle des chariots**
     - a. « Colorier par différentes couleurs sur le schéma cinématique 3D ci-dessous les éléments
       de commande manuelle pour les mouvements relatifs suivants :
       - du chariot longitudinal par rapport au banc ;
       - du chariot transversal par rapport au chariot longitudinal ;
       - du chariot porte outil par rapport au chariot transversal ;
       - de la tourelle par rapport au chariot porte outil. »
     - b. « Compléter le tableau suivant : » (toutes cellules vides)

       | Nom du chariot | Mouvement d'entrée | Mouvement de sortie | Organe menant | Dispositif de transformation de mouvement |
       | --- | --- | --- | --- | --- |
       | Traînard | | | | |
       | chariot transversal | | | | |
       | chariot porte outil | | | | |

  4. (p.153–154) **Étude de la commande automatique des chariots.**
     Texte verbatim (p.153) : « En cas d'avance automatique, le mouvement de rotation de la barre
     de chariotage se transforme en avance longitudinale ou transversale du chariot porte-outil,
     par l'intermédiaire des engrenages situés dans le tablier. »
     - a. (p.153) « Compléter le graphe de la chaîne cinématique pour la position du levier de
       commande provoquant l'avance du chariot longitudinal. »
       Graphe imprimé : **Barre de chariotage** → ▭ → ▭ → ▭ ; puis (2ᵉ rangée, sens droite→gauche)
       ▭ → ▭ → **▭ / Crémaillère** → **Chariot longitudinal**.
     - b. (p.154) « Donner l'expression littérale de la vitesse de rotation de la manivelle de
       traînard Nz en fonction de la vitesse de rotation de la barre de chariotage Nb. »
     - c. (p.154) « Donner l'expression littérale de la vitesse d'avance du traînard Vz en fonction
       de la vitesse de rotation de la barre de chariotage Nb. »
     - d. (p.154) « Pour une vitesse Nb = 210 trs/min, calculer la vitesse d'avance Vz. »
     - e. (p.154) « Compléter le graphe de la chaîne cinématique pour la position du levier de
       commande provoquant l'avance du chariot transversal. »
       Graphe imprimé : **Barre de chariotage** → ▭ → ▭ → **Roue (Z₁)** ; puis (2ᵉ rangée, sens
       droite→gauche) ▭ → ▭ → ▭ → **Chariot transversal + écrou**.
     - f. (p.154) « Donner l'expression littérale de la vitesse de rotation de la vis de commande
       du chariot transversal Nx en fonction de la vitesse de rotation de la barre de chariotage
       Nb. »
     - g. (p.154) « Donner l'expression littérale de la vitesse d'avance du chariot transversal Vx
       en fonction de la vitesse de rotation de la barre de chariotage Nb. »
     - h. (p.154) « Calculer la vitesse d'avance Vx maximale (Nbmax = 210 trs/min). »
- **Vocabulaire & terminologie officielle** : traînard (chariot longitudinal), chariot transversal,
  chariot porte-outil, tourelle, banc, tablier, tambour gradué, graduation chiffrée, réglet,
  manivelle, barre de chariotage, système vis-écrou, pas P, roue et vis sans fin, pignon–crémaillère,
  organe menant, dispositif de transformation de mouvement, vitesse d'avance, avance longitudinale /
  transversale.

---

##### Activité 3 — Maquette de boîte de vitesses (p.155–162 ; la tranche s'arrête à la fin de la p.162)

- **Système / support d'étude** : **maquette d'une boîte de vitesses d'automobile à commande
  manuelle** (5 vitesses + marche arrière, 3 arbres) **et d'un frein à tambour de stationnement**
  accompagné de son levier.
- **Compétences affichées** : CD 1.3, CD 2.3, CD 1.9 (p.158–162). Pictogrammes (p.158) : COOP,
  R. PRO, CRITI. Bandeau de tête : « Boîte de vitesses » (p.155–161), « Frein » (p.162).
- **Avertissement de manipulation, verbatim (p.155)** :
  « La maquette de la boite de vitesses est fragile. Sa manipulation doit être à tour de rôle par
  les apprenants en présence obligatoire de l'enseignant. »
- **Mise en situation (p.155)** :
  « Chaîne de transmission de puissance d'un automobile à 2 roues motrices arrières : »
  Schéma-bloc imprimé (avec une photo sous chaque bloc — moteur, embrayage, boîte de vitesses,
  pont) :
  **Energie chimique** → **Transformer l'énergie** → *P, Nm* → **Transmettre ou non la puissance**
  → *P, Nm* → **Adapter le couple et la vitesse** → *P', N'* → **Répartir la vitesse sur les deux
  roues motrices arrières** → sorties **C₁.ω₁** et **C₂.ω₂**. QR code **PDF**.

  Puis : « Les figures ci-dessous représentent la maquette d'une boîte de vitesses à commande
  manuelle d'un automobile et d'un frein accompagné de son levier. La sélection des vitesses
  s'effectue à l'aide des fourchettes commandées par un levier de changement de vitesses. »
  **Fig.1** : photo de la maquette, repères 1 à 8. **Fig.2** : vue 3D du mécanisme assemblé, **carter retiré** (écorché), légendée
  *Dispositif de commande, Arbre de sortie, Arbre d'entrée, Arbre intermédiaire*.
  Légende imprimée sous les figures :

| | |
| --- | --- |
| (1) : Levier de frein | (5) : Levier de changement de vitesse |
| (2) : Arbre d'entrée | (6) : Guide ressort |
| (3) : Secteur denté | (7) : Couvercle |
| (4) : Tige | (8) : Tringle |

- **Ressources fournies** :
  - **Dessin d'ensemble p.156**, cartouche « **Maquette de boîte de vitesses** », **Echelle: 1:2**
    (dessin imprimé tourné à 90°). Coupe portant les repères 1 à 38. En bas à droite, un croquis
    d'implantation des axes montrant les cercles primitifs **Z₃₁**, **Z₃₂** et **Z₃₃+Z₃₄** (train
    de marche arrière). QR code **PDF**.
  - **Nomenclature p.157** (38 repères ; les dentures sont données directement dans la
    désignation) :

| Rep. | Nbr. | Désignation | Rep. | Nbr. | Désignation |
| --- | --- | --- | --- | --- | --- |
| 1 | 1 | Arbre d'entrée | 20 | 1 | Ressort |
| 2 | 2 | Couvercle | 21 | 1 | Levier |
| 3 | 4 | Anneau élastique | 22 | 3 | Coulisseau |
| 4 | 4 | Roulement type BC | 23 | 1 | Fourchette |
| 5 | 1 | Pignon ; Z= 20 dents | 24 | 1 | Baladeur |
| 6 | 1 | Roue dentée ; Z= 43 dents | 25 | 1 | Coulisseau |
| 7 | 1 | Coussinet | 26 | 1 | Roue dentée ; Z= 38 dents |
| 8 | 4 | Flasque | 27 | 1 | Pignon ; Z= 20 dents |
| 9 | 12 | Tige | 28 | 3 | Tige |
| 10 | 1 | Coulisseau | 29 | 1 | Fourchette |
| 11 | 1 | Fourchette | 30 | 1 | Baladeur |
| 12 | 1 | Baladeur | 31 | 1 | Roue dentée ;Z= 45 dents |
| 13 | 1 | Pignon ; Z= 26 dents | 32 | 1 | Pignon ; Z= 15 dents |
| 14 | 1 | Roue dentée ; Z= 37 dents | 33 | 1 | Pignon ; Z= 22 dents |
| 15 | 1 | Bague | 34 | 1 | Pignon ; Z= 22 dents |
| 16 | 1 | Roue dentée ; Z= 31 dents | 35 | 1 | Arbre intermédiaire |
| 17 | 1 | Pignon ; Z= 27 dents | 36 | 1 | Arbre sortie |
| 18 | 1 | Couvercle | 37 | 2 | Flasque extérieur |
| 19 | 1 | Rotule | 38 | 1 | Couvercle |

  - **Schéma cinématique p.157** : arbre d'entrée (1) en haut, arbre intermédiaire au milieu, arbre
    de sortie (36) à droite. Repères portés sur le schéma : 5, 12, 13, 16, 24, 26, 30, 31 (rangée
    supérieure) et 6, 14, 17, 27, 32, 33, 34 (rangée inférieure) ; annotations des positions de
    baladeurs **V-IV**, **III-II**, **I-MA**.
  - **Fig.3 (p.161)** : vue 3D éclatée du **frein de stationnement à tambour**, légendée *Levier,
    Tirant, Biellette, Tige réglable, Bras, Came, Tambour, Machoires* [sic : sans cédille].
  - **Fig.4 (p.162)** : coupe circulaire du frein à tambour (deux mâchoires + ressort), avec
    **4 lignes de repère vides** à compléter et une seule étiquette imprimée : **Garniture**.
- **Encadré officiel (verbatim)** :

  > **I. Situation déclenchante** (p.158)
  > La boîte de vitesses, est un système mécanique de transmission de puissance, qui permet
  > d'engendrer différents rapports de vitesses du moteur aux roues motrices d'un véhicule.
  > La boîte est constituée de plusieurs éléments permettant le changement des différents rapports
  > de vitesses.
  > **Faisons une analyse de fonctionnement de cette boîte, pour identifier ses constituants.**

- **Données numériques de l'énoncé** :
  - Dentures : voir la nomenclature p.157 (Z₅=20, Z₆=43, Z₁₃=26, Z₁₄=37, Z₁₆=31, Z₁₇=27, Z₂₆=38,
    Z₂₇=20, Z₃₁=45, Z₃₂=15, Z₃₃=22, Z₃₄=22 dents).
  - (p.160) Points de lecture du graphique **N'₃₆ = f (N'₁)** : 1ᵉʳᵉ vitesse **N'₁ = 8** ;
    2ᵉᵐᵉ vitesse **N'₁ = 2,5** et **N'₃₆ = 0,64** ; 3ᵉᵐᵉ vitesse **N'₁ = 3,5** ;
    4ᵉᵐᵉ vitesse **N'₁ = 2** ; 5ᵉᵐᵉ vitesse **N'₁ = 1**.
  - (p.161) Vitesse de rotation du moteur : **Nm = 3000 tr/min**.
- **Travail demandé (II, p.158–162)** :

  **A. Analyse fonctionnelle (p.158–159)**
  1. (p.158) « Compléter l'actigramme A-0 ci-dessous : »
     Cadre **A-0** imprimé, portant en dessous la mention **Boite de vitesses** ; entrées, sorties,
     données de contrôle et fonction sont **toutes en pointillés** (à renseigner).
  2. (p.158) « En se référant à la maquette de la boîte de vitesses compléter le tableau de
     liaisons suivant : »

     | Liaison | Nom de la liaison |
     | --- | --- |
     | Levier (21) + (19) / Carter (38) + (18) + (20) | *(à compléter)* |
     | Roue dentée (31) / Arbre de sortie (36) | *(à compléter)* |
     | Arbre intermédiaire (35) / Flasques extérieurs (37) | *(à compléter)* |
     | Pignon (5) / Roue dentée (6) | *(à compléter)* |

  3. (p.158–159) « En observant la maquette de boîte de vitesses, Indiquer par une croix le(s)
     type(s) d'engrenage(s) utilisé(s) pour transmettre la puissance de l'arbre d'entrée (1) vers
     l'arbre de sortie (36). »
     Tableau de 4 colonnes, chacune illustrée d'une photo et suivie d'une case à cocher :
     **Engrenage conique | Engrenage hélicoïdal | Engrenage intérieur à denture droite | Engrenage
     extérieur à denture droite**.
  4. (p.159) « Pour les types d'engrenages identifiés dans la question précédente, indiquer dans le
     tableau suivant la ou les conditions d'engrènement. »
     Tableau : ligne de tête « **Nature de la denture** » couvrant deux colonnes
     « Denture ............. » et « Denture ............. » ; ligne « **Conditions d'engrènement** »
     avec trois lignes de pointillés dans chaque colonne.
  5. (p.159) « Compléter le tableau suivant en indiquant la solution technologique assurant chaque
     fonction. »

     | Fonction | Solution |
     | --- | --- |
     | Guider en rotation l'arbre (35) | *(à compléter)* |
     | Guider en translation la roue dentée (31) | *(à compléter)* |
     | Déplacer le baladeur (30) | *(à compléter)* |
     | Guider en translation le coulisseau (22) | *(à compléter)* |

  **B. Etude des caractéristiques de la transmission (p.159–161)**
  1. (p.159) « Dans quelle position peut-on avoir un rapport de transmission nul ? »
     Cases imprimées : **Point mort** [....]   **Marche Avant** [....]   **Marche Arrière** [....]
  2. (p.159) « Manœuvrer le levier de commande (21) et déduire le nombre de vitesses possibles »
  3. (p.159) « Expliquer pour quelle raison le constructeur a choisi des dentures droites pour la
     roue (34) de la marche arrière. »
  4. (p.159) « Justifier la présence des roues (33) et (34). »
  5. (p.159–160) « Pour chaque position du levier (21), compléter le tableau ci-dessous en
     identifiant les couples des roues engrenées qui assurent l'entraînement de l'arbre de sortie
     (36) et calculer le rapport de transmission correspondant. »

     | Position | Couples des roues dentées | Rapport de transmission « r » |
     | --- | --- | --- |
     | M. Arrière | (Z5 ,Z6) ;(Z32 ,Z33) ;(Z34,Z31) | *(à compléter)* |
     | 1 | *(à compléter)* | *(à compléter)* |
     | 2 | *(à compléter)* | *(à compléter)* |
     | 3 | *(à compléter)* | *(à compléter)* |
     | 4 | *(à compléter)* | *(à compléter)* |
     | 5 | *(à compléter)* | *(à compléter)* |

     *(Seule la ligne « M. Arrière » est pré-remplie ; elle sert de modèle. Les indices Z\_i y
     désignent les repères de nomenclature p.157.)*
  6. (p.160) « On donne la courbe du nombre de tours : N'36 = f (N'1) »
     Graphique imprimé : ordonnée **N'₃₆ (Nombre de tours de l'arbre de sortie)** graduée de 0,1 à
     2 par pas de 0,1 ; abscisse **N'₁ (Nombre de tours de l'arbre d'entrée)** graduée
     0 ; 0,5 ; 1 ; 1,5 ; 2 ; 2,5 ; 3 ; 3,5 ; 4 ; 4,5 ; 5 ; 5,5 ; 6 ; **6,6** [sic — la graduation
     régulière attendue serait 6,5] ; 7 ; 7,5 ; 8 ; 8,5 ; 9 ; 9,5 ; 10.
     Quatre droites passant par l'origine, étiquetées **5ème vitesse** (rouge, la plus raide),
     **4ème vitesse** (jaune), **3ème vitesse** (bleu foncé) et **1ère vitesse** (magenta, la moins
     raide). La courbe de la 2ᵉᵐᵉ vitesse est **absente** : c'est l'objet de la question b.
     - a. « A partir du graphique (voir page précédente), compléter le tableau suivant : »

       | | Nombre de tours de l'arbre d'entrée | Nombre de tours de l'arbre de sortie | Rapport de transmission |
       | --- | --- | --- | --- |
       | 1ère Vitesse | 8 | *(à compléter)* | *(à compléter)* |
       | 2ème Vitesse | 2,5 | 0,64 | *(à compléter)* |
       | 3ème Vitesse | 3,5 | *(à compléter)* | *(à compléter)* |
       | 4ème Vitesse | 2 | *(à compléter)* | *(à compléter)* |
       | 5ème Vitesse | 1 | *(à compléter)* | *(à compléter)* |

     - b. « En se référant au tableau ci-dessus, tracer sur le même graphique la courbe de nombres
       de tours correspondant à la 2ème vitesse. »
     - c. « Comparer les résultats des rapports des vitesses trouvés par la méthode graphique à ceux
       obtenus par la méthode analytique (voir question 5.). »
  7. (p.161) « En se référant à la maquette de la boîte de vitesses et au schéma cinématique du
     dossier technique, placer ci-dessous les baladeurs (12) et (24) pour obtenir la 3ème position
     du levier de commande (21). »
     Schéma cinématique identique à celui de la p.157, mais **les deux baladeurs (12) et (24) sont
     dessinés à l'écart, hors ligne d'arbre** (étiquetés « Baladeur 12 » et « Baladeur 24 »), et
     leurs emplacements sur les arbres sont laissés en **traits mixtes fins** ; repères présents sur
     le schéma : 5, 13, 16, 26, 30, 31, 33, 34, 6, 14, 17, 27, 32 ; annotations **V-IV**,
     **III-II**, **I-MA** ; **Arbre d'entrée (1)** et **Arbre de sortie (36)**.
  8. (p.161) « Pour quelle raison les roues (16) et (17) sont à dentures hélicoïdales ? »
  9. (p.161) « Par quoi est assurée l'obtention de la 3ème vitesse : (Crabotage / Adhérence) »
  10. (p.161) « Calculer la vitesse de rotation de l'arbre de sortie (36) pour cette position des
      baladeurs de la question 7. (On donne Nm = 3000tr/min). »

  **C. Etude du frein de stationnement (p.161–162)**
  *(La section s'ouvre p.161 sur la Fig.3 ; le questionnaire est imprimé p.162.)*
  1. (p.162) « Compléter le graphe des éléments qui participent au freinage. »
     Graphe imprimé : **Levier** → ▭ → ▭ → ▭ ; puis (2ᵉ rangée, sens droite→gauche)
     **Bras** → ▭ → ▭ → **Tambour**.
  2. (p.162) « Donner le nom du frein utilisé. »
  3. (p.162) « Identifier le type de commande de ce frein. »
  4. (p.162) « Identifier le mode d'action (radiale ou axiale ?). »
  5. (p.162) « En vous aidant de la maquette, compléter la désignation des pièces sur la (fig.4). »
  6. (p.162) « Donner le rôle du ressort. (Voir fig.4) »
  7. (p.162) « En manipulant le frein de la maquette, compléter (en mettant une croix) le tableau
     ci-dessous. »

     | Levier du frein à main | Tambour — Tourne | Tambour — Fixe |
     | --- | --- | --- |
     | Non actionné | | |
     | Actionné | | |

  8. (p.162) « En se référant à la (fig.3) ; Compléter, au crayon et au instruments [sic], la
     représentation du dispositif de freinage dans la position freinée. »
     Deux dessins circulaires imprimés côte à côte : **« Position : Libre »** (tambour + deux
     mâchoires + ressort déjà tracés) et **« Position: Freinée »** (tambour seul, l'intérieur est à
     compléter par l'élève).
- **Vocabulaire & terminologie officielle** : actigramme A-0, baladeur, fourchette, coulisseau,
  tringle, secteur denté, guide ressort, rotule, flasque extérieur, arbre d'entrée / intermédiaire /
  de sortie, carter, point mort, marche avant, marche arrière (M. Arrière), rapport de transmission
  nul, engrenage conique / hélicoïdal / intérieur à denture droite / extérieur à denture droite,
  conditions d'engrènement, nature de la denture, crabotage, adhérence, roue de renvoi (roues 33 et
  34), frein de stationnement, frein à tambour, mâchoires, came, bras, biellette, tige réglable,
  tirant, garniture, mode d'action radial / axial, méthode graphique / méthode analytique.

##### Bornes de scope observées — p.129–162

- ✅ **INCLUS** dans cette tranche, traité explicitement et intégralement :
  - **Embrayage à disque** : constitution (dessin d'ensemble + nomenclature 38 rep.), positions
    embrayée/débrayée, transmission par adhérence, mise en charge progressive, effort presseur,
    types de surface de friction, chaîne de commande, et le **calcul du couple transmissible
    Ct = (2/3)·n·f·N·(R³−r³)/(R²−r²)** avec choix de matériau de garniture par le coefficient de
    frottement (p.130–135).
  - **Embrayage limiteur de couple du tour** (barre de chariotage) : transmission par obstacle vs
    adhérence, embrayage progressif/instantané, moletage, réglage du couple à transmettre, calcul
    de Ct avec f = 0,45 et N = 150 N (p.138–141).
  - **Frein à sabot** : constitution, type de frein et sa commande, et une **étude cinématique
    graphique complète** (trajectoires, vitesse instantanée en m/s, vecteur vitesse à l'échelle
    1 mm → 0,01 m/s, vitesse angulaire par changement de solide, deuxième position, angle de
    rotation) — p.142–145.
  - **Boîte de vitesses du tour** : vitesse de coupe → vitesse de rotation (Vc = 60 m/min, Ø24),
    schéma cinématique à **14 roues repérées** (Z₁→Z₁₃ et Z₁₈), dont 12 avec leur nombre de
    dents, rapport de transmission par poulie-courroie, tableau des
    **9 positions** de baladeurs, chaîne de rendements (η poulies-courroies 0,8 × η BdV 0,9) et
    couple maximal à la broche (p.146–150).
  - **Transformation de mouvement** : commande manuelle et automatique des chariots, tambours
    gradués, **système vis-écrou (P = 5 mm)**, **roue et vis sans fin (r = 1/40)**,
    **pignon–crémaillère**, expressions littérales Nz(Nb), Vz(Nb), Nx(Nb), Vx(Nb) et applications
    numériques à Nb = 210 tr/min (p.151–154).
  - **Boîte de vitesses d'automobile (maquette)** : chaîne de transmission de puissance d'un
    véhicule 2 roues motrices arrières, actigramme A-0, tableau de liaisons, **typologie des
    engrenages et conditions d'engrènement**, solutions technologiques de guidage, rapports de
    transmission des 5 vitesses + marche arrière, exploitation d'un **graphique N'₃₆ = f(N'₁)** et
    confrontation graphique/analytique, positionnement des baladeurs, crabotage (p.155–161).
  - **Frein de stationnement à tambour** : graphe des éléments, nom du frein, type de commande,
    mode d'action radial/axial, rôle du ressort, comportement du tambour levier actionné/non
    actionné, tracé de la position freinée (p.161–162).
- ⛔ **EXCLU / seulement annoncé** à ce stade de la tranche :
  - **Machines thermiques** (CD 1.9) : annoncées dans la séquence et le tableau de compétences
    p.129, non traitées **dans ces pages** — le thème les traite plus loin, à l'activité 5.1
    « Machine thermique » (p.187–191).
  - **Trains épicycloïdaux simples** : annoncés p.129 (savoirs de CD 1.3/CD 2.3), non traités
    **dans ces pages** — le thème les traite plus loin, à l'activité 6.2 « Train épicycloïdal »
    (p.208–210) et dans la synthèse (p.211–215).
  - **Excentriques, cames, bielle-manivelle, liens flexibles** : annoncés p.129 comme
    transformations de mouvement ; la tranche ne traite explicitement que **vis-écrou** et
    **pignon–crémaillère** (p.151–154).
  - **Accouplements** et **limiteurs de couples** en tant que tels : cités p.129 ; seul
    l'embrayage-limiteur du tour (p.138–141) les approche.
  - **Formule de la vitesse de rotation N = f(Vc, D)** (p.148, question a) : **non imprimée** — le
    manuel demande à l'élève de la donner.
  - **Tableau des vitesses disponibles sur le tour** (p.148, question c « choisir sur le tour la
    vitesse la plus proche ») : **non imprimé** — la lecture se fait sur la machine réelle.
  - **Aucun corrigé, aucune synthèse encadrée de fin d'activité** dans cette tranche : le manuel
    est un *manuel d'activités* à trous ; il n'y a ni « Je retiens », ni « Retenir », ni
    « Rappel ». La seule règle générale énoncée dans la tranche est la formule de Ct (p.135), imprimée hors encadré ; les autres
    encadrés sont les **Situations déclenchantes** (p.133, 137, 140, 144, 148, 151, 158).
  - **Renvois hors tranche** : les QR codes (Vid / PDF, dont **QR49** p.138) pointent vers des
    ressources vidéo et PDF externes, non transcriptibles ici.
  - **Suite de l'Activité 3** : la p.162 se termine sur la question 8 du § C. L'**Activité 3**
    s'achève là ; la p.163 ouvre l'**Activité 4** (fraiseuse universelle).

##### Activité 4 — Fraiseuse universelle (p.163–180)

L'activité 4 se déroule en trois volets successifs, chacun avec sa propre présentation
(mise en situation + dessin d'ensemble + nomenclature) puis son travail demandé :
**4.1 Frein électromagnétique** (p.163–167), **4.2 Boîte de vitesses** (p.168–175),
**4.3 Transformation de mouvement — Vis écrou** (p.176–180).

---

###### Activité 4 — Présentation du support d'activité : Frein (p.163–165)

- **Système / support d'étude** : fraiseuse universelle « Milko-12 » ; zone d'étude = le frein
  électromagnétique en bout d'arbre moteur.
- **Compétences affichées** : aucune pastille CD sur p.163–165 (le bandeau ne porte que
  « TRANSMISSION DE PUISSANCE / Frein »).
- **Mise en situation (p.163, verbatim)** :

  > La fraiseuse est une machine-outil permettant de réaliser différentes opérations
  > d'usinage, la majorité de ces machines sont équipées de freins pour différentes
  > raisons :
  > - Pour de très courtes opérations il permet de gagner du temps au changement de
  >   pièce en minimisant le temps d'arrêt de l'outil.
  > - Dans le cas d'un accident (cassure de l'outil, de la pièce ou en cas de blessure) où
  >   l'arrêt immédiat de la broche de la machine sera indispensable.

- **Ressources fournies** :
  - p.163 : photographie de la fraiseuse universelle « Milko-12 », avec encart « Zone d'étude »
    agrandissant le frein. Éléments annotés sur l'encart : **Plateau mobile**, **Moteur**,
    **Disque frein**, **Bobine**. QR-code étiqueté **Vid** (vidéo).
  - p.164 : **dessin d'ensemble** en coupe du frein électromagnétique, repères 1 à 23.
    Cartouche : « Fraiseuse universelle — Frein électromagnétique », **Échelle 1:2**,
    symbole de projection européenne (cône + cercles).
  - p.165 : **nomenclature** complète (23 repères).

- **Nomenclature du frein électromagnétique (p.165)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Cage du ventilateur | S235 | |
| 2 | 1 | Ventilateur | PVC | |
| 3 | 3 | Écrou hexagonal ISO 4032 - M10 | | Standard |
| 4 | 1 | Armature de bobine | | |
| 5 | 3 | Écrou bas hexagonal ISO 4035 - M10 | | Standard |
| 6 | 3 | Écrou hexagonal autofreiné ISO 7040 - M10 | | Standard |
| 7 | 3 | Ressort | 51Cr V4 | |
| 8 | 3 | Goujon M10 | | Standard |
| 9 | 1 | Moyeu | C35 | |
| 10 | 1 | Flasque | | |
| 11 | 2 | Roulement rigide à billes | | |
| 12 | 1 | Stator | Al Si13 | |
| 13 | 1 | Bague entretoise | | |
| 14 | 2 | Garniture | | |
| 15 | 4 | Vis à tête cylindrique à six pans creux M8 | | Standard |
| 16 | 1 | Disque de frein | | |
| 17 | 1 | Plateau mobile | | |
| 18 | 1 | Clavette parallèle | | |
| 19 | 1 | Anneau élastique | | Standard |
| 20 | 1 | Câble d'alimentation | | |
| 21 | 1 | Arbre moteur | C40 | bout strié |
| 22 | 1 | Bobine | | |
| 23 | 1 | Bague de serrage | 51Cr V4 | |

- **Vocabulaire & terminologie officielle** : frein électromagnétique, disque de frein, plateau
  mobile, armature de bobine, bobine, stator, flasque, moyeu, garniture, bague entretoise,
  bague de serrage, goujon, écrou autofreiné, écrou bas, cage du ventilateur, broche.

---

###### Activité 4.1 — Frein (p.166–167)

- **Système / support d'étude** : frein électromagnétique de la fraiseuse universelle « Milko-12 »
  (dessin d'ensemble p.164, nomenclature p.165).
- **Compétences affichées** : p.166 sans pastille (picto **R. PRO**) ; p.167 **CD 2.2 / CD 3.8**.
- **Encadré « I. Situation déclenchante » (p.166, verbatim)** :

  > L'utilisation prolongée de la machine, exige un contrôle préventif visant les pannes
  > inopinées.
  >
  > **Dans notre cas l'organe ciblé pour cette vérification est le frein électromagnétique.**

- **Consignes de sécurité (p.166, verbatim)** — bloc rouge, accompagné des pictogrammes
  « Sécurité » (triangle rouge) et « Danger Electrique » :

  > **Consignes de sécurité**
  > Durant le déroulement de l'activité :
  > - Dans un premier temps la fraiseuse ne doit pas être sous tension
  > - Effectuer les manipulations avec des grandes précautions et en présence de votre professeur.

- **Ressources fournies** : dessin d'ensemble p.164 et sa nomenclature p.165 ; schéma cinématique
  partiel à compléter (p.166, en bas à droite) ; expression du couple de freinage donnée (p.167).
- **Données numériques de l'énoncé** : coefficient de frottement **f = 0,4** ; couple de freinage
  visé **Cf = 18 Nm** ; nombre de surfaces de frottement **n** et rayons **r**, **R** (en mm) à
  relever sur le dessin ; classe d'équivalence donnée
  **A = { 1, 3, 4, 5, 6, 8, 10, 13, 15, BE11, 12, 22, 20 }**.

- **Travail demandé (II. Travail demandé — p.166–167)** :
  1. Enlever avec précaution la cage du ventilateur (1), (Bien ranger les vis de fixation)
  2. Mettre sous tension la machine.
  3. Mettre en marche la machine avec le bouton d'essai (prendre une distance suffisante par
     rapport au moteur)
  4. En se référant au dessin d'ensemble et sa nomenclature, identifier la nature du mouvement
     des différentes pièces par rapport au bâti de la machine en mettant une croix dans la case
     correspondante. — Tableau à quatre colonnes **Pièce / Tournante / Glissante / Fixe**, lignes :

     | Pièce | Tournante | Glissante | Fixe |
     | --- | --- | --- | --- |
     | Disque de frein (16) | … | … | … |
     | Plateau mobile (17) | … | … | … |
     | Armature de bobine (4) | … | … | … |
     | Bride moteur (10) | … | … | … |

  5. Compléter les blocs cinématiques qui constituent le frein ainsi que le schéma cinématique
     (symboles normalisés et repères des classes d'équivalences).
     A = { 1, 3, 4, 5, 6, 8, 10, 13, 15, BE₁₁, 12, 22, 20 }
     B = { …………………………………………………… }
     C = { …………………………………………………… }
     D = { …………………………………………………… }
     *(Figure à droite : ébauche de schéma cinématique — un axe horizontal rouge, deux liaisons
     hachurées vertes, deux symboles de liaison encadrés d'une croix, un symbole de ressort en
     bas ; la classe **A** est fléchée, trois autres flèches partent de pointillés à renseigner.)*
  6. Quelle est le type de commande du frein ?
  7. Suite à l'état du dessin d'ensemble.
     a. Indiquer si la bobine (21) est excitée ou non, justifier votre réponse.
     b. Déduire dans ce cas si la fraiseuse est freinée ou libre.
  8. On donne l'expression du couple de freinage
     **Cf = (2/3) · Fp · f · n · (R³ − r³) / (R² − r²)** et le coefficient de frottement **f = 0,4**.
     a. Déduire du dessin d'ensemble le nombre de surfaces de frottement « n » et relever les
        rayons correspondants « r » et « R ».
        n = ………… ,  r = ………… mm ,  R = ………… mm
     b. Calculer l'effort presseur Fp fourni par les ressorts (7), permettant un couple de
        freinage **Cf = 18 Nm**.
     c. Déduire l'effort de chaque ressort.
  9. Donner le rôle des écrous hexagonaux autofreinés (6).

- **Formule imprimée dans l'énoncé de la question 8 (p.167, verbatim — non encadrée)** :

  > Cf = 2/3 · F<sub>p</sub> · f · n · (R³ - r³) / (R² - r²)

- **Vocabulaire & terminologie officielle** : couple de freinage, effort presseur, surfaces de
  frottement, coefficient de frottement, classes d'équivalence, blocs cinématiques, schéma
  cinématique, symboles normalisés, bâti, type de commande, bobine excitée, freinée / libre.

---

###### Activité 4.2 — Présentation du support d'activité : Boîte de vitesses (p.168–171)

- **Système / support d'étude** : boîte de vitesses de la fraiseuse universelle (photo p.168 :
  fraiseuse « Milko-14 », zone d'étude cadrée en rouge sur la colonne de la machine).
- **Compétences affichées** : aucune pastille CD sur p.168–171.
- **Mise en situation (p.168, verbatim)** :

  > Le principe de base de l'usinage est l'enlèvement de matière. Il est obtenu par la coupe du
  > matériau constituant la pièce.
  > En usinage, la vitesse de coupe dépend de la matière usinée, du type d'opération, de l'outil,
  > de l'état de surface souhaité, etc. C'est pour cette raison que la machine-outil est équipée
  > d'un mécanisme permettant le réglage de la vitesse de la broche après avoir choisi la vitesse
  > de coupe convenable. Dans notre cas on va s'intéresser à ce mécanisme qui est la boite de
  > vitesses de la fraiseuse universelle.

- **Ressources fournies** :
  - p.169 : **dessin d'ensemble** de la boîte de vitesses, deux vues en coupe superposées,
    repères 1 à 50. Cartouche : « Fraiseuse universelle — Boîte de vitesses »,
    **Echelle 1:4** [sic — « Echelle » sans accent], symbole de projection européenne.
    QR-code **PDF**. Note portée sur le dessin : « Nb: Les commandes des baladeurs sont
    ramennées [sic] dans le même plan ».
  - p.170–171 : **nomenclature** (repères 1 à 51, la ligne 51 étant volontairement laissée vide
    pour la pièce ajoutée à la question 5.b p.175).

- **Nomenclature de la boîte de vitesses (p.170–171)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Moteur électrique | | |
| 2 | 4 | Vis à tête hexagonale ISO 4014 - M10 | | Standard |
| 3 | 4 | Rondelle M10 | | Standard |
| 4 | 1 | Bâti | EN-GJL-200 | |
| 5 | 1 | Arbre moteur | C40 | |
| 6 | 1 | Pignon-baladeur | 20 Ni Cr Mo 2 | Z6 = 16 dents |
| 7 | 1 | Pignon | 20 Ni Cr Mo 2 | Z7 = 24 dents |
| 8 | 1 | Pignon | 20 Ni Cr Mo 2 | Z8 = 21 dents |
| 9 | 1 | Clavette parallèle | | Standard |
| 10 | 3 | Roulement rigide à billes | | Standard |
| 11 | 5 | Anneau élastique | | Standard |
| 12 | 3 | Bouchon | | Standard |
| 13 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z13 = 37 dents |
| 14 | 1 | Pignon | 20 Ni Cr Mo 2 | Z14 = 19 dents |
| 15 | 1 | Arbre intermédiaire | | |
| 16 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z16 = 34 dents |
| 17 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z17 = 42 dents |
| 18 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z18 = 56 dents |
| 19 | 1 | Pignon | 20 Ni Cr Mo 2 | Z19 = 17 dents |
| 20 | 1 | Pignon-baladeur | 20 Ni Cr Mo 2 | Z20 = 34 dents |
| 21 | 1 | Arbre intermédiaire cannelé | C40 | |
| 22 | 1 | Clavette parallèle | | Standard |
| 23 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z23 = 49 dents |
| 24 | 1 | Couvercle | EN-GJL-200 | |
| 25 | 1 | Roulement à rouleaux coniques | | Standard |
| 26 | 1 | Broche | C40 | Traité |
| 27 | 1 | Porte outil conique | C35 | Traité |
| 28 | 2 | Vis à tête cylindrique à six pans creux M6 | | Standard |
| 29 | 2 | Tenon | | |
| 30 | 3 | Vis à tête cylindrique à six pans creux M8 | | Standard |
| 31 | 1 | Roue dentée | 20 Ni Cr Mo 2 | Z31 = 73 dents |
| 32 | 1 | Clavette parallèle | | Standard |
| 33 | 1 | Pignon | 20 Ni Cr Mo 2 | Z33 = 34 dents |
| 34 | 1 | Écrou à encoches auto-freiné | | Standard |
| 35 | 2 | Roulement rigide à billes avec segment d'arrêt | | Standard |
| 36 | 1 | Roulement à rouleaux coniques | | Standard |
| 37 | 1 | Écrou à encoches auto-freiné | | Standard |
| 38 | 1 | Tirant de serrage | | |
| 39 | 1 | Couvercle | EN-GJL-200 | |
| 40 | 1 | Cale de réglage | | |
| 41 | 3 | Fourchette | | |
| 42 | 3 | Goupille élastique | | Standard |
| 43 | 2 | Axe | | |
| 44 | 3 | Plaque | | |
| 45 | 3 | Ressort | 51 Cr V 4 | |
| 46 | 3 | Bille | | |
| 47 | 3 | Barillet | | |
| 48 | 3 | Poignée | | |
| 49 | 1 | Joint plat | | |
| 50 | 1 | Bouchon | | Standard |
| 51 | … | ……………………………. | | |

- **Vocabulaire & terminologie officielle** : boîte de vitesses, pignon-baladeur, baladeur,
  arbre intermédiaire cannelé, broche, porte-outil conique, fourchette, barillet, tirant de
  serrage, cale de réglage, roulement à rouleaux coniques, écrou à encoches auto-freiné,
  vitesse de coupe, enlèvement de matière.

---

###### Activité 4.2 — Travail demandé : Boîte de vitesses (p.172–175)

- **Système / support d'étude** : boîte de vitesses de la fraiseuse universelle
  (dessin d'ensemble p.169, nomenclature p.170–171).
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.172, 173, 174, 175). Pictos p.172 :
  **COOP**, **DECI**, **CRITI**.
- **Encadré « I. Situation déclenchante » (p.172, verbatim)** :

  > Pour pouvoir usiner des pièces de différents matériaux avec des outils variés, les fraiseuses
  > sont équipées d'une boîte de vitesses permettant la rotation de la broche à différentes
  > vitesses.
  >
  > **Faisons l'étude de la boîte de vitesses de la fraiseuse.**

- **Ressources fournies** : machine réelle au laboratoire, plaque signalétique du moteur,
  tachymètre, plaque des vitesses de la machine (photo p.172), schéma cinématique de la boîte
  (p.173), dessin d'ensemble + nomenclature (p.169–171), figure partielle du barillet (p.175),
  grille de graphe de montage (p.175).

- **Données numériques de l'énoncé** :
  - Plaque des vitesses photographiée p.172 (12 vitesses lisibles, deux colonnes par ligne,
    sélection par un repère de couleur ■ / □, un levier **A / B** et un levier **1 / 2 / 3**) :

    | Position | Colonne gauche | Colonne droite |
    | --- | --- | --- |
    | A / 1 | 50 | 128 |
    | A / 2 | 240 | 92 |
    | A / 3 | 68 | 180 |
    | B / 1 | 910 | 352 |
    | B / 2 | 653 | 1700 |
    | B / 3 | 1280 | 490 |

  - Exemple de codage donné p.172 : « **Faiseuse** [sic] Milko : (■ / B / 1) → 352 ou
    (□ / A / 3) → 180 ».
  - Engrenage pignon (7) / roue (16) : **module m = 3 mm**, **entraxe a = 87 mm**,
    **rapport r = 12/17**.
  - **Rendement de la boîte de vitesses Ŋ = 0,8** [sic — glyphe imprimé à la place de η].
  - Puissance moteur **Pm** et fréquence de rotation **Nm** : à relever sur la plaque
    signalétique (cases vides dans le manuel).

- **Travail demandé (II. Travail demandé — p.172–175)** :
  1. Sur la machine :
     a. Identifier les caractéristiques du moteur inscrites sur la plaque signalétique.
        — Tableau à remplir : **Puissance (Pm)** | **Fréquence de rotation (Nm)**.
     b. Saisir la gamme des vitesses, puis remplir dans l'ordre croissant le tableau suivant
        selon le modèle de machine existant au laboratoire.
        — Deux tableaux de 6 colonnes (positions **1 à 6** puis **7 à 12**), lignes
        « Fréquence de rotation » et « \* Combinaison des levier » [sic].
        \* Exemple : Faiseuse [sic] Milko : (■ / B / 1) → 352 ou (□ / A / 3) → 180.
        D'autres modèles (plus anciens) peuvent être repérés par la position des leviers.
  2. Régler la vitesse la plus faible, puis mettre la machine en marche et à l'aide d'un
     tachymètre, mesurer la vitesse de rotation de la broche.
     - Vitesse réglée : N… = ……………………
     - Vitesse mesurée : N<sub>mesurée</sub> = ……………………
     Comparer les deux vitesses puis écrire vos constatations
  3. On Donne le schéma cinématique de la boite de vitesses de la fraiseuse
     a. Que signifie le symbole représenté à gauche du moteur ?
     b. Sachant que les roues dentées (7) et (16) sont cylindriques à denture droite,
        compléter le tableau si dessous [sic] :

        | Pignon - roue | Module m (mm) | Nombre de dents Z | Diamètre primitif d (mm) | Entraxe a (mm) | Rapport r |
        | --- | --- | --- | --- | --- | --- |
        | Pignon (7) | 3 | ……………… | ……………… | 87 | 12/17 |
        | Roue (16) | 3 | ……………… | ……………… | 87 | 12/17 |

        Calcul : ……………………………………………………………
  4. A partir du dessin d'ensemble de la boîte de vitesses et sa nomenclature.
     a. Identifier les couples des roues en prise assurant la plus petite vitesse de rotation
        et donner l'expression du rapport **r = N₂₆ / N<sub>m</sub>**
        r = N₂₆ / N<sub>m</sub> = (…… , ……) ; (…… , ……) ; (…… , ……) = ………………
     b. Calculer la vitesse de rotation de la broche (26) **N₂₆mini**.  → case encadrée :
        N₂₆mini = ………………
     c. Identifier les couples des roues en prise assurant la plus grande vitesse de rotation
        et donner l'expression du rapport **r = N₂₆ / N<sub>m</sub>**
        r = N₂₆ / N<sub>m</sub> = (…… , ……) ; (…… , ……) ; (…… , ……) = ………………
     d. Calculer la vitesse de rotation de la broche (26) **N₂₆maxi**.  → case encadrée :
        N₂₆maxi = ………………
     e. On donne le rendement de la boite de vitesses **Ŋ = 0,8** [sic pour η] ; Calculer la
        puissance sur la broche (26).
     f. Calculer le couple **C₁** à la broche pour la vitesse **N₂₆mini**  → case encadrée :
        C₁ = ………………
     g. Calculer le couple **C₂** à la broche pour la vitesse **N₂₆maxi**  → case encadrée :
        C₂ = ………………
  5. Etude du mécanisme de changement de vitesses
     a. Donner la fonction de la bille (46) et le ressort (45).
     b. La bille (46) est susceptible de s'éjecter facilement par le ressort (45) au moment de
        montage ou de démontage. On désire modifier la solution en utilisant une vis de pression
        permettant de faciliter le montage et régler la tension du ressort. Compléter cette
        solution à l'échelle du dessin ci-dessous.
        *(Dessin p.175 : coupe locale du barillet monté sur le bâti (4) et l'axe (43), avec les
        repères sortis 47 — barillet, 42 — goupille élastique, 46 — bille, 45 — ressort et
        51 — pièce nouvelle à dessiner ; à droite les repères 4 et 43 sur la coupe.)*
     c. Compléter le graphe de montage de la bille (46) relatif à la nouvelle solution.
        *(Grille quadrillée p.175 : trois cases vides empilées « …. » alimentent le bloc
        « Sous- ensemble restant "Barillet" », lui-même relié par une flèche au bloc
        « Ensemble boite de vitesses ».)*

- **Schéma cinématique de la boîte de vitesses (p.173) — description** : quatre lignes d'arbres
  horizontales superposées, tracées en couleurs.
  - En bas, l'**arbre moteur (5)** issu du bloc « **Moteur** » (avec, à gauche du moteur, un
    symbole à identifier — question 3.a) : il porte le pignon-baladeur triple **Z₆ – Z₇ – Z₈**.
  - Au-dessus, l'**arbre intermédiaire (15)** portant **Z₁₃**, **Z₁₄**, **Z₁₆**, **Z₁₇**.
  - Au-dessus, l'**arbre intermédiaire cannelé (21)** portant **deux baladeurs** : le baladeur
    **Z₂₀ – Z₂₃** (qui engrène avec Z₁₆ ou Z₁₄ de l'arbre 15) et le baladeur **Z₁₈ – Z₁₉** (qui
    engrène avec Z₃₃ ou Z₃₁ de la broche).
  - En haut, l'ensemble **broche (26+27)** portant **Z₃₁** et **Z₃₃**.
  - Les liaisons pivot sont figurées par des rectangles aux extrémités ; les repères 5, 15, 21 et
    26+27 sont fléchés sur le schéma.

- **Vocabulaire & terminologie officielle** : gamme des vitesses, combinaison des leviers,
  plaque signalétique, tachymètre, denture droite, module, diamètre primitif, entraxe, rapport de
  transmission, couples de roues en prise, rendement, couple à la broche, graphe de montage,
  sous-ensemble, vis de pression.

---

###### Activité 4.3 — Présentation du support d'activité : Transformation de mouvement - Vis écrou (p.176–178)

- **Système / support d'étude** : **table longitudinale** (chariot longitudinal) de la fraiseuse
  universelle. Zone d'étude fléchée sur la photo p.176 (bas de la machine).
- **Compétences affichées** : aucune pastille CD sur p.176–178.
- **Mise en situation (p.176, verbatim)** :

  > En fraisage le mouvement d'avance est communiqué à la pièce à usiner qui est fixée sur la
  > table de la machine. Ce mouvement peut être fait suivant trois axes différents ce qui donne
  > à la table trois types de mouvement d'avance :
  > - Avance longitudinale ;
  > - Avance transversale ;
  > - Avance verticale.
  >
  > Chaque type d'avance est commandé de deux manières :
  > - Commande manuelle ;
  > - Commande automatique.
  >
  > En mode automatique l'avance peut être soit lente (phase de coupe) soit rapide
  > (Approche à vide ou dégagement de l'outil).

- **Ressources fournies** :
  - p.176 : photo de la fraiseuse annotée **Pendentif de commande**, **Broche**, axes **X**,
    **y**, **z**, **Table (Chariot longitudinal)**, **Chariot transversal**, **Chariot vertical**,
    encart bleu « Zone d'etude » [sic — sans accent]. QR-code **PDF**.
  - p.177 : **dessin d'ensemble** « Fraiseuse universelle — Table longitudinale »,
    **Echelle 1:5** [sic], repères 1 à 48, vue principale en coupe + coupes **A-A** et **B-B**
    + un **Détail 1:3**. QR-code **PDF**.
  - p.178 : **nomenclature** sur deux colonnes (repères 1 à 46 seulement — voir § Incertitudes).

- **Nomenclature de la table longitudinale (p.178)** :

| Rep. | Nbr. | Désignation | | Rep. | Nbr. | Désignation |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | Manette | | 24 | 1 | Écrou à encoche type KM M40 |
| 2 | 1 | Volant | | 25 | 1 | Chapeau de palier |
| 3 | 1 | Moyeu du volant | | 26 | 1 | Vis de pression M8 |
| 4 | 1 | Cadran gradué | | 27 | 1 | Écrou spécial M26 |
| 5 | 1 | Bague | | 28 | 1 | Écrou de réglage M26 |
| 6 | 4 | Vis à tête cylindrique à six pans creux M4 | | 29 | 1 | Chariot vertical |
| 7 | 1 | Butée à billes | | 30 | 2 | Capteur fin de course |
| 8 | 1 | Bague | | 31 | 1 | Goupille élastique |
| 9 | 1 | Palier avant | | 32 | 2 | Écrou à encoche type KM M25 |
| 10 | 12 | Vis à tête cylindrique à six pans creux M8 | | 33 | 2 | Rondelle frein type KB |
| 11 | 1 | Vis d'entraînement de la table | | 34 | 2 | Graisseur |
| 12 | 8 | Vis à tête hexagonale M12 | | 35 | 1 | Soufflet de protection |
| 13 | 4 | Manette indexable | | 36 | 4 | Butée de fin de course |
| 14 | 8 | Vis à tête hexagonale M10 | | 37 | 1 | Cale de réglage |
| 15 | 1 | Cale latérale | | 38 | 1 | Chariot longitudinal |
| 16 | 2 | Contre glissière | | 39 | 1 | Clavette |
| 17 | 1 | Chariot transversal | | 40 | 1 | Arbre intermédiaire |
| 18 | 1 | Anneau élastique | | 41 | 1 | Raccord |
| 19 | 1 | Cale | | 42 | 1 | Flexible d'évacuation |
| 20 | 1 | Chapeau de palier | | 43 | 1 | Bouton de manœuvre |
| 21 | 1 | Coussinet | | 44 | 1 | Vis de blocage |
| 22 | 1 | Roue conique | | 45 | 1 | Écrou de réglage |
| 23 | 1 | Roue conique | | 46 | 1 | Vis sans fin de réglage |

- **Vocabulaire & terminologie officielle** : mouvement d'avance, avance longitudinale /
  transversale / verticale, commande manuelle / automatique, phase de coupe, approche à vide,
  dégagement de l'outil, pendentif de commande, chariot, glissière / contre-glissière, cadran
  gradué, vis d'entraînement, butée à billes, écrou à encoche type KM, rondelle frein type KB,
  capteur fin de course, soufflet de protection, manette indexable.

---

###### Activité 4.3 — Travail demandé : Transformation de mouvement - Vis écrou (p.179–180)

- **Système / support d'étude** : système vis-écrou d'entraînement de la table longitudinale
  (dessin d'ensemble p.177, nomenclature p.178).
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.179 et p.180). Pictos p.179 : **COOP**,
  **R. PRO**, **DECI**.
- **Encadré « I. Situation déclenchante » (p.179, verbatim)** :

  > Le mouvement d'avance de la table (chariot longitudinal) de la fraiseuse, est obtenu à partir
  > d'un mouvement de rotation, délivré, soit directement par l'utilisateur à l'aide du volant, ou
  > automatiquement à l'aide d'une boite d'avance préréglée.
  >
  > **Faisons l'étude de transformation de mouvement de la rotation à la translation.**

- **Ressources fournies** : la machine réelle (marquage au stylo sur les chariots), deux
  photographies de la marque faite sur les chariots transversal et longitudinal (p.179, la seconde
  cotée **C**), un croquis de vis avec la cote **Pas** (p.179), un chronomètre (question 8),
  la figure explicative du rattrapage de jeu **Table / Vis / Écrou réglable / Écrou / Tambour
  gradué** (p.180), le dessin d'ensemble et sa nomenclature.

- **Données numériques de l'énoncé** :
  - Tableau de manipulation p.179 : **n : nombre de tours du volant = 1, 2, 3** ;
    lignes « C : déplacement de la table » et « Rapport C/n » à remplir.
  - **Pas** de la vis d'entraînement (11) : à mesurer, en mm.
  - Course **C** en m et temps **t** en min (question 8) → vitesse **V** en **m/min**.
  - **N₁₁** en **tr/min** (question 10).

- **Travail demandé (II. Travail demandé — p.179–180)** :

  **Manipulation** (p.179, verbatim) : « Au stylo, faire une marque sur les deux chariots
  transversal et longitudinal comme le montre la figure ci-contre, positionner le cadran à
  « 0 », tourner le volant puis mesurer le déplacement du chariot longitudinal pour chaque nombre
  de tours effectué. »

  1. Mesurer le Pas de la vis d'entraînement (11)  → Pas = ………………… mm.
  2. Comparer C/n par rapport à la valeur du pas mesurée sur la vis.  → C/n ………………… pas
  3. Vérifier sur la machine si la vis a un ou plusieurs filets …………………
  4. Conclusion : La course est exprimée : C = …………………
  5. En poussant la table longitudinalement peut-on avoir la rotation de la vis d'entraînement (11) ?
  6. La transformation de mouvement est-elle :  Réversible ☐   Irréversible ☐
  7. Expliquer brièvement ce choix pour une machine-outil.
  8. Choisir une vitesse sur la boite des avances. En chronométrant le déplacement entre les deux
     marques réalisées précédemment, déterminer la vitesse d'avance réelle.
     C = ……………… m ; t = ……………… min  ⟹  V = ……………… m/min
  9. Comparer les deux vitesses …………………
  10. A partir de la vitesse du tableau déterminer la vitesse de rotation de la vis d'entraînement.
      → N₁₁ = ……………… tr/min
  11. Le système vis-écrou est très pratique comme solution dans les machines-outils, le seul
      problème est le rattrapage du jeu à l'inversion de sens de déplacement de la table.
      En se référant au dessin d'ensemble, sa nomenclature et en vous aidant par la figure
      explicative ci-contre
      a. Donner les repères des pièces permettant le réglage (rattrapage) du jeu.
      b. Décrire dans l'ordre les opérations à réaliser pour faire ce réglage.

- **Vocabulaire & terminologie officielle** : système vis-écrou, pas, filet (vis à un ou plusieurs
  filets), course, transformation de mouvement réversible / irréversible, rattrapage du jeu,
  écrou réglable, tambour gradué, boîte d'avances, vitesse d'avance.

---

##### Activité 5 — Maquette moteur à explosion (p.181–200)

---

###### Activité 5 — Présentation du support d'activité : Machine thermique (p.181–186)

- **Système / support d'étude** : **maquette de moteur à explosion** (coupe pédagogique)
  comprenant, d'un bout à l'autre : **Boite de vitesses**, **Embrayage**, **Moteur thermique**
  (photo annotée p.181).
- **Compétences affichées** : aucune pastille CD sur p.181–186. QR-code **PDF** p.181, p.184,
  p.185.
- **Mise en situation (p.181, verbatim)** :

  > La maquette du moteur à explosion permet d'étudier le fonctionnement d'un moteur réel de
  > véhicule.

- **Cours « 2. Moteur thermique à combustion interne » (p.181, verbatim)** :

  > Le moteur thermique de cette maquette, transforme l'énergie thermique produite par la
  > combustion (carburant + comburant) en énergie motrice mécanique. C'est donc un moteur
  > thermique à combustion interne à pistons alternatifs.
  > L'énergie mécanique, est obtenue par transformation du mouvement de translation du piston en
  > mouvement de rotation continu de l'arbre de sortie (vilebrequin).

- **« a. Définition du cycle à 4 temps » (p.181, verbatim)** :

  > On appelle cycle l'ensemble des phases qui se succèdent dans le moteur. Dans notre cas, le
  > cycle comprend quatre phases ou quatre temps :

- **Le cycle à quatre temps (p.182)** — quatre figures en coupe d'un cylindre (soupapes en V,
  bougie, piston, bielle, vilebrequin), légendées de gauche à droite **Admission**,
  **Compression**, **Explosion - Détente**, **Echappement** ; la flèche rouge dans le cylindre
  indique le sens de déplacement du piston (descente / montée / descente / montée) et la flèche
  courbe le sens de rotation du vilebrequin. Texte verbatim :

  > - **Temps admission :** Aspiration mélange air-essence.
  > - **Temps compression :** Compression du mélange.
  > - **Temps combustion-détente :** Inflammation rapide du mélange provoquant une brusque montée
  >   en pression des gaz puis leur détente.
  > - **Temps échappement :** Évacuation des gaz brûlés.
  >
  > **Remarque :** On constate que seul le troisième temps fournit de l'énergie, c'est le temps
  > moteur, les trois autres temps sont résistants.

- **« b. Différents composants d'un moteur thermique » (p.182)** — deux figures :
  - Schéma de principe d'un cylindre, annoté : **Echappement**, **Admission**, **Soupape**,
    **Chambre**, **Piston**, **Bielle**, **Vilebrequin**.
  - Vue 3D écorchée d'un moteur 4 cylindres, annotée : **Arbre à cames**, **Piston**,
    **Volant moteur**, **Bielle**, **Vilebrequin**, **Carter inférieur**,
    **Chaîne de distribution**.

- **« c. Fonctionnement d'un moteur à quatre temps (voir dessin d'ensemble) » (p.183, verbatim)** :

  > Le moteur étudié est un moteur thermique à quatre temps, il se compose essentiellement d'un
  > bloc (14) comportant quatre cylindres recevant quatre pistons (5).
  > Les pistons, oscillent verticalement entre deux positions extrêmes appelées point mort haut
  > (PMH) et point mort bas (PMB). Une bielle (2) articulée à l'une de ses extrémités au piston
  > (5) et à l'autre à un arbre coudé (1) appelé vilebrequin, permet de transformer le mouvement
  > rectiligne alternatif du piston en un mouvement de rotation continu du vilebrequin et du
  > volant moteur (15).
  > La chambre de combustion, délimitée par le piston (5) et le cylindre, est fermée dans sa
  > partie supérieure par la culasse (11). Cette culasse est équipée de huit soupapes (12), ayant
  > un mouvement alternatif de translation grâce à un arbre à cames (9). Les cames sont
  > synchronisées à la rotation du vilebrequin, elles gèrent la circulation des gaz au travers du
  > moteur dans la chambre de combustion. Le moteur est caractérisé par sa cylindrée, qui est
  > égale au volume balayé par le piston, multiplié par le nombre de cylindres.
  > Un temps correspond à une course de piston dans le cylindre. Le cycle à quatre temps met en
  > œuvre quatre courses de piston (deux aller et retour) et correspond donc à deux tours du
  > vilebrequin.

- **Nomenclature du moteur à explosion (p.183)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Vilebrequin | 100 Cr Mo 7 | |
| 2 | 4 | Corps de bielle | C40 | |
| 3 | 4 | Axe du piston | C40 | |
| 4 | 4 | Coussinet | Cu Sn 10 Pb | |
| 5 | 4 | Piston | | |
| 6 | 4 | Segment coup de feu | | |
| 7 | 1 | Pignon | 20 Ni Cr Mo 2 | |
| 8 | 1 | Chaîne de distribution | | Standard |
| 9 | 1 | Arbre à cames | En-GJMB-450-6 | |
| 10 | 1 | Couvercle | | |
| 11 | 1 | Culasse | | |
| 12 | 8 | Soupape | | Standard |
| 13 | 1 | Joint de culasse | | Standard |
| 14 | 1 | Bloc moteur | | |
| 15 | 1 | Volant moteur | | |
| 16 | 5 | Coussinet en deux parties | Cu Sn 10 Pb | |
| 17 | 5 | Palier | | |
| 18 | 1 | Carter inférieur | | |
| 19 | 4 | Coussinet en deux parties | Cu Sn 10 Pb | |
| 20 | 4 | Chapeau de bielle | | |
| 21 | 16 | Ressort | 51 Cr V4 | |

- **Dessin d'ensemble du moteur à explosion (p.184)** : coupe longitudinale du moteur 4 cylindres,
  repères **1 à 21** placés sur les quatre bords. Cartouche : « **Moteur à explosion à quatre
  temps** », **Echelle :1:5** [sic], symbole de projection européenne. QR-code **PDF**.

- **« 5. Boite de vitesses » (p.185, verbatim)** :

  > La boite de vitesses est destinée à adapter la vitesse du véhicule aux différentes situations
  > de conduite.

- **Dessin d'ensemble de la boîte de vitesses (p.185)** : coupe de la boîte de vitesses de la
  maquette, repères **1 à 33** répartis sur les quatre bords. Note portée sur le dessin :
  « L'axe (30) porte pignon marche arrière (13) ramené dans le plan de coupe ».
  Cartouche : « **Boîte de vitesses** », **Echelle :1:5** [sic]. QR-code **PDF**.

- **Schéma cinématique de la boîte de vitesses (p.186)** : cinq trains repérés en chiffres
  romains **I, II, V, III, IV** entre l'arbre d'entrée (14) et l'arbre de sortie (16), plus le
  train de **marche arrière** noté **MA** à gauche. Repères fléchés en haut :
  11, 9, 17, 7, 5, 16, 18, 3, 19, 1, 14 ; en bas : 20, 13, 12, 10, 8, 6, 4, 2 ; à droite : **15**
  (arbre intermédiaire, ligne inférieure). Les liaisons pivot sont figurées par des rectangles,
  les baladeurs par des symboles à croix, le bâti par des hachures en bas à droite.

- **Nomenclature de la boîte de vitesses de la maquette (p.186)** :

| Rep. | Nbr. | Désignation | | Rep. | Nbr. | Désignation |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | Pignon ; Z = 37 | | 18 | 1 | Baladeur 3<sup>ème</sup> vitesse |
| 2 | 1 | Pignon arbré ; Z = 47 | | 19 | 1 | Baladeur 4<sup>ème</sup> et 5<sup>ème</sup> vitesse |
| 3 | 1 | Pignon fou 4<sup>ème</sup> vitesse ; Z = 44 | | 20 | 1 | Roue dentée |
| 4 | 1 | Pignon arbré ; Z = 41 | | 21 | 1 | Vis sans fin pour câble compteur |
| 5 | 1 | Pignon fou 3<sup>ème</sup> vitesse ; Z = 31 | | 22 | 1 | Carter gauche |
| 6 | 1 | Pignon arbré ; Z = 47 | | 23 | 1 | Carter principal |
| 7 | 1 | Pignon fou 2<sup>ème</sup> vitesse ; Z = …. | | 24 | 1 | Carter droit |
| 8 | 1 | Pignon arbré ; Z = ….dents | | 25 | 3 | Fourchette |
| 9 | 1 | Pignon fou 1<sup>ère</sup> vitesse ; Z = 37 | | 26 | 3 | Moyeu de synchroniseur |
| 10 | 1 | Pignon arbré ; Z = 13 | | 27 | 3 | Tige de manœuvre |
| 11 | 1 | Roue dentée ; Z = 46 | | 28 | 2 | Roulement KB |
| 12 | 1 | Pignon ; Z = 25 | | 29 | 2 | Roulement BC |
| 13 | 1 | Pignon marche arrière ; Z = 17 | | 30 | 1 | Axe |
| 14 | 1 | Arbre d'entrée (Moteur) | | 31 | 1 | Bouchon de remplissage |
| 15 | 1 | Arbre intermédiaire | | 32 | 1 | Bouchon de vidange |
| 16 | 1 | Arbre de sortie | | 33 | 1 | Fourchette pour marche arrière |
| 17 | 1 | Baladeur 1<sup>ère</sup> et 2<sup>ème</sup> vitesse | | | | |

- **Vocabulaire & terminologie officielle** : moteur thermique à combustion interne, pistons
  alternatifs, carburant + comburant, cycle à 4 temps, admission / compression /
  combustion-détente (explosion-détente) / échappement, temps moteur, temps résistants,
  point mort haut (PMH), point mort bas (PMB), arbre coudé, vilebrequin, bielle, culasse,
  soupape, arbre à cames, came, chambre de combustion, cylindrée, volume balayé, course,
  segment coup de feu, coussinet en deux parties, chapeau de bielle, chaîne de distribution,
  volant moteur, carter inférieur, pignon fou, pignon arbré, baladeur, moyeu de synchroniseur,
  fourchette, marche arrière (MA).

---

###### Activité 5.1 — Machine thermique (p.187–191)

- **Système / support d'étude** : maquette du moteur à explosion (dessin d'ensemble p.184,
  nomenclature p.183).
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.187 à 191). Pictos p.187 : **COMM**,
  **R. PRO**.
- **Encadré « I. Situation déclenchante » (p.187, verbatim)** :

  > Le moteur à explosion est un moteur à combustion interne, principalement utilisé pour la
  > propulsion de différents véhicules mobiles (voiture, avion…), ainsi que pour des installations
  > fixes (pompe, groupe électrogène…)
  >
  > **Voyons comment ces moteurs transforment l'énergie chimique en puissance mécanique grâce à
  > des combustions très rapides ?**

- **Ressources fournies** : maquette réelle (manœuvre du piston, mesure à la règle métallique),
  photo de la maquette avec étiquettes à relier (p.187), photo en coupe des soupapes et
  évidements (p.188), photo de la culasse et des ressorts de soupapes (p.188), quatre figures
  a/b/c/d du mécanisme bielle-manivelle (p.188), figure cotée piston/bielle/vilebrequin (p.190),
  photo arbre à cames + poussoir (p.191), diagramme des espaces et cercle minimal (p.191),
  QR-code **Vid** (p.187).

- **Données numériques de l'énoncé** :
  - Diamètre du piston **85 mm** (question B.5) → cylindrée à calculer **en litre**.
  - Vitesse du vilebrequin à un régime donné **N₁ = 1600 tr/min** (p.190).
  - **Échelle des vitesses : 0,3 m/s → 1 mm** (p.190).
  - Diagramme des espaces de la came (p.191) : axe **Course (mm)** gradué 1, 3, 5, 7 ;
    axe **Temps (s)** gradué de 0 à 12. La courbe est nulle de 0 à ≈4 s, monte jusqu'à
    **7 mm** au voisinage de t = 6 s, redescend à zéro vers t = 8 s et reste nulle jusqu'à 12 s
    (repères verticaux tracés à t = 5, 6 et 7 s).
  - Phases de la came (p.191) : **Phase 1** — demi-tour (course nulle) ; **Phase 2** — quart de
    tour ; **Phase 3** — quart de tour.

- **Travail demandé — A. Analyse fonctionnelle (p.187–188)** :
  1. Quelle est la fonction globale du moteur à explosion ?
  2. Quelle est la matière d'œuvre entrante du moteur à explosion ?
  3. Quelle est la matière d'œuvre sortante du moteur à explosion ?
  4. Sur la figure ci-dessous de la maquette du moteur à explosion, relier par une flèche chaque
     terme, par l'élément qui lui correspond.
     — Étiquettes à relier : **Manette de commande**, **Arbre à came**, **Soupape**,
     **Cylindre**, **Piston**, **Boite de vitesses**, **Volant moteur**, **Vilebrequin**,
     **Bielle**.
  5. En se référant à la figure ci-contre, deux types de soupapes existent, (soupape gauche,
     soupape droite) donner leurs noms. *(Photo annotée **Soupape** et **Evidement**.)*
  6. Donner le rôle des soupapes.
  7. Par quoi est assurée l'étanchéité entre la chambre de combustion et le carter moteur ?
  8. Donner le rôle des évidements créés sur le carter moteur.
  9. En se référant à la figure ci-contre, expliquer le rôle des ressorts liés à chaque soupape.
  10. Donner le mode d'obtention de la culasse supportant les soupapes.

- **Travail demandé — B. Étude cinématique du mouvement de piston (p.188–190)** :
  1. Compléter ci-dessous :
     - Le schéma cinématique du mécanisme bielle manivelle sur la figure (a).
     - Les schémas du piston, bielle et vilebrequin sur les figures (c) et (d).
     - Indiquer la course du piston sur les figures (c) et (d).
     *(Quatre figures titrées **Schéma cinématique** (a — annotée Piston, Bielle, Vilebrequin,
     Carter), **Position intermédiaire du piston** (b), **Position haute du piston** (c),
     **Position basse du piston** (d).)*
  2. Manœuvrer la maquette pour mettre le piston en position haute, puis, mesurer la valeur
     réelle de la course du piston à l'aide d'une règle métallique.
  3. Trouver la relation de la course du piston en fonction du rayon de vilebrequin.
  4. Déduire la valeur du rayon de vilebrequin.
  5. Calculer en litre la cylindrée du moteur, sachant que le diamètre du piston est de **85 mm**.
  6. Pour le moteur, compléter le tableau des mouvements suivant (mettre une croix) :

     | | Mouvement d'entrée | Mouvement de sortie |
     | --- | --- | --- |
     | Vilebrequin | | |
     | Piston | | |

  7. Que peut-t-on [sic] dire de la transformation de mouvement ?
     Réversible ☐   Irréversible ☐
  8. Par quoi est assuré le mouvement continu du vilebrequin ?
  9. Donner à chaque terme général, le nom de l'élément qui lui correspond du moteur à explosion.

     | | Terme général | Désignation des pièces du moteur à explosion |
     | --- | --- | --- |
     | 1 | Manivelle | ……………………………… |
     | 2 | Bielle | ……………………………… |
     | 3 | Coulisseau | ……………………………… |
     | 4 | Glissière | ……………………………… |

     *(Schéma associé : manivelle **1** de rayon **R** tournant autour d'un bâti hachuré,
     point **A** en tête de manivelle, bielle **2**, coulisseau **3** au point **B** guidé dans
     la glissière **4** ; mentions **Rotation** et **Translation**.)*
  10. Détermination graphique de la vitesse linéaire du point B du piston.
      On donne : La vitesse du vilebrequin à un régime donné, est **N₁ = 1600 tr/min**.
      - Tracer sur la figure ci-contre, les trajectoires des deux points A et B en utilisant deux
        couleurs différentes.
      - Calculer la vitesse angulaire instantanée du vilebrequin : **ω₁**
      - Déterminer et représenter sur la même figure, la vitesse linéaire du point A : **V<sub>A/0</sub>**
        Échelle des vitesses : **0,3 m/s → 1 mm**
      - Représenter et déterminer graphiquement la norme de la vitesse du point B appartenant au
        piston par rapport à la partie fixe, en utilisant le **théorème de l'équiprojectivité**.
      *(Figure p.190 : piston en rouge portant le point **B**, bielle en vert, vilebrequin en bleu
      portant le point **A**, sens de rotation indiqué par une flèche courbe.)*

- **Travail demandé — C. Étude du système à came (p.191)** :

  Texte introductif (verbatim) :

  > En se référant à la maquette de moteur à explosion, la translation alternative des soupapes
  > « l'ouverture et la fermeture », est assurée par un système de transformation de mouvement de
  > rotation continu de l'arbre à cames, en un mouvement de translation rectiligne alternatif des
  > poussoirs.

  1. De quel type de cames s'agit-il ?
  2. Ce système est-il réversible ?
  3. Préciser le type de frottement entre Poussoir/ Came : (Glissement ; roulement)
  4. Proposer une autre solution constructive pour réduire le frottement.
  5. On désire tracer le profil de la came.
     La rotation de l'arbre à cames commande l'ouverture et la fermeture des soupapes.
     Pour un tour de l'arbre à cames on a trois phases :
     - Phase 1 : Fermeture de la soupape pendant un demi-tour (course nulle).
     - Phase 2 : Descente de la soupape pendant un quart de tour.
     - Phase 3 : Montée de la soupape pendant un quart de tour.
     A partir du diagramme des espaces ci-dessous, tracer le profil extérieur de la came.
     *(À droite : cercle de construction divisé en 12 secteurs, avec le **Cercle minimal**
     intérieur et l'origine **0** repérée à gauche ; sens de rotation fléché.)*

- **Vocabulaire & terminologie officielle** : fonction globale, matière d'œuvre entrante /
  sortante, évidement, mode d'obtention, mécanisme bielle-manivelle, manivelle, coulisseau,
  glissière, course du piston, rayon de vilebrequin, cylindrée, vitesse angulaire instantanée ω,
  vitesse linéaire V<sub>A/0</sub>, échelle des vitesses, théorème de l'équiprojectivité, came,
  poussoir, profil de came, cercle minimal, diagramme des espaces, frottement de glissement /
  de roulement, solution constructive.

---

###### Activité 5.2 — Présentation de l'embrayage (p.192–193)

- **Système / support d'étude** : **embrayage automobile** de la maquette du moteur à explosion.
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.192 et p.193).
- **« 1. Fonctionnement » (p.192, verbatim)** :

  > L'action sur la fourchette (18) pousse la butée d'embrayage (13) contre le diaphragme (11),
  > qui se déforme de manière à faire reculer le plateau (8) pour assurer le débrayage.
  > Le retour de la fourchette (18) par le ressort (24) assure l'embrayage.

- **Ressources fournies** : dessin d'ensemble p.193 (« **EMBRAYAGE AUTOMOBILE** »,
  **Echelle :1:2** [sic], repères 1 à 30, QR-code **PDF**) et nomenclature p.192.

- **Nomenclature de l'embrayage (p.192)** :

| Rep. | Nbr. | Désignation | Matière | Observation |
| --- | --- | --- | --- | --- |
| 1 | 1 | Arbre porte volant | C 60 | |
| 2 | 6 | Ressort d'embrayage | 60 Si Cr 7 | |
| 3 | 1 | Disque droit | C 35 | |
| 4 | 1 | Disque gauche | C 35 | |
| 5 | 12 | Rivet | | |
| 6 | 3 | Vis à tête cylindrique à six pans creux ISO 4762 | | |
| 7 | 1 | Couronne dentée | C 60 | |
| 8 | 1 | Plateau | EN-GJL-200 | |
| 9 | 1 | Couvercle | C 35 | |
| 10 | 1 | Carter | EN-MC 21 120 | |
| 11 | 4 | Diaphragme | | |
| 12 | 1 | Rivet | | |
| 13 | 1 | Butée d'embrayage | 10 Cr 6 | |
| 14 | 1 | Bague porte butée | S 235 | |
| 15 | 1 | Bague | Cu Sn 8 | |
| 16 | 1 | Joint à lèvre, type A | | |
| 17 | 1 | Arbre d'embrayage | C 60 | |
| 18 | 1 | Fourchette | C 35 | |
| 19 | 1 | Axe de fourchette | C 60 | |
| 20 | 1 | Levier ressort | 60 Si Cr 7 | |
| 21 | 1 | Membrane | | |
| 22 | 3 | Ressort de maintien | 60 Si Cr 7 | |
| 23 | 1 | Rivet | | |
| 24 | 1 | Ressort | 60 Si Cr 7 | |
| 25 | 3 | Vis sans tête fondue à bout plat ISO 4026 | | |
| 26 | 1 | Disque porte garniture | C 35 | |
| 27 | 1 | Volant | EN-GJL-200 | |
| 28 | 3 | Rivet | | |
| 29 | 4 | Vis à tête hexagonale ISO 40-18 | | |
| 30 | 1 | Moyeu amortisseur | C 35 | |

- **Vocabulaire & terminologie officielle** : embrayage, débrayage, fourchette, butée
  d'embrayage, diaphragme, plateau, disque porte garniture, moyeu amortisseur, couronne dentée,
  volant, joint à lèvre, levier ressort, ressort de maintien.

---

###### Activité 5.2 — Travail demandé : Embrayage (p.194–195)

- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.194 et p.195). Picto p.194 : **DECI**.
- **Encadré « I. Situation déclenchante » (p.194, verbatim)** :

  > L'embrayage d'automobile, transmet à volonté la puissance du moteur à la boîte de vitesses,
  > puis, vers les roues. C'est grâce à l'embrayage et à la boite qu'on peut changer les rapports
  > de vitesses.
  >
  > **Faisons une analyse de fonctionnement de cet embrayage, pour identifier ses constituants.**

- **Ressources fournies** : dessin d'ensemble p.193 + nomenclature p.192 ; deux photographies de
  la maquette (p.194) à annoter ; photographie d'un kit d'embrayage réel (disque + mécanisme +
  butée) à légender (p.195) ; maquette réelle (manivelle + pédale d'embrayage).
- **Données numériques de l'énoncé** : repères à placer sur les photos —
  **(9 ; 7 ; 8 ; 30 ; 6 ; 11 ; 13 ; 18)** ; noms à placer sur le kit — **Couvercle – Plateau –
  Butée – Diaphragme – Disque porte garniture – Moyeu amortisseur**.

- **Travail demandé — A. Analyse fonctionnelle (p.194–195)** :
  1. Se référer au dessin d'ensemble de l'embrayage, pour placer les repères des pièces suivantes
     (9 ;7 ;8 ;30 ;6 ;11 ;13 ;18) sur les figures ci-dessous.
     *(Photo de gauche : 5 flèches à renseigner ; photo de droite : 3 flèches à renseigner.)*
  2. Citer les facteurs dont dépend le couple transmissible.
  3. Expliquer l'utilité de la couronne (7) montée sur le volant moteur (27).
  4. En se référant à la maquette du moteur à explosion, appuyer sur la pédale de l'embrayage,
     tourner le vilebrequin à l'aide de la manivelle et donner l'état du disque (26)
     (tourne ; ne tourne pas).
  5. Placer le nom de chaque constituant de l'embrayage à disque sur les figures ci-dessous:
     *Couvercle – Plateau – Butée – Diaphragme – Disque porte garniture – Moyeu amortisseur.*
     *(Photo p.195 : disque d'embrayage à garnitures et ressorts de moyeu, mécanisme à diaphragme
     et butée ; six traits de légende, trois en haut et trois en bas.)*
  6. Donner la fonction des ressorts situés sur le moyeu amortisseur

- **Vocabulaire & terminologie officielle** : couple transmissible, constituants de l'embrayage,
  embrayage à disque, couronne dentée (démarreur), pédale d'embrayage, moyeu amortisseur.

---

###### Activité 5.3 — Boîte de vitesses (p.196–198)

- **Système / support d'étude** : boîte de vitesses de la maquette du moteur à explosion
  (dessin d'ensemble p.185, schéma cinématique et nomenclature p.186).
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.196, 197, 198). Pictos p.196 : **COOP**,
  **R. PRO**.
- **Encadré « I. Situation déclenchante » (p.196, verbatim)** :

  > La boîte de vitesses, est un système mécanique de transmission de puissance, qui permet
  > d'engendrer différents rapports de vitesses du moteur aux roues motrices d'un véhicule.
  >
  > La boîte est constituée de plusieurs éléments permettant le changement des différents rapports
  > de vitesses.
  >
  > **Faisons une analyse de fonctionnement de cette boîte, pour identifier ses constituants.**

- **Ressources fournies** : mécanisme réel manipulable, schéma cinématique p.186, photo en coupe
  des arbres et pignons (p.196 et p.197), grille de la **grille de sélection**
  (1 3 5 / 2 4 MA), photo extérieure de la boîte avec deux éléments fléchés (p.197), photo de la
  prise de mouvement du compteur (p.198, repères **20** et **21** fléchés).

- **Données numériques de l'énoncé** :
  - Grille des vitesses reproduite deux fois (p.196 et p.197) :
    ligne du haut **1 | 3 | 5**, ligne du bas **2 | 4 | MA**.
  - Repères des composants donnés dans le tableau à compléter : **15**, **16**,
    **1-2-3-4-5-6-7-8-9-10**.
  - Six positions du levier **A à F** → ordres de vitesse **1ère, 2ème, 3ème, 4ème, 5ème, MA** ;
    couple d'engrenage donné pour A : **(Z1 , Z2) ; (Z9 , Z10)** ; rapport de transmission donné
    pour D : **1** ; sens de mouvement donné pour A : **Même sens**.
  - Nombres de dents (question B.2) : **Pignon (1) = 37 dents**, **Roue (2) = 47 dents**,
    **Pignon (7) = ……… dents**, **Roue (8) = ……… dents**.
  - Question B.4 : **10 tours** de l'arbre d'entrée (1) → **N₁₆** tours de l'arbre de sortie (16).
  - Question B.7.c : **Vitesse du véhicule V = 30 km/h** ; **Diamètre du pneu de la roue
    d<sub>pneu</sub> = 60 cm**.

- **Travail demandé — A. Analyse fonctionnelle (p.196–197)** :

  Consigne d'entrée (verbatim) : « En manipulant le mécanisme réel et en s'aidant du schéma
  cinématique et de la figure ci-contre de la boite de vitesses. »

  1. Compléter le tableau suivant :

     | Désignation des composants | Repères des composants | Fonction |
     | --- | --- | --- |
     | Arbre d'entrée | ………………… | Transmettre le mouvement de rotation à la boite de vitesses |
     | ……………………………… | 15 | ………………………………………………… |
     | Arbre de sortie | 16 | ………………………………………………… |
     | Engrenage à dentures droites | ………………… | ………………………………………………… |
     | ……………………………… | 1-2-3-4-5-6-7-8-9-10 | Adapter la vitesse en proposant plusieurs rapports |
     | Baladeurs | ………………… | ………………………………………………… |

  2. Identifier les éléments de guidage en rotation des arbres (15) et (16).
  3. Identifier le type de lubrification adoptée pour cette boite de vitesses.
  4. Donner les noms des deux éléments indiqués sur la figure ci-dessous:
     *(Photo extérieure du carter de boîte, deux flèches rouges pointant deux bouchons ; à droite,
     la grille de sélection 1 3 5 / 2 4 MA.)*

- **Travail demandé — B. Étude des caractéristiques de la transmission (p.197–198)** :
  1. On distingue 6 positions possibles du levier de vitesse. Pour chaque position, compléter sur
     le tableau suivant les couples d'engrenages, le rapport de transmission, l'ordre des vitesses
     et comparer les sens de mouvement.

     | Position du levier | Couples d'engrenage | Rapport de transmission | Ordre de vitesse | Sens de mouvement |
     | --- | --- | --- | --- | --- |
     | A | (Z1 , Z2) ; (Z9 , Z10) | ……………… | 1<sup>ère</sup> | Même sens |
     | B | ……………………… | ……………… | 2<sup>ème</sup> | ……………………… |
     | C | ……………………… | ……………… | 3<sup>ème</sup> | ……………………… |
     | D | ……………………… | 1 | 4<sup>ème</sup> | ……………………… |
     | E | ……………………… | ……………… | 5<sup>ème</sup> | ……………………… |
     | F | ……………………… | ……………… | MA | ……………………… |

  2. Compléter le tableau suivant relatif à la 2ème vitesse par les nombres de dents des roues
     (7) et (8).

     | | |
     | --- | --- |
     | Pignon (1) | 37 dents |
     | Roue (2) | 47 dents |
     | Pignon (7) | ……… dents |
     | Roue (8) | ……… dents |

  3. Calculer le rapport de transmission de cette vitesse **r₂**.
  4. Déterminer par calcul, le nombre de tours **N₁₆** effectué par l'arbre de sortie (16), pour
     **10 tours** de l'arbre d'entrée (1).
  5. Faire cette manipulation sur la maquette et déduire le nombre de tours de l'arbre de sortie
     **N'₁₆**.
  6. Comparer les deux résultats trouvés.
  7. La prise de mouvement au câble du compteur de vitesse est réalisée par le système roue et vis
     sans fin (21 ; 20) comme le montre la figure ci-contre.
     a. Compter le nombre de filets de la vis ainsi que le nombre de dents de la roue
     b. Calculer le rapport de vitesse de cet engrainement [sic] **(20)/(21)**.
     c. On suppose que le pont arrière ne varie pas la vitesse et que le premier rapport de la
        boite est sélectionné.
        On donne :
        - Vitesse du véhicule **V = 30 km/h** ;
        - Diamètre du pneu de la roue **d<sub>pneu</sub> = 60 cm** ;
        Calculer la vitesse de rotation de l'arbre de sortie (16) en **tr/min**.
     d. Déduire la vitesse de rotation du câble compteur

- **Vocabulaire & terminologie officielle** : rapports de vitesses, roues motrices, levier de
  vitesse, couples d'engrenage, rapport de transmission, ordre de vitesse, sens de mouvement,
  guidage en rotation, lubrification, bouchon de remplissage / de vidange, engrenage à dentures
  droites, système roue et vis sans fin, filets de la vis, câble compteur, pont arrière.

---

###### Activité 5.4 — Synchroniseur / Boîte de vitesses (p.199–200)

- **Système / support d'étude** : **synchroniseur** de la boîte de vitesses de la maquette
  (dessin d'ensemble de la page **185**, explicitement rappelé par le manuel).
- **Compétences affichées** : **CD 2.2 / CD 3.8** (p.199 et p.200). Pictos p.199 : **COOP**,
  **DECI**, **CRITI**. QR-code **Vid** p.200.
- **Encadré « I. Situation déclenchante » (p.199, verbatim)** :

  > Le synchroniseur est un dispositif égalisant la vitesse de deux arbres avant d'établir leurs
  > liaison par crabotage. Cette opération s'effectue à partir du point mort en deux temps.
  >
  > **Faisons une analyse de fonctionnement de ce dispositif.**

- **Ressources fournies** :
  - Consigne d'entrée (p.199, verbatim) : « En se référant au dessin d'ensemble de la page 185. »
  - **Vue éclatée 3D** du synchroniseur (p.199) : de gauche à droite, **Pignon fou (7)**, une
    bague, le **baladeur** puis le **moyeu**, trois clavettes et **deux joncs** (un anneau de
    chaque côté du moyeu), une bague, puis
    **Pignon fou (9)**. Six traits de légende à renseigner (trois en haut, trois en bas).
  - **Trois coupes couleur du synchroniseur** (p.199 bas, p.200 ×2) montrant, avec le même
    codage : le pignon fou **(5)** en vert, la **Bague de synchronisation** en violet, le
    baladeur **(18)** en rose, le moyeu **(26)** en jaune et les clavettes en bleu ; les flèches
    rouges donnent le sens de déplacement du baladeur et l'effort sur la clavette.
- **Données numériques de l'énoncé** : repères de la coupe **5**, **18**, **26** ;
  liste de termes à placer sur la vue éclatée : **Bague de synchronisation ; Baladeur ; Moyeu ;
  Clavette ; Ressort ; Bague de friction.**

- **Travail demandé (II. Travail demandé — p.199–200)** :
  1. Placer sur la vue éclatée suivante les noms des constituants du synchroniseur relatif à la
     1ère et 2ème vitesse : *Bague de synchronisation ; Baladeur ; Moyeu ; Clavette ; Ressort ;
     Bague de friction.*
  2. Pour enclencher la 5<sup>ème</sup> vitesse, compléter les paragraphes de la page suivante
     relatifs à chaque temps.

     **POINT MORT :** (texte donné, p.199, verbatim)

     > Le baladeur (18) est au point mort, la bague de synchronisation n'est pas en contact avec
     > le pignon fou (5) au niveau des surfaces coniques.

     **Temps 1 : SYNCHRONISATION** — texte à trous (p.200, verbatim, trous compris) :

     > …………………………………… se déplace en translation vers le pignon fou (5). (18) entraine la bague de
     > synchronisation par intermédiaire ……………………………… vers la gauche. En conséquence il y a
     > entraînement par …………………………, (5) tourne à la même vitesse que la bague de synchronisation.

     **Temps 2 : CRABOTAGE** — texte à trous (p.200, verbatim, trous compris) :

     > Le baladeur (18) poursuit sa translation vers ………………………… les clavettes s'effacent et
     > ………………………… s'effectue. Le pignon fou (5) et le moyeu (26) sont …………………… et tournent à la
     > même vitesse.

- **Vocabulaire & terminologie officielle** : synchroniseur, crabotage, point mort, bague de
  synchronisation, bague de friction, surfaces coniques, baladeur, moyeu, clavette, pignon fou,
  enclencher une vitesse, égalisation des vitesses.

##### Bornes de scope observées — p.163–200

- ✅ INCLUS :
  - **Frein électromagnétique** (p.163–167) : lecture de dessin d'ensemble + nomenclature,
    identification des mouvements (tournante / glissante / fixe), classes d'équivalence et schéma
    cinématique, type de commande, état excité / non excité de la bobine, et **calcul du couple de
    freinage** avec la formule fournie Cf = (2/3)·Fp·f·n·(R³−r³)/(R²−r²), f = 0,4, Cf = 18 Nm →
    effort presseur Fp puis effort par ressort. Rôle des écrous autofreinés.
  - **Boîte de vitesses de fraiseuse** (p.168–175) : plaque signalétique moteur, gamme des
    12 vitesses et combinaison des leviers, mesure au tachymètre, lecture du schéma cinématique,
    **engrenage cylindrique à denture droite** (module, nombre de dents, diamètre primitif,
    entraxe a = 87 mm, rapport r = 12/17), **chaînes cinématiques** mini et maxi de la broche
    (rapports r = N₂₆/N<sub>m</sub>), **rendement η = 0,8**, **puissance sur la broche** et
    **couples C₁ et C₂**, mécanisme d'indexage bille + ressort, modification constructive par
    vis de pression et **graphe de montage**.
  - **Transformation de mouvement vis-écrou** (p.176–180) : mesure expérimentale du rapport C/n
    et du **pas**, nombre de filets, expression de la course, **réversibilité / irréversibilité**,
    vitesse d'avance V = C/t, vitesse de rotation N₁₁ de la vis, **rattrapage du jeu** par écrou
    réglable.
  - **Moteur thermique à explosion** (p.181–191) : cycle à **quatre temps** (admission,
    compression, combustion-détente, échappement ; un seul temps moteur), composants du moteur,
    PMH/PMB, cylindrée = volume balayé × nombre de cylindres, **analyse fonctionnelle**
    (matière d'œuvre entrante/sortante), **mécanisme bielle-manivelle** (manivelle, bielle,
    coulisseau, glissière), course en fonction du rayon de vilebrequin, **cylindrée en litre**
    (Ø piston 85 mm), **cinématique graphique** (ω₁ à partir de N₁ = 1600 tr/min, V<sub>A/0</sub>,
    échelle 0,3 m/s → 1 mm, **théorème de l'équiprojectivité** pour V<sub>B</sub>), **système à
    came** (type de came, réversibilité, frottement poussoir/came, tracé du profil à partir du
    **diagramme des espaces** et du cercle minimal, phases 1/2 + 1/4 + 1/4 de tour).
  - **Embrayage automobile** (p.192–195) : chaîne fonctionnelle fourchette → butée → diaphragme →
    plateau (débrayage) et retour par ressort (embrayage), **facteurs dont dépend le couple
    transmissible**, rôle de la couronne dentée sur le volant, identification des constituants
    d'un embrayage à disque, rôle des ressorts du moyeu amortisseur.
  - **Boîte de vitesses automobile** (p.196–198) : composants et fonctions, guidage en rotation,
    lubrification, **6 positions du levier** (5 vitesses + MA) avec couples d'engrenage, rapports
    et sens de mouvement, calcul de **r₂**, nombre de tours de l'arbre de sortie, **roue et vis
    sans fin** du câble compteur, passage V = 30 km/h + d<sub>pneu</sub> = 60 cm → N₁₆ en tr/min.
  - **Synchroniseur** (p.199–200) : constituants, **point mort / synchronisation / crabotage**
    en deux temps.

- ⛔ EXCLU / seulement mentionné :
  - Le **pont arrière** est explicitement neutralisé par hypothèse (« On suppose que le pont
    arrière ne varie pas la vitesse », p.198) : il n'est pas étudié.
  - La **boite d'avances** de la fraiseuse est nommée (p.179 « boite d'avance préréglée », p.180
    « Choisir une vitesse sur la boite des avances ») mais son mécanisme n'est ni dessiné ni
    analysé dans cette tranche.
  - Le **pendentif de commande**, le **chariot transversal** et le **chariot vertical** sont
    nommés et localisés p.176, mais seul le **chariot longitudinal** est étudié.
  - Les **capteurs fin de course (30)** et **butées de fin de course (36)** figurent en
    nomenclature p.178 sans aucune question associée.
  - L'**allumage** (bougie, carburateur, circuit d'alimentation) apparaît sur les figures p.182 et
    p.181 mais n'est jamais traité : le manuel reste sur la mécanique.
  - Le **diagramme thermodynamique (P-V)** du cycle **n'est pas** présenté : le cycle à quatre
    temps est décrit par des **figures en coupe du cylindre** et par le texte des quatre temps
    (p.182), pas par un diagramme de Clapeyron ni par un calcul de rendement thermique.
  - Le **tracé du profil de came** est demandé graphiquement (p.191) mais aucune loi de mouvement
    (courbe d'accélération, came à galet dimensionnée) n'est donnée.
  - Le **synchroniseur** est étudié en fonctionnement (deux temps) : aucun calcul d'énergie de
    synchronisation ni de couple de friction n'est demandé.
  - Le **renvoi explicite hors tranche** : p.199 renvoie au dessin d'ensemble de la **page 185**
    (dans la tranche) ; aucun renvoi vers des pages postérieures à 200 n'apparaît.

##### Activité 6 — Palan électrique à chaine · Présentation du support d'activité (p.201–205)

- **Système / support d'étude** : palan électrique à chaine (levage industriel, capacité 1000 kg),
  équipé d'un moteur électrique, d'un réducteur à double train épicycloïdal et d'un mécanisme
  frein-limiteur de couple. Bandeau de page : « TRANSMISSION DE PUISSANCE » ; titre du support :
  « Palan électrique à chaine » (p.201).
- **Compétences affichées** : **aucune** sur les pages de présentation p.201 à p.205 (le bandeau ne
  porte pas de pastille CD). Les pastilles **CD 2.2 / CD 3.8** n'apparaissent qu'à partir de la
  p.206 (activités 6.1, 6.2 et Synthèse).
- **Mise en situation** (p.201, § 1) :

  > Le système objet d'étude est un palan électrique à chaine, conçu pour le levage industriel de
  > petite et moyenne capacité (1000 kg). Le palan se combine avec des chariots à déplacement
  > manuel ou électrique installés sur monorail, potence ou pont roulant.

- **Ressources fournies** :
  - p.201 : vue écorchée 3D du palan, légendée **Carter du palan**, **Noix de levage**,
    **Réducteur à double train épicycloïdal**, **Moteur électrique**, **Mécanisme limiteur-frein**,
    **Crochet de levage**, **Chaine calibrée à maillons** ; photo d'un palan complet (corps orange,
    marquage « 1 t », boîtier de commande pendant, crochet et chaine). Deux QR-codes : l'un marqué
    **« Vid »** (vidéo, en haut à droite), l'autre marqué **« PDF »** (en bas à droite).
  - p.202 : tableau de caractéristiques techniques + **schéma cinématique** du palan.
  - p.203 : **dessin d'ensemble** du palan complet (coupe longitudinale), échelle **1:2**,
    cartouche « Palan électrique à chaîne », QR-code **« PDF »**. Note portée sur le dessin :
    « Le guide chaîne n'est pas représenté dans cette vue ». Un maillon de chaine est repéré par
    la légende « Chaine ».
  - p.204 : **dessin d'ensemble de détail** du mécanisme frein-limiteur de couple, échelle **5:4**,
    cartouche « Palan électrique à chaîne / Mécanisme frein-limiteur de couple ». Une cote
    fonctionnelle est annotée **« Jeu »** (jeu axial entre l'électro-aimant (31) et le disque).
  - p.205 : **nomenclature** complète, 40 repères.
- **Données numériques de l'énoncé** (p.202, § 2 « Caractéristiques techniques ») :

  | Puissance | Vitesse de levage | Poids | Charge maximale |
  | --------- | ----------------- | ----- | --------------- |
  | 0.8 KW    | 3.6 m/min         | 27 Kg | 1000 Kg         |

  Composition (p.202) :

  > Le palan électrique à chaine est composé d' :
  > - Un moteur électrique (Pm = 0.8 KW).
  > - Un réducteur à double train épicycloïdal.
  > - Un frein de levage à disque.
  > - Un limiteur de couple.
  > - Une chaine calibrée à maillons d'acier à haute résistance.

- **Description de fonctionnement** (p.202, § 3 — « voir dessin d'ensemble ») :

  > Le réducteur à double train épicycloïdal assure la transmission de mouvement de rotation de
  > l'arbre de transmission (2) à la noix (5) qui entraine la chaine à l'extrémité de laquelle est
  > attachée la charge à soulever.

- **Description du mécanisme frein-limiteur de couple** (p.202, § 4) :

  > Le disque-frein (28) (non magnétique) est en liaison glissière par rapport à l'arbre de
  > transmission (2), grâce à des cannelures. Le reste du frein est lié en rotation par rapport au
  > carter(39).
  >
  > Le ressort (36) maintient en pression (28) sur (26). L'écrou (1) maintient l'ensemble sur (2).
  >
  > Pendant la montée ou la descente, l'électro-aimant (31) est sous tension et il est plaqué sur
  > le disque d'ancrage (29). Les disques (26) et (28) tournent librement et peuvent entraîner en
  > rotation le planétaire (20).
  >
  > Il y a freinage lorsque la bobine n'est plus alimentée et que le ressort (30) repousse (31) et
  > sa garniture (33) sur le disque de frein (28).
  >
  > Si la charge à soulever est excessive, il se produit un glissement entre (28) et (26). Cela
  > permet de préserver l'ensemble du système contre toute rupture intempestive.

- **Schéma cinématique** (p.202, § 5) : schéma linéaire en couleurs, arbre principal horizontal,
  bâti hachuré à gauche. Repères appelés en tête, de gauche à droite :
  **37+38+39**, **5**, **9+10**, **13**, **16+17**, **19**, **20+26**, **28**, **33**, **31** ;
  en flanc droit, deux repères supplémentaires : **30** et **36** (les deux ressorts, dessinés en
  zigzag). Deux légendes en bas : **« Moteur »** (à gauche, sur le bloc d'entrée) et
  **« Chaine »** (en bas à gauche, sur la boucle de chaine reliée au bâti). Le schéma montre
  symétriquement les deux étages de satellites (haut et bas de l'axe), les deux disques
  (frein / limiteur) hachurés en jaune-violet à droite et les deux ressorts.

- **Dessins d'ensemble** (p.203–204) : le dessin d'ensemble p.203 (coupe, échelle 1:2) appelle la
  **totalité des 40 repères** de la nomenclature : à gauche 27, 8, 34, 39, 17, 19, 18, 16, 14, 13,
  12, 11, 10, 9, 7, 6, 5 ; en haut 23, 31, 29, 36, 30, 24, 25 ; à droite 32, 33, 28, 26, 21, 22,
  20, 15, 37, 38 ; en bas 40, 35, 2, 1, 4, 3. Le dessin de détail p.204 (échelle 5:4) n'appelle
  que le mécanisme frein-limiteur : à gauche 39, 34, 28, 2, 20, 26, 33 ; à droite 23, 31, 29, 36,
  1, 30, 32, 24, 25 ; plus la cote **« Jeu »**.

- **Nomenclature** (p.205, § 7) — transcription intégrale :

  | Rep. | Nbr. | Désignation             | Matière               | Observation      |
  | ---- | ---- | ----------------------- | --------------------- | ---------------- |
  | 1    | 2    | Écrou auto-freiné M8    |                       |                  |
  | 2    | 1    | Arbre de transmission   | 35 Cr Mo 4            |                  |
  | 3    | 1    | Rotor (Assemblage)      |                       |                  |
  | 4    | 3    | Roulement BC            |                       | 6004 2RS1        |
  | 5    | 1    | Noix de levage          |                       |                  |
  | 6    | 1    | Roulement BC            |                       | 6005 2RS1        |
  | 7    | 1    | Anneau élastique        |                       |                  |
  | 8    | 1    | Bague de limiteur       |                       |                  |
  | 9    | 1    | Porte satellites 2ème étage |                   |                  |
  | 10   | 3    | Axe porte satellites    | 35 Cr Mo 4            | Serré sur 9      |
  | 11   | 2    | Rondelle                | Cu Sn 8               |                  |
  | 12   | 3    | Bague autolubrifiante   |                       |                  |
  | 13   | 3    | Satellite 2ème étage    |                       | Z13= ?           |
  | 14   | 6    | Rondelle de retenue     |                       | Standard         |
  | 15   | 1    | Planétaire 2ème étage   |                       | Z15= 15 dents    |
  | 16   | 1    | Porte satellites 1er étage |                    |                  |
  | 17   | 3    | Axe porte satellites    | 35 Cr Mo 4            | Serré sur 16     |
  | 18   | 3    | Bague autolubrifiante   |                       |                  |
  | 19   | 3    | Satellite 1er étage     |                       | Z19= 37 dents    |
  | 20   | 1    | Planétaire 1er étage    |                       | Z20 = ?          |
  | 21   | 1    | Joint torique           |                       |                  |
  | 22   | 1    | Roulement BC            |                       | 6005 2RSL        |
  | 23   | 3    | Vis de fixation         |                       |                  |
  | 24   | 3    | Vis de blocage          |                       |                  |
  | 25   | 3    | Écrou de réglage        |                       |                  |
  | 26   | 1    | Disque limiteur +garniture |                    |                  |
  | 27   | 1    | Joint à lèvres          |                       | Standard         |
  | 28   | 1    | Disque frein +garniture | X2 Cr Ni Mo 17-12-2   | Non magnétique   |
  | 29   | 1    | Disque d'ancrage        | S235                  |                  |
  | 30   | 1    | Ressort de frein        | 50 Cr V 4             |                  |
  | 31   | 1    | Electro-aimant          |                       |                  |
  | 32   | 1    | Corps magnétique        |                       |                  |
  | 33   | 1    | Disque fixe de friction |                       |                  |
  | 34   | 3    | Écrou spécial           |                       | Serré sur 33     |
  | 35   | 3    | Rondelle                |                       | Standard         |
  | 36   | 1    | Ressort de limiteur     | 50 Cr V 4             |                  |
  | 37   | 1    | Couronne                |                       | Z37= 89 dents    |
  | 38   | 1    | Carter principal        | EN-GJL-200            |                  |
  | 39   | 1    | Carter secondaire       | EN-GJL-200            |                  |
  | 40   | 1    | Couvercle               | EN-GJL-200            |                  |

- **Vocabulaire & terminologie officielle** : palan électrique à chaine, chariot, monorail,
  potence, pont roulant, noix de levage, crochet de levage, chaine calibrée à maillons, carter
  (principal / secondaire), réducteur à double train épicycloïdal, planétaire, satellite, porte
  satellites, couronne, arbre de transmission, cannelures, liaison glissière, disque-frein,
  disque limiteur, disque d'ancrage, disque fixe de friction, garniture, électro-aimant, bobine,
  corps magnétique, ressort de frein / de limiteur, écrou auto-freiné, écrou de réglage, vis de
  blocage, bague autolubrifiante, joint torique, joint à lèvres, roulement BC, anneau élastique,
  glissement, rupture intempestive.

---

##### Activité 6.1 — Frein - limiteur de couple (p.206–207)

- **Système / support d'étude** : le mécanisme frein-limiteur de couple du palan électrique à
  chaine (dessin d'ensemble p.204, nomenclature p.205).
- **Compétences affichées** : **CD 2.2**, **CD 3.8** (pastille en tête de page p.206 et p.207).
  Pictogrammes de démarche en tête de la p.206 : **« R. PRO »** (silhouette verte) et
  **« CRITI »** (silhouette bleu foncé).
- **Mise en situation — I. Situation déclenchante** (p.206, encadré bleu) :

  > Le palan est équipé d'un mécanisme limiteur-frein pour préserver l'ensemble et l'utilisateur à
  > la fois.
  >
  > **Faisons l'étude de ce mécanisme pour comprendre les phases de fonctionnement pour chaque
  > état.**

- **Ressources fournies** : dessin d'ensemble du mécanisme limiteur-frein (p.204), dessin
  d'ensemble général (p.203), nomenclature (p.205), description du § 4 de la p.202.
- **Données numériques de l'énoncé** :
  - coefficient de frottement **f = 0,4** (p.206, question 7) ;
  - effort presseur du ressort (30) : **F30 = 500 N** (p.206, question 7) ;
  - expression fournie du couple de freinage (p.206, question 7) :
    **C_f = (2/3) . F30 . f.n. (R³ - r³)/(R² - r²)** ;
  - « n », « r » et « R » sont à **relever sur le dessin d'ensemble** (valeurs non données).

- **Travail demandé — II. Travail demandé** :

  **A. Étude de frein** (p.206) — chapeau : « A partir du dessin d'ensemble du mécanisme
  limiteur-frein. »

  1. Quelle est le type de commande de frein ?
  2. Préciser et justifier si le palan est libre ou freiné.
  3. Quelle est la forme des surfaces de contact ?
  4. Déduire le type de ce frein.
  5. Justifier l'utilisation de ce type de frein.
  6. Indiquer les facteurs dont dépend le couple de freinage.
  7. L'expression du couple de freinage est : C_f = (2/3) . F30 . f.n. (R³ - r³)/(R² - r²), le
     coefficient de frottement, f = 0,4 et l'effort presseur du ressort (30), F30 = 500 N.
     En se référant au dessin d'ensemble du mécanisme limiteur-frein.
     - Relever le nombre de surfaces de frottement « n » et les rayons correspondants « r » et
       « R ».  n = …………… ,  r = …………… ,  R = ……………
     - Calculer le couple de freinage :
  8. Expliquer comment peut-on varier le couple de freinage.

  **B. Étude du limiteur de couple** (p.207)

  1. Quelle est l'utilité du limiteur de couple dans ce mécanisme?
  2. Représenter le symbole normalisé d'un limiteur de couple. *(zone de dessin vierge)*
  3. Compléter le tableau des mobilités cinématiques des composants suivants selon les deux
     conditions proposées (L'électro-aimant (31) étant actionné).
     (Par convention : 1 = Mouvement ; 0 = Pas de Mouvement)

     |                           | C < C_nominal | C > C_nominal |
     | ------------------------- | ------------- | ------------- |
     | Arbre de transmission (2) | …             | …             |
     | Disque(28)                | …             | …             |
     | Disque(26)                | …             | …             |
     | Planétaire (20)           | …             | …             |
     | Noix de levage (5)        | …             | …             |

  4. Décrire le fonctionnement si la charge à soulever est excessive.
  5. Quelle opération doit-on effectuer pour augmenter le couple à transmettre ?

- **Vocabulaire & terminologie officielle** : type de commande de frein, palan libre / freiné,
  forme des surfaces de contact, type de frein, couple de freinage, surfaces de frottement,
  coefficient de frottement, effort presseur, limiteur de couple, symbole normalisé, mobilités
  cinématiques, couple nominal (C_nominal), couple à transmettre.

---

##### Activité 6.2 — Train épicycloidal (p.208–210)

- **Système / support d'étude** : le palan électrique à chaine, réducteur à **double train
  épicycloïdal** (dossier technique p.201–205).
- **Compétences affichées** : **CD 2.2**, **CD 3.8** (pastille en tête des p.208, 209 et 210).
  Pictogrammes de démarche en tête de la p.208 : **« R. PRO »** (silhouette verte) et
  **« DECI »** (silhouette violette).
- **Mise en situation — I. Situation déclenchante** (p.208, encadré bleu) :

  > Dans les travaux de manutention industrielle, le palan électrique à chaine est indispensable
  > pour lever et déplacer les charges, ce qui évite tout effort physique du côté des travailleurs.
  >
  > **Comment procède-t-on pour caractériser et vérifier les performances cinématiques du palan
  > dans le cas de fonctionnement normal?**

- **Ressources fournies** : dossier technique du palan (p.201–205), QR-code **« PDF »** (p.208),
  diagramme FAST à compléter (p.208), chaîne de transmission de puissance à compléter (p.209),
  formule de Willis fournie (p.209).
- **Données numériques de l'énoncé** :
  - denture connue par la nomenclature p.205 : **Z15 = 15 dents** (planétaire 2ème étage),
    **Z19 = 37 dents** (satellite 1er étage), **Z37 = 89 dents** (couronne) ;
    **Z13 = ?** et **Z20 = ?** sont les inconnues à calculer ;
  - vitesse de montée de la charge : **V = 3,6 m/min** (p.210) ;
  - primitif d'enroulement de la chaîne sur la noix (5) : **d5 = 42 mm** (p.210) ;
  - puissance du moteur : **Pm = 800 W** (p.210) ;
  - rendement du palan : **η = 0.75** (p.210).

- **Travail demandé — II. Travail demandé** :

  **A. Analyse fonctionnelle** (p.208) — énoncé : « En se référant au dossier technique du palan
  électrique à chaine. Compléter le diagramme FAST descriptif relatif à la fonction principale :
  FP : Déplacer la charge. »

  Diagramme FAST imprimé (une colonne de droite est titrée **« Proceusseurs/Composants »**
  [sic — pour « Processeurs »]) ; les pointillés marquent les cases à compléter par l'élève :

  | Fonction | Sous-fonction | Processeurs/Composants (colonne de droite) |
  | -------- | ------------- | ------------------------------------------ |
  | **FP: Déplacer la charge** | **FT1 : Suspendre le palan** | *(à compléter)* |
  |  | **FT2 : Lever ou descendre la charge** → **FT21 : Convertir l'énergie** → **FT211 : Créer le couple** | *(à compléter)* |
  |  | **FT2** → **FT21** → **FT212 : Adapter le couple** | *(à compléter)* |
  |  | **FT2** → **FT22 : Supporter la charge** | **Crochet + chaine** *(donné)* |
  |  | **FT2** → **FT23 : Entrainer la chaine** | **Noix** *(donné)* |
  |  | **FT3 : Protéger le palan contre les surcharges** | *(à compléter)* |
  |  | **FT4 : Immobiliser la charge** | *(à compléter)* |

  **B. Étude cinématique du palan** (p.209–210)

  1. (p.209) Compléter le cheminement de transmission de puissance ci-dessous du rotor (3) à la
     noix (5).
     Chaîne imprimée sous forme de bulles reliées par des flèches ; les bulles « … » et certaines
     étiquettes de liaison sont à compléter. Structure exacte :
     - **1ère ligne (gauche → droite), 7 bulles** : **(3)** → … → … → … → … → … → … ;
       étiquettes des 6 liaisons, dans l'ordre : **« Cannelure »** (donnée, sous la flèche) ;
       *(pointillés à compléter, au-dessus)* ; **« Adhèrence »** [sic — pour « Adhérence »]
       (donnée, sous la flèche) ; **« Engrènement »** (donnée, sous la flèche) ;
       *(pointillés à compléter, au-dessus)* ; **« (17) »** (donné, au-dessus).
     - **Liaison verticale** de la dernière bulle de la ligne 1 vers la ligne 2 :
       *(pointillés à compléter)*.
     - **2ème ligne (droite → gauche), 4 bulles** : … → … → … → **(5)** ; étiquettes des 3
       liaisons, de droite à gauche : *(pointillés à compléter)* ; **« (10) »** (donné) ;
       *(pointillés à compléter)*.
  2. (p.209) Déterminer la condition géométrique d'engrènement en fonction des diamètres
     primitifs, puis calculer Z20 pour le premier étage et Z13 pour le deuxième étage.
  3. (p.209) Quelle remarque peut-on faire concernant les deux étages?
  4. (p.209) En utilisant la formule de Willis :

     > n_{s/ps} / n_{e/ps} = (n_s − n_ps) / (n_e − n_ps) = (− 1)^k · Produit (Zmenantes) / Produit (Zmenées)
     >
     > Avec : k : Le nombre de contacts extérieurs;
     > n_ps : La vitesse de rotation du porte satellite.

     a. (p.209) Exprimer puis calculer le rapport de transmission du 1er étage :
        Sachant que : La couronne planétaire (37) bloqué ;
        Le pignon planétaire (20) en entrée ;
        Le porte-satellite (16) en sortie.

     b. (p.210) Déduire et calculer le rapport global de transmission.

     c. (p.210) Calculer la vitesse de rotation de la noix (5) N5 sachant que :
        - La vitesse de la montée de la charge V = 3,6 m/min
        - Le primitif d'enroulement de la chaîne sur la noix (5) est d5 = 42 mm.

     d. (p.210) Calculer la vitesse de rotation du moteur N_moteur.

     e. (p.210) Calculer la valeur de la charge maximale à soulever en N sachant que :
        - La puissance de moteur est Pm = 800 W.
        - Le rendement du palan η = 0.75.

- **Vocabulaire & terminologie officielle** : diagramme FAST descriptif, fonction principale (FP),
  fonctions techniques (FT1…FT4, FT21, FT211, FT212, FT22, FT23), processeurs/composants,
  cheminement de transmission de puissance, cannelure, adhérence, engrènement, condition
  géométrique d'engrènement, diamètre primitif, formule de Willis, contacts extérieurs, porte
  satellite, roues menantes / menées, rapport de transmission (d'étage, global), couronne
  planétaire, pignon planétaire, primitif d'enroulement, rendement.

---

##### Synthèse — Transmission de puissance (p.211–215)

- **Compétences affichées** : **CD 2.2**, **CD 3.8** (pastille en tête des p.211 à 215).
- **Structure de la synthèse** : bandeau « **Synthèse** » (p.211), puis
  « **1. Auto-évaluation** » et « **2. Synthèse assemblage** » [sic — le titre annonce
  « assemblage » alors que la synthèse porte sur la transmission de puissance] ; sous ce dernier,
  la numérotation repart à 1 et court jusqu'à 5 (p.211 → p.215), suivie de l'espace
  « **Savoirs plus** » et de la mention finale « **Grille d'évaluation des savoirs et
  savoir-faire de l'apprenant** » (p.215, avec QR-code « PDF »).

**1. Auto-évaluation** (p.211) :

> Tester vos connaissances avant de passer à la synthèse avec les Quiz.

Deux QR-codes marqués **« EXE »** : **« QUIZ transmission de puissance »** (libellé surligné en
jaune) et **« QUIZ transformation de mouvement »**.

**2. Synthèse assemblage** — encadré de synthèse, verbatim (p.211–215) :

> **1. Fonction transmission de puissance**
>
> La transmission d'une puissance est la fonction la plus usuelle des chaînes mécaniques. Il
> s'agit d'entraîner un arbre récepteur à partir d'un arbre moteur plus ou moins éloigné par des
> moyens de transmission (engrenages, poulies -courroie, pignons et chaine, embrayage…).
>
> **2. Quelques notions**
>
> **a. Puissance P**
>
> La puissance est exprimée en Watt ; 1 Watt = 1 joule / 1 seconde = 1j / 1s ou j.s⁻¹
>
> Elle est exprimée aussi en cheval ; 1 cv = 736 W.
>
> - Puissance développée par une force : P = **F** . **V** *(F et V surmontés d'une flèche de
>   vecteur)* ; Avec P en (watt) ; F en (N) ; V en (m/s).
> - Puissance développée par un couple : P = C. ω ; avec P : puissance en (W) ; C : couple en
>   (Nm) ; ω : vitesse angulaire en (rad.s⁻¹) ; ω = 2.π.N / 60 ; N : vitesse de rotation en tr/min
>
> **b. Rendement ŋ** [sic — glyphe imprimé à la place de η]
>
> - Pour une énergie; η = Ws / We ; Ws : énergie de sortie et We : énergie d'entrée.
> - Pour une puissance ; η = Ps / Pe ; Ps : puissance de sortie et Pe : puissance d'entrée
>
> **3. Transmission de puissance sans transformation de mouvement**

Organigramme (p.211) — « **Transmission sans transformation de mouvement** » se divise en deux
branches :

| Branche | Familles listées |
| ------- | ---------------- |
| **Sans modification de vitesses angulaire** [sic] | Accouplements · Embrayages · Limiteurs de couples · Freins |
| **Avec modification de vitesses angulaire** [sic] | Boite de vitesses · Trains épicycloïdaux · … |

> **a. Les accouplements** *(p.212)*
>
> On distingue généralement 3 familles d'accouplements :
>
> - Rigides de symbole *(symbole imprimé : un rectangle traversé par l'arbre, contenant deux
>   traits verticaux barrés chacun d'une croix)*
> - Élastiques de symbole *(rectangle traversé par l'arbre, contenant deux traits verticaux reliés
>   par une diagonale montante)*
> - Flexibles de symbole *(même motif que l'élastique, le cadre du rectangle étant ouvert /
>   dégradé en bas à gauche)*
>
> **b. Les embrayages**
>
> L'embrayage a pour but de transmettre à volonté la puissance d'une partie motrice à une partie
> réceptrice. On distingue deux types : progressif et instantané.
>
> - **Symbole** *(rectangle traversé par l'arbre, avec deux courts traits verticaux affrontés
>   au centre — les deux plateaux)*
> - **Couple transmissible par un embrayage à friction plane**
>
>   Ct = (2/3) . n . f . **N** . (R³ − r³) / (R² − r²)
>   *(la formule imprime « N » là où la légende ci-dessous définit « F » — voir § Incertitudes)*
>
>   ; Ct : Couple transmissible en N.m ; F : Effort presseur des surfaces de friction en N ;
>   f : Coefficient de frottement ; n : Nombre de surface de friction ; R : Rayon extérieur du
>   disque de friction en mètre ; r : Rayon intérieur du disque de friction en mètre.
>
>   *(Figure d'accompagnement : disque de friction vu de face, couronne rouge extérieure sur fond
>   bleu, cotée par deux flèches partant du centre — le rayon extérieur R et le rayon intérieur
>   r.)*
>
> - **Couple transmissible par un embrayage à friction conique**
>
>   C_t = (2/3) . (F / sinα) . f. R_moy   avec R_moy = (R³ − r³) / (R² − r²)
>
>   *(Figure d'accompagnement : demi-coupe d'un cône de friction, cotée R (rayon extérieur) et
>   r (rayon intérieur), axe en trait mixte.)*
>
> **c. Limiteurs de couple**
>
> La transmission est interrompue en cas de dépassement du couple préréglé.
>
> - **Symbole** *(rectangle traversé par l'arbre, deux traits verticaux affrontés au centre reliés
>   par un trait horizontal supérieur, et cadre interrompu au milieu en haut et en bas)*
> - **Couple transmissible par un limiteur de couple**
>
>   C_t = (2/3) . F . f. (R³ − r³) / (R² − r²)
>
> **d. Les freins**
>
> Le frein a comme fonction de ralentir ou arrêter un organe (un mécanisme) en mouvement.
>
> - **Symbole** *(arbre horizontal se terminant par un T, une flèche verticale descendante
>   appuyant sur la mâchoire, et à droite un cercle marqué « + » représentant le disque/tambour)*
> - **Couple de freinage (frein à disque)**
>
>   C_f = (2/3) . F . n . f. (R³ − r³) / (R² − r²)
>
> **e. Rapport de transmission par engrenage ordinaire** *(p.213)*
>
> r = (− 1)^k . Produit des Z menantes / Produit des Z menées
>
> **f. Rapport de transmission par trains épicycloïdaux**
>
> Un train d'engrenages est dit épicycloïdal quand, pendant le fonctionnement, une ou plusieurs
> roues dentées (appelées satellites) tournent autour d'axes qui ne sont pas fixes par rapport au
> bâti.
>
> Le rapport dépend de la partie bloquée pendant le fonctionnement.

Tableau des trois cas (p.213) — chaque colonne porte un schéma cinématique du même train
(planétaire 1, satellite 3, planétaire/couronne 4, porte-satellites PS), la partie bloquée étant
reliée au bâti hachuré :

| Planétaire (4) bloqué | Planétaire (1) bloqué | Porte-satellites (PS) bloqué |
| --------------------- | --------------------- | ---------------------------- |
| Schéma : repères 4 (bloqué, relié au bâti), PS, 3, 1 | Schéma : repères 1 (bloqué, relié au bâti), PS, 3, 4 | Schéma : repères PS (bloqué, relié au bâti), 4, 3, 1 |
| ω_{ps/4} / ω_{1/4} = Z₁ / (Z₁ + Z₄) | ω_{ps/1} / ω_{4/1} = Z₄ / (Z₁ + Z₄) | ω_{4/ps} / ω_{1/ps} = − Z₁ / Z₄ |

> **4. Transmission de puissance avec transformation de mouvement.**

Organigramme (p.213) — « **Transmission avec transformation de mouvement** » se ramifie en :
Système vis écrou · Excentrique · Cames · Bielle manivelle · Pignon crémaillère · Liens flexibles.

> **a. Système vis écrou**
>
> Pour une rotation θ de la vis on a un déplacement "x" de l'écrou :  x = (P / 2π) . θ
>
> **b. Excentrique**
>
> La course C = 2.e ; « e » est la valeur de l'excentricité.
>
> **c. Cames**
>
> On distingue 3 familles de type de cames (à disque, à tambour, à rainure).
>
> **d. Bielle-manivelle** *(p.214)*
>
> La course C = 2.R ; « R » est le rayon de la manivelle.
>
> *(Figure : schéma cinématique du système bielle-manivelle dans un repère (x, y) ; repères 1
> (manivelle), 2 (bielle), 3 (coulisseau/piston), 0 (bâti hachuré) ; points O (axe de rotation),
> A (maneton) et B (axe du piston) ; angle α entre OA et l'axe x ; annotations imprimées :
> « Rayon manivelle R = OA », « Longueur bielle L = AB », « Course C = 2R ».)*
>
> **e. Pignon-crémaillère**
>
> - **Déplacement linéaire**
>
>   Le déplacement linéaire "x" de la crémaillère pour une rotation θ en degrés : x = R .θ
>
> - **Vitesse linéaire V**   V = (d / 2) . ω = R . ω
>
> *(Figure : pignon denté (légendé « Pignon ») engrenant sur une crémaillère (légendée
> « Crémaillère ») ; ω, flèche de rotation rouge sur le pignon ; V, flèche de translation rouge
> horizontale.)*
>
> **f. Liens flexibles**
>
> Les liens flexibles sont soit une courroie avec poulies, soit une chaine avec pignons.
>
> La vitesse de déplacement linéaire d'un point du lien est :
>
> V = (d / 2) . ω = R . ω
>
> *(Photo d'accompagnement : module de translation à courroie crantée et chariot.)*
>
> **5. Machines thermiques**
>
> Une machine thermique est un convertisseur d'énergie qui permet de transformer l'énergie
> thermique en énergie mécanique ou inversement.

Schéma (p.214) : **Puissance thermique** ⟷ **Machines thermiques (Convertisseur)** ⟷ **Puissance
mécanique** (double flèche de part et d'autre du bloc central).

> **a. Moteur à explosion**
>
> - **Moteur 4 temps:** Le cycle de fonctionnement comporte quatre phases: Admission, compression,
>   détente et échappement.
> - **Moteur 2 temps:** Le cycle de fonctionnement comporte uniquement deux temps. En effet les
>   phases admission, compression et échappement du cycle 4 temps sont faites en même temps.
>
> - **Cylindrée** *(p.215)*
>
>   La cylindrée unitaire V :  V = (π . D²) / 4 . L
>
>   La cylindrée totale C : C = V.n (en mm³);
>   Avec D : diamètre du cylindre, nommé alésage : (souvent exprimé en mm) ;
>   L : la course, (souvent exprimée en mm);
>   n : nombre de cylindre.

Encadré-figure d'accompagnement (p.215, à droite) :

> **La cylindrée**
>
> **Définition:** La cylindrée est le volume décrit par une course du piston

*(Figure : piston au PMH et au PMB dans son cylindre, la « Course » cotée entre les deux
positions, puis le volume balayé représenté par un cylindre bleu coté « D » (diamètre) et
« Course » ; formule portée sous la figure : « Cylindrée = π.D⁴/4 · course » [sic — exposant 4
imprimé au lieu de 2].)*

**Savoirs plus** (p.215) :

> **Savoirs plus** (espace réservé pour les remarques, astuces, conseils… à rédiger par
> l'apprenant)

*(Suivent environ 25 lignes de pointillés vierges, puis, en pied de page, la mention
« Grille d'évaluation des savoirs et savoir-faire de l'apprenant » accompagnée d'un QR-code
« PDF ».)*

- **Vocabulaire & terminologie officielle de la synthèse** : chaîne mécanique, arbre moteur /
  arbre récepteur, moyens de transmission, puissance (watt, cheval), joule, couple, vitesse
  angulaire, vitesse de rotation, rendement, transmission sans / avec transformation de mouvement,
  accouplement (rigide, élastique, flexible), embrayage (progressif, instantané ; friction plane,
  friction conique), effort presseur, surfaces de friction, coefficient de frottement, rayon
  extérieur / intérieur, rayon moyen, limiteur de couple, couple préréglé, frein à disque, couple
  de freinage, rapport de transmission, roues menantes / menées, train épicycloïdal, satellite,
  planétaire, porte-satellites, bâti, système vis-écrou, excentricité, came (à disque, à tambour,
  à rainure), bielle-manivelle, manivelle, course, pignon-crémaillère, liens flexibles, courroie,
  poulie, machine thermique, convertisseur d'énergie, moteur à explosion 4 temps / 2 temps,
  admission, compression, détente, échappement, cylindrée unitaire / totale, alésage, PMH, PMB.

##### Bornes de scope observées — p.201–215

- ✅ INCLUS :
  - Dossier technique complet d'un palan électrique à chaine 1000 kg : mise en situation,
    caractéristiques (0.8 KW, 3.6 m/min, 27 Kg, 1000 Kg), description de fonctionnement,
    description littérale du mécanisme frein-limiteur, schéma cinématique, deux dessins d'ensemble
    (1:2 et 5:4) et nomenclature de 40 repères avec matières et observations (p.201–205).
  - Étude d'un **frein à disque à commande électromagnétique** : type de commande, état
    libre/freiné, forme des surfaces de contact, type de frein, justification, facteurs dont
    dépend le couple de freinage, **calcul numérique** du couple de freinage à partir de
    C_f = (2/3).F30.f.n.(R³−r³)/(R²−r²) avec f = 0,4 et F30 = 500 N, et moyens de le faire varier
    (p.206).
  - Étude d'un **limiteur de couple à friction** : utilité, symbole normalisé, tableau de mobilités
    cinématiques sous les deux régimes C < C_nominal et C > C_nominal, description du
    fonctionnement en surcharge, réglage pour augmenter le couple transmissible (p.207).
  - **Analyse fonctionnelle** : complètement d'un diagramme FAST descriptif (FP + FT1 à FT4,
    FT21/FT211/FT212, FT22, FT23) et de sa colonne processeurs/composants (p.208).
  - **Cinématique du train épicycloïdal** : chaîne de transmission de puissance à reconstituer du
    rotor (3) à la noix (5), condition géométrique d'engrènement en diamètres primitifs, calcul de
    Z20 et Z13, **formule de Willis** appliquée à un train à couronne bloquée, rapport d'étage puis
    rapport global, N5 à partir de V = 3,6 m/min et d5 = 42 mm, N_moteur, charge maximale en N à
    partir de Pm = 800 W et η = 0.75 (p.209–210).
  - **Synthèse du thème** : puissance (P = F.V, P = C.ω, ω = 2πN/60, 1 cv = 736 W), rendement
    (énergie et puissance), classement des transmissions sans transformation de mouvement
    (accouplements, embrayages, limiteurs, freins / boîte de vitesses, trains épicycloïdaux),
    symboles normalisés, couples transmissibles (embrayage plan, embrayage conique, limiteur) et
    couple de freinage, rapport d'engrenage ordinaire, **les trois cas de train épicycloïdal**
    (planétaire 4 bloqué, planétaire 1 bloqué, PS bloqué) ; transformations de mouvement
    (vis-écrou, excentrique, cames, bielle-manivelle, pignon-crémaillère, liens flexibles) ;
    machines thermiques, moteurs 4 et 2 temps, cylindrée unitaire et totale (p.211–215).
- ⛔ EXCLU / seulement mentionné :
  - Les **quiz d'auto-évaluation** (« QUIZ transmission de puissance », « QUIZ transformation de
    mouvement ») et la **grille d'évaluation des savoirs et savoir-faire de l'apprenant** ne sont
    **pas imprimés** : ils ne sont accessibles que par QR-code (p.211, p.215).
  - Les ressources numériques appelées par QR-code « Vid » (p.201) et « PDF » (p.201, p.203,
    p.208, p.215) ne sont pas reproduites dans le manuel.
  - Le **guide chaîne** est explicitement écarté du dessin d'ensemble : « Le guide chaîne n'est pas
    représenté dans cette vue » (p.203).
  - Les **cames** sont seulement citées par familles (à disque, à tambour, à rainure) — aucune loi
    de levée, aucun profil, aucun diagramme (p.213).
  - Les **machines thermiques** ne vont pas au-delà de la définition, des phases des cycles 4 et
    2 temps et des formules de cylindrée : ni diagramme (P,V), ni rendement thermodynamique, ni
    couple/puissance moteur (p.214–215).
  - Les **boîtes de vitesses** apparaissent uniquement comme une case de l'organigramme (p.211) ;
    aucune étude ne leur est consacrée dans la synthèse.
  - Le **symbole normalisé du limiteur de couple** demandé en 6.1-B.2 (p.207) n'est pas donné sur
    la page : la case est vierge (l'élève doit le tracer) ; il figure en revanche dans la synthèse
    (p.212).
  - La **couche « corrigé »** n'existe pas : toutes les questions des activités 6.1 et 6.2, ainsi
    que les cases du FAST, de la chaîne de transmission et du tableau de mobilités, sont laissées
    en pointillés à remplir.
  - Le paragraphe « **Savoirs plus** » (p.215) est un espace vierge réservé à l'apprenant, sans
    contenu imprimé.

#### Thème : COMPORTEMENT DES SOLIDES DÉFORMABLES (p.216–251)

**Page d'ouverture du thème (p.216)** — bandeaux successifs, transcrits tels qu'imprimés :

> **AXE 2**
> **ANALYSE STRUCTURELLE ET CONCEPTION**
>
> **THÈME**
> **COMPORTEMENT DES SOLIDES DÉFORMABLES**
>
> **SÉQUENCE**
> - Torsion simple
> - Flexion plane simple
> - Sollicitations composées
>
> **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES**
> CD 1.7: Retrouver les différentes sollicitations que subit un solide.
> CD 2.1: Dimensionner un composant mécanique et vérifier sa résistance.

Tableau « Carte du manuel » en bas de la p.216, intitulé **Comportement des solides déformables** :

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 1.7 | **Torsion simple:** - Essai - Contrainte. - Condition de résistance. - Condition de rigidité. | - Détermination correcte des différentes types de sollicitations |
| CD 2.1 | **Flexion plane simple:** - Essai. - Contraintes. - Efforts tranchants. - Moments fléchissant. - Condition de résistance. **Sollicitations composées**: Condition de résistance. | - Dimensionnement correct d'un composant. - Vérification correcte de la résistance d'un composant. - Maitrise convenable des logiciels de calcul. |

*(Note : la répartition CD 1.7 / CD 2.1 des lignes du tableau est celle des deux cellules fusionnées imprimées ; « Condition de rigidité » est typographiquement rattachée au bloc CD 1.7, la suite au bloc CD 2.1.)*
Un QR-code marqué **PDF** figure en bas à droite de la p.216.

**Bandeaux d'en-tête (repères de lecture)** : p.217–221 « TORSION SIMPLE » ; p.222–226 « FLEXION PLANE SIMPLE » ; p.227–251 « COMPORTEMENT DU SOLIDE DEFORMABLE ». Les badges **CD 1.7 / CD 2.1** apparaissent en angle haut-gauche des pages de travail (p.219–221, 223–226, 229–232, 234–238, 242–244, 247–251) et sont absents des pages de présentation (p.216–218, 222, 227–228, 233, 239–241, 245–246).

---

##### Activité 1 — Banc d'essai de torsion (p.217–221)

- **Système / support d'étude** : banc d'essai de torsion (banc didactique à colonnes, éprouvette cylindrique horizontale, levier + mâchoires, comparateur à cadran, charge suspendue).
- **Compétences affichées** : CD 1.7 et CD 2.1 (imprimées en tête des p.219, 220, 221 ; les p.217–218 de présentation ne portent pas de badge). Pictogrammes de démarche en tête de la p.219 : **COOP** et **R. PRO**.
- **Mise en situation (p.217, verbatim)** :

  > Ce banc d'essai est destiné à :
  > - Étudier expérimentalement le comportement mécanique d'éprouvettes cylindriques sollicitées en torsion pure à partir de courbe moment de torsion/rotation axiale ;
  > - Étudier l'évolution des contraintes induites par la sollicitation de torsion dans l'éprouvette durant la phase de chargement (application du moment de torsion) et d'identifier expérimentalement la contrainte tangentielle.
  > - Déterminer le module d'élasticité transversale G d'un matériau.

- **Ressources fournies** :
  - **Photo-rendu 3D du banc (p.217)** : bâti bleu à deux montants reliés par deux colonnes cylindriques ; l'éprouvette (tige dorée) traverse le banc de part en part ; repères d'annotation **Comparateur à cadran**, **Eprouvette** [sic, sans accent], **Charge** (masse cylindrique suspendue à un levier coudé).
  - **Dispositif de l'essai (p.217, § 2)** — liste du matériel :
    - Banc d'essai ;
    - Support de charge (2,5 N) ;
    - 02 Masses de 5 N ;
    - 01 Masse de 10 N ;
    - 03 Éprouvettes métalliques de diamètre 8 mm, en acier, aluminium et laiton de longueur 600 mm.
    - Comparateur à cadran + support.
    - Pieds à coulisse au 1/50 + réglet.
  - **Dessin d'ensemble de l'appui support levier (p.218, § 3)** : à gauche une vue 3D annotée **Levier**, **Colonne**, **Eprouvette**, **Bouton de réglage** ; à droite une **coupe** en dessin technique de l'appui, avec les repères de nomenclature **1** à **6** en flèches (1 en haut à droite, puis 4, 5, 6 sur la droite ; 2 et 3 sur la gauche) et l'indication **Eprouvette**.
  - **Vue éclatée en 3D du levier et mâchoires (p.218, § 4)** : arbre-levier, **Mâchoire porte éprouvette**, **Mâchoire de fixation**, **Vis de pression**, roulement et anneau élastique, deux vis à tête cylindrique à six pans creux.
  - **Nomenclature (p.218, § 5)** — les colonnes *Matière* et *Observation* sont imprimées **vides** (à compléter par l'élève) :

    | Rep. | Nbr. | Désignation | Matière | Observation |
    | --- | --- | --- | --- | --- |
    | 1 | 1 | Portée réglable | *(vide)* | *(vide)* |
    | 2 | 1 | Appui | *(vide)* | *(vide)* |
    | 3 | 2 | Vis à tête cylindrique à six pans creux | *(vide)* | *(vide)* |
    | 4 | 1 | Roulement | *(vide)* | *(vide)* |
    | 5 | 1 | Anneau élastique pour arbre | *(vide)* | *(vide)* |
    | 6 | 1 | Mâchoire porte éprouvette | *(vide)* | *(vide)* |

  - **Schéma de principe de l'essai (p.219 et p.221, en marge)** : éprouvette cylindrique encastrée à gauche dans un bloc, de longueur repérée **x** ; à l'extrémité libre, un levier de longueur **r** portant la force **F** verticale descendante ; l'angle **α** repère la rotation de la section d'extrémité.

- **Données numériques de l'énoncé** :
  - Éprouvettes : diamètre **8 mm**, longueur **600 mm**, matériaux **acier, aluminium, laiton**.
  - Charges disponibles : support de charge **2,5 N** ; 2 masses de **5 N** ; 1 masse de **10 N**.
  - § 1 (p.219) : portées de fixation réglées à **x = 600 mm** ; charges du tableau **F = 2,5 ; 5 ; 7,5 ; 10 N**.
  - § 2 (p.220) : éprouvette **en aluminium**, charge **12.5 N (2.5 + 10)** ; longueurs **x = 500, 400, 300, 200 mm**.
  - § 3 (p.221) : portées réglées à **X = 500 mm** ; charges **F = 7.5 ; 12.5 ; 17.5 ; 22.5 N**.
  - Table des valeurs théoriques (p.221) : **G_th (GPa)** — Acier **80**, Laiton **37**, Aluminium **28**.
  - § 4 (p.221) : **Mt = 1608 N mm** ; **Reg = 48 N/mm²** ; **s = 3** ; poutre en **aluminium**.
  - Conversion de lecture répétée trois fois : **1 tour de l'aiguille du comparateur correspond à 1°**.

- **Situation déclenchante (p.219, encadré, verbatim)** :

  > Comment reconnaître les grandeurs qui permettent de déterminer :
  > - La résistance d'une poutre en torsion simple
  > - Le rapport entre le moment de torsion (Mt) et l'angle de rotation d'une section circulaire de trois éprouvettes (acier, laiton et  aluminium),.
  > - La résistance et la rigidité d'un composant sollicitée à la torsion ?

- **Consignes de sécurité (p.219, encadré, verbatim)** :

  > **Consignes de sécurité**
  > Vérifier les consignes de sécurité à respecter relativement à cette activité.

- **Travail demandé** :

  1. **(p.219) 1. Relation entre le moment de torsion (M_t) et l'angle relatif de torsion (α) — Éprouvette en acier.** Démarche imprimée :
     - Régler les portées de fixation sur support à x = 600 mm.
     - Placer une éprouvette à travers les éléments de fixation et la bloquer dans la portée fixe.
     - Fixer l'autre bout dans la machoire [sic].
     - Régler le dispositif de mesure de sorte que l'extrémité du comparateur soit exactement en face de l'entaille du levier.
     - Baisser le comparateur et régler l'aiguille à zéro en tournant son anneau extérieur.
     - Varier la charge comme c'est indiqué dans le tableau suivant ; relever l'angle relatif de torsion (α) et déterminer le moment de torsion correspondant.
     - **Remarque : 1** *tour de l'aiguille de comparateur correspond à 1°.*

     **Tableau de mesures** (à compléter) :

     | Charge F (N) | Moment de torsion Mt (N.mm) | Angle relatif de torsion α en (°) |
     | --- | --- | --- |
     | 2,5 | .................. | .................. |
     | 5 | .................. | .................. |
     | 7,5 | .................. | .................. |
     | 10 | .................. | .................. |

     **Tracer la courbe Mt = f(α)** — grille vierge, axe des ordonnées **Mt (N.mm)**, axe des abscisses **α (°)**, origine 0.

  2. **(p.220, haut) Interprétation et conclusion** : ................... (4 lignes pointillées à compléter).

  3. **(p.220) 2. Étude de la déformation angulaire.** « Dans cette partie, on étudie la dépendance de l'angle relatif de torsion de la longueur de l'éprouvette. » Démarche imprimée :
     - Placer une éprouvette en aluminium à travers les éléments de fixation et la bloquer dans la portée fixe.
     - Fixer l'autre bout dans la mâchoire.
     - Régler le dispositif de mesure de sorte que l'extrémité du comparateur soit exactement en face de l'entaille du levier.
     - Baisser le comparateur et régler l'aiguille à zéro.
     - Charger l'éprouvette avec 12.5N (2.5 + 10).
     - Varier la longueur de l'éprouvette comme c'est indiqué dans le tableau.
     - Relever l'angle relatif de torsion pour chaque longueur.
     - **N.B. :** *1 tour de l'aiguille du comparateur correspond à 1°*

     **a. Tableau de mesures** :

     | Longueur x (mm) | Angle relatif de torsion α en (°) |
     | --- | --- |
     | 500 | ................... |
     | 400 | ................... |
     | 300 | ................... |
     | 200 | ................... |

     **Tracer la courbe α = f(x)** — grille vierge, ordonnée **α (°)**, abscisse **x (mm)** graduée 0, 100, 200, 300, 400, 500, 600 ; mention **Echelle : 0,1° → 1mm**.

  4. **(p.220) b. Conclusion** : ................... (4 lignes à compléter).
  5. **(p.220) c. Déduire la valeur de l'angle unitaire de torsion pour le matériau proposé** (2 lignes à compléter).
  6. **(p.221) 3. Détermination du module d'élasticité transversale G — a. Démarche** :
     - Choisir une éprouvette, mesurer son diamètre puis calculer le moment quadratique polaire de la section I₀ ;
       **d = ................ ; I₀ = ................ ;**
     - Régler les portées de fixation sur support à **X = 500 mm** ;
     - Mesurer la longueur du levier **r = ................** ;
     - Varier l'intensité de la charge et completer [sic] le tableau suivant.
     - **N.B. :** *1 tour de l'aiguille du comparateur correspond à 1°.*

     **Tableau (p.221)** — colonnes imprimées : *Valeur de F (N)* | *r (mm)* | *Valeur de Mt (N.mm)* | *Angle relatif de torsion α (°)* | *Module d'élasticité transversale* → sous-colonnes *G (N/mm²)* et *G moyen (N/mm²)* :

     | Valeur de F (N) | r (mm) | Valeur de Mt (N.mm) | Angle relatif de torsion α (°) | G (N/mm²) | G moyen (N/mm²) |
     | --- | --- | --- | --- | --- | --- |
     | 7.5 | (cellule unique fusionnée : ..............) | .............. | .............. | .............. | (cellule unique fusionnée : ..............) |
     | 12.5 | | .............. | .............. | .............. | |
     | 17.5 | | .............. | .............. | .............. | |
     | 22.5 | | .............. | .............. | .............. | |

  7. **(p.221) b.** Donner l'expression du module d'élasticité transversale « G ». (2 lignes)
  8. **(p.221) c.** Compléter le tableau ci-dessus et déduire la valeur moyenne de G, **G_moyen**.
  9. **(p.221) d.** Comparer la valeur de **G_moyen** trouvée avec celle théorique.

     | Matière | Acier | Laiton | Aluminium |
     | --- | --- | --- | --- |
     | G_th (GPa) | 80 | 37 | 28 |

  10. **(p.221) 4. Calculer le diamètre (d) d'une poutre en aluminium pour qu'elle résiste en toute sécurité.** Sachant que :
      - Moment de torsion **Mt = 1608 N mm**.
      - Limite élastique au cisaillement **Reg = 48 N/mm²**.
      - Coefficient de sécurité **s = 3**.

- **Encadrés officiels (verbatim)** : les deux encadrés de cette activité sont la *Situation déclenchante* (p.219) et les *Consignes de sécurité* (p.219), déjà transcrits ci-dessus. Aucun encadré de cours/formule n'est donné dans l'activité 1 : les formules correspondantes sont renvoyées à la Synthèse (p.250).

- **Vocabulaire & terminologie officielle** : torsion pure / torsion simple, éprouvette, moment de torsion (Mt), angle relatif de torsion (α), angle unitaire de torsion, module d'élasticité transversale (G), moment quadratique polaire de la section (I₀), portée réglable, mâchoire porte éprouvette, comparateur à cadran, limite élastique au cisaillement (Reg), coefficient de sécurité (s), condition de résistance, condition de rigidité.

---

##### Activité 2 — Banc d'essais de flexion (p.222–226)

- **Système / support d'étude** : banc d'essais de flexion (même bâti bleu à deux montants et deux colonnes que le banc de torsion ; éprouvette posée sur deux appuis A et B, comparateur à cadran au milieu, charges suspendues).
- **Compétences affichées** : CD 1.7 et CD 2.1 (p.223 à 226). Pictogrammes en tête de la p.223 : **COOP** et **R. PRO**.
- **Mise en situation (p.222, verbatim)** :

  > Le banc d'essai permet :
  > - D'identifier la relation entre les efforts appliqués sur une poutre sollicitée en flexion et les déformations correspondantes.
  > - D'identifier les relations entre les dimensions de la poutre ainsi que la portée (distance entre les appuis) et la déformée.

- **Ressources fournies** :
  - **Photo-rendu 3D du banc (p.222)** : éprouvette plate posée sur deux appuis mobiles le long des colonnes, comparateur à cadran monté sur potence au milieu, masses cylindriques suspendues.
  - **Conditions de réalisation et moyens (p.222, § 2)** :
    - Banc d'essais de flexion
    - Support de charges de poids 2,5 N
    - Deux masses de poids 5 N
    - Une masse de poids 10 N
    - Trois éprouvettes en acier de sections différentes.
    - Trois éprouvettes métalliques (acier, aluminium et laiton) de section circulaire de diamètre 8 mm et de longueur 600 mm.
  - **Schéma de l'essai (p.223)** : poutre horizontale sur appui articulé en **A** (à gauche) et appui à rouleaux en **B** (à droite) ; charge **F** verticale descendante au milieu via un sabot ; comparateur au milieu mesurant la flèche **f** ; portée cotée **L** entre A et B ; déformée en pointillés.
  - **Quatre schémas de portée variable (p.224)** : mêmes appuis A et B, charge F centrale, cotes **200 mm**, **300 mm**, **400 mm**, **500 mm**, chacun avec la lecture **f = ...........**
  - **Schéma de l'étude théorique (p.225)** : poutre sur appuis **A** (articulé) et **B** (rouleaux), point **C** intermédiaire ; cotes **AC = 200 mm** et **CB = 300 mm** ; force **F** verticale descendante appliquée en C.
  - **Grilles de tracé vierges** : f(F) (p.223, ordonnée f (mm), abscisse F (N)) ; f(L) et f(L³) (p.224, ordonnée f (mm) graduée 0,1 / 0,2 / 0,3 / 0,4, abscisses L (mm) graduée 100…600 et L³ (mm³)).
  - **Logiciel** : « Winflex » (simulation, p.226).

- **Données numériques de l'énoncé** :
  - Charges disponibles : support **2,5 N**, deux masses de **5 N**, une masse de **10 N**.
  - Éprouvettes : trois en acier de sections différentes ; trois de section circulaire **Ø 8 mm**, longueur **600 mm** (acier, aluminium, laiton).
  - § A.1 (p.223) : distance entre appuis **A et B = 400 mm** ; charges **F = 5, 10, 15, 20 N**.
  - § A.2 (p.224) : masse de poids **10 N** ; **L = 200, 300, 400, 500 mm** ; **F = 10 N**.
  - § B (p.225) : poutre **de section circulaire pleine d = 8 mm**, **acier**, **Re = 240 MPa**, **E = 210 GPa**, **s = 3**, **F = 15 N** appliquée en C, **AC = 200 mm**, **CB = 300 mm**.
  - § 3 (p.226) : poutre en acier de section circulaire pleine **d = 8 mm**.

- **Situation déclenchante (p.223, encadré, verbatim)** :

  > Étudions expérimentalement le comportement d'une poutre soumise à des charges variables sollicitée à la flexion simple.
  >
  > **Comment peut-on déterminer et vérifier les conditions de résistance et de déformation?**

- **Consignes de sécurité (p.223, verbatim)** :

  > **Consignes de sécurité**
  > Vérifier les consignes de sécurité à respecter relatives à cette activité.

- **Travail demandé** :

  **A. Étude de la flèche**

  1. **(p.223) 1. Relation entre l'intensité de la charge et la flèche : f = f (F).** Démarche :
     - Choisir une éprouvette, relever les dimensions de la section (b et h) puis calculer le moment quadratique **I_GZ** ;
       **b = ................ ; h = ................ ; I_GZ = ................ ;**
     - Régler la distance entre les appuis A et B à 400 mm.
     - Placer l'éprouvette sur les deux appuis A et B et positionner la charge F au milieu
     - Placer le comparateur de sorte que son palpeur soit au milieu de l'éprouvette.
     - Mesurer la flèche et reporter le résultat pour chaque valeur de la charge dans le tableau suivant:

     | Charge F (N) | 5 | 10 | 15 | 20 |
     | --- | --- | --- | --- | --- |
     | Flèche f (mm) | .......... | .......... | .......... | .......... |

     - Tracer le diagramme f(F)
     - **Interprétation et conclusion :** (6 lignes à compléter)

  2. **(p.224) 2. Dépendance de la portée de la flèche : f = f(L).**
     - Utiliser une éprouvette de section rectangulaire mise à plat.
     - Utiliser une masse de poids 10N
     - **a.** Faire varier la distance « L » comme indiqué dans les figures suivantes et relever la valeur de la flèche correspondante indiquée par le comparateur. *(quatre figures cotées 200 / 300 / 400 / 500 mm, chacune avec « f = ........... »)*
     - **b.** Compléter le tableau suivant :

       **F = 10 N**

       | L (mm) | 200 | 300 | 400 | 500 |
       | --- | --- | --- | --- | --- |
       | L³ (mm³) | .......... | .......... | .......... | .......... |
       | f (mm) | .......... | .......... | .......... | .......... |
       | f/L | .......... | .......... | .......... | .......... |
       | f/L³ | .......... | .......... | .......... | .......... |

     - **c.** Tracer les deux courbes f(L) et f(L³)
     - **d. (p.225)** En se référant aux courbes choisir la formule adéquate en cochant la bonne réponse. *(quatre cases à cocher ; « k étant une constante »)*
       - f = k/L³ ☐
       - f = k.L³ ☐
       - f = k/L ☐
       - f = k.L ☐

  **B. Validation des résultats théoriques et de simulation par l'expérimentation sur le banc d'essai de flexion. (p.225)**

  Énoncé (verbatim) : « On se propose de vérifier les résultats théoriques et de simulation par un essai de flexion d'une poutre de section circulaire pleine de diamètre d = 8mm. La poutre est en acier de limite élastique Re = 240 MPa et de module d'Young E = 210 GPa supportée par deux appuis de niveau en A et B. On prendra un coefficient de sécurité s = 3. Une force verticale F = 15 N est appliquée au point C comme montrée sur la figure ci-dessous. »

  3. **1. Étude théorique (p.225)**
     - **a.** Calculer les réactions des appuis en A et B. (3 lignes)
     - **b.** Donner les expressions des moments fléchissants le long de la poutre. On déduire [sic] le moment de flexion maximal **M_fMaxi**. (3 lignes)
     - **c.** Calculer la contrainte maximale **σ_Maxi** dans cette poutre. (2 lignes)
     - **d.** Calculer le rapport **σ_Maxi/Rp** et conclure. (1 ligne)
  4. **2. Simulation (p.226)**
     - **a.** Utiliser les mêmes données de l'étude théorique pour déterminer le moment fléchissant "M_fzmaxi" et la contrainte maximale "σ_Maxi" par le logiciel "Winflex".
       **M_fzmaxi = ..................... σ_Maxi = ...................**
     - **b.** Relever la valeur de la flèche maximale et son abscisse (au point D).
       **f_Maxi = ................., AD = .................**
     - **c.** Comparer les valeurs obtenues de "M_fzmaxi" et "σ_Maxi" avec celles de l'étude théoriques [sic]. (2 lignes)
  5. **3. Étude expérimentale (p.226)**
     - Choisir la poutre en acier de section circulaire pleine de diamètre d = 8mm.
     - Régler la distance entre les appuis A et B et reposer la poutre.
     - Placer la charge F au point C.
     - Placer le comparateur au point D.
     - **a.** Relever la valeur de la flèche **f_Maxi**. **f_Maxi = .................**
     - **b.** Comparer les valeurs de la flèches [sic] trouvées par simulation et l'étude expérimentale. (1 ligne)

- **Encadrés officiels (verbatim)** : *Situation déclenchante* et *Consignes de sécurité* (p.223), transcrits ci-dessus. Pas de formule encadrée dans l'activité 2 ; renvoi implicite à la Synthèse p.251.

- **Vocabulaire & terminologie officielle** : flexion plane simple, flèche (f), portée (distance entre appuis), déformée, moment quadratique I_GZ, appuis de niveau, module d'Young E, limite élastique Re, contrainte maximale σ_Maxi, moment fléchissant / moment de flexion maximal M_fMaxi, M_fzmaxi, coefficient de sécurité s, résistance pratique Rp.

---

##### Activité 3 — Micro-tour (p.227–232)

- **Système / support d'étude** : **Micro-tour** — mécanisme d'entraînement de la broche (zone d'étude encerclée en pointillés sur la coupe locale 3D p.227).
- **Compétences affichées** : CD 1.7 et CD 2.1 (p.229–232). Pictogrammes en tête de la p.229 : **R. PRO** et **DECI**.
- **Mise en situation (p.227, verbatim)** :

  > La figure ci-dessous représente le mécanisme d'entraînement de la broche en coupe locale 3D d'un micro-tour. Ce mécanisme est représenté sur le dessin d'ensemble de la page suivante. Le mouvement de rotation, est transmis du moteur électrique (21) à la broche (11) par un système poulies-courroies. La broche est guidée en rotation par deux roulements à rouleaux coniques (10).

- **Ressources fournies** :
  - **Coupe locale 3D du micro-tour (p.227)** avec repère **Zone d'étude** (ellipse pointillée autour de la broche, du mandrin et des roulements).
  - **Nomenclature partielle (p.227, § 2)** — deux colonnes, repères 8 à 22 :

    | Rep. | Nbr. | Désignation | | Rep. | Nbr. | Désignation |
    | --- | --- | --- | --- | --- | --- | --- |
    | 8 | 1 | Mandrin | | 16 | 1 | Encodeur |
    | 9 | 3 | Écrou hexagonal | | 17 | 2 | Écrou à encoches |
    | 10 | 2 | Roulement à rouleaux coniques | | 18 | 1 | Cage |
    | 11 | 1 | Broche | | 19 | 1 | Courroie crantée |
    | 12 | 6 | Vis à tête cylindrique à six pans creux | | 20 | 1 | Poulie motrice |
    | 13 | 1 | Poulie réceptrice | | 21 | 1 | Moteur électrique |
    | 14 | 1 | Flasque | | 22 | 1 | Banc |
    | 15 | 1 | Clavette parallèle | | | | |

  - **Dessin d'ensemble (p.228, § 3)** : coupe du **MICRO TOUR — Mécanisme d'entraînement de la broche**, **Echelle : 2:5**, symbole de projection européenne dans le cartouche. Repères en flèches : **14, 13, 12, 11, 10, 9, 8** en haut (de gauche à droite), **15, 16, 17** à gauche, **18, 19, 20, 21, 22** en bas.
  - **Modélisation de la broche (11) dans le plan xy (p.229, figure)** : poutre horizontale portant, de gauche à droite, les points **O**, **A**, **B**, **C** ; cotes **OA = 40**, **AB = 80**, **BC = 60** (mm) ; **appui articulé (triangle plein) en A**, **appui à rouleaux en B** ; force **F₁₉/₁₃** verticale descendante appliquée en **O** ; effort **F_T** vertical ascendant appliqué en **C** ; sens positif des moments repéré par une flèche courbe **+** ; repère (x horizontal vers la droite, y vertical).

- **Données numériques de l'énoncé (p.229, verbatim)** :

  > Les données du problème sont :
  > - Puissance du moteur électrique (13) [sic] : P_m = 0.55 KW;
  > - Rendement du système poulies-courroie : η = 0.92;
  > - Vitesse de rotation du moteur : N_m = 750 tr/min;
  > - Diamètre de la poulie motrice (20) : D₂₀ = 24 mm;
  > - Diamètre de la poulie réceptrice (13) : D₁₃ = 48 mm;
  > - Diamètre de la pièce au cours d'usinage D_pièce = 18 mm;
  > - Module d'élasticité longitudinal de l'acier : E = 200 GPa
  > - La résistance pratique au glissement de l'acier est R_pg = 5 daN/mm² ;
  > - L'effort tangentiel appliqué par l'outil sur la pièce à usiner est F_T;
  > - La résultante des actions de la courroie sur la poulie réceptrice est F₁₉/₁₃ = 537 N ;
  > - Les actions des roulements sont R_A et R_B ;

  **Hypothèses (p.229, verbatim)** :

  > Dans ce qui suit nous supposons que :
  > - Toutes les liaisons sont parfaites;
  > - Les poids de toutes les pièces sont négligeables devant les actions mécaniques;
  > - L'arbre est assimilé à une poutre reposant sur deux appuis de niveau A et B;
  > - L'effort axial appliqué par l'outil sur la pièce est négligé.

  Cotes de la modélisation (p.229) : **OA = 40 mm ; AB = 80 mm ; BC = 60 mm** (soit x ∈ [0 ; 180 mm]).
  Autres valeurs imprimées dans les questions : **λ = R_pg/R_pe = 0.5** (p.232) ; **d/D = 0,8** (p.232).

- **Situation déclenchante (p.229, encadré, verbatim)** :

  > L'arbre de la broche, est un arbre de transmission qui subit des sollicitations dépendant de l'opération d'usinage et des paramètres de coupe.
  >
  > **Comment faire pour identifier ces sollicitations, vérifier la résistance et la rigidité de la broche au cours d'une opération de tronçonnage ?**

- **Travail demandé** :

  1. **(p.230)** Calculer la puissance **P₁₁** reçu par la broche (11). (2 lignes)
  2. **(p.230)** Déterminer le couple **C₁₁** appliqué à la broche (11). (4 lignes)

  **A. Étude statique (p.230)**

  3. Calculer l'effort tangentiel **F_T** appliqué par l'outil sur la pièce à usiner. (4 lignes)
  4. Étudier l'équilibre de l'ensemble et déterminer les actions des appuis simples en **A** et **B** : (12 lignes)
  5. Déduire la valeur du moment de torsion tout le long de la poutre. (4 lignes)
  6. Donner les expressions des moments fléchissant tout le long de la poutre et calculer leurs valeurs en **O, A, B et C**. Découpage imprimé (p.231) :
     - Entre O et A : **0 ≤ x ≤ 40 mm** (3 lignes)
     - Entre A et B : **40 ≤ x ≤ 120 mm** (3 lignes)
     - Entre B et C : **120 ≤ x ≤ 180 mm** (4 lignes)
  7. **(p.231)** Tracer respectivement sur les figures ci-dessous le diagramme des moments de torsion et le diagramme des moments de flexion.
     *(deux repères vierges superposés : le premier d'ordonnée **M_t (N.m)** et d'abscisse **x (mm)**, le second d'ordonnée **M_f (N.m)** et d'abscisse **x (mm)** ; sur chacun les verticales pointillées repèrent O, A, B, C ; mention « Echelle : ......... » en haut.)*
  8. **(p.232)** Indiquer la section la plus sollicitée de la broche. (1 ligne)
  9. **(p.232)** Déduire à quelle type [sic] de sollicitation est soumise la broche (11) ? justifier votre réponse. (1 ligne)

  **B. Étude de la résistance de la broche (11) (p.232)**

  10. Calculer le moment idéal de Flexion. *(formule fournie — voir encadré ci-dessous)* (3 lignes)
  11. Trouver le diamètre minimal pour que la broche (11) résiste en toute sécurité. (5 lignes)
  12. « Pour améliorer les performances de la machine (usinage des pièces longues, allègement de la broche...). On se propose de changer la section circulaire pleine par une section creuse dont le rapport des diamètres **d/D = 0,8** . Déterminer les diamètres extérieur **D_min** et intérieur **d_Max** de la broche. » (12 lignes)

- **Encadrés officiels (verbatim)** — formule imprimée à la question B.1 (p.232) :

  > Sachant que : M_fidéal = (1 − 1/(2λ)) . M_f + (1/(2λ)) . √(M_f² + M_t²)  ;
  >
  > Pour l'acier de la broche (11)  λ = R_pg / R_pe = 0.5

- **Vocabulaire & terminologie officielle** : broche, arbre de transmission, opération de tronçonnage, paramètres de coupe, système poulies-courroies, courroie crantée, roulement à rouleaux coniques, rendement η, effort tangentiel F_T, résistance pratique au glissement R_pg, résistance pratique à l'extension R_pe, moment de torsion, moment fléchissant, moment idéal de flexion M_fidéal, section la plus sollicitée, sollicitation composée, section creuse, diamètres D_min / d_Max.

---

##### Activité 4 — Touret à meuler (p.233–238)

- **Système / support d'étude** : **Touret à meuler** (machine d'enlèvement de matière par abrasion : ébavurage, affûtage).
- **Compétences affichées** : CD 1.7 et CD 2.1 (p.234–238 ; la p.233 de présentation ne porte pas de badge). Pictogrammes en tête de la p.235 : **R. PRO** et **DECI**.
- **Mise en situation (p.233, verbatim)** :

  > Le touret à meuler ci-dessous est une machine qui permet d'enlever la matière par abrasion (opérations d'ébavurage, d'affûtage…).
  > Il est constitué principalement d'un arbre entraîné en rotation par poulies-courroie et guidé par des roulements à billes. Une meule liée à l'arbre sert comme outil de meulage.

  puis : « Le schéma cinématique du touret à meuler est représenté par la figure ci-dessous. »

- **Ressources fournies** :
  - **Vue 3D en coupe et vue extérieure (p.233)**, annotées **Roulement**, **Arbre**, **Poulie**, **Meule**.
  - **Schéma cinématique (p.233, bas)** : ligne d'arbre horizontale (axe x) portant, de gauche à droite, **O** (plan de la meule), **A** (palier), **G**, **C** (palier), **B** (poulie) ; cotes **O→A = 100**, **A→C = 240**, **C→B = 90** (mm) ; **Bâti** hachuré sous les deux paliers ; **Arbre (1)** et **Poulie (2)** repérés ; sens positif **+** en flèche courbe. À gauche, vue de face de la meule (disque jaune) dans le plan (y, z) avec le point **D** en périphérie et l'effort **F_T** vertical ascendant ; à droite, vue de face de la poulie (disque bleu) dans le plan (y, z) avec **B'** et **B"** et les brins **t** et **T** verticaux descendants.
  - **Dessin d'ensemble (p.234, § 2)** : coupe longitudinale, **Echelle: 2:9**, cartouche **Touret à meuler**, symbole de projection européenne. Repères en flèches : **6, 1, 7, 8, 9** en haut ; **5, 3, 4, 10, 2** en bas.
  - **Nomenclature (p.234)** — imprimée de bas en haut sous le dessin :

    | Rep. | Nb. | Désignation | Matière | Observation |
    | --- | --- | --- | --- | --- |
    | 10 | 1 | Joint à lèvre | *(vide)* | *(vide)* |
    | 9 | 1 | Couvercle | S 275 | *(vide)* |
    | 8 | 1 | Boîtier | S 275 | *(vide)* |
    | 7 | 1 | Bague | S 275 | *(vide)* |
    | 6 | 2 | Roulement | *(vide)* | *(vide)* |
    | 5 | 2 | Flasque | S 275 | *(vide)* |
    | 4 | 1 | Bâti | EN-GJL-200 | *(vide)* |
    | 3 | 1 | Meule | *(vide)* | *(vide)* |
    | 2 | 1 | Poulie | S 275 | *(vide)* |
    | 1 | 1 | Arbre | S 275 | *(vide)* |

  - **Figure des actions sur la meule et la poulie (p.235, marge droite)** : deux cercles concentriques de rayons **r_m** (meule) et **r_p** (poulie) centrés en **O** ; **F_T** vertical ascendant appliqué en **D** ; **T** et **t** verticaux descendants ; axe **z** horizontal.
  - **Modèle de poutre (p.236, question 2)** : axe x avec **O, A, G, C, B** ; cotes **100 / 240 / 90** ; appui articulé en **A**, appui à rouleaux en **C** ; sens positif **+**.
  - **Diagrammes vierges (p.238, haut)** : repère **Mt (N.m)** / **x(mm)** puis repère **Mf (N.m)** / **x(mm)**, verticales pointillées repérant **O, A, G, C, B**, mention « Echelle:.................... ».
  - **QR-code marqué PDF** (p.235, marge droite).

- **Données numériques de l'énoncé (p.235, verbatim)** :

  > Dans ce qui suit nous supposons que toutes les liaisons sont parfaites.
  > On donne :
  > - AC = 240 mm ; AB = 330 mm et OA = 100 mm
  > - Rayon de la poulie (2) : r_p = BB' = 22 mm.
  > - Rayon de la meule (3) : r_m = OD = 75 mm.
  > - Les actions mécaniques qui s'exercent sur l'arbre (1) sont :
  >   • Les efforts appliqués par la pièce à ébavurer sur la meule se réduisent à l'effort tangentiel F_T = 110 N;
  >   • Les actions de la courroie sur la poulie (2) sont T et t avec  T ≈ 4.t.
  >   • Les actions des paliers sont : R_A et R_C.
  >   • Le poids du système {arbre (1) + poulie (2) + meule (3)} est P = 30 N appliqué au milieu d'OB.

  Autres valeurs imprimées : tableau p.236 (**F_T** : Ox = 0, Oy = **110 N** ; **T + t** au point B : Ox = 0, Oy = **− 625 N** ; **P** au point G : Oy = **30 N**) ; découpage en 4 sections p.237 (**0–100 / 100–215 / 215–340 / 340–430 mm**) ; **λ = R_pg/R_pe = 0.5** (p.238) ; acier **S275**, coefficient de sécurité **s = 2** (p.238).

- **Situation déclenchante (p.235, encadré, verbatim)** :

  > On se propose de rechercher le diamètre de l'arbre plein, du touret à meuler.
  >
  > **Comment faire pour dimensionner et pour vérifier la résistance et la rigidité d'un composant soumis à une sollicitation composée ?**

- **Travail demandé** :

  **A. Étude statique**

  1. **(p.235)** En écrivant la condition d'équilibre de l'ensemble {arbre (1) + poulie (2) + meule (3)} autour de l'axe x, déterminer les actions de la courroie sur la poulie (2). (8 lignes)
     Résultats à reporter en bas de page : **‖T‖ = ....................  ‖M_t‖ = ....................**
  2. **(p.236)** Représenter sur le modèle suivant de la poutre {arbre (1) + poulie (2) + meule (3)} les actions extérieures qui lui sont appliquées. *(figure du modèle O-A-G-C-B, cotes 100 / 240 / 90)*
  3. **(p.236)** Calculer **R_A** et **R_C** puis compléter le tableau suivant des actions mécaniques extérieures qui s'exercent sur la poutre :

     | Force | Point de réduction | Projection sur Ox | Projection sur Oy |
     | --- | --- | --- | --- |
     | F_T | O | 0 | 110 N |
     | R_A | A | 0 | ................ |
     | R_C | C | ................ | ................ |
     | P | G | ................ | 30 N |
     | T + t | B | 0 | − 625 N |

     (10 lignes de calcul à compléter sous le tableau)

  **B. Étude de la résistance de l'arbre porte meule (1) (p.237–238)**

  4. **(p.237)** Déduire la valeur du moment de torsion tout le long de la poutre. (2 lignes)
  5. **(p.237)** Donner les expressions des moments fléchissant tout le long de la poutre et calculer leurs valeurs en **O, A, G, C et B**. Découpage imprimé :
     - Section 1 : **0 ≤ x ≤ 100 mm** (4 lignes)
     - Section 2 : **100 ≤ x ≤ 215 mm** (4 lignes)
     - Section 3 : **215 ≤ x ≤ 340 mm** (5 lignes)
     - Section 4 : **340 ≤ x ≤ 430 mm** (5 lignes)
  6. **(p.237 fin → p.238 haut)** Tracer respectivement sur les figures ci-dessous le diagramme des moments de torsion et le diagramme des moments de flexion. *(les deux repères vierges annoncés en bas de la p.237 sont imprimés en haut de la p.238)*
  7. **(p.238)** Indiquer la section la plus sollicitée de l'arbre porte meule (1). (1 ligne)
  8. **(p.238)** Déduire à quelle type [sic] de sollicitation est soumis l'arbre porte meule (1) ? justifier votre réponse. (2 lignes)
  9. **(p.238)** Calculer le moment idéal de Flexion. *(formule fournie — voir encadré ci-dessous)* (2 lignes)
     Puis, imprimé entre les questions 6 et 7 : « L'arbre du touret à meuler est réalisé en acier S275. Le coéficient [sic] de sécurité est s=2. »
  10. **(p.238)** En utilisons [sic] la condition de résistance à la flexion trouver le diamètre minimal de l'arbre. (3 lignes)
  11. **(p.238)** Relever le diamètre du dessin d'ensemble et vérifier le choix du constructeur. (2 lignes)

- **Encadrés officiels (verbatim)** — formule imprimée à la question B.6 (p.238) :

  > Sachant que : M_fidéal = (1 − 1/(2λ)) . M_f + (1/(2λ)) . √(M_f² + M_t²)  ;
  >
  > Pour l'acier de l'arbre porte meule (1)  λ = R_pg / R_pe = 0.5

- **Vocabulaire & terminologie officielle** : touret à meuler, abrasion, ébavurage, affûtage, meule, arbre porte meule, poulies-courroie, roulements à billes, schéma cinématique, brins de courroie T et t, palier, condition d'équilibre autour de l'axe x, point de réduction, projection sur Ox / Oy, moment idéal de flexion, condition de résistance à la flexion, acier S275, EN-GJL-200.

---

##### Activité 5 — Machine de torsion de limes dentaires (p.239–244)

- **Système / support d'étude** : **Machine de torsion de limes dentaires** — plus précisément sa **boîte de vitesses** (mécanisme d'avance et de recul du traînard) ; composant dimensionné : le **pignon arbré (39)**.
- **Compétences affichées** : CD 1.7 et CD 2.1 (p.242–244 ; les p.239–241 de présentation ne portent pas de badge). Pictogrammes en tête de la p.242 : **R. PRO** et **DECI**.
- **Mise en situation (p.239, verbatim)** :

  > La machine (Fig.1) est destinée à la torsion des tiges meulées afin de les transformer en limes dentaires utilisées par les dentistes pour le traitement d'une dent infectée (Fig.2). La lime est composée d'une manche en plastique et d'une tige torsadée en acier inoxydable représentant sa partie active.
  >
  > Un mandrin assure le serrage de la tige sur sa partie cylindrique(Fig.1). L'opération de torsadage est assurée par la rotation du mandrin entraîné par le moteur Mt1. Le blocage de la tige au niveau de sa forme prismatique est efféctué [sic] par la pince à 4 mors. Le reglage [sic] de la longueur est éffectué [sic] par l'avance et le recul du traînard.
  > Le déplacement du traînard est assuré par un système vis-écrou et une boite de vitesses accouplée au moteur Mt2.

  **2. Description de fonctionnement du mécanisme d'avance et de recul du traînard (p.239, verbatim)** :

  > L'avance et le recul du traînard sont assurés par un système vis-écrou et un guidage prismatique (Fig.1).
  > L'écrou est fixé sur le traînard et la vis est animée d'un mouvement de rotation à l'aide de la boite de vitesses.
  > Le mouvement de rotation de l'arbre moteur (1) est transmis vers la vis mère (36) à travers un ensemble de roues dentées et l'un des deux embrayages E1 ou E2 selon la vitesse de déplacement du traînard. (Voir dessin d'ensemble).

- **Ressources fournies** :
  - **Fig. 1 (p.239)** : vue 3D de la machine annotée **Mandrin**, **Tige**, **Pince à 4 mors**, **Trainard** [sic], **Vis mère**, **Boite vitesse**, **Mt1** (moteur de torsadage, à gauche), **Mt2** (moteur d'avance, à droite), **Support** ; inscription « MACHINE DE TORSION DE LIMES DENTAIRES » sur le bâti.
  - **Fig. 2 (p.239)** : coupe anatomique d'une dent annotée **Lime dentaire** et **Dent infectée**.
  - **Dessin d'ensemble (p.240, § 3)** : coupe de la **BOÎTE DE VITESSES**, cartouche **MACHINE DE TORSION DE LIMES DENTAIRES**, **Echelle: 1:2**, symbole de projection européenne. Repères **1 → 45** disposés autour du dessin (1 à 17 en haut à gauche, 18 à 33 en bas, 34 à 36 en bas à droite, 37 à 45 en haut à droite) ; les deux embrayages sont annotés **E1** et **E2** ; le moteur est annoté **Moteur (Mt2)** ; un repère **S** figure au centre-droit. Un **QR-code marqué PDF** accompagne le dessin.
  - **Nomenclature complète (p.241, § 4)**, repères 1 à 45 :

    | Rep. | Nbr. | Désignation | | Rep. | Nbr. | Désignation |
    | --- | --- | --- | --- | --- | --- | --- |
    | 1 | 1 | Arbre moteur | | 24 | 1 | Arbre |
    | 2 | 1 | Vis de pression | | 25 | 4 | Clavette parallèle |
    | 3 | 7 | Vis CHc | | 26 | 2 | Anneau élastique |
    | 4 | 1 | Support moteur | | 27 | 2 | Bobine (KA2, KA3) |
    | 5 | 1 | Flasque droite | | 28 | 2 | Roulement BC |
    | 6 | 1 | Pignon | | 29 | 2 | Anneau élastique |
    | 7 | 1 | Carter | | 30 | 1 | Pignon arbré |
    | 8 | 2 | Cloche | | 31 | 1 | Flasque gauche |
    | 9 | 2 | Bague collectrice | | 32 | 1 | Roulement à aiguilles |
    | 10 | 1 | Pignon | | 33 | 1 | Roue dentée |
    | 11 | 1 | Clavette disque | | 34 | 1 | Vis CHc |
    | 12 | 2 | Roulement BC | | 35 | 1 | Bouchon de remplissage |
    | 13 | 1 | Bague entretoise | | 36 | 1 | Vis mère |
    | 14 | 1 | Anneau élastique | | 37 | 2 | Roulement BC |
    | 15 | 1 | Rondelle spéciale | | 38 | 1 | Couvercle |
    | 16 | 4 | Disque intérieur | | 39 | 1 | Pignon arbré |
    | 17 | 4 | Disque extérieur | | 40 | 2 | Plateau de pression |
    | 18 | 5 | Vis CHc | | 41 | 2 | Support bobine |
    | 19 | 1 | Roue dentée | | 42 | 1 | Roue dentée |
    | 20 | 1 | Manchon cannelé | | 43 | 1 | Bague à collerette |
    | 21 | 12 | Vis CHc | | 44 | 4 | Vis CHc |
    | 22 | 4 | Roulement BC | | 45 | 1 | Clavette parallèle |
    | 23 | 3 | Bague entretoise | | | | |

  - **Figure de l'action de la roue (33) sur le pignon arbré (39) (p.242, marge droite)** : cercle (roue) centré sur l'axe y ; en périphérie, point **D** (haut) et point **C** (juste au-dessous, sur l'axe) ; effort **F₃₃/₃₉** incliné, décomposé en **T** (tangentiel, horizontal) et **R** (radial, vertical descendant) ; l'angle entre **F₃₃/₃₉** et **T** est coté **20°** ; couple résistant **Cr** représenté par une flèche courbe ; axe **z** horizontal.
  - **Modèle de poutre du pignon arbré (39) (p.242, bas)** : axe x avec **A**, **C**, **B**, **D** ; cotes **A→C = 40**, **C→B = 50**, **B→D = 35** (mm) ; **R_A** vertical ascendant en A (appui articulé), **T** vertical descendant en C (appliqué depuis le point **D** situé au-dessus), **R_B** vertical ascendant en B (appui à rouleaux) ; sens positif **+** ; axe **z** vers le bas.
  - **Diagrammes vierges (p.243)** : repère **M_t (N.m)** / **x(mm)** et repère **M_f (N.m)** / **x(mm)**, verticales pointillées repérant **A, C, B, D**, mention « Echelle:.................... ».

- **Données numériques de l'énoncé (p.242, verbatim)** :

  > Hypothèses :
  > - Le pignon arbré (39) est assimilé à une poutre cylindrique à section creuse.
  > - Les poids des pièces sont négligés ainsi que les frottements.
  >
  > On donne :
  > - Rendement de la boite de vitesses ŋ = 0,97. [sic — glyphe « ŋ » imprimé à la place de η]
  > - Puissance du moteur P_m = 1000 Watts.
  > - La vis mère tourne à une vitesse constante N₃₆ = 70 tr/min.

  Autres valeurs imprimées : angle **20°** sur la figure de l'engrènement (p.242) ; cotes **40 / 50 / 35 mm** du modèle (p.242) ; découpage en 3 sections **0–40 / 40–90 / 90–125 mm** (p.243) ; **λ = R_pg/R_pe = 0.5** (p.244) ; acier **30CrNiMo16**, **Re = 700 MPa**, **s = 2**, **D = 3/2.d** (p.244).

- **Situation déclenchante (p.242, encadré, verbatim)** :

  > On se propose de déterminer les dimensions de la section creuse du pignon arbré (39) pour qu'il résiste en toute sécurité.
  >
  > **Comment faire pour dimensionner et vérifier un composant soumis à une sollicitation composée ?**

- **Travail demandé** :

  1. **(p.242)** Calculer la puissance transmise au pignon arbré (39). (2 lignes)
  2. **(p.242)** Déduire le couple exercé sur l'arbre (39): **C₃₉**. (2 lignes)

  **A. Étude statique (p.242)**

  3. L'action de la roue (33) sur le pignon arbré (39) est représentée sur la figure ci-contre.
     - **a.** Relever le rayon de la roue (39) sur le dessin d'ensemble et déterminer l'effort tangentiel **‖T‖**. (1 ligne)
     - **b.** Déterminer l'effort radial **‖R‖** (3 lignes)
  4. On suppose que l'effet de l'effort radial est négligeable devant l'effort tangentiel et en modélise [sic] le pignon arbré (39) par la figure ci-contre. *(figure du modèle A-C-B-D, cotes 40 / 50 / 35)*

  **B. Étude de la résistance du pignon arbré (39) (p.243–244)**

  5. **(p.243)** Déduire la valeur du moment de torsion tout le long de la poutre. (1 ligne)
  6. **(p.243)** Donner les expressions des moments fléchissant tout le long de la poutre et calculer leurs valeurs en **A, C, B et D**. Découpage imprimé :
     - Section 1 : **0 ≤ x ≤ 40 mm** (3 lignes)
     - Section 2 : **40 ≤ x ≤ 90 mm** (3 lignes)
     - Section 3 : **90 ≤ x ≤ 125 mm** (4 lignes)
  7. **(p.243)** Tracer respectivement sur les figures ci-dessous le diagramme des moments de torsion et le diagramme des moments de flexion.
  8. **(p.244)** Indiquer la section la plus sollicitée du pignon arbré (39). (1 ligne)
  9. **(p.244)** Déduire à quelle type [sic] de sollicitation est soumis le pignon arbré (39) ? justifier votre réponse. (3 lignes)
  10. **(p.244)** Calculer le moment idéal de flexion. *(formule fournie — voir encadré ci-dessous)* (4 lignes)
  11. **(p.244)** Le pignon arbré (39) est en acier **30CrNiMo16** de limite élastique **Re = 700 MPa**. Sachant que le coefficient de sécurité **s = 2**, déterminer **D_min** de la section creuse pour qu'il résiste en toute sécurité ; On prend **D = 3/2.d**. (7 lignes)
  12. **(p.244)** Déduire la valeur **d_Max**. (2 lignes)

- **Encadrés officiels (verbatim)** — formule imprimée à la question B.6 (p.244) :

  > Sachant que : M_fidéal = (1 − 1/(2λ)) . M_f + (1/(2λ)) . √(M_f² + M_t²)  ; Pour l'acier  λ = R_pg / R_pe = 0.5

- **Vocabulaire & terminologie officielle** : lime dentaire, tige meulée / torsadée, mandrin, pince à 4 mors, traînard, système vis-écrou, guidage prismatique, boîte de vitesses, vis mère, embrayages E1 / E2, pignon arbré, roue dentée, effort tangentiel T, effort radial R, couple résistant Cr, section creuse, acier 30CrNiMo16, limite élastique Re, coefficient de sécurité s.

---

##### Activité 6 — Grue d'atelier (p.245–249)

- **Système / support d'étude** : **Grue d'atelier** hydraulique ; composant dimensionné : la **flèche extensible** (tube de section carrée).
- **Compétences affichées** : CD 1.7 et CD 2.1 (p.247–249 ; les p.245–246 de présentation ne portent pas de badge). Pictogrammes en tête de la p.247 : **R. PRO** et **DECI**.
- **Mise en situation (p.245, verbatim)** :

  > Les grues d'atelier hydrauliques sont indispensables pour manœuvrer facilement sans le moindre effort et en toute sécurité des charges lourdes.
  > Elles sont utilisées pour réaliser des opérations de maintenance dans le domaine mécanique ou dans le domaine de manutention.

- **Ressources fournies** :
  - **Vue 3D de la grue (p.245)**, annotée **Flèche extensible**, **Charge à soulever**, **Manette de pompage**, **Vérin hydraulique**, **Support**.
  - **Caractéristiques techniques (p.245, § 2, verbatim)** :
    - Capacité maximale : 250 kg ;
    - La longueur de la flèche est extensible à 3 valeurs (895-1685 mm);
    - Hauteur de 540 à 2519 mm ;
    - Grue déplaçable et repliable ;
    - Vérin hydraulique double effets pour levage rapide, de course 495 mm, sa langueur [sic] maximale x_max = 1165 mm et sa longueur minimale x_min = 670 mm ;
  - **Dessin d'ensemble (p.246, § 3)** : trois vues (vue de côté, vue de face avec la charge, vue de dessus) ; **Echelle: 1:36** ; cartouche **Grue d'atelier** ; symbole de projection européenne. Points repérés sur la vue de face : **A** (pied de la flèche), **B** (attache du vérin sur la flèche), **C** (extrémité de la flèche / crochet), **D** (attache basse du vérin), **E** et **F** (extrémités du châssis au sol) ; repère **Charge**. Une vue de détail cinématique en bas à gauche donne **θ = 38°** (position haute) et **θ = 35°** (position basse), **H_maxi = 2519**, **H_mini = 540**, avec la mention manuscrite **« La flèche extensible est à sa longueur maximale »**. Repères de nomenclature **1** (vérin), **2** (flèche extensible), **3** (douille à aiguilles), **4** (crochet), **5** (roue), **6** (traverse coudée).
  - **Nomenclature (p.246)** :

    | Rep. | Nb. | Désignation | Matière | Observation |
    | --- | --- | --- | --- | --- |
    | 6 | 2 | Traverse coudée | S 355 | *(vide)* |
    | 5 | 3 | Roue | EN AW-2017 | *(vide)* |
    | 4 | 1 | Crochet | C 60 | *(vide)* |
    | 3 | 14 | Douille à aiguilles | *(vide)* | SKF |
    | 2 | 1 | Flèche extensible | S 355 | *(vide)* |
    | 1 | 1 | Vérin | EN AW-2017 | *(vide)* |

  - **Modèle de la flèche (p.247)** : poutre horizontale **A — B — C** (axe x, axe y vertical) ; **a** = distance A→B ; **L** = distance A→C ; effort **F_V** appliqué en **B**, incliné vers le haut à droite, l'angle avec l'axe de la poutre étant coté **β** ; charge **P** appliquée en **C**, dirigée vers le bas à gauche, l'angle avec l'axe étant coté **θ**.
  - **Diagrammes vierges (p.248)** : trois repères superposés — **N (N)** / **x(mm)**, **T_y (N)** / **x(mm)**, **M_fz (N.m)** / **x(mm)** — verticales pointillées repérant **A, B, C**, mention « Echelle:................... » sur chacun.
  - **Figure de la section (p.249, marge droite)** : tube de section carrée, côté extérieur coté **B** (horizontalement et verticalement), épaisseur cotée **T**, centre de gravité **G**, axes **y** (vertical) et **z** (horizontal).
  - **Trois figures de répartition de contraintes (p.249, question 4)** : *Contrainte induite par N* **+** *Contrainte induite par M_fz* **=** *Superposition des contraintes*, chacune tracée dans un repère (G, x, y) sur une section, avec mention « Echelle:................... ».

- **Données numériques de l'énoncé (p.247, § A, verbatim)** :

  > On donne : β = 51°, θ = 38°, AC = 1685mm, AB = 420mm, P = 2500 N.

  Autre donnée imprimée à la question 2 : **F_v = 10170 N**. Sections disponibles (p.249) : **70x70x5**, **80x80x5**, **90x90x5** ; acier **S355**, coefficient de sécurité **s = 4** ; abscisse d'étude **x = 200 mm**.

- **Situation déclenchante (p.247, encadré, verbatim)** :

  > Dimensionnement de la flèche de la grue dans la position la plus haute (θ = 38°).
  >
  > **Comment faire pour vérifier le dimensionnement de la flèche dans cette position ?**

  **Hypothèses (p.247, verbatim)** :

  > - Les poids des éléments de la grue sont négligés devant les efforts extérieurs.
  > - Toutes les liaisons sont supposées parfaites.

- **Travail demandé** :

  **A. La flèche atteint la hauteur maximale (p.247–248)**

  1. Représenter sur le modèle suivant de la flèche l'effort exercé en **A**.
     **Remarque (verbatim)** : « Pour des raisons de commodité de calcul, le repère lié à la flèche extensible est pivoté dans angle [sic] de θ = 38° par rapport à sa position réelle. »
  2. Compléter le tableau suivant des actions mécaniques extérieures qui s'exercent sur la flèche sachant que **Fv = 10170N**.

     | Force | Point d'application | Projection sur Ax | Projection sur Ay |
     | --- | --- | --- | --- |
     | F_A | A | ..................... | ..................... |
     | F_V | B | ..................... | ..................... |
     | P | C | ..................... | ..................... |

  3. Calculer les efforts tranchants, les efforts normaux et les moments fléchissants tout le long de la poutre.
     - Section 1 entre A et B : **0 ≤ x ≤ 420 mm** → **N = ........ ; T_y = ........ ; M_fz = ........**
     - Section 2 entre B et C : **420 ≤ x ≤ 1685 mm** → **N = ........ ; T_y = ........ ; M_fz = ........**
  4. **(p.248)** Tracer les diagrammes des efforts tranchants, normaux et des moments fléchissants. *(trois repères vierges N(N), T_y(N), M_fz(N.m))*
  5. **(p.248)** Compléter le tableau suivant en précisant les types de sollicitation dans chaque section.

     | Sections | Section 1  0 ≤ x ≤ 420mm | Section 2  420 ≤ x ≤ 1685mm |
     | --- | --- | --- |
     | Sollicitations | ..................... | ..................... |

  6. **(p.248)** Préciser le lieu de la section la plus sollicitée et en déduire les valeurs maximales de **M_fz** et **N**. (2 lignes)

  **B. Choix de la section de la flèche extensible (p.249)**

  Énoncé (verbatim) :

  > - La flèche extensible est faite d'un tube de section carrée supposé constante sur toute la longueur.
  > - Le constructeur a choisi l'acier S355 avec un coefficient de sécurité s=4.
  > Dans le magasin de matière première, on dispose de tubes carrés de trois sections différentes.

  7. Compléter les caractéristiques géométriques de chaque section dans le tableau suivant :

     | Section BxBxT | Section S (mm² × 10²) | I_GZ/V (mm³ x 10³) | σ_f (MPa) | σ_N (MPa) | σ_éq (MPa) |
     | --- | --- | --- | --- | --- | --- |
     | 70x70x5 | ............ | ............ | ............ | ............ | ............ |
     | 80x80x5 | ............ | ............ | ............ | ............ | ............ |
     | 90x90x5 | ............ | ............ | ............ | ............ | ............ |

  8. Calculer la contrainte pratique pour le matériau choisi. (2 lignes)
  9. D'après le tableau, choisir la section la plus convenable qui résiste en toute sécurité. (1 ligne)
  10. Pour une section droite **S_x** d'abscisse **x = 200 mm**, tracer l'allure des contraintes normales induites par **N** et **M_fz** et leur superposition. **Conclure :** (3 lignes)

- **Vocabulaire & terminologie officielle** : grue d'atelier hydraulique, flèche extensible, vérin hydraulique double effets, course, manette de pompage, manutention, capacité maximale, effort tranchant T_y, effort normal N, moment fléchissant M_fz, sollicitation composée (flexion-traction / flexion-compression), contrainte pratique, contrainte équivalente σ_éq, module I_GZ/V, acier S355, EN AW-2017, C 60, douille à aiguilles.

---

##### Synthèse — Comportement du solide déformable (p.250–251)

*(Bandeau imprimé « **Synthèse** » en tête de la p.250. En-tête courant des deux pages : « COMPORTEMENT DU SOLIDE DEFORMABLE », badges CD 1.7 / CD 2.1. Un QR-code marqué **EXE** figure en haut à droite de la p.250, un QR-code marqué **PDF** en bas à droite de la p.251.)*

**1. Auto-évaluation (p.250, verbatim)**

> Tester vos connaissances avant de passer à la synthèse avec les Quiz.

**2. Synthèse torsion simple (p.250, verbatim)**

> **a. Définition**
> Une poutre est sollicitée à la torsion lorsqu'elle est soumise à ses deux extrémités à des actions mécaniques qui se réduisent à deux couples égaux et opposés dont les axes sont confondus avec la ligne moyenne

> **b. Étude des déformations.**
> Angle unitaire de torsion  θ = α / L ;
> Avec:
> α : angle relatif de torsion en rd;
> θ: est exprimé en rd/mm;
> L : Longueur de l'éprouvette en mm.

*Figure associée (p.250, § b)* : à gauche, section circulaire de centre **G** montrant le rayon **GA** tourné en **GA'** de l'angle **α** ; à droite, cylindre d'axe **x** encastré à gauche (section **A₀ / G₀**) et sollicité par deux moments **Mt** opposés ; les sections successives **A₁, A₂, A** tournent des angles **α₁, α₂, α** aux abscisses **x₁, x₂, x** ; la génératrice initiale devient une hélice.

> **c. Étude des contraintes**
> La contrainte tangentielle en un point M de la section est: **τ = G . θ . ρ**
> Avec:
> G: Module d'élasticité transversale ou module de Coulomb en MPa ou Pa.
> ρ : Distance entre le centre et le point M en mm ou en m;
> La contrainte tangentielle  τ  est maximale pour ρ = R;

*Figure associée (p.250, § c)* : section circulaire **(S)** de centre **G** et de rayon **R**, point **M** à la distance **ρ** ; répartition linéaire des contraintes tangentielles le long d'un diamètre, valant **τ_max** en périphérie côté +y et **−τ_max** côté opposé, **τ** au point M ; axe **y** vertical.

> **d. Relation entre θ et le moment de torsion Mt:**
>
> **θ = M_t / (G . I₀)**
>
> Avec I_O : Moment quadratique polaire de la section exprimé en mm⁴ ou en m⁴.
> L'angle unitaire de torsion est exprimé en rad/mm ou en rad/m

> **e. Condition de rigidité : θ ≤ θ_limite**
>
> θ_limite est fixé par l'expérience

> **f. Relation entre τ et le moment de torsion Mt :**
>
> **τ = (M_t / I_o) . ρ**
>
> τ est maximale sur la génératrice la plus éloignée du centre : ρ = R
>
> **τ_maxi = M_t / (I_o / R)**

> **g. Condition de résistance :**
> Un arbre de section circulaire sollicité à la torsion peut résister en toute sécurité si  à cette sollicitation si : **τ_maxi ≤ R_pg** avec
> Avec : R_pg : Résistance pratique au glissement en MPa ou en Pa.   **R_pg = R_eg / s**
> Reg : Limite élastique au cisaillement ou au glissement en MPa ou en Pa.
> s: coefficient de sécurité

**3. Synthèse flexion plane simple (p.251, verbatim)**

> **a. Contrainte normale σ**
> σ : contrainte normale exprimée en MPa ou Pa
> I_Gz : moment quadratique par rapport à l'axe neutre Gz de la section de la poutre en(mm⁴)
> Pour un moment de flexion donné, la contrainte normale est proportionnelle à l'ordonnée (y) du point M.
>
> **σ = (M_fz / I_Gz) . y**
>
> σ est maximale lorsque (y) atteint sa valeur maximale (y_max). On pose  v = y_max en (mm)
>
> **σ_max = M_fz / (I_GZ / v)**
>
> La quantité  I_GZ / v  est appelée module de rigidité à la flexion exprimée en mm³ ou en m³

*Figure associée (p.251, § a)* : section **(S)** avec le centre de gravité **G**, axes **x** et **y**, point **M** d'ordonnée **y** ; répartition linéaire des contraintes normales sur la hauteur, valant **σ_max** en fibre inférieure et **−σ_max** en fibre supérieure, **σ** au point M.

> **b. Condition de résistance**
> Pour qu'une poutre, sollicitée à la flexion simple résiste en toute sécurité il faut que :
> **σ_max ≤ R_pe**  avec  **R_pe = R_e / s**; R_e est la limite élastique à la traction

**4. Synthèse sollicitations composées (p.251, verbatim)**

> **a. Flexion-traction / Flexion-compression**
> - **Contraintes normales**

*Figure associée (p.251)* : trois diagrammes de répartition sur une même section, reliés par « **=** » et « **+** » — (Traction + Flexion), portant le repère **Nouveau plan neutre**, égale (Traction) — répartition uniforme — plus (Flexion) — répartition linéaire ; chaque diagramme est tracé dans un repère (G, x, y).

> - **Condition de résistance**
> La sollicitation de traction-flexion augmente la zone de traction en déplaçant la ligne neutre au-dessus ou au dessous de la ligne moyenne. Dans ce cas pour qu'une poutre, résiste en toute sécurité il faut que :
>
> **‖N‖ / S + ‖M_fzmax‖ / (I_Gz / v) ≤ R_pe**

> **b. Flexion-torsion**
> Un arbre est soumis à une sollicitation de flexion-torsion si le moment résultant en G est :
> Dans ce cas le dimensionnement de l'arbre est déterminé à partir du moment idéal de flexion.
>
> **M_G = M_t . x⃗ + M_f . z⃗**
>
> - **Moment idéal de flexion**
>
> Avec  λ = Rpg / Rpe          **Mf_i = (1  [signe absent à l'impression]  1/(2λ)) Mf   [signe absent à l'impression]  (1/(2λ)) √(Mf² + Mt²)**
>
> Remarque: λ dépend de la nature des matériaux.

*(Sur la p.251, les signes « − » et « + » de cette dernière formule ne sont pas imprimés : deux espaces blancs subsistent à leur place. La forme complète, imprimée trois fois dans les activités — p.232, p.238 et p.244 — est : **M_fidéal = (1 − 1/(2λ)) . M_f + (1/(2λ)) . √(M_f² + M_t²)**.)*

Dernière ligne de la p.251 (verbatim) :

> Grille d'évaluation comportement des solides déformables

*(Cette ligne est un renvoi : la grille elle-même n'est pas imprimée dans les pages 250–251 ; elle est associée au QR-code « PDF » placé en regard.)*

---

##### Bornes de scope observées — p.216–251

- ✅ **INCLUS — traité explicitement à ce niveau** :
  - **Torsion simple** : définition (deux couples égaux et opposés d'axes confondus avec la ligne moyenne) ; essai expérimental sur banc (Mt = f(α), α = f(x), détermination de G) ; angle relatif de torsion α, angle unitaire de torsion θ = α/L ; contrainte tangentielle τ = G.θ.ρ et τ = (Mt/I₀).ρ ; τ_maxi = Mt/(I₀/R) ; moment quadratique polaire I₀ ; relation θ = Mt/(G.I₀) ; **condition de rigidité** θ ≤ θ_limite ; **condition de résistance** τ_maxi ≤ R_pg avec R_pg = R_eg/s ; valeurs théoriques de G pour acier / laiton / aluminium ; dimensionnement d'un diamètre en torsion.
  - **Flexion plane simple** : essai expérimental (flèche f = f(F), f = f(L), reconnaissance de la loi f = k.L³) ; réactions d'appuis sur deux appuis de niveau ; expressions et diagrammes des moments fléchissants ; contrainte normale σ = (M_fz/I_Gz).y ; σ_max = M_fz/(I_GZ/v) ; module I_GZ/v ; **condition de résistance** σ_max ≤ R_pe avec R_pe = R_e/s ; comparaison théorie / simulation (« Winflex ») / expérimentation.
  - **Sollicitations composées** : **flexion-torsion** (moment résultant M_G = M_t.x⃗ + M_f.z⃗, moment idéal de flexion M_fidéal, λ = R_pg/R_pe) appliquée trois fois (broche de micro-tour, arbre porte meule, pignon arbré) ; **flexion-traction / flexion-compression** (superposition des contraintes normales, déplacement de la ligne neutre, condition ‖N‖/S + ‖M_fzmax‖/(I_Gz/v) ≤ R_pe) appliquée à la flèche de grue ; dimensionnement de sections **pleines** et **creuses** (rapports d/D = 0,8 et D = 3/2.d) et choix d'une section **carrée creuse** dans un catalogue.
  - **Efforts tranchants T_y et efforts normaux N** : introduits et diagrammés une seule fois, dans l'activité 6 (grue d'atelier).
  - **Outillage** : logiciel de calcul **Winflex** (activité 2) ; QR-codes renvoyant à des ressources PDF/EXE (p.216, 235, 240, 250, 251).

- ⛔ **EXCLU / seulement mentionné, jamais traité dans ces pages** :
  - Les **encadrés de cours ne figurent que dans la Synthèse (p.250–251)** : les six activités ne contiennent aucune définition ni formule de cours, hormis la formule du moment idéal de flexion rappelée en note d'énoncé (p.232, 238, 244). Aucune démonstration n'est donnée.
  - **Traction / compression simples, cisaillement simple, flambage, matage** : jamais traités ici ; seuls la « limite élastique à la traction R_e » et le terme « limite élastique au cisaillement R_eg » sont utilisés comme données.
  - Le **calcul de la flèche** en flexion n'est jamais formalisé : la flèche est mesurée expérimentalement, lue en simulation, et la loi f = k.L³ est seulement *choisie* parmi quatre propositions ; aucune formule de flèche n'est imprimée dans la synthèse.
  - Le **θ_limite** est déclaré « fixé par l'expérience » : aucune valeur numérique n'est donnée nulle part dans la tranche.
  - Les **concentrations de contraintes**, la **fatigue**, les **contraintes de Von Mises / Tresca** ne sont pas nommées ; la contrainte équivalente apparaît uniquement comme colonne « σ_éq » d'un tableau à remplir (p.249), sans formule imprimée.
  - Les **colonnes « Matière » et « Observation » de la nomenclature p.218 sont vides** (travail d'élève) ; la nomenclature du micro-tour (p.227) est explicitement **partielle** (repères 8 à 22 seulement, les repères 1 à 7 ne sont jamais donnés).
  - La **« Grille d'évaluation comportement des solides déformables »** est annoncée en dernière ligne de la p.251 mais n'est pas imprimée : elle est renvoyée au QR-code PDF.
  - Les **corrigés** et toute valeur de résultat : aucune application numérique n'est résolue dans le manuel ; toutes les cases et lignes sont vierges.

### AXE 3 — La réalisation et la production (p.252–288)

#### Thème : Obtention des pièces (p.252–288)

##### Ouverture de l'AXE 3 et du thème (p.252)

Page d'ouverture en bandeaux colorés (bleu = axe, vert = thème, magenta = séquence, bleu clair =
compétences), avec deux QR-codes marqués **PDF**. Aucun numéro de page imprimé sur cette page.

- **Bandeaux d'ouverture (verbatim)** :

> **AXE 3**
> **RÉALISATION ET PRODUCTION**
>
> **THÈME**
> **OBTENTION DES PIÈCES**
>
> **SÉQUENCE**
> - Obtention des pièces par enlèvement de matière
> - Obtention des pièces par méthode additive
> - Métrologie
> - Plasturgie
>
> **COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES**
> CD 3.9: Décoder un document de fabrication.
> CD 2.6: Mettre en œuvre les machines conventionnelles et les micro-machines à commande
> numérique (MOCN) pour réaliser une pièce simple.
> CD2.8 : Mettre en œuvre les composantes d'une chaine numérique de fabrication additive.
> CD2.7 : Contrôler une pièce.

- **Tableau « Obtention des pièces » (p.252)** — colonnes *CD* / *Savoirs et savoir-faire* /
  *Critères d'évaluation*. ⚠️ Dans la source, la colonne « Savoirs » est décalée d'une ligne par
  rapport aux étiquettes CD ; la transcription ci-dessous respecte la position imprimée de chaque
  bloc :

| CD | Savoirs et savoir-faire | Critères d'évaluation |
| --- | --- | --- |
| CD 3.9 | **Obtention des pièces par enlèvement de matière:**<br>- Contrainte d'antériorité (Rappel).<br>- Positionnement isostatique et moyen d'ablocage (Rappel).<br>- Cotes de fabrication.<br>- Lecture et rédaction d'un document de fabrication.<br>- Programmation simple en code ISO. | - Lecture correcte d'un document de fabrication.<br>- Détermination correcte des cotes de fabrication.<br>- Rédaction correcte d'un document de fabrication.<br>- Calcul exact de la vitesse de rotation et la vitesse d'avance. |
| CD 2.6 | - Réalisation des opérations d'usinage sur les machines conventionnelles et les micromachines.<br>**Obtention des pièces par méthode additive**: impression 3D. | - Programmation adéquate d'un usinage sur les machines à commande numérique (MOCN). |
| CD 2.8 | **Métrologie dimensionnelle et géométrique.**<br>**Plasturgie:** | - Impression 3D réussie. |
| CD 2.7 | Principe de: l'injection, l'injection-soufflage, l'extrusion gonflage, l'extrusion soufflage, thermoformage, rotomoulage | - Contrôle adéquat d'une pièce. |

- **Vocabulaire & terminologie officielle (p.252)** : enlèvement de matière ; méthode additive ;
  métrologie ; plasturgie ; contrainte d'antériorité ; positionnement isostatique ; moyen
  d'ablocage ; cotes de fabrication ; document de fabrication ; code ISO ; machines
  conventionnelles ; micromachines ; MOCN ; impression 3D ; injection ; injection-soufflage ;
  extrusion gonflage ; extrusion soufflage ; thermoformage ; rotomoulage.

---

##### Activité — Bateau à pédales (Plasturgie) (p.253–256)

- **Système / support d'étude** : un **pédalo** (bateau à pédales), produit complet en matières
  plastiques, avec sa coque, ses accessoires d'entraînement et son gouvernail.
- **Compétences affichées** : bandeau de tête **CD 3.9 / CD 2.6 / CD 2.8 / CD 2.7** (imprimé en
  pastille bleue sur p.255 ; absent des p.253, p.254 et p.256). En-tête courant des quatre
  pages : « OBTENTION DES PIECES » [sic, sans accent] / « **PLASTURGIE** ».
- **Pictogrammes de compétences transversales (p.255)** : **COMM**, **COOP**.
- **Ressources fournies** : dossier technique = Fig. 1 et Fig. 2 (p.253), planches photo des
  accessoires (p.253), nomenclature 18 repères (p.254), caractéristiques commerciales du pédalo
  (p.254), schéma du principe de rotomoulage en 4 vignettes (p.256), 3 photos d'objets à
  identifier (p.256). QR-codes **Vid** (vidéos) sur p.253, p.255 (×2) et p.256.

###### 1. Mise en situation (p.253)

> Un pédalo, ou bateau à pédales fig1 et 2, est un petit bateau dont le principe est de pédaler
> pour avancer grâce à des roues à aube (pales, hélice). C'est une activité qui se pratique sur
> les lacs, la mer ou certaines rivières, elle est accessible à tous et ne nécessite aucune
> compétence technique particulière.

**Figures (p.253)** — *décrites, non recopiées* :
- **Fig. 1** : photo du pédalo complet en vue 3/4 avant, avec auvent déployé. Repères fléchés
  visibles : **18** (toile/auvent), **6** (coque), **5** (poignée avec écrou), **16** (pale de
  roue, sous la coque), **2** (bielle, tube posé au sol devant le bateau).
- **Fig. 2** : photo du pédalo vu de dessus. Repères fléchés visibles : **6**, **5**, **1**
  (bouchon de drain), **8** (pédale), **10** (pédalier régulier), **14** (guidon et tige),
  **3** (dossier ajustable), **17** (couvercle pour glacière).
- **Accessoires d'entraînement** (4 vignettes photo) : **4** (moyeu, tube + visserie), **7**
  (bagues de roulement, 2 pièces bleues + 2 anneaux), **9** (étoile noire à 5 branches + vis),
  **16** (pale de roue noire).
- **Accessoires du gouvernail** (4 vignettes photo) : **11** (gouvernail, safran noir), **12**
  (axe de gouvernail, tube + bague), **13** (ensemble de coude régulier, pièce coudée noire +
  vis + écrou), **15** (perce-coque blanc).

###### 2. Nomenclature (p.254)

| Rep. | Nbr. | Désignation | Matière | Observation |
| ---: | ---: | --- | --- | --- |
| 1 | 1 | Bouchon de drain | Polyéthylène | |
| 2 | 1 | Bielle | Aluminium | |
| 3 | 2 | Dossier ajustable | Polyester | |
| 4 | 1 | Moyeu | Aluminium | |
| 5 | 1 | Poignée avec écrou | Phénoplaste | |
| 6 | 1 | Coque | Polyéthylène | |
| 7 | 4 | Bague de roulement | Polyoxyde de Méthylène | |
| 8 | 4 | Pédale | Phénoplaste | |
| 9 | 1 | Etoile | Plastique | |
| 10 | 2 | Pédalier régulier | Aluminium marin | |
| 11 | 1 | Gouvernail | Phénoplaste | |
| 12 | 1 | Axe de gouvernail | Acier inox | |
| 13 | 2 | Ensemble de coude régulier | Polyéthylène | |
| 14 | 1 | Guidon et tige | Acier inox | |
| 15 | 2 | Perce-coque | Phénoplaste | |
| 16 | 5 | Pale de roue | Polyéthylène | |
| 17 | 2 | Couvercle pour glacière | Polyéthylène | |
| 18 | 1 | Toile | Polyester | |

###### 3. Caractéristiques (p.254)

> Résistant : Grande résistance aux chocs.
> - **Confortable :** Permet de naviguer en tout confort grâce aux deux dossiers ajustables qui
>   s'adaptent pour les sièges orientés vers l'avant et vers l'arrière.
> - **Rangement :** Ce pédalo comprend quatre porte-verres et un compartiment de
>   réfrigération/stockage intégré équipé de couvercles solides. Il comprend également un auvent
>   pliable pour vous protéger pendant une journée au soleil.
> - **Haute capacité :** Le pédalo peut accueillir jusqu'à 5 personnes et a une capacité maximale
>   de 350 Kg.
> - **Transport facile :** Avec ses poignées de transport à l'avant et à l'arrière, il est facile
>   à transporter jusqu'au bord de l'eau.

###### I. Situation problème (p.255)

> Les techniques de transformation de la matière plastique diffèrent d'une pièce à une autre.
>
> **Qu'elles [sic] techniques peut-on adopter pour l'obtention des différents éléments du pédalo
> et en particulier la coque (6) ?**

###### II. Travail demandé (p.255–256)

Consigne d'entrée : « En se référant à la nomenclature et aux figures 1 et 2 du dossier
technique ».

1. **a.** « Compléter le tableau de tri des pièces. » — tableau à deux colonnes à remplir :
   *Pièces métalliques* / *Pièces non métalliques*, une seule ligne intitulée « Repères de
   pièces ». (Réponses non imprimées.)
2. **b.** « Citer les caractéristiques des deux familles de la matière plastique. » — deux
   amorces à compléter : « Les Thermoplastiques : … » et « Les Thermodurcissables : … ».
3. **c.** « Compléter le tableau ci-dessous en indiquant la matière plastique correspondante à
   chaque pièce du Pédalo. (Mettre une croix dans la case qui convient). » — tableau vide à
   3 colonnes *Pièce* / *Thermoplastique* / *Thermodurcissable*, lignes :
   **Dossier ajustable (3)** ; **Moulure (coque) (6)** [sic — la nomenclature p.254 désigne le
   repère 6 par « Coque »] ; **Bague de roulement (7)** ; **Perce-coque (15)**.
4. **d.** « La matière de la toile (18) du pédalo est le Polyester ; cette matière est-elle
   recyclable ? »
5. **e.** « Parmi les procédés de transformation de la matière plastique, on a la transformation
   par injection et par injection soufflage. Quelle est la différence entre les deux procédés? »
   — deux amorces à compléter : « Le principe de l'Injection : … » et « Le principe de
   l'injection soufflage : … ». Deux QR-codes **Vid** en marge.
6. *(p.256, suite de e.)* « La coque du pédalo est obtenu [sic] par rotomoulage, expliquer
   brièvement ce principe. » — 5 lignes à compléter, QR-code **Vid** en marge.
7. **f.** « Numéroter les étapes du principe de rotomoulage du Pédalo. » — s'appuie sur la figure
   à 4 vignettes ci-dessous.
8. **g.** « Compléter par vrai ou faux » — quatre affirmations, chacune suivie d'une case à
   cocher :
   - « Le rotomoulage a une capacité de produire des pièces d'une très grande complexité
     technique »
   - « Le rotomoulage permet une grande résistance aux pièces fabriquée [sic] »
   - « Le rotomoulage est adapté à la production des pièces en petite et moyenne séries avec un
     coût d'outillage relativement élevé »
   - « En rotomoulage, 90% seulement de la matière sera recyclée »
9. **h.** « Indiquer le type de procédé utilisé pour l'obtention de chaque objet : » — tableau à
   3 colonnes avec une photo par colonne et une ligne de pointillés à remplir :
   **Coque (6)** (photo de coque bleue et blanche) / **Dossier (3)** (photo de dossier bleu) /
   **Couvercle (17)** (photo de deux couvercles bleus nervurés).

**Figure du principe de rotomoulage (p.256)** — *décrite* : bandeau gris de 4 vignettes montrant
un moule en bout de bras oscillant. Légendes imprimées, dans l'ordre de lecture :
« Moule ouvert » + « Support du moule » + « Matière sous forme de poudre » (vignette 1) ;
« Mouvement de balancier » + « La matière fond et adhére [sic] au moule » (vignette 2) ;
« La matière cristallise et durcit » (vignette 3, avec pictogramme de ventilateur) ;
« Pièce réalisée » (vignette 4, moule rouvert et pièce verte extraite).

- **Vocabulaire & terminologie officielle (p.253–256)** : matière plastique ;
  thermoplastique / thermodurcissable ; polyéthylène ; polyester ; phénoplaste ; polyoxyde de
  méthylène ; aluminium marin ; acier inox ; recyclable ; injection ; injection soufflage ;
  rotomoulage ; roue à aube ; pale ; hélice ; coque ; gouvernail ; pédalier ; moyeu ;
  perce-coque ; bague de roulement.

---

##### Projet 1 — Maquette d'un train épicycloïdal (p.257–280)

Dossier de réalisation guidée en **20 étapes numérotées**, suivi d'un volet **fabrication
additive**. En-tête courant : « OBTENTION DES PIECES » / « **PROJET** » à partir de p.258
(⚠️ p.257 porte encore « PLASTURGIE » — voir § Incertitudes). Bandeau de tête **CD 3.9 / CD 2.6 /
CD 2.8 / CD 2.7** sur p.258 à p.280.

- **Système / support d'étude** : maquette de laboratoire d'un **train épicycloïdal** (train
  planétaire) à 3 satellites, entraînée à la main par un volant, montée sur semelle avec deux
  paliers, une couronne, un porte-satellite, un pignon et une roue.
- **Pictogrammes de compétences transversales (p.257)** : **COMM**, **COOP**, **R. PRO**, **CREA**.
- **Ressources fournies (tout le dossier)** : bête à cornes (p.257), diagramme pieuvre (p.258),
  tableau des fonctions de service (p.258), tri croisé + histogramme (p.258–259), cahier des
  charges fonctionnel (p.259), actigramme A-0 (p.259), 3 schémas de trains épicycloïdaux
  (p.260), FAST partiel (p.261), schéma cinématique (p.262), dessin 3D (p.265), perspective
  éclatée (p.266), dessin d'ensemble 4 vues (p.267), nomenclature 37 repères (p.268), 4 dessins
  de définition (p.269–272, p.277), feuille d'avant-projet d'étude de fabrication 2 pages
  (p.273–274), contrat de phase (p.275), tableau de programmation ISO (p.276, p.279), procédure
  d'usinage de la douille (p.277–278), fiche de fabrication additive (p.280). QR-codes **Vid**
  (p.262–263), **PDF** (p.269, p.272) et **ZIP** (p.280).

###### I. Situation problème (p.257)

> **A partir d'un mouvement d'entrée « source » à vitesse constante.**
> - **Transmettre deux puissances motrices de rotation en variant le couple et la vitesse aux
>   besoins du récepteur.**
> - **Permettre la réversibilité de la transmission.**
> - **Bon rendement.**
> - **Encombrement réduit.**
>
> **Comment étudier et concevoir un mécanisme de transmission qui répond à ces conditions ?**

###### II. Travail demandé (p.257)

> Faite [sic] une étude complète et structurée pour répondre à ce besoin tout en respectant les
> étapes de la démarche de projet et en exploitant les équipements et le matériel disponibles au
> laboratoire.

###### Étape 1 — Expression de besoin (p.257)

Diagramme « bête à cornes » du **Mécanisme de transmission** :
- *A qui rend-il service ?* → **Utilisateur**
- *Sur quoi agit-il ?* → **Deux puissances motrices de rotation**
- *Dans quel but ?* → **Transmettre deux puissances motrices de rotation en variant le couple et
  la vitesse aux besoins du récepteur.**

###### Étape 2 — Valider le besoin (p.257)

> **Pourquoi le produit existe-t-il ?**
> L'existence limitée des organes mécaniques qui transmettent deux mouvements de rotation à
> l'entrée en adaptant le couple et la vitesse aux besoins du récepteur.
> **Qu'est ce qui pourrait faire évoluer le besoin ?**
> Une nouvelle technologie.
> **Qu'est ce qui pourrait faire disparaitre ce besoin ?**
> La disparition de l'organe récepteur.
> Une nouvelle technologie à coût modéré.
> **Conclusion :** Le besoin est validé.

###### Étape 3 — Recensement des FS (p.258)

Diagramme pieuvre centré sur **MECANISME DE TRANSMISSION**, avec 8 milieux extérieurs :
**Organe récepteur** (FP1), **Energies mécaniques** (FC1), **Stabilité** (FC2), **Sécurité**
(FC3), **Milieu ambiant** (FC4), **Coût** (FC5), **Esthétique** (FC6), **Utilisateur** (FC7).
FP1 relie *Organe récepteur* et *Utilisateur*.

###### Étape 4 — Formulation des fonctions de service (p.258)

| F. S | Expression des fonctions de service |
| --- | --- |
| FP1 | Permettre à l'utilisateur la transmission de deux puissances mécaniques de rotation en variant le couple et la vitesse aux besoins du récepteur. |
| FC1 | Entrainer manuellement la maquette. |
| FC2 | Être stable en fonctionnement. |
| FC3 | Etre ergonomique et respecter les normes de sécurité. |
| FC4 | S'adapter à l'environnement. |
| FC5 | Avoir un coût modéré. |
| FC6 | Avoir une forme esthétiquement acceptable. |
| FC7 | S'adapter à la source de mouvement. |

###### Étape 5 — Valorisation et hiérarchisation des fonctions de service (p.258)

Tri croisé (chaque cellule = fonction gagnante / note de supériorité) :

| | FC1 | FC2 | FC3 | FC4 | FC5 | FC6 | FC7 | Points | % |
| --- | --- | --- | --- | --- | --- | --- | --- | ---: | ---: |
| **FP1** | FP1/2 | FP1/2 | FP1/2 | FP1/2 | FP1/3 | FP1/3 | FP1/2 | 16 | 32 |
| **FC1** | | FC1/2 | FC1/2 | FC1/2 | FC1/3 | FC1/2 | FC1/2 | 13 | 26 |
| **FC2** | | | FC2/1 | FC2/2 | FC2/3 | FC2/2 | FC2/1 | 9 | 18 |
| **FC3** | | | | FC3/0 | FC3/2 | FC3/1 | FC3/2 | 5 | 10 |
| **FC4** | | | | | FC4/1 | FC4/1 | FC4/1 | 3 | 6 |
| **FC5** | | | | | | FC6/1 | FC5/1 | 1 | 2 |
| **FC6** | | | | | | | FC7/2 | 1 | 2 |
| **FC7** | | | | | | | | 2 | 4 |
| | | | | | | | **Total** | **50** | **100%** |

Barème encadré (verbatim) :

> | 0 | Pas de supériorité |
> | 1 | Légèrement supérieure |
> | 2 | Moyennement supérieure |
> | 3 | Nettement supérieure |

###### Étape 6 — Histogramme des souhaits (p.259)

Diagramme en barres, ordonnée « Souhait en % » graduée 15 et 30, abscisse « Fonctions » ; barres
dans l'ordre **FP1, FC1, FC2, FC3, FC4, FC5, FC6, FC7**, décroissantes et conformes aux
pourcentages du tri croisé (32, 26, 18, 10, 6, 2, 2, 4).

###### Étape 7 — Cahier des charges fonctionnel (p.259)

| F. S | Expression | Critères d'appréciation | Niveaux | Flexibilités |
| --- | --- | --- | --- | --- |
| FP1 | Permettre à l'utilisateur la transmission de deux puissances mécaniques de rotation en variant le couple et la vitesse aux besoins du récepteur. | Puissance d'entrée<br>Rapports de vitesses r<br>Rendement | P = 10 W<br>r<sub>i</sub> de 0,25 à 4<br>η ≈ 0,9 | ± 1 W<br><br>± 0,05 |
| FC1 | Entrainer manuellement la maquette. | Couple<br>Vitesse | C ≈ 1 N.m<br>90 trs/min | ± 0,2 N.m<br>± 5 trs/min |
| FC2 | Être stable en fonctionnement. | Stabilité<br>Support<br>Encombrement<br>Masse. | L x H x l = 280x220x180<br>Masse = 2 Kg | ± 1 mm<br>± 50 g |
| FC3 | Etre ergonomique et respecter les normes de sécurité. | Sécurité<br>Norme en vigueur | | |
| FC4 | S'adapter à l'environnement. | Matériaux durables et sanitaire | | |
| FC5 | Avoir un coût modéré. | Coût | | |
| FC6 | Avoir une forme esthétiquement acceptable. | Forme<br>Couleur | Choix en fonction de la sensibilité de l'utilisateur | |
| FC7 | S'adapter à la source de mouvement. | Manœuvre manuelle<br>Vitesse de rotation | N<sub>maxi</sub> = 90 trs/min | |

###### Étape 8 — Modélisation (p.259)

Actigramme **A-0** : fonction centrale « Transmettre deux puissances mécaniques de rotation en
variant le couple et la vitesse aux besoins du récepteur » ; entrée matière « Deux puissances
mécaniques » ; sorties « Couple et vitesse au besoin du récepteur » et « Bruit » ; données de
contrôle « Réglage », « Contrôle », « Utilisateur » ; support « Mécanisme de transmission ».

###### Étape 9 — Approche fonctionnelle (p.260)

> Un train épicycloïdal (ou train planétaire) est un train d'engrenages dont au moins une roue
> dentée (appelée satellite) est en mouvement épicycloïdal par rapport au carter fixe.

Trois cas, chacun avec un texte, un actigramme simplifié et un schéma cinématique (éléments
repérés 1, 2, 3, 4 et « Bâti (0) ») :

- **Cas 1 : Transmettre et adapter** — *« On peut bloquer un élément et conserver une entrée, une
  sortie. On assure ainsi les mêmes fonctions qu'un réducteur classique mais avec des
  performances élevées (réduction d'encombrement). »*
  Actigramme : P1 → « Transmettre et adapter » → P3. Effets listés : *Adapter la puissance ;
  Augmenter le couple ; Réduire la vitesse.* Schéma : entrée **E₁**, sortie **S₃**.
- **Cas 2 : Transmettre et répartir** — *« On peut également transmettre et répartir la puissance
  d'un même moteur à 2 récepteurs différents (1E/2S). (Transmission classique ou intégrale de
  véhicule). »* Actigramme : P1 → « Transmettre et répartir » → P3 et P4. Effets : *Répartir la
  puissance ; Répartir le couple ; Différencier les vitesses.* Schéma : **E₁** en entrée, **S₃**
  et **S₄** en sorties.
- **Cas 3 : Transmettre et combiner** — *« On peut également gérer et optimiser 2 puissances
  motrices tout en variant la vitesse du récepteur (véhicule hybride). »* Actigramme : P1 et P3 →
  « Transmettre et combiner » → P4. Effets : *Combiner 2 puissances motrices ; Augmenter le
  couple ; Varier la vitesse.* Schéma : **E₁** et **E₃** en entrées, **S₄** en sortie.

###### Étape 10 — Recherche des solutions associées aux fonctions techniques (FAST) (p.261)

> **Le diagramme FAST partiel de la fonction FT1**
> Les solutions constructives associées aux fonctions techniques qui contribuent à la
> satisfaction de la fonction technique FT1 : « Transmettre manuellement un mouvement de rotation
> de l'arbre planétaire au satellite».

| Fonction | Énoncé | Solutions associées aux fonctions |
| --- | --- | --- |
| **FT1** | Transmettre manuellement un mouvement de rotation de l'arbre planétaire au satellite. | |
| **FT11** | Entrainer manuellement l'arbre d'entrée en rotation. | Manivelle / **Volant** *(retenue)* |
| **FT12** | Transmettre la vitesse de l'arbre planétaire au satellite. | |
| **FT121** | Lier l'arbre d'entrée à l'élément d'entraînement | **Liaison rigide démontable** *(retenue)* / Liaison rigide indémontable |
| **FT122** | Guider l'arbre d'entrée en rotation | Palier direct / Roulement / **Coussinet** *(retenue)* |
| **FT123** | Lier le planétaire à l'arbre d'entrée | **Liaison rigide démontable** *(retenue)* / Liaison rigide indémontable |
| **FT124** | Adapter le mouvement des satellites | **Engrenages : planétaire - satellites - couronne** *(retenue)* |

Légende imprimée : case jaune « : Solution retenue ».

> **Justification du choix des solutions constructives**
> On prend le cas d'un train épicycloïdal simple à trois satellites : les composants sont moins
> sollicités, dimensionnés en conséquence, donc moins volumineux et moins lourd. Le
> porte-satellite en particulier est parfois monté "flottant" et donc auto-centré par les
> satellites.
>
> **FT1** : le choix du volant est pris pour des raisons économique, ergonomique et de fabrication
> selon les équipements disponibles au laboratoire de GM.
> **FT121 et FT123** : le choix d'une liaison rigide est pris pour avoir une transmission de
> mouvement de rotation ; et démontable pour l'entretien et la maintenance.
> **FT122** : le guidage de l'arbre d'entrée en rotation par coussinet, résulte des efforts
> résistants et faible vitesse à transmettre.

###### Étape 11 — Schéma cinématique (p.262)

Schéma cinématique plan du train, repères **1, 2, 3, 4**, liaison au **Bâti (0)** (deux
hachurages de bâti), et un bloc encadré « **Roue** » relié en bas de chaîne par un dernier
engrenage. Tracé en 4 couleurs (rouge = arbre d'entrée, magenta = planétaire, vert = satellite /
sortie, bleu = couronne / porte-satellite).

###### Étape 12 — Étude cinématique (p.262–263)

**Données de l'énoncé** :
- Vitesse d'entrée **N<sub>e</sub> = 90 trs/min**, « c'est la vitesse du volant à entrainer ».
- **N<sub>s</sub>** = vitesse de rotation de sortie ; rapport de transmission **r = N<sub>s</sub>/N<sub>e</sub>**,
  « varie selon la configuration du train épicycloïdal ».
- Dentures : **Z₂₅ = Z₂₆ = 18 dents**, **Z₃₁ᵢₙₜ = 54 dents**, **Z₃₁ₑₓₜ = 72 dents** et
  **Z₃₃ = 24 dents**.

**Rapports de transmission possibles du train épicycloïdal** — 3 cas × 2 possibilités, chacun
résolu par la formule de Willis (QR-codes **Vid** en marge de chaque possibilité) :

| Cas | Possibilité | Formule de Willis imprimée | Résultat |
| --- | --- | --- | --- |
| **1er cas : couronne (31) bloquée** | 1ère : planétaire (26) menant ; porte satellite (11) mené | r₁ = N₁₁/N₂₆ = Z₂₆/(Z₃₁ᵢₙₜ + Z₂₆) = 18/(54 + 18) = 1/4 = 0.25 | N<sub>s</sub> = r₁·N<sub>e</sub> = 0,25 · 90 = **22,5 tr/min** ; réducteur non-inverseur. |
| | 2ème : porte satellite (11) menant ; planétaire (26) mené | r₁' = N₂₆/N₁₁ = (Z₃₁ᵢₙₜ + Z₂₆)/Z₂₆ = (54 + 18)/18 = 4 | N<sub>s</sub> = r₁'·N<sub>e</sub> = 4 · 90 = **360 tr/min** ; Multiplicateur non-inverseur |
| **2ème cas : planétaire (26) bloqué** | 1ère : Couronne (31) menant ; porte satellite (11) mené | r₂ = N₁₁/N₃₁ = Z₃₁ᵢₙₜ/(Z₃₁ᵢₙₜ + Z₂₆) = 54/(54 + 18) = 3/4 = 0.75 | N<sub>s</sub> = r₂·N<sub>e</sub> = 0,75 · 90 = **67,5 tr/min** ; réducteur non-inverseur |
| | 2ème : porte satellite (11) menant ; Couronne (31) menée | r₂' = N₃₁/N₁₁ = (Z₃₁ᵢₙₜ + Z₂₆)/Z₃₁ᵢₙₜ = (54 + 18)/54 = 4/3 = 1.33 | N<sub>s</sub> = r₂'·N<sub>e</sub> = 1,33 · 90 = **120 tr/min** ; Multiplicateur non-inverseur |
| **3ème cas : porte satellite (11) bloqué** *(p.263)* | 1ère : planétaire (26) menant ; Couronne (31) menée | r₃ = N₃₁/N₂₆ = −Z₂₆/Z₃₁ᵢₙₜ = −18/54 = −1/3 = − 0.33 | N<sub>s</sub> = r₃·N<sub>e</sub> = −0,33 · 90 = **−30 tr/min** ; réducteur inverseur |
| | 2ème : Couronne (31) menant ; planétaire (26) mené | r₃' = N₂₆/N₃₁ = −Z₃₁ᵢₙₜ/Z₂₆ = −54/18 = − 3 | N<sub>s</sub> = r₃'·N<sub>e</sub> = −3 · 90 = **−270 trs/min** ; Multiplicateur inverseur. |

###### Étape 13 — Statique (p.263)

> Couple appliqué par le volant (28)
> C₂₈ = F₂₈/₂₇ . R₂₈ = 1080 N.mm ; F₂₈/₂₇ = 30 N
> P₂₈ = C₂₈ . π . N<sub>e</sub> / 30 = 10.17 W
> Rendement η = 0.98

###### Étape 14 — RDM (p.263–264)

**a) Calcul de résistance des dentures (p.263)**

> **Calcul de résistance des dentures :**
> Pendant l'engrènement, les efforts de l'action inter dentaire sont exercés en M par le satellite
> (25) sur le planétaire (26).
>
> T : Effort tangentiel utile à la transmission
> R : Effort radial transmis aux paliers
>
> **Hypothèses :**
> - La denture de planétaire (26) est assimilée à une poutre encastrée, de section rectangulaire
>   pleine de section S = (k.m) . (π.m/2) sollicitée à la flexion ;
> - L'effort exercé en bout de dent (début d'engrènement) ;
> - Une seule dent en prise ;
> - Le planétaire (26) est en PLA de résistance pratique à l'extension R<sub>pe</sub> = 15 MPa.

Figures associées : profil de deux dents en prise (satellite **25** sur planétaire **26**) avec
la force **F₂₅/₂₆** décomposée en **T** (tangentiel) et **R** (radial), angle de pression **20°**
repéré ; puis modélisation en poutre encastrée en E, effort **T** appliqué à **2,25·m** de
l'encastrement, largeur de dent **k.m** et « Pas/2 » cotés.

Résultat imprimé :

> Le calcul nous donne : m<sub>mini</sub> ≥ 2,34 . √(T / (k . R<sub>pe</sub>)) en prenant K = 6 et T = 60 N ;
> on obtient : m<sub>mini</sub> ≥ 2,34 . √(60 / (6 . 15)) ; m<sub>mini</sub> ≥ 1,91 mm ; **choix m = 2 mm**

**b) Dimensionnement de l'arbre de planétaire (27) (p.264)**

> **Hypothèses :**
> - Toutes les pièces sont rigides et indéformables et toutes les liaisons sont parfaites.
> - Le poids est négligeable.
> - L'arbre est en PVC de résistance pratique à l'extension Rpe = 27,5 MPa.

Déroulé du calcul, verbatim des lignes imprimées :

> Vérification de la résistance de l'arbre du planétaire (27) à la flexion+torsion
> M<sub>t</sub> = C₂₈ = R₂₆ . T = 1080 N.mm avec : R₂₆ = m.Z₂₆/2 = 18 mm ; alors T = 60 N.
> - Les actions inconnues : F<sub>A</sub> = 470 N ; F<sub>B</sub> = 530 N
> - Le moment de flexion : Mf = 2400 N.mm
> - Le moment idéal : Mf<sub>idéal</sub> = √(Mf² + Mt²) = √((2400)² + (1080)²) = 2631,80 N.mm
> - Le diamètre minimal de l'arbre de planétaire (27) qui résiste à la flexion+torsion :
>   d₂₇ₘᵢₙᵢ ≥ ∛(32 . Mf<sub>idéal</sub> / (π . R<sub>pe</sub>)) ;
>   d₂₇ₘᵢₙᵢ ≥ ∛(32 . 2631,80 / (π . 27,5)) ; d₂₇ₘᵢₙᵢ ≥ 9,91 mm ; **choix d = 10 mm**

Schéma de la poutre (p.264) : axe x horizontal, points **O**, **A**, **B**, **C** ; force
**F₂₈/₂₇** appliquée en O (verticale vers le haut) ; appui A avec **F<sub>A</sub>** dirigée vers le
bas ; appui B avec **F<sub>B</sub>** dirigée vers le haut ; effort **T** vers le bas en C.
Cotes portées sur l'axe : **22,5** (O→A), **15** (A→B), **40** (B→C).

###### Étape 15 — Cotation fonctionnelle (p.264–265)

> Le bon fonctionnement de la maquette train épicycloïdal impose des conditions fonctionnelles
> telles que :

Deux extraits de dessin d'ensemble en coupe portent les chaînes de cotes :
- **Chaîne Ja** (pièces repérées 35, 33, 12, 5, 4, 32, 34) : **a₃₂ = Ja + a₃₅ + a₅ + a₄ + a₅' + a₃₄**
- **Chaîne Jb** (pièces repérées 17, 21, 22, 23) : **b₂₃ = Jb + b₁₇ + b₂₁ + b₂₂**
- **Chaîne Jc** : **c₂₂ = Jc + c₂₃**
- Note imprimée : *« **NB.** Pour le traçage de Jb, on suppose que (22) est en contact bilatéral
  avec (21) et (23) »*

Définitions des jeux (p.265) :

> Ja : Jeu fonctionnel axial pour assurer le guidage en rotation de l'arbre porte roue (32) par
> rapport au palier porte roue (4).
> Jb : Dépassement de taraudage sur le volant (17) assurant le serrage de la poignée (22).
> Jc : La tête cylindrique de la vis (23) est logée dans le lamage pour assurer la condition de
> sécurité.

###### Étape 16 — Dessin en 3D (p.265)

Vue 3D rendue en couleurs de la maquette assemblée : semelle grise en tôle pliée sur quatre
appuis, deux flasques circulaires (rouge à gauche portant le volant planétaire, verte à droite),
grande couronne dentée bleue à denture intérieure et extérieure, trois satellites rouges et un
satellite vert central, deux poignées noires cylindriques, une roue grise crantée en bas.

###### Étape 17 — Dessin en perspective éclatée (p.266)

Éclaté complet de la maquette dans un cadre, **repères 1 à 37** tous fléchés (repères visibles :
1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26,
27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37). Aucune cote.

###### Étape 18 — Dessin d'ensemble (p.267)

Dessin d'ensemble normalisé, cartouche : **Echelle : 2:5**, titre **« Maquette train
epicycloïdal »** [sic, sans accent], symbole de projection européenne.
Vues et coupes : **A-A** (coupe principale, repères fléchés 23, 22, 21, 16, 9, 10, 13, 24, 31,
25, 14, 26, 29, 15, 19, 3, 12, 17, 2, 20, 27, 18, 28, 37, 11, 6, 8, 30) ; **B-B** (repères 36,
33, 4, 35, 5, 32, 34 avec **Détail D — Echelle : 1:1**) ; **C-C** (vue de face, repères 1 et 7).
Traits de coupe A-A, B-B, C-C et détail D repérés sur les vues.

###### Étape 19 — Nomenclature (p.268)

| Rep. | Nbr. | Désignation | Matière | Observation |
| ---: | ---: | --- | --- | --- |
| 1 | 1 | Semelle | PVC | |
| 2 | 1 | Palier droit | PLA | |
| 3 | 4 | Coussinet à collerette | CuSn8P | Ø arbre 10 mm |
| 4 | 1 | Palier porte roue | PLA | |
| 5 | 2 | Coussinet à collerette | CuSn8P | Ø arbre 8 mm |
| 6 | 1 | Palier gauche | PLA | |
| 7 | 6 | Vis à tête cylindrique à six pans creux, M4-20 | | ISO 4762 |
| 8 | 6 | Rondelle plate M4 | | ISO 7092 |
| 9 | 1 | Disque volant satellite | PLA | |
| 10 | 3 | Arbre porte satellite | PVC | |
| 11 | 1 | Porte satellite | PLA | |
| 12 | 16 | Vis à tête fraisée à six pans creux, M4-16 | | ISO 10642 |
| 13 | 3 | Anneau élastique 10x1 | | |
| 14 | 3 | Rondelle plastique | PA 6 | |
| 15 | 1 | Arbre porte disque | PVC | |
| 16 | 2 | Clavette parallèle type C | | |
| 17 | 1 | Volant satellite | PLA | |
| 18 | 2 | Rondelle plate M8 | | ISO 4089 |
| 19 | 2 | Ecrou borgne M8 | | |
| 20 | 2 | Vis sans tête à six pans creux, M4-6 | | ISO 4026 |
| 21 | 2 | Ecrou hexagonal M8 | | ISO 7719 |
| 22 | 2 | Poignée | PA6 | |
| 23 | 2 | Vis à tête cylindrique fendue, M8-14-38 | | ISO 1580 |
| 24 | 5 | Coussinet | CuSn8P | |
| 25 | 3 | Satellite | PLA | m=2 ; Z=18 |
| 26 | 1 | Planétaire | PLA | m=2 ; Z=18 |
| 27 | 1 | Arbre planétaire | PVC | |
| 28 | 1 | Volant planétaire | PLA | |
| 29 | 1 | Porte planétaire | PLA | |
| 30 | 3 | Douille taraudé [sic] | PVC | |
| 31 | 1 | Couronne | PLA | m=2 ; Zint=54 ; Zext=72 |
| 32 | 1 | Arbre porte roue | PVC | |
| 33 | 1 | Pignon | PLA | m=2 ; Z= 24 |
| 34 | 1 | Anneau élastique, 8x0,7 | | |
| 35 | 1 | Rondelle plastique 8-14 | PA 6 | |
| 36 | 1 | Roue | PLA | |
| 37 | 1 | Goupille d'arrêt | C 30 | |

###### Étape 20 — Lecture et rédaction d'un document de fabrication (p.269–279)

**a) Dessin de définition de la semelle (1) (p.269)** — cartouche : Rp. 1, Nb. 1, *Semelle*,
matière **PVC**, **Echelle : 1:2**, « Maquette train epicycloïdal ». Vue de face (contour
octogonal à angles coupés) + coupe **C-C**. QR-code **PDF** en marge.
Cotes lisibles : épaisseur **10 (+0,1 / 0)** ; **66±0,1** ; **152,5±0,1** ; **214±0,1** ;
**250±0,2** ; **12±0,1** ; **15±0,2** ; **20,5±0,1** ; **30±0,1** ; **72±0,1** ; **84,5±0,1** ;
**160±0,2** ; chanfrein **30x45°** ; perçages **4xØ8** et **6xM4**.
Indications : **Ra 3,2** (état de surface général) ; **Tolérances générales ISO 2768 - mk**.

**b) Dessin de définition du porte satellite (11) (p.270)** — cartouche : Rp. 11, Nb. 1,
*Porte satellite*, matière **PLA**, **Echelle : 1:1**.
Vue de face (pièce à 3 bras à 120°) + coupe **A-A**.
Cotes lisibles : **R8** ; **R36** ; **R45** ; **Ø10H7** (×3, aux extrémités des bras) ;
**Ø16H7** (alésage central) ; **Ø4,5** ; **2,5x45°** ; **6 (+0,1 / 0)** ; **13±0,3**.
Tolérances explicitées : **Ø 16H7 = Ø 16 (+0,018 / 0)** ; **Ø 10H7 = Ø 10 (+0,015 / 0)**.
**Ra 3,2** ; **Tolérances générales ISO 2768 - mk**.

**c) Dessin de définition de l'arbre planétaire (27) (p.271)** — cartouche : Rp. 27, Nb. 1,
*Arbre planétaire*, matière **PVC**, **Echelle : 1:1**.
Vue de face en arbre étagé + coupe **A-A** + vue de gauche.
Cotes lisibles : **Ø8g6** ; **Ø9g6** ; **Ø10f7** ; **3N9** ; **M8** ; **3 (+0,1 / 0)** ;
**8 (+0,5 / 0)** ; **39 (+0,2 / 0)** ; **43±0,2** ; **7 (+0,1 / 0)** ; **6 (+0,1 / 0)** ;
**1±0,1** ; **2,5 (+0,1 / 0)** ; **0,25 (+0,1 / 0)** ; **0,5 (+0,1 / 0)** (×2) ;
**8 (+0,1 / 0)** ; **12±0,1** ; **69±0,05** ; **78±0,1**.
Spécifications géométriques cotées par rapport au référentiel **A** : symétrie **0,04 | A**
(×2) ; perpendicularité **⊥ 0,05 | A** ; coaxialité **Ø0,02 | A**.
Tolérances explicitées : **Ø 10f7 = Ø 10 (−0,013 / −0,028)** ; **Ø 9g6 = Ø 9 (−0,005 / −0,014)** ;
**Ø 8g6 = Ø 8 (−0,005 / −0,014)** ; **3N9 = 3 (−0,004 / −0,029)**.
**Ra 3,2** ; **Tolérances générales ISO 2768 - mk**.

**d) Dessin de définition de la couronne (31) (p.272)** — cartouche : Rp. 31, Nb. 1, *Couronne*,
matière **PLA**, **Echelle : 1:2**. QR-code **PDF** en marge.
Vue de face (couronne à denture intérieure et extérieure, 3 trous à 120°) + coupe **A-A**.
Cotes lisibles : **Ø 108** ; **Ø 144** ; **R 63** ; **Ø 10H7** (×3) ; **Ø 4,5** ;
**2,5x45°** ; **5 (+0,1 / 0)** ; **12±0,3**.
Tolérance explicitée : **Ø 10H7 = Ø 10 (+0,015 / 0)**.
Indications : **Chanfreins: 0,5x45° sauf indication** ; **Ra 3,2** ;
**Tolérances générales ISO 2768 - mk**.

**e) Feuille d'avant-projet d'étude de fabrication — arbre planétaire (27) (p.273–274)**

Consigne (p.273) : *« Lire et compléter les documents de fabrication, puis se référer de ces
documents, pour la réalisation des pièces demandées. »*

En-tête commun aux deux pages : **Feuille d'avant-projet d'étude de fabrication** —
Ensemble : Maquette train épicycloïdal · Élément : Arbre planétaire (27) · Matière : PVC ·
Nombre : Unitaire · Brut : Scié · **Bureau des méthodes** · pages **1/2** puis **2/2**.
Colonnes : *N° de phase* / *Désignation des phase-sous phase et opérations* /
*Machines-outils. Outils* / *Croquis de phase*.

| N° phase | Désignation des phase-sous phase et opérations | Machines-outils. Outils |
| ---: | --- | --- |
| **10** | Contrôle du brut | PC au 1/50 — croquis : **Ø12 ; L = 80** |
| **20** | **TOURNAGE**<br>Le référentiel est défini par : - Centrage long (1,2,3,4) - Appui ponctuel (5) - Serrage<br>a. Dresser (1) en finition directe Cm1= 79<sup>±0,5</sup><br>b. Charioter et dresser simultanément (2) et (3) en ébauche<br>c. Charioter et dresser simultanément (2) et (3) en demi-finition<br>d. Charioter et dresser simultanément (2) et (3) en finition en 2Cm2= Ø 10f7, Cm3= 40<sup>±0,5</sup><br>e. Charioter et dresser simultanément (4) et (5) en ébauche<br>f. Charioter et dresser simultanément (2) et (3) en demi-finition<br>g. Charioter et dresser simultanément (2) et (3) en finition 2Cm4= Ø 9g6 et Cm5= 71<sup>±0,1</sup><br>h. Chanfreiner (6):0,25 à 45°<br>i. Chanfreiner (7):0,25 à 45°<br>j. Centrer (8)<br>k. Percer (8) Co8 = 3,3<sup>±0,1</sup> | TP<br>Outil à charioter coudé en A.R.S<br>Outil à charioter couteau en A.R.S<br>Foret à center<br>Foret Ø3,3<br>CMD Ø10f7<br>CMD Ø9g6<br>Plaquette rugotest<br>PC au 1/50 |
| **30** | **TARAUDAGE MANUEL**<br>Le référentiel est défini par : - Centrage long (1,2,3,4) - Appui ponctuel (5) - Serrage<br>**Sécurité** *(en rouge)* - Ne pas mettre le tour sous tension<br>a. Tarauder (9) Co9=M4 | Tourne à gauche<br>Taraud ébauche M4<br>Taraud demi-finition M4<br>Taraud finition M4<br>Bague filetée M4 |
| **40** *(p.274)* | **TOURNAGE**<br>Le référentiel est défini par : (trois lignes de pointillés **à compléter par l'élève**)<br>a. Dresser (10) en finition directe Cm10 = 78<sup>±0,2</sup><br>b. Charioter (2) en ébauche<br>c. Charioter (2) en demi-finition<br>d. Charioter (2) en finition<br>e. Charioter et dresser simultanément (11) et (12) en ébauche<br>f. Charioter et dresser simultanément (11) et (12) en demi-finition<br>g. Charioter et dresser (11) et (12) en 2Cm10=Ø8g6 et Cm12= ?<br>h. Réaliser la gorge en 2Cm13=6.5<sup>±0,1</sup> et Cm13=69<sup>±0,05</sup><br>i. Chanfreiner (14) en : 0,5 à **45°**<br>j. Chanfreiner (15) en : 0,25 à 45°<br>**+ encadré « Recherche de Cm12: »** — 6 lignes de pointillés à compléter, le croquis de phase portant un « Graphe de transfert » repéré A | TP<br>Outil à charioter coudé en A.R.S<br>Outil à charioter couteau en A.R.S<br>Outil gorge A.R.S<br>CMD Ø10f7<br>CMD Ø8g6<br>PC au 1/50<br>Plaquette rugotest |
| **50** *(p.274)* | **FILETAGE MANUEL**<br>Le référentiel est défini par : - Centrage long (1,2,3,4) - Appui ponctuel (5) - Serrage<br>Sécurité - Ne pas mettre le tour sous tension<br>a. Fileter (2) en finition Co16=M8 | Porte – filières<br>Filière M8<br>Jauge de filetage |
| **60** *(p.274)* | **FRAISAGE**<br>Le référentiel est défini par : - Appui linéaire (1,2) - Appui linéaire (3,4) - Appui ponctuel (5) - Serrage<br>a. Rainurage de la pièce | MICRO-FRAISEUSE<br>Fraise à deux lèvres Ø3<br>Jauge de profondeur au 1/50 |

**f) Contrat de phase (p.275)** — **CONTRAT DE PHASE** · Ensemble : Maquette train épicycloïdal ·
Élément : Arbre planétaire 27 · **Phase N° 30** · Matière : PVC · Nombre : Unitaire ·
Bureau des méthodes · **1/1** · **Désignation : Tournage** · **Machine-outil : Tour parallèle**.
*(⚠️ la phase 30 de la FAPF p.273 est un taraudage manuel — voir § Incertitudes.)*
Croquis de phase : arbre étagé, symboles de mise en position 1, 2, 3, 4, 5 ; cotes machines
repérées **Cm10, Cm12, Cm13, 2Cm2, 2Cm11, 2Cm13, Co14** ; surfaces repérées 2, 10, 11, 12, 13,
14, 15.

Tableau des conditions de coupe (colonnes : *Désignation des opérations* / *Éléments de coupe*
[Vc (m/mn) · N (tr/mn) · f (mm/dent) · a (mm) · Vf (mm/min)] / *Outillage* [Fabrication ·
Vérification]) :

| Désignation des opérations | Vc (m/mn) | N (tr/mn) | a (mm) |
| --- | ---: | ---: | ---: |
| Dresser (10) en finition directe Cm10 = 78<sup>±0,2</sup> | 24 | 800 | 0.1 |
| Charioter (2) | | 800 | |
| Charioter et dresser simultanément (11) et (12) en ébauche | | | 0.1 |
| Charioter et dresser simultanément (11) et (12) en demi-finition | | 800 | |
| Charioter et dresser simultanément (11) et (12) en 2Cm11=Ø8g6 et Cm12=57<sup>±0,05</sup> | | | 0.1 |
| Réaliser la gorge en Cm13=69<sup>±0,1</sup> et 2Cm13=Ø6,5<sup>±0,1</sup> | | 800 | 0.2 |
| Chanfreiner (14) en : 0,5 à 45° | | 400 | |
| Chanfreiner (15) en : 0,25 à 45° | | | |

Outillage — *Fabrication* : « Outil à charioter coudé en A.R.S · Outil à charioter couteau en
A.R.S · Outil gorge en A.R.S » ; *Vérification* : « CMD Ø10f7 · CMD Ø8g6 · Plaquette rugotest ·
PC au 1/50 ». Les colonnes f (mm/dent) et Vf (mm/min) sont laissées vides.

**g) Préparation de la micro-fraiseuse — phase 60 de l'arbre planétaire (27) (p.276)**

Titre imprimé : « Dessin de définition de l'arbre planétaire (27) » *(reprise du titre de la
p.271 ; le contenu porte en réalité sur la programmation de la phase 60)*.

> On demande de préparer la machine micro-fraiseuse pour l'exécution de la phase 60 de l'arbre
> planétaire (27).
> a. Repérer les points qui définissent la trajectoire de l'outil et déterminer leurs coordonnées
> par rapport à l'origine pièce (OP) choisie.

- Tableau **Point / X / Y / Z** pour les points **1 à 8** — toutes les cases vides.
- Croquis coté de la pièce dans les plans (z,x) et (y,x) : cotes **7** (×3), **6**, **2,5**,
  **57** ; **OP** repérée en rouge sur l'extrémité gauche ; points 1 à 8 numérotés.
- **b.** « Donner les paramètres nécessaires à l'usinage de la pièce et compléter le programme en
  gcode » — trois amorces vides : **Vc = …** ; **N = …** ; **F= …**
- Tableau *Programme* / *Interprétation* à trous (les cases vides sont notées « … ») :

| Programme | Interprétation |
| --- | --- |
| % Phase 60 (Rainurage) | % : début de programme : phase 60 |
| N10 … M03 | M03 : rotation de la broche dans le sens horaire |
| N20 G95 T2 D2 M6 | G95 : avance exprimée en mm/tr |
| N30 … | G0 : avance rapide ; X=0 ; Y=0 ; Z=15 |
| N40 G1 F.1 Z-2 | G1 : interpolation linéaire ; Avance en mm/tr : … |
| N50 … | G1 : interpolation linéaire ; X= 6 ; Y=0 ; Z =-2 |
| N60 … | G0 : avance rapide ; Avance en mm/tr : … |
| N70 … | G0 : avance rapide ; X=53.5 ; Y=0 ; Z=15 |
| N80 … | G1 : interpolation linéaire ; Avance en mm/tr : … |
| N90 … | G1 : interpolation linéaire ; X= 60.5 ; Y=0 ; Z =-1.5 |
| N100 … | G0 : avance rapide ; Avance en mm/tr : … |
| N110 … | G0 : avance rapide ; X=60.5 ; Y=0 ; Z=15 |
| N120 … | M02 : fin du programme. |

Puis les consignes d'atelier :
> c. Ouvrir le logiciel Mach 3 (choisir le profil PX1).
> d. Ecrire le programme.
> e. Simuler le programme avant l'usinage.
> f. Appeler votre enseignant.
> g. Usiner la pièce.

**h) Dessin de définition et usinage de la douille taraudée (30) (p.277–279)**

> **Dessin de définition de la douille taraudée (30)**
> On veut préparer le micro-tour pour réaliser l'usinage de la douille taraudée (30).
> On donne le dessin de définition et la procédure d'usinage et le programme de la phase 20 de la
> pièce.

*Dessin de définition (p.277)* : coupe **A-A** + vue de gauche ; cotes **28** (longueur),
**Ø10**, **M4** ; indications imprimées : « Chanfreins: 0,5x45° » ; « Tolérances générales :
±0,1 » ; « Etat de surface général : Ra 3,2 » ; « Matière : PVC » ; **Echelle : 2:1**.

*Procédure d'usinage de la douille (p.277–278)* — colonnes *N° phase* / *Schéma* / *Machine* /
*Opération* / *Condition de coupe* :

| N° phase | Machine | Opération | Condition de coupe |
| ---: | --- | --- | --- |
| 10 | Scie mécanique | Ø12 ; L=30 — PC au 1/50 | |
| 20 | Micro-tour | Exécution de la phase 20 — Outil couteau | Vc=60 m/mn · N=1500 tr/mn · f=0.04 mm/tr |
| 30 | Micro-tour | Exécution de la phase 30 — Outil couteau | Vc=60 m/mn · N=1500 tr/mn · f=0.04 mm/tr |
| 40 *(p.278)* | Micro-tour | Exécution de la phase 40 — Mandrin de perçage · Foret à center · Foret Ø3,3 · Centrer et Percer Co1 = 3,3<sup>±0,1</sup> | Vc=60 m/mn · N=1500 tr/mn |
| 50 *(p.278)* | **Sécurité — Ne pas mettre le micro-tour sous tension** *(en rouge, à la place du nom de machine)* | Exécution de la phase 40 [sic] — Tourne à gauche · Taraud ébauche M4 · Taraud demi-finition M4 · Taraud finition M4 · Bague filetée M4 · Taraudage manuelle Co2=M4 | |

*Questions (p.278–279)* :
- **a.** « Repérer les points qui définissent la trajectoire de l'outil et déterminer leurs
  coordonnées par rapport à l'origine pièce (OP) choisie de la phase 30. »
  Croquis en repère (X, Z) avec **OP** en rouge et les points **1 à 7** placés.
  Tableau à compléter (valeurs déjà imprimées en gras ci-dessous, le reste en pointillés) :

  | Point | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
  | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
  | X | **8** | … | … | … | … | **8** | … |
  | Z | **-1** | … | … | … | … | … | **20** |

- **b.** (p.279) « On tenant [sic] compte des paramètres nécessaires à l'usinage de la pièce,
  écrire le programme en gcode de la phase 30. » — deux croquis de trajectoire côte à côte :
  celui de la phase 20 (points **A, B, C, D, E, F, G** et OP) et celui de la phase 30 (points
  **1 à 7** et OP). Tableau à deux colonnes, la gauche donnée, la droite à écrire :

  | Programme de la phase 20 | Programme de la phase 30 |
  | --- | --- |
  | % Phase 20 | … |
  | N10 S1500 M03 | N10 … |
  | N20 G95 T1 D1 M6 | N20 … |
  | N30 G00 X8 Z-1 (Approche) | N30 … X8 Z-1 … |
  | N40 G01 X0 Z-1 F0.04 (Dressage) | N40 … |
  | N50 G01 X4.5 Z-1 | N50 … |
  | N60 G01 X5 Z-1.5 | N60 … |
  | N70 G01 X5 Z-15 | N70 … |
  | N80 G01 X8 Z-15 | N80 … X8 Z-15 |
  | N90 G00 X8 Z20 (Dégagement) | N90 … X8 Z20 |
  | N100 M02 | N100 … |

- **c.** « On demande de préparer la machine micro-tour pour l'exécution de la phase 20. »
  1. Ouvrir le logiciel Mach 3 (choisir le profil PC1).
  2. Ecrire le programme.
  3. Simuler le programme avant l'usinage.
  4. Appeler votre enseignant.
  5. Usiner la pièce.

###### Obtention des pièces par méthode additive (p.280)

Fiche de fabrication additive du **porte satellite (11)** :
Ensemble : Maquette train épicycloïdal · Élément : Porte satellite (11) · Matière : PLA ·
Nombre : Unitaire · **Brut : Filament PLA**.
Colonnes *Etape* / *Démarche* / *Présentation* (capture d'écran ou photo par étape) :

| Etape | Démarche |
| ---: | --- |
| **1** | **CONCEPTION** (Logiciels 3D et 2D)<br>a. Modéliser la pièce en 3D à l'échelle 1<br>b. Modéliser la pièce à l'aide de référence<br>c. Mailler : exporter le fichier pour le tranchage en format .STL |
| **2** | **TRANCHAGE** (Logiciels Repetier-Host, Slicer ou Cura …)<br>a. régler la densité de remplissage et le type d'adhésion au plateau<br>b. Trancher et découper le fichier<br>c. Exporter le fichier format. STL en format.Gcode vers la carte SD. |
| **3** | **IMPRIMANTE 3D**<br>*Avertissement : toutes les manipulations seront faites à la présence de l'enseignant.* *(en rouge)*<br>d. Mettre l'imprimante 3D sous tension.<br>e. Insérer la carte SD<br>f. Lancer l'impression |

Mention finale : « Lien vers le répertoire contenant les fichiers .STL : » + QR-code **ZIP**.
*(La numérotation des sous-étapes court a, b, c puis d, e, f d'une ligne à l'autre : elle est
continue sur toute la fiche, pas remise à zéro à l'étape 3.)*

- **Vocabulaire & terminologie officielle (Projet 1)** : train épicycloïdal / train planétaire ;
  satellite ; planétaire ; couronne ; porte-satellite ; carter fixe ; formule de Willis ;
  réducteur / multiplicateur ; inverseur / non-inverseur ; rapport de transmission ; bête à
  cornes ; diagramme pieuvre ; fonction principale (FP) / fonction contrainte (FC) ; tri croisé ;
  cahier des charges fonctionnel ; critère d'appréciation ; niveau ; flexibilité ; actigramme
  A-0 ; FAST ; solution constructive ; schéma cinématique ; effort tangentiel / radial ; module
  m ; résistance pratique à l'extension R<sub>pe</sub> ; moment idéal ; cotation fonctionnelle ;
  jeu fonctionnel ; chaîne de cotes ; dessin de définition ; perspective éclatée ; nomenclature ;
  feuille d'avant-projet d'étude de fabrication ; contrat de phase ; phase / sous-phase ;
  référentiel de mise en position ; centrage long ; appui plan / linéaire / ponctuel ; serrage ;
  ablocage ; cote machine (Cm) / cote outil (Co) ; graphe de transfert ; dresser ; charioter ;
  chanfreiner ; centrer ; percer ; tarauder ; fileter ; rainurer ; ébauche / demi-finition /
  finition ; A.R.S ; CMD ; plaquette rugotest ; PC au 1/50 ; micro-tour ; micro-fraiseuse ;
  origine pièce (OP) ; code ISO / gcode ; Mach 3 ; fabrication additive ; tranchage ; .STL ;
  Gcode ; PLA ; PVC ; CuSn8P ; PA 6.

---

##### Projet 2 — Maquette mécanisme à came (p.281–284)

- **Système / support d'étude** : **banc didactique de mécanisme à came** — bâti vertical sur
  semelle, came montée sur un axe porte-tambour avec disque gradué, poussoir guidé en
  translation, mesure du déplacement par **comparateur à cadran**.
- **Compétences affichées** : bandeau **CD 3.9 / CD 2.6 / CD 2.8 / CD 2.7** ; en-tête courant
  « OBTENTION DES PIECES » / « PROJET ».
- **Pictogrammes de compétences transversales (p.281)** : **COMM**, **COOP**, **R. PRO**, **CREA**.
- **Ressources fournies** : modèle 3D photo-réaliste (p.281, + QR-code **ZIP**), dessin en vue
  éclatée (p.282), dessin d'ensemble à 4 vues (p.283), nomenclature 29 repères (p.284).

###### I. Situation problème (p.281)

> Les commandes à came font partie des transmissions irrégulières, qui sont utilisés [sic] pour
> transformer des mouvements d'entraînement circulaires réguliers, en mouvements entraînés
> irréguliers avec ou sans pause.
>
> La courbe de mouvement souhaitée est déterminée par la géométrie des corps de came, et produite
> par le balayage d'un contour ou d'un profil au niveau de ce que l'on appelle l'élément suiveur.
>
> **Comment étudier, concevoir et réaliser un banc didactique, permettant de démontrer de manière
> explicite la fonction d'une commande à came ?**

###### II. Travail demandé (p.281)

> Faite [sic] une étude complète et structurée pour répondre à ce besoin tout en respectant les
> étapes de la démarche de projet et en exploitant les équipements et le matériel disponible au
> laboratoire afin de développer les quatre compétences suivantes :
> - Décoder un document de fabrication.
> - Mettre en œuvre les machines conventionnelles et les micromachines à commande numérique
>   (MOCN) pour réaliser une pièce simple.
> - Mettre en œuvre les composantes d'une chaine numérique de fabrication additive.
> - Contrôler une pièce

###### Étape 1 — Modèle 3D de mécanisme à came (p.281)

Rendu 3D : socle noir sur quatre pieds, plaque support bleu clair verticale, comparateur à cadran
en haut relié à un poussoir vertical, disque gradué circulaire (graduation périphérique en
degrés) portant une came en forme de goutte, écrou moleté de blocage au centre.
QR-code **ZIP** en bas à gauche.

###### Étape 2 — Dessin en vue éclatée (p.282)

Éclaté complet du banc dans le plan de la page, **repères 1 à 29** tous fléchés (1, 2, 3, 4, 5,
6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29).
Aucune cote.

###### Étape 3 — Dessin d'ensemble (p.283)

Cartouche : **Echelle: 1:3**, titre **« Mécanisme à came »**, symbole de projection européenne.
Quatre vues : coupe **A-A** (repères fléchés 1, 22, 21, 20, 19, 18, 17, 16, 15, 14, 13, 12, 11 à
gauche ; 2, 3, 4, 5, 6, 7, 8, 9, 10 à droite) ; vue de face (repères 1, 29, 8, 9) ;
coupe **B-B** (repères 29, 23, 24, 25) ; coupe **C-C** (repères 28, 4, 27, 26).
Traits de coupe A-A, B-B, C-C repérés sur les vues.

###### Étape 4 — Nomenclature (p.284)

| Rep. | Nbr. | Désignation | Matière | Observation |
| ---: | ---: | --- | --- | --- |
| 1 | 1 | Comparateur à cadran | | |
| 2 | 1 | Plaque support | PA 6 | |
| 3 | 1 | Glissière | | |
| 4 | 1 | Coulisseau de poussoir | | |
| 5 | 2 | Coussinet à collerette | CuSn8P | Arbre 14 mm |
| 6 | 1 | Axe porte tambour | | |
| 7 | 1 | Clavette disque 3x3.7 | | |
| 8 | 1 | Disque gradué | PLA | |
| 9 | 1 | Came | PLA | |
| 10 | 3 | Vis à tête cylindrique à six pans creux, M6-25 | | DIN 6912 |
| 11 | 4 | Pied | PLA | |
| 12 | 4 | Vis à tête cylindrique à six pans creux, M6-10 | | ISO 4762 |
| 13 | 1 | Semelle | PA 6 | |
| 14 | 2 | Vis à tête cylindrique à six pans creux, M3-6 | | ISO 4762 |
| 15 | 1 | Repère d'angle | | |
| 16 | 1 | Écrou moleté de blocage tambour | PLA | |
| 17 | 1 | Roulement à une rangée de billes à contact radial | | BC 8x22x7. |
| 18 | 1 | Axe de poussoir | | |
| 19 | 2 | Écrou moleté de blocage | | |
| 20 | 2 | Rondelle plate M8 | | ISO 7092 |
| 21 | 1 | Palier de poussoir | | |
| 22 | 1 | Corps de poussoir | | |
| 23 | 1 | Vis à tête cylindrique à six pans creux, M4-25 | | ISO 4762 |
| 24 | 1 | Support de comparateur | | |
| 25 | 1 | Vis à tête cylindrique à six pans creux, M4-25 | | ISO 4762 |
| 26 | 4 | Vis à tête cylindrique à six pans creux, M4-6 | | ISO 4762 |
| 27 | 2 | Vis à tête fraisée à empreinte cruciforme, M3-20 | | ISO 7046 |
| 28 | 6 | Vis à tête cylindrique à six pans creux, M4-16 | | ISO 4762 |
| 29 | 1 | Poussoir de comparateur | | |

- **Vocabulaire & terminologie officielle (Projet 2)** : commande à came ; transmission
  irrégulière ; mouvement d'entraînement circulaire régulier ; mouvement entraîné irrégulier ;
  corps de came ; contour / profil ; élément suiveur ; banc didactique ; comparateur à cadran ;
  poussoir ; coulisseau ; glissière ; disque gradué ; axe porte tambour ; écrou moleté de
  blocage ; repère d'angle ; roulement à une rangée de billes à contact radial ; coussinet à
  collerette ; clavette disque.

---

##### Synthèse — Synthèse obtention des pièces (p.285–286)

Bandeau **Synthèse** en tête de p.285, QR-code **EXE** (quiz d'auto-évaluation).

> **1. Auto-évaluation**
> Tester vos connaissances avant de passer à la synthèse avec les Quiz.

###### 1. Isostatisme (p.285)

> **1. Isostatisme**
> C'est l'élimination de six degrés de liberté de la pièce et du porte-pièce par un ensemble de
> composants de mise en position.
> Pour assurer une bonne précision à l'usinage, l'ensemble de ces composants doit permettre une
> mise en position identique après la pose d'une nouvelle pièce sur son porte-pièce.
>
> **a. Mise en position isostatique d'une pièce prismatique**
> **Mise en position (MIP)**
> - L'appui plan (1,2,3) élimine Rx, Rz et Ty.
> - L'appui linéaire (4,5) élimine Ry et Tx.
> - L'appui ponctuel (6) élimine Tz.
> **Maintien en position (MAP)**
> - Serrage contre (4,5).
>
> **b. Mise en position isostatique d'une pièce cylindrique courte**
> - Centrage long (1,2,3,4) élimine Ry, Rz, Ty et Tz.
> - Appui ponctuel (5) élimine Tx.
> - Serrage contre le centrage long.
> -
>
> **c. Mise en position isostatique d'une pièce cylindrique longue**
> - Centrage long (1,2,3,4) élimine Ry, Rz, Ty et Tz.
> - Appui ponctuel (5) élimine Tx.
> - Serrage contre le centrage long.
>
> **d. Surface de base**
> Une étude de ces spécifications dimensionnelles et géométriques est nécessaire afin de
> déterminer les surfaces d'appui appelées surfaces de base (SB).

*(⚠️ Les paragraphes b. et c. portent le même triplet de règles ; le b. comporte en outre un
tiret vide en fin de liste — voir § Incertitudes.)*

Schéma imprimé sous d. :
> SB → Elle peut être → **Sur surface usinée appelée surface de référence (SR)**
> SB → Elle peut être → **Sur surface brute appelée surface de départ (SD)**

Figures associées (p.285) : symbolisation technologique de la mise en position sur trois vues
pour chacun des trois cas (prismatique, cylindrique courte, cylindrique longue), avec les
numéros de normales de repérage 1 à 6 et les axes x, y, z.

###### 2. Les cotes de fabrication (p.285–286)

> **2. Les cotes de fabrication**
> Les cotes de fabrication (Cf) sont classées en trois catégories :
> - Les cotes machines (Cm) ;
> - Les cotes outils (Co) ;
> - Les cotes appareillage (Ca).
>
> **a. Les cotes machines**
> Cotes réalisées en contrôlant le déplacement produit par la machine entre l'outil et la pièce.
>
> **b. Les cotes outils**
> Cotes sur la pièce qui reproduisent les dimensions des outils ou sur des réglages des outils
>
> **c. Les cotes appareillage**
> Cotes sur les pièces résultant des dimensions d'appareillages, de montages, etc.
>
> **d. Transfert de cotes dimensionnelles**
> Si la cote de fabrication ne coïncide pas à une cote du dessin de définition.
> C'est une cote transférée.

Figures associées (p.286) : pour **a.** deux croquis d'usinage en tournage et en fraisage, avec
« Référentiel des côtes [sic] diamétrales », « Référentiel des cotes de longueurs », « Plans de
travail de l'outil », cotes Cm1 et Cm2 ; pour **b.** deux croquis (fraise à 3 tailles, train de
fraises) avec Cm1, Cm2, Co1, Co2, Co ; pour **c.** un croquis « Montage de d'usinage » [sic — « de » surnuméraire] + « Canon de
perçage » avec Ca1 et Ca2 ; pour **d.** un croquis de transfert avec **B=24<sup>±0,3</sup>**,
**A=18<sup>±0,2</sup>**, **Cf1** et **Cf2**.

###### 3. La métrologie (p.286)

> **3. La métrologie**
> La métrologie rassemble l'ensemble des techniques permettant de réaliser des mesures, de les
> interpréter et d'assurer leur fiabilité.
>
> **a. Contrôle par comparaison**
> La mesure par comparaison mécanique consiste à comparer les pièces à contrôler à une cale étalon
> de référence, généralement de même longueur nominale au moyen d'un comparateur.
>
> **b. Contrôles géométriques des pièces**

Figure de a. : photo légendée **Comparateur**, **Pièce à contrôler**, **Cale étalon**, **Marbre**.
Tableau de b. : trois colonnes illustrées — **Parallélisme** (tolérance ⫽ 0,1 | A, référence A),
**Perpendicularité** (tolérance ⊥ 0,1 | B, référence B, écart Δx = 0,06 relevé),
**Coaxialité** (tolérance Ø 0,1 | C, référence C).

---

##### Synthèse — Synthèse plasturgie (p.287–288)

Bandeau **Synthèse** en tête de p.287.

###### 1. La plasturgie (p.287)

> **1. La plasturgie**
> La plasturgie désigne la transformation du plastique en de nombreux objets de notre quotidien
> grâce à différentes techniques de transformation des polymères (extrusion, injection, impression
> 3D, thermoformage, etc.).

###### 2. Classification des plastiques (p.287)

> **2. Classification des plastiques**
> Les matières plastiques se transforment sous la chaleur et la pression.
>
> **a. Les thermoplastiques**
> Les thermoplastiques sont les matières plastiques les plus utilisées. Ils se ramollissent sous
> l'effet de la chaleur, ce qui permet de les modeler à une forme souhaitée. Une fois refroidi, le
> plastique durcit et garde sa forme. Cette opération peut être réalisée de manière répétée.
> Les thermoplastiques sont ainsi recyclables.
>
> **b. Les thermodurcissables**
> Les thermodurcissables sont des matériaux plastiques qui prennent une forme définitive après
> polymérisation.
> Cette propriété ne permet donc pas aux thermodurcissables d'être recyclés. Les
> thermodurcissables sont des matériaux solides et très résistants.
>
> **c. Les élastomères**
> Les élastomères sont des polymères qui présentent des propriétés élastiques. Ils peuvent
> supporter de grandes déformations avant rupture.
> On distingue 3 catégories : les caoutchoucs, les élastomères spéciaux et les élastomères très
> spéciaux.
>
> **d. Les composites**
> Un matériau composite est un matériau qui est constitué d'au moins deux matériaux de nature
> différente.
> Lorsque l'on combine deux matériaux ou plus, on obtient un matériau plus performant car ce
> dernier possède les propriétés de l'ensemble des matériaux utilisés.
> Aujourd'hui, les principales matières plastiques combinées sont les plastiques thermodurcissables
> (TD) et les plastiques thermoplastiques (TP).

Illustrations (p.287) : brosses à dents (thermoplastiques), boutons/molettes noirs
(thermodurcissables), sabots roses type crocs (élastomères), casque de football américain
(composites).

###### 3. Les procédés de mise en œuvre des matières plastiques (p.287–288)

> **3. Les procédés de mise en œuvre des matières plastiques**
>
> **a. L'impression 3D**
> L'impression 3D, aussi connu sous le nom de « fabrication additive » est un procédé permettant de
> créer des objets en 3 dimensions à l'aide d'une imprimante 3D.
>
> **b. L'injection**
> Dans le moulage par injection, la matière est fluidifiée dans un organe approprié puis injectée
> sous forte pression dans l'empreinte (ou les empreintes) du moule.
>
> **c. L'Injection-soufflage** *(p.288)*
> Cette technique est essentiellement réservée aux thermoplastiques.
> Ce procédé permet d'obtenir de type flacon (pharmacie, cosmétique) où les volumes doivent être
> très précis ainsi que des bouteilles légères pour boisson.
>
> **d. Extrusion-soufflage**
> Ce procédé consiste à combiner la technique de l'extrusion avec celle du soufflage.
>
> **e. Le thermoformage**
> Le thermoformage est une technique qui consiste à prendre un matériau sous forme de plaque
> (verre, plastique…), à le chauffer pour le ramollir, ainsi qu'à profiter de cette ductilité pour
> le mettre en forme avec un moule. Le matériau redurcit quand il refroidit, gardant cette forme.
>
> **f. Le rotomoulage**
> Le moulage par rotation est conçu pour réaliser des corps creux de toutes dimensions. La matière
> (thermoplastique) est introduite dans un moule sous forme de poudre très fine ou de liquide, le
> moule est fermé puis chauffé.
> Pendant que la matière devient fluide, l'ensemble est mis en double rotation (ou rotation plus
> une oscillation) pour que la matière tapisse toutes les parois. Lorsque la matière est fondue et
> correctement répartie dans l'empreinte, le moule est introduit dans un système de
> refroidissement.
> En rotomoulage, il n'y a aucune perte de matériau, toute la matière peut être 100% recyclée.

Figures associées (p.288) :
- **b. L'injection** : photo de bouchons/roulettes plastiques colorés.
- **c. L'Injection-soufflage** : photo de bouteilles PET à bouchon bleu.
- **d. Extrusion-soufflage** : bandeau de 5 vignettes montrant les phases successives
  (paraison extrudée entre deux demi-moules, gonflage, formage, refroidissement, éjection).
- **e. Le thermoformage** : schéma de ligne en 7 étapes numérotées et légendées —
  **1 Bobine**, **2 Préchauffage**, **3 Chauffage**, **4 Formage**, **5 Découpe**,
  **6 Empilage**, **7 Ramassage Conditionnement**.
- **f. Le rotomoulage** : schéma « UN PROCESS EN QUATRE ETAPES », légendes **Poudre**, **Moule**,
  **Pièce**, et quatre colonnes titrées **Chargement du moule**, **Chauffage**,
  **Refroidissement**, **Démoulage de la pièce**.

Dernière ligne imprimée du manuel (p.288), avec QR-code **PDF** :

> Grille d'évaluation des savoirs et savoir-faire de l'apprenant

- **Vocabulaire & terminologie officielle (Synthèses p.285–288)** : isostatisme ; degré de
  liberté ; porte-pièce ; mise en position (MIP) / maintien en position (MAP) ; appui plan /
  linéaire / ponctuel ; centrage long ; serrage ; surface de base (SB) ; surface de référence
  (SR) ; surface de départ (SD) ; cote de fabrication (Cf) ; cote machine (Cm) ; cote outil (Co) ;
  cote appareillage (Ca) ; transfert de cotes ; cote transférée ; montage d'usinage ; canon de
  perçage ; métrologie ; contrôle par comparaison ; cale étalon ; comparateur ; marbre ;
  parallélisme ; perpendicularité ; coaxialité ; plasturgie ; polymère ; thermoplastique ;
  thermodurcissable ; polymérisation ; élastomère ; caoutchouc ; composite ; TD / TP ;
  impression 3D / fabrication additive ; injection ; moule ; empreinte ; injection-soufflage ;
  extrusion ; extrusion-soufflage ; paraison ; thermoformage ; ductilité ; rotomoulage ;
  moulage par rotation ; corps creux ; double rotation ; recyclable.

##### Bornes de scope observées — p.252–288

- ✅ **INCLUS — plasturgie** : classification des plastiques (thermoplastiques,
  thermodurcissables, élastomères, composites) ; principes de l'impression 3D, de l'injection, de
  l'injection-soufflage, de l'extrusion-soufflage, du thermoformage et du rotomoulage, chacun
  défini en un paragraphe court + une figure de principe (p.287–288) ; application au pédalo
  (tri métallique/non métallique, association pièce ↔ famille de plastique, recyclabilité du
  polyester, procédé d'obtention par objet) (p.255–256).
- ✅ **INCLUS — obtention par enlèvement de matière** : isostatisme (prismatique, cylindrique
  courte, cylindrique longue), MIP/MAP, surfaces de base SB/SR/SD ; les trois catégories de cotes
  de fabrication (Cm, Co, Ca) et la notion de transfert de cote (p.285–286) ; lecture ET rédaction
  d'une feuille d'avant-projet d'étude de fabrication et d'un contrat de phase, sur une pièce
  réelle en PVC (p.273–275) ; opérations de tournage (dresser, charioter, gorge, chanfreiner,
  centrer, percer), taraudage et filetage manuels, rainurage en fraisage.
- ✅ **INCLUS — MOCN** : programmation ISO élémentaire sur micro-tour et micro-fraiseuse, limitée
  aux codes **G00/G0, G01/G1, G95, M03, M02, M6, T, D, S, F** et au repérage des points de
  trajectoire par rapport à l'origine pièce (OP) ; mise en œuvre via le logiciel **Mach 3**
  (profils PX1 et PC1) (p.276, p.278–279).
- ✅ **INCLUS — méthode additive** : chaîne numérique complète en 3 étapes (conception → tranchage
  → impression), logiciels cités **Repetier-Host, Slicer, Cura**, formats **.STL** et **.Gcode**,
  transfert par carte SD, matière **filament PLA** (p.280).
- ✅ **INCLUS — métrologie** : contrôle par comparaison (comparateur + cale étalon + marbre) et
  contrôles géométriques de parallélisme, perpendicularité et coaxialité (p.286).
- ✅ **INCLUS — démarche de projet complète** : le Projet 1 déroule 20 étapes, de l'expression du
  besoin jusqu'aux documents de fabrication et à l'impression 3D d'une pièce.
- ⛔ **EXCLU / seulement mentionné** :
  - **L'« extrusion gonflage »** est annoncée dans le tableau des savoirs p.252 mais **n'est pas
    traitée** : la synthèse plasturgie p.287–288 ne développe que impression 3D, injection,
    injection-soufflage, **extrusion-soufflage**, thermoformage et rotomoulage.
  - **L'extrusion seule** n'est citée que dans la définition de la plasturgie (p.287) et dans
    l'intitulé « extrusion-soufflage » — aucun principe propre n'en est donné.
  - **Le Projet 2 (mécanisme à came) s'arrête à la nomenclature (p.284)** : il annonce en p.281
    une « étude complète et structurée » et les quatre compétences, mais ne fournit ni analyse
    fonctionnelle, ni étude cinématique, ni dessin de définition, ni document de fabrication, ni
    aucun travail chiffré. Seuls 4 documents sont livrés : modèle 3D, vue éclatée, dessin
    d'ensemble, nomenclature.
  - **Aucune loi de came, aucune courbe de levée** n'est étudiée : le profil de came reste
    qualitatif (« la géométrie des corps de came », « l'élément suiveur »).
  - **Les corrigés ne sont pas imprimés** : tous les travaux demandés de l'activité plasturgie
    (p.255–256), les tableaux de points/programmes (p.276, p.278–279), le référentiel de la phase
    40 et la recherche de Cm12 (p.274) sont laissés en pointillés.
  - **La grille d'évaluation** finale (p.288) n'est pas imprimée : elle est renvoyée à un QR-code
    PDF externe. De même, les vidéos (**Vid**), les dessins (**PDF**) et les fichiers .STL
    (**ZIP**) sont hors manuel.
  - **Contrainte d'antériorité** et **moyen d'ablocage** sont annoncés p.252 comme « (Rappel) » :
    ils ne font l'objet d'aucun développement dans cette tranche (l'ablocage n'apparaît que sous
    la forme « Serrage » dans les référentiels de phase et la synthèse isostatisme).
  - **Aucune fin d'ouvrage** : le manuel s'achève p.288 sur la synthèse plasturgie. Il n'y a **ni
    bibliographie, ni annexes, ni table des matières finale, ni glossaire, ni quatrième de
    couverture** dans les pages 286 à 288 — voir § Incertitudes.

## 2 bis. PARTIE GÉNIE ÉLECTRIQUE (manuel `228461`, 240 pages)

> Transcription du manuel élève CNP `228461` « TECHNOLOGIE — Génie électrique — Manuel d'activités — 4ème année Sciences
> Techniques » (P01 = p.1-79, P02 = p.80-170, P03 = p.171-240, pagination continue). Scan sans couche texte : les 240 pages ont été
> lues à l'image. Même convention que la partie mécanique : cases vides `……` non remplies, `[sic]`, `[?]`, `[erreur source]`.
> Programmes en **MikroC** ; les sujets d'examen 2009-2019 sont en MikroPascal.

### Pages liminaires (p.1–9)

- **p.1** (couverture intérieure) : République Tunisienne, Ministère de l'Éducation. « GÉNIE ÉLECTRIQUE — MANUEL D'ACTIVITÉS — 4ème année de l'enseignement secondaire — Sciences Techniques ». Auteurs : Hiyem Frikha Djemel, Fredj Hmidi, Hatem Ben Hmida, Mohamed Elleuch (professeurs principaux émérites HC), Ridha Saibi (inspecteur général de l'enseignement préparatoire et secondaire), Zouhaier Sbai (inspecteur). Évaluateurs : Anis Sellami (professeur universitaire), Mohamed Labidi (inspecteur général expert en éducation), Rafik Kastouri (inspecteur général). Centre National Pédagogique ; QR codes ecole.edunet.tn et www.cnp.com.tn.
- **p.2** : page blanche, mention « ©Tous droits réservés au Centre National Pédagogique ».
- **p.3 — Avant-propos** : la technologie s'enseigne par approche systémique sur des produits supports ; ouvrage « conforme aux programmes d'étude de la 4ème année […] génie électrique, section sciences techniques », en deux volumes : « un manuel de cours (numérique) et un manuel d'activités (papiers) », composés de **six thèmes** ; « Un résumé et un code QR pour l'évaluation sont présentés à la fin de chaque séquence. »
- **p.4–5 — Préface** : approche par compétences (pédagogie de l'intégration). Compétences disciplinaires (p.5), verbatim :

> CD1: s'approprier des connaissances et des habiletés pour résoudre des problèmes d'ordre scientifique et technologique.
> CD2: mobiliser ses connaissances et ses habiletés pour concevoir, créer et réaliser des produits technologiques.
> CD3: communiquer à l'aide de textes, codes et langages scientifiques et technologiques.

  Démarches (p.5) : investigation, résolution de problèmes, projet.
- **p.6 — Structure du manuel** (vignettes) : page d'ouverture de thème (composantes des CD, compétences de vie, contenu, liens) ; Activité N°1 situation déclenchante ; apprentissage (Act2, Act3…) ; résumé ; projet ; fiche de candidature ; grille d'auto-évaluation.
- **p.7 — Logos** : compétences disciplinaires, compétences de vie, contenu du thème, lien cours numérique, code QR, situation déclenchante, problématique, idée, en petits groupes, mise en œuvre, résumé, grille d'auto-évaluation, fiche candidature, prévention danger électrique ; « J'observe l'objet d'apprentissage », « J'analyse la situation », « Je réfléchis », « Je réponds », « Je récapitule », « Je réalise mon Projet », « Je synthétise », « Je conclus ».
- **p.8–9 — Sommaire** :
  - Thème 1 Microcontrôleurs — S1 Sources d'interruption (p.12–22), S2 Timers (p.24–32), S3 Convertisseur Analogique Numérique (p.34–42) ; projet p.44 ; grille p.47.
  - Thème 2 Logique combinatoire — S1 Circuits combinatoires (act. 1–9 : FP1, FP2, FP3, multiplexage, CI 74151, 74138, 74381, UAL à microcontrôleur), p.50–79.
  - Thème 3 Logique séquentielle — S1 Compteurs/décompteurs intégrés synchrones (act. 1–11 : 4510, 4516, 74193, 74192/74193, 74160, 74163, TIMER0 en mode compteur, décompteur par interruption), p.82–102 ; S2 GRAFCET synchronisé, p.104–123.
  - Thème 4 Amplificateurs linéaires intégrés [le sommaire imprime « Amplicateurs » [sic]] — S1 (act. 1–13), p.126–157.
  - Thème 5 Systèmes triphasés équilibrés — S1 Réseau triphasé p.160–166 ; S2 Moteurs asynchrones triphasés p.168–203 (résumé indiqué « 298 » [sic], vraisemblablement 198).
  - Thème 6 Moteur à courant continu — S1 MCC à excitation indépendante (act. 1–7), p.206–236.
  - Liens des ressources numériques p.238.

### Thème 1 — Microcontrôleurs (FONCTION TRAITER) (p.10–48)

#### Ouverture du thème (p.10–11)

> Le thème «Microcontrôleurs» permettra aux apprenants d'approfondir leurs savoirs et savoir-faire relatifs à la programmation en langage évolué, d'enrichir leurs habiletés relatives à l'implantation d'un programme dans un microcontrôleur et sa mise en œuvre pour commander un système technique. (p.10)

**Composantes des compétences disciplinaires attendues (p.10)** :

> CD 1.7 — Programmer un microcontrôleur.
> CD 2.7 — Mettre en oeuvre un système technique et une maquette didactique pilotés par une carte électronique à base de microcontrôleur.
> CD 3.7 — Traduire un cahier des charges de fonctionnement d'un système en algorithme et/ou en programme et en rendre compte.

**Compétences de vie visées (p.10)** : Participation. Prise de décision. Communication.

**Microcontrôleurs (p.10)** :

> 1 PRÉREQUIS : Présentation. Critères de choix. Langage de programmation.
> 2 SAVOIRS ET SAVOIR-FAIRE NOUVEAUX : Sources d'interruption. Timers. Convertisseur Analogique Numérique.
> 3 CONDITIONS MATÉRIELLES NÉCESSAIRES : Logiciels. Microcontrôleurs. Maquette didactique.
> 4 CRITÈRES D'ÉVALUATION : Choix correct et argumenté d'un microcontrôleur. Mise en oeuvre réussie d'une application à base de microcontrôleur programmé en langage évolué. Participation active. Respect total des règles de communication.

**Contenu du thème 1 (p.11)** : situation déclenchante de chaque séquence = activité N°1 (« J'observe, j'analyse la situation et je fixe un plan d'action et les étapes à suivre ») ; apprentissage (je développe, j'applique, je consolide) et évaluation ; S1 Sources d'interruption (act. 2–5), S2 Timers (act. 2–4), S3 C.A.N (act. 2–4) ; CD1.7, CD2.7, CD3.7 ; supports : ressources numériques, logiciels, microcontrôleurs, maquettes didactiques, ordinateurs, vidéoprojecteur ; intégration : « J'intègre mes acquis et je réalise mon P.C.E (Projet Commun Encadré) ».
QR : Evaluation TH1_seq1, TH1_seq2, TH1_seq3, Annexe MikroC, Projet n°01, Cours TH1.

> D'autres solutions programmées, comme il est indiqué dans le programme de technologie, seront intégrées dans d'autres séquences d'apprentissage lors de l'étude des différents thèmes tels que : THÈME2 : Logique combinatoire ; THÈME3 : Logique séquentielle ; THÈME4 : Amplificateur linéaire intégré ; THÈME6 : Moteur à courant continu. (p.11)

#### Séquence 1 — Sources d'interruption (p.12–23)

##### Activité 1 — Situation déclenchante : système d'alarme (p.12–14)

QR : Cours TH1, Vidéo1 TH1_seq1.

**J'observe l'objet d'apprentissage (p.12)** :

> Des statistiques faites dans le monde entier montrent que le nombre de cambriolages (vols) augmente de manière considérable d'une année à une autre.
> L'une des solutions possibles pour assurer la sécurité d'un logement, de ses occupants et de tout ce qu'il contient et réduire le risque d'être victime d'un vol, est l'installation d'un système d'alarme. Ce dernier permet de prévenir des intrusions. Il assure une surveillance permanente soit en présence ou non du propriétaire.

Illustration : schéma de maison sécurisée (détecteurs, caméra, sirène, smartphone, télécommande).

> Problématique : Comment éviter les vols dans des locaux ? (p.12)

> Idée n°1 : Présentation de l'idée de départ. Le rôle du système d'alarme, objet d'étude, est de déceler une intrusion. Il joue un rôle dissuasif (décourageant) en déclenchant une sirène, ce qui peut paniquer (trembler) l'intrus. (p.12)

> Idée n°2 : Constituants du système d'alarme (figure 1). Les constituants essentiels du système d'alarme sont : les capteurs permettant de déceler une intrusion ; l'unité centrale qui gère les informations issues des capteurs et de la console ; la console (clavier tactile) permettant à l'utilisateur de communiquer avec l'unité centrale ; la sirène de dissuasion ; les voyants de signalisation : mode_veille et voyant_flash. (p.12)

**Figure 1 (p.12)** : photos légendées Sirène, Clavier tactile (écran « Menu principal » avec icônes Désarmer, Utilisateurs, Planifications, État, Services), Détecteur de mouvement, Capteur magnétique « Sabot », Caméra de surveillance, Barrière infrarouge, Détecteur de fumée.

> Idée n°3 : Fonctionnement du système d'alarme. L'opérateur définit le mode de fonctionnement par l'intermédiaire de la console : Mode veille (système actif). Mode hors service.
> En mode veille (icône «Armer» sélectionnée (icone_armer = 1)) : les capteurs surveillent constamment les locaux ; le système exécute l'algorithme 1 ci-dessous. (p.13)

```text
Algorithme 1
Déclaration des variables
Fonction principale du programme
Début
  Configuration des registres
  Initialisation des sorties
  Boucle infinie
    Début
      Voyant_flash est désactivé
      Si icone_armer est sélectionnée alors
         voyant mode_veille s'allume
      Sinon voyant mode_veille est désactivé
    Fin boucle
Fin fonction principale
```

> Lors de la détection d'une intrusion, le capteur informe l'unité centrale. Celle-ci enclenche la sirène et active le clignotement du voyant_flash. Le bruit déclenché par la sirène dissuade l'intrus qui prend alors la fuite. L'intervention de l'utilisateur sur les lieux permet éventuellement de dissuader l'intrus.
> Lors d'une détection d'intrusion, le système exécute l'algorithme 2 ci-dessous : (p.13)

```text
Algorithme 2
Déclaration d'une fonction d'interruption
Début
Tant que (icone_armer est actionnée) faire
      Début
         Allumer voyant mode_veille
         Clignoter le voyant_flash
         Activer sirene
      Fin tant que
         Eteindre voyant mode_veille
Fin fonction d'interruption
```

> Après la détection d'une intrusion, l'opérateur peut, par l'intermédiaire de la console, arrêter le fonctionnement de la sirène et désactiver le voyant (voyant_flash=0) (deuxième action sur l'icône armer (icone_armer =0)) et mettre le système en mode hors service. (p.13)

> Remarques : Lors de l'activation du mode veille, l'opérateur dispose d'un laps de temps prédéfini (30 secondes) pour quitter le local sans déclencher la sirène. Lorsque l'opérateur retourne sur les lieux sans qu'il n'y ait eu d'intrusion étrangère, celui-ci intervient sur la console (en un laps de temps défini) pour mettre le système hors service. (p.13)

> Ces deux remarques ne sont pas tenues en considération dans les programmes à envisager dans les activités de l'interruption. La programmation d'une attente de durée prédéfinie fera l'objet d'une étude ultérieure (lors de l'étude du TIMER0 en mode temporisateur). (p.14)

> Dans cette étude, le système d'alarme est géré par une carte électronique à base du microcontrôleur 16F876A. Ce dernier intègre un convertisseur analogique numérique et présente 22 broches configurables en entrées/sorties. Ce qui couvre nos besoins. — Une action sur l'icône «Armer» met le système d'alarme en mode veille. — Une deuxième action sur l'icône «Armer» met le système en mode hors service. (p.14)

**J'analyse la situation (p.14) — en petits groupes** :

1. Compléter les questions suivantes par les termes : interruption ; rôle ; différence ; déroule.
   - « Quelle est la …… entre une fonction principale et celle d'une ……? »
   - « Quel est le …… de la fonction d'interruption? »
   - « Comment se …… une fonction d'interruption? »
2. Compléter les hypothèses (H1, H2 et H3) par les termes : déroule ; principal ; fonction ; secondaire ; l'appel.
   - H1 : « L'algorithme 1 décrit le fonctionnement …… du système. »
   - H2 : « L'algorithme 2 décrit le fonctionnement …… du système. »
   - H3 : « Le programme se …… normalement. Lors d'une intrusion, l'appel de la …… secondaire se fait à partir de la fonction principale par …… de son nom. »
3. Proposer d'autres hypothèses si elles vous paraîtront nécessaires. ……
4. Plan d'action : réalisation des activités, recherches d'informations, cours… ; vérification des hypothèses ; formulation des nouveaux savoirs et évaluations.

##### Activité 2 — Mise en œuvre d'une interruption par RB0 (INT) (p.14–17)

« On donne, à la figure 2, le schéma de simulation relatif au système d'alarme étudié. » QR : Aide à l'activité 2, Annexe MikroC.

**Figure 2 (p.15)** — PIC16F876A (U1) :
- entrée logique `detect_intrusion` (état 0) → **RB0/INT** ;
- entrée logique `icone_armer` (état 0) → **RA0/AN0** ;
- **RB1** → voyant `mode_veille` ; **RB2** → voyant `voyant_flash` ; **RB3/PGM** → `sirene` (haut-parleur, autre borne à la masse) ;
- autres broches non connectées (OSC1/CLKIN, OSC2/CLKOUT, RA1–RA5, MCLR/Vpp/THV, RB4–RB7, RC0–RC7).

**Travail demandé (p.15–17)** — en petits groupes.

1. En se référant à la description du fonctionnement, à la figure 2 et à l'algorithme 1 :
   1.1. Compléter le programme pour assurer le fonctionnement en mode veille. (p.15)

```c
// Fonctionnement du système en mode veille
sbit icone_armer at……;                          // Déclarer variables
sbit mode_veille at ……;
……at PortB.B2;
void main()                                     // Fonction principale
 {                                              // Début fonction principale
trisA=0x……; trisB=0x……; ADCON1=0x86;            // Configurer et initialiser
 PortB=……;
 Sound_Init(&PORTB, 3);
                                                // Corps du programme
  while (1)  {
           voyant_flash =……;
           if (……)  mode_veille = …;
             …… mode_veille =……;
             }
}                                               // Fin fonction principale
```

   1.2. Compiler ce programme et tester son fonctionnement à l'aide d'un logiciel de simulation.
2. En se référant à la description et à l'algorithme 2, compléter la fonction pour assurer le fonctionnement lors de la détection d'une intrusion. (p.15–16)

```c
// Fonctionnement du système d'alarme lors de la détection d'une intrusion
void interrupt() {                  // Déclarer fonction d'interruption
while (……==……) {                     // Corps de la fonction
mode_veille =….;
voyant_flash = ! ……;
Sound_Play( 2000, 1000);
}
mode_veille =….;
}
```

3. « On désire commander le système d'alarme en tenant compte du fonctionnement en mode veille et en cas de détection d'une intrusion. » (p.16)
   3.1. Proposer une solution et tester son fonctionnement. ……
   3.2. Obtient-on le fonctionnement désiré? ……
   3.3. « On donne ci-dessous le programme 1 complet : » (p.16–17) — les instructions ① à ④ sont imprimées en rouge ; dans la source, les lignes d'instructions portent des marques de commentaire `/* … */` en marge droite.

```c
// Fonctionnement du système en mode veille
sbit icone_armer at PortA.B0;
sbit mode_veille at PortB.B1;           // Déclarer variables
sbit voyant_flash at PortB.B2;
void main() {                           // Début du programme
 trisA = 0xff; trisB = 0x01;            /* Configurer et initialiser
 ADCON1 = 0x86;
 INTCON = 0x90 ;                           Instruction ①
 PortB = 0;
Sound_Init(&PORTB, 3);                     */
  while (1)  {                          /* Corps du programme
           PORTC = INTCON ;                Instruction ②
           voyant_flash = 0;
           if (icone_armer == 1)
          mode_veille =1;
           else mode_veille = 0;
           }
}                                          */
// Fonctionnement du système d'alarme lors de la détection d'une intrusion
void interrupt() {                      /* Fonction interrupt
           while (icone_armer == 1)
         {
           PORTC=INTCON ;                  Instruction④
           mode_veille = 1;
           voyant_flash = ! voyant_flash;
           Sound_Play( 2000, 1000);
         }
           mode_veille = 0;
           INTCON = 0x90 ;                 Instruction ③      */
}
```

Note : la disposition des marques `/* … */` est un artifice de mise en page (annotation des instructions) ; recopiées littéralement, elles commenteraient du code utile. [mise en page de la source, non exécutable telle quelle]

**Étape 1 (p.17)** : saisir le programme 1 avec MikroC « (sans tenir compte des instructions ②, ③ et ④) » et le compiler ; simuler. Compléter par les termes « déroule ; exécute ; ne revient pas ; principal ; saute » :
- « Le programme principal se …… normalement. »
- « Une interruption survient (intrusion), le microcontrôleur …… vers la routine d'interruption et …… les instructions mais il …… au programme ……. »
- Conclure sur le fonctionnement du système. ……

**Étape 2 (p.17)** : compiler le programme 1 « (sans tenir compte des instructions ② et ④) » ; simuler ; « Sur maquette d'expérimentation ZITOPIC ou autres, vérifier le fonctionnement du système. » Compléter par « exécute ; déroule ; revient ; principal ; saute » :
- « Le programme principal se …… normalement. »
- « Une interruption survient (intrusion), le microcontrôleur …… vers la routine d'interruption et …… ses instructions puis il …… au programme ……. »
- Conclure sur le fonctionnement du système. ……

##### Activité 3 — Fonction interruption (p.17–18)

QR : Aide à l'activité 3.

1. Compléter par les termes : exécuter ; routine d'interruption ; interruption ; INTCON ; l'arrêt.
   - « Une …… est un évènement qui provoque …… d'un programme en cours d'exécution pour aller …… un autre programme appelé ……. »
   - « Le registre …… permet de contrôler les interruptions. »
2. Cocher les réponses correctes. « La détection d'un front actif sur l'entrée d'interruption (RB0/INT) d'un microcontrôleur provoque : » (p.18)
   - ☐ l'arrêt définitif du programme en cours ;
   - ☐ une pause dans l'exécution du programme principal ;
   - ☐ l'appel d'une fonction spécifique qui gère les évènements extérieurs.
3. Préciser le type de la source d'interruption utilisée dans l'activité 2 (interne ou externe). ……

##### Activité 4 — Configuration des bits du registre INTCON (p.18–19)

QR : Aide à l'activité 4.

1. « A l'aide d'un logiciel de simulation, saisir le schéma de la figure 3. »

**Figure 3 (p.18)** — identique à la figure 2 (`detec_Intrusion` [sic] → RB0/INT, `icone_armer` → RA0/AN0, RB1 mode_veille, RB2 voyant_flash, RB3 sirene) plus 8 témoins sur le port C visualisant INTCON : RC0→RBIF, RC1→INTF, RC2→T0IF, RC3→RBIE, RC4→INTE, RC5→T0IE, RC6→PEIE, RC7→GIE.

2. Reprendre le programme 1, le compiler avec les instructions ①, ②, ③ et ④ et en configurant le registre TRISC. Simuler puis compléter les tableaux pour déterminer la valeur d'INTCON.

| Moment | GIE | PEIE | T0IE | INTE | RBIE | T0IF | INTF | RBIF | INTCON |
|---|---|---|---|---|---|---|---|---|---|
| Avant l'interruption | …… | …… | …… | …… | …… | …… | …… | …… | (……)₁₆ |
| Au cours de l'interruption | …… | …… | …… | …… | …… | …… | …… | …… | (……)₁₆ |
| Après l'interruption | …… | …… | …… | …… | …… | …… | …… | …… | (……)₁₆ |

3. Identifier les bits d'INTCON qui ont subi un changement d'état au cours de l'interruption. ……

4. « Par pair, récapituler les nouveaux savoirs » (p.19). Mots proposés : « 0x90 ; l'interruption INT; INTCON.B7 ; revenir ; INTF; INTCON.B1; entrée; GIE ; INTCON.GIE ; autre; 0x90 ; INTCON.INTF ; descendant. »

> Pour pouvoir exploiter la source d'interruption externe INT (par RB0):
> La broche RB0 doit être configurée en …… ;
> le registre INTCON doit être configuré à …… au début du programme principal (pour activer ……) ;
> à la fin de la routine d'interruption, on doit réactiver le bit …… du registre INTCON (pour autoriser une …… interruption) et désactiver l'indicateur …… (pour …… au programme principal). Cela revient à écrire à la fin de la routine d'interruption les deux instructions suivantes : (……=1 ; ……=0) ou bien (…… = 1 ; ……=0) ; ou tout simplement écrire l'instruction INTCON= …….
> L'interruption INT se produit sur un front …… de la broche RB0 si on configure le bit 6 du registre option_reg à 0: OPTION_REG.INTEDG = 0 ;

##### Activité 5 — Mise en œuvre d'une interruption par RBI (p.19–21)

> Le système d'alarme couvre en réalité quatre zones qui peuvent être contrôlées séparément. La figure 4.a représente les quatre zones à contrôler. (p.19)

QR : Aide à l'activité 5.

**Figure 4.a (p.19)** — chaque zone : une ligne avec des contacts de détecteurs dessinés à la suite (en série) :

| Zone | Détecteurs (lieu) |
|---|---|
| 1 | détecteur de présence d'eau (salle de bain) ; détecteur audiosonique de bris de vitres (porte chambre1) ; détecteur de fumée (cuisine) |
| 2 | détecteur d'ouverture de volet roulant (fenêtre salon) ; détecteur d'ouverture de porte et fenêtre (fenêtre1 chambre1) ; détecteur d'ouverture de porte et fenêtre (fenêtre2 chambre2) |
| 3 | détecteur de mouvement extérieur (couloir) ; détecteur de mouvement extérieur (terrasse) |
| 4 | détecteur de mouvement intérieur (plafond) |

**Figure 4.b (p.20)** — « les sources d'interruption du microcontrôleur 16F87XA » (logigramme) : (INTF ET INTE) [Front sur RB0] ; (RBIF ET RBIE) [Modification RB4 à RB7] ; (T0IF ET T0IE) [Débordement du Timer0] ; (autres sources (ADC, EEPROM, …) ET PEIE) ; les quatre sorties entrent dans un OU, dont la sortie ET GIE donne « Interruption ».

1. En se référant à la figure 4.b, citer : 1.1. quelques sources d'interruptions internes ; 1.2. les sources d'interruptions externes. ……
2. Le système d'alarme couvre quatre zones pouvant être contrôlées séparément.
   2.1. Préciser la source d'interruption qui pourrait être utilisée. ……
   2.2. Sur la figure 5, apporter les modifications nécessaires au schéma de la figure 3 pour valider la solution proposée.

**Figure 5 (p.20)** : PIC16F876A ; `icone_armer` → RA0 ; RB1 mode_veille ; RB2 voyant_flash ; RB3 sirene ; entrées logiques Detect_zone1 à Detect_zone4 (état 0) : seule Detect_zone1 est reliée (à RB4), les trois autres sont dessinées non reliées (à câbler) ; RB0/INT libre ; témoins RC0–RC7 → RBIF, INTF, T0IF, RBIE, INTE, T0IE, PEIE, GIE.

   2.3. Compléter les tableaux (avant / au cours / après l'interruption) : mêmes 8 colonnes GIE, PEIE, T0IE, INTE, RBIE, T0IF, INTF, RBIF + INTCON (……)₁₆, toutes cases vides (p.20–21).
   2.4. Apporter les modifications au programme 1 en complétant les instructions ⑤ et ⑥ du programme 2. (p.21)

```c
// Fonctionnement du système en mode veille
sbit icone_armer at PortA.B0;
sbit mode_veille at PortB.B1;
sbit voyant_flash at PortB.B2;
void main() {
TRISA=0xFF; TRISB=0xF0; TRISC=0x00; ADCON1=0x86;
INTCON=…… ; // Instruction ⑤
PORTB=0;
Sound_Init(&PORTB, 3);
while (1)  {
PORTC=INTCON ;  // Affichage de la valeur du registre INTCON sur le PortC
voyant_flash =0;
if (icone_armer==1) mode_veille =1;
else mode_veille =0;}
}

// Fonctionnement du système d'alarme lors de la détection d'une intrusion
void interrupt() {
while (icone_armer==1) {
PORTC=INTCON ;
mode_veille =1;
voyant_flash=! voyant_flash;
Sound_Play( 2000, 1000);
}mode_veille =0;
INTCON=…… ; // Instruction ⑥
}
```

   2.5. Compiler le programme 2, le simuler puis tester sur maquette d'expérimentation (photo de la maquette câblée).

##### Résumé — Sources d'interruption (p.22–23), intégral

> **1 — De quoi s'agit-il ?**
> Une interruption est un évènement qui provoque l'arrêt d'un programme en cours d'exécution pour aller exécuter un autre programme appelé programme (ou routine) d'interruption.
> A la fin du programme d'interruption, le microcontrôleur reprend le programme principal à l'endroit où il s'est arrêté. (p.22)

**2 — Déroulement d'une interruption (p.22)**, figure : « Programme principal » : Début du programme → Instruction (1) → Instruction (....) → Instruction (n) ; l'« Evènement » survient sur l'instruction (n) → « Aller » → « Routine d'interruption » : Instruction (1') → Instruction (....) → Instruction (n') → « Reprendre » → Instruction (n+1) ⇢ Fin du programme.

**3 — Quel est le registre à configurer ? (p.22)** — « Registre de contrôle d'une interruption : INTCON »

| bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
|---|---|---|---|---|---|---|---|
| GIE | PEIE | T0IE | INTE | RBIE | T0IF | INTF | RBIF |

```c
// Source d'interruption RB0              Intcon =0x90;
// Source d'interruption RBI              Intcon =0x88;
// Source d'interruption (RB0 et RBI)     Intcon =0x98;
```

Figure (légende : « Les sources d'interruption des microcontrôleurs de types PIC 16F87XA ») : Front sur RB0 → INTF·INTE ; Modification RB4 à RB7 → RBIF·RBIE ; Débordement du Timer0 → T0IF·T0IE ; Autres sources (ADC, EEPROM, …) · PEIE ; OU des quatre, puis ET avec GIE → Interruption. Soit : Interruption = GIE·(INTF·INTE + RBIF·RBIE + T0IF·T0IE + PEIE·autres) [mise en formule du lecteur, d'après le logigramme].

> **4 — De quelle manière ?**
> Pour exploiter la source d'interruption externe INT :
> - la broche RB0 doit être configurée en entrée ;
> - le registre INTCON doit être configuré à 0x90 au début du programme principal (pour activer l'interruption INT) et on doit remettre l'indicateur INTF à zéro et le bit GIE à un à la fin de la routine d'interruption pour revenir au programme principal et autoriser une autre interruption par RB0.
> Pour exploiter la source d'interruption externe RBI :
> - les broches RB4, RB5, RB6 et RB7 doivent être configurées en entrées.
> - le registre INTCON doit être configuré à 0x88 au début du programme principal (pour activer l'interruption RBI) et on doit remettre l'indicateur RBIF à zéro et le bit GIE à un à la fin de la routine d'interruption pour revenir au programme principal et autoriser une autre interruption par RBI. (p.23)

**5 — Quelle est la structure d'un programme contenant une interruption INT ? (p.23)**

```c
//Déclaration des variables
// Déclaration d'une fonction d'interruption
void interrupt() {
              .............   // Instructions
              intcon = 0x90; }

// Fonction principale
void main() {
       .......// Configurations des registres
        trisB=0xFF; intcon = 0x90;
           .................... // Instructions
           }
```

**6 — Où cela se produit ? (p.23)** : système d'alarme anti-intrusion ; appel téléphonique lors d'un jeu vidéo ; détecteur optique de flamme. QR : Evaluation TH1_seq1.

##### Bornes de scope observées

**INCLUS** : définition et déroulement d'une interruption (p.22) ; fonction `void interrupt()` en MikroC (p.16, 23) ; registre INTCON, 8 bits nommés (p.18, 22) ; valeurs 0x90, 0x88, 0x98 (p.22) ; sources INT/RB0 (p.14–19) et RBI RB4–RB7 (p.19–21) ; Timer0 et périphériques (PEIE) seulement cités dans le logigramme (p.20, 22) ; front actif de INT via OPTION_REG.INTEDG, cité une fois (p.19) ; remise à zéro de l'indicateur et GIE (p.19, 23) ; Sound_Init, Sound_Play, sbit, TRIS, PORT, ADCON1=0x86 (utilisé sans explication).

**EXCLU (constaté)** : priorités d'interruption ; registres PIE1/PIR1 ; sauvegarde de contexte ; identification de la source (test des indicateurs) quand plusieurs sont actives ; identification de la zone déclenchée par RBI (non demandée dans les programmes imprimés) ; MikroPascal (le manuel est en MikroC).

**Incertitudes / points à signaler** :
- p.16–17 : marques `/* … */` qui engloberaient des instructions du programme 1 (artifice de mise en page).
- p.19 : la banque de mots cite « 0x90 » deux fois (présent tel quel) et « descendant » pour INTEDG = 0.
- p.23 : la phrase du résumé dit de remettre INTF/RBIF à zéro et GIE à un ; la structure de programme écrit `intcon = 0x90;` (cohérent). Simplification de la source : le PIC remet GIE à 1 de lui-même au retour d'interruption ; c'est l'effacement de l'indicateur qui est indispensable. Garder la formulation du manuel, sans affirmer que GIE doit l'être « obligatoirement ». [connaissance de l'auditeur, hors manuel]
- p.14 : H3 (« appel … à partir de la fonction principale par l'appel de son nom ») est une hypothèse à vérifier, et elle est fausse : c'est l'évènement qui déclenche la routine (p.22). Ne pas la reprendre comme un savoir.
- p.21 : TRISB=0xF0 (RB0–RB3 en sorties, RB4–RB7 en entrées) ; p.23 : trisB=0xFF dans la structure type INT.

#### Séquence 2 — Timers (p.24–33)

##### Activité 1 — Situation déclenchante (p.24–25)

QR : Cours TH1.

**Je cherche une solution (p.24)** :

> Lors de l'activation du mode veille du système d'alarme, l'opérateur dispose d'un laps de temps prédéfini (30s) pour quitter le local sans déclencher la sirène.
> Lorsque l'opérateur retourne à son local sans qu'il n'y ait eu d'intrusion étrangère, il intervient sur la console (en un laps de temps défini) pour mettre le système hors service.

Figure : photo d'une sirène et d'un clavier de centrale (écran « System is Ready to Arm »).

> Problématique : Existe-t-il un module intégré dans le microcontrôleur qui permet d'obtenir une temporisation prédéfinie ? (p.24)

**J'analyse la situation — en petits groupes (p.24–25)** :

1. Compléter par : la fonction ; temporisation ; besoin ; programmer.
   - « Comment programmer une……? » — « De quoi a-t-on……pour ……une temporisation? » — « Comment réaliser ……temporisation? »
2. Compléter les hypothèses par : temporisation ; TIMER0 ; réaliser ; OPTION_REG.
   - H1 : « Le …… peut être utilisé pour …… une temporisation. »
   - H2 : « La configuration du registre…… est nécessaire pour programmer une ……. »
3. Proposer d'autres hypothèses. ……
4. Plan d'action : activités, recherches, cours… ; vérification des hypothèses ; formulation des nouveaux savoirs et évaluations.

##### Activité 2 — Détermination de la durée d'un cycle de comptage (p.25–27)

> La durée d'un cycle de comptage du TIMER0 en mode temporisateur est donnée par la formule 1 ou par l'application PIC Timer Calculator : (p.25)

**Formule 1** : $T_c = \dfrac{(256 \times DIV) \times 4}{F_{osc}}$

> Avec : DIV : valeur de prédiviseur ; Fosc : fréquence de l'oscillateur ; Tc : temps écoulé pour un cycle.

> PIC Timer Calculator (PTC) : Cette application permet de calculer la durée d'un cycle de comptage du TIMER0, la fréquence et la configuration du registre OPTION_REG. (p.25)

Capture d'écran PTC (lue au zoom ; notation anglaise, la virgule sépare les milliers) : Fosc 4 MHz, Fosc/4, Timer0 8 bits, prédiviseur 111 → 1:256, TMR0 preload 0, « Cycles to interrupt: 256 », « Interrupt Period 65,536.00 µs » (= 65 536 µs), « Interrupt Frequency 15.25879 Hz », « Clock Frequency 15,625 Hz » (= 15 625 Hz), « Clock Frequency For TIMER 3,906 Hz » (= 3 906 Hz), « Instruction Cycle 256,000 ns » (= 256 000 ns = 256 µs, soit une période après prédivision) ; code généré commentant les bits OPTION_REG (T0CS = 0, T0SE = 0, PSA = 0, PS2..PS0 = 1). QR : Aide à l'activité 2.

« On donne ci-dessous, le schéma de simulation (figure 1), l'algorithme 1 relatif au calcul et à l'affichage de la durée d'un cycle de comptage et le programme en MikroC incomplet. »

**Figure 1 — schéma de simulation (p.25)** : PIC16F876A ; entrée logique `icone_armer` (1) → RA0/AN0 ; RB1 → témoin `mode_veille` (1) ; module `afficheur_tempo` (compteur/chronomètre VSM : broches CLK, CE, RST) : **RB6/PGC → CE**, **RB7/PGD → RST**, CLK non relié. Affichage montré : 00001024 (fenêtre « VSM Counter Timer » : 00.001024, mode TIME (secs)).

```text
Algorithme 1 (p.26)
Déclaration des variables
Déclaration d'une fonction principale
 Début
 Configuration des registres
 Initialisation des variables et des registres
 Boucle infinie
 Début
  Si (icone_armer=0)
     Début
     Initialisation du module VSM counter TIMER
     Initialisation du TMR0 à 0
     Mise à zéro de l'indicateur T0IF
     Désactivation du voyant mode_veille
     Mise à zéro de la variable interne tempo
     Fin si
  Si ((icone_armer=1) et (tempo=0))
     Début
     Démarrage du module VSM counter TIMER
  Si (l'indicateur T0IF=1) //Détection de la fin de cycle de comptage
     Début
     Arrêt du module VSM counter TIMER
     Initialisation du TMR0 à 0
     Mise à zéro de l'indicateur T0IF
     Activation du voyant mode_veille
     Inhibition du comptage d'un nouveau cycle
     Fin si
  Fin si icone_armer
  Fin boucle infinie
Fin fonction principale
```

1. « Traduire l'algorithme 1 en langage MikroC (programme 1) en complétant les instructions manquantes puis le simuler. » (photo de maquette ; programme p.27)

```c
# define icone_armer ……
# define mode_veille……
bit tempo;
void main() {
  adcon1=0x87; trisb=0x00; trisA =0x01;
  icone_armer=0; tempo=0;
  Portb=0;
  TMR0=0;
option_reg=0x08;
while(1) {
    if (icone_armer==0) {
          rb6_bit=0; rb7_bit=1;
          TMR0=……; INTCON.T0IF=……;
          Mode_veille=……; tempo=……; }

    if ((icone_armer==1)……(tempo==0)) {
          rb6_bit=1; rb7_bit=0;
          if(INTCON.T0IF==……) {
            rb6_bit=0;
            tmr0=……; INTCON.T0IF=……;
            mode_veille =……; Tempo=1; } }
           }
        }
```

2. « Pour différentes pré-divisions (DIV) et pour une fréquence d'oscillateur fosc = 4MHz, compléter le tableau ci-dessous par : la valeur du registre option_reg ; la valeur de la durée Tc (Tc_theo) en appliquant la formule 1 ou l'application (PTC) ; la valeur de la durée Tc (Tc_prat) obtenue par simulation après avoir modifié à chaque fois la valeur du registre option_reg dans le programme 1. » (p.27)

| DIV | 1 | 2 | 4 | 8 | 16 | 32 | 64 | 128 | 256 |
|---|---|---|---|---|---|---|---|---|---|
| Option_reg | 0x08 | …… | 0x01 | …… | 0x03 | …… | 0x05 | 0x06 | …… |
| Tc_theo(µs) | 256 | …… | 1024 | …… | 4096 | …… | 16384 | 32768 | …… |
| Tc_prat(µs) | 259 | …… | 1024 | …… | 4099 | …… | 16384 | 32764 | …… |

3. « Déduire l'intérêt du programme ainsi simulé. » ……
4. « Par pair, récapituler les nouveaux savoirs » (p.27) :
   - « Le TIMER0 compte de …… à …… (compteur modulo ……) puis recommence à 0, on parle dans ce cas de ……. »
   - « Tout …… du TMR0 (passage de …… à 0) entraîne le positionnement (mise à 1) de l'indicateur T0IF du registre …… »
   - « L'effacement (mise à 0) du bit …… se fait par programmation. »

##### Activité 3 — Programmation d'une temporisation de 0,5s (p.28–29)

> La période de clignotement du voyant « mode_veille » est d'une seconde (1s) : le voyant s'allume pendant 0,5s et s'éteint pendant 0,5s. On prend une pré-division DIV = 256 du TIMER0 et une fréquence fosc = 4MHz. Le TIMER0 est initialisé à zéro : TMR0 = 0. (p.28)

QR : Aide à l'activité 3.

1. « Sachant qu'un cycle de comptage dure 65536µs, calculer le nombre d'itérations « i » nécessaires pour obtenir une temporisation de 0,5s. » ……
2. « On donne ci-dessous, le schéma de simulation (figure 2) et l'algorithme partiel 2 relatif à la détermination et à l'affichage de la durée d'une temporisation de 0,5s. »

**Figure 2 (p.28)** : même montage que la figure 1 (icone_armer → RA0 ; RB1 mode_veille ; RB6 → CE, RB7 → RST) ; afficheur_tempo / VSM Counter Timer : 00.524285 s.

```text
Algorithme partiel 2 : comptage du nombre d'itérations « i »
Si (l'indicateur T0IF=1)
     Début
     Incrémentation de la variable i
     Remise à zéro le l'indicateur T0IF        [sic]
     Fin si
Si (i=8) // Nombre d'itérations nécessaires correspondant à 0.5s
     Début
     Mise à 1 de la variable Tempo
     Arrêt du module VSM
     Activation du voyant mode_veille
     Initialisation de la variable i à 0
     Fin si
```
Note : la valeur 8 est imprimée dans l'algorithme (la question 1 la fait calculer).

2.1. « Compléter dans le programme 2 ci-dessous, les instructions manquantes relatives à l'algorithme partiel 2 afin d'allumer le voyant mode_veille après 0,5s de l'activation de l'entrée icone_armer. » (p.29)

```c
# define icone_armer PortA.B0
# define mode_veille PortB.B1
char i;
bit tempo;
void main() {
  adcon1=0x87;  trisb=0x00;  trisA =0x01;
  option_reg=0x07;
  icone_armer=0; tempo=0; i=0;
  Portb=0;
  TMR0=0;
while(1==1) {
 if (icone_armer==0) {
          rb6_bit=0; rb7_bit=1; // Initialiser le module VSM
          TMR0=0; INTCON.T0IF=0;
          mode_veille=0; tempo=0; }
If((icone_armer==1)&&(tempo==0)) {
         rb6_bit=1; rb7_bit=0; // Démarrer le module VSM
         if(INTCON.T0IF==1) {
              i=……;
              ……;  }
if (i ==……) {
          Tempo=1;
          rb6_bit=0;
          mode_veille =……;
          ……; }
           }  }   }
```

2.2. « Compiler ce programme, simuler son fonctionnement à l'aide d'un logiciel de simulation puis le tester sur maquette d'expérimentation. »

##### Activité 4 — Programmation d'une temporisation de 30s (p.29–31)

1. « Calculer le nombre d'itérations « j » pour obtenir une temporisation de 30s nécessaire pour que le propriétaire quitte le local sans déclencher l'alarme. » (p.29)

> La programmation de la temporisation est assurée par le TIMER0 en mode temporisation. Tj = 30s pour Fosc = 4MHz et DIV = 256. On suppose qu'initialement TMR0 = 0.

QR : Aide à l'activité 4. Réponse : …… (p.30)

2. « On donne ci-dessous, le schéma de simulation (figure 3) et l'algorithme partiel 3 relatif à la détermination et à l'affichage de la durée d'une temporisation de 30s. » (p.30)

**Figure 3 (p.30)** : même montage ; afficheur : 30.015507 s.

```text
Algorithme partiel 3 : comptage du nombre d'itérations « j »
Si (l'indicateur T0IF=1)
     Début
     Incrémentation de la variable j
     Remise à zero le l'indicateur T0IF        [sic]
     Fin si
Si (j =458) // Nombre d'itérations nécessaires correspondant à 30s
     Début
     Mise à 1 de la variable Tempo
     Arrêt du module VSM
     Activation du voyant mode_veille
     Initialisation à 0 de la variable j
     Fin si
```

2.1. « En se référant à l'algorithme partiel 3 et aux commentaires proposés, compléter le programme 3 en MikroC : si l'entrée icone_armer est actionnée, le voyant mode_veille clignote à une période de 1s pendant une durée de 30s. Après la temporisation de 30s, le voyant mode_veille reste allumé. » (p.30–31)

```c
# define icone_armer PortA.B0
# define mode_veille PortB.B1
char i;
……;   // Déclaration d'une variable j de type entier non signé
bit tempo;
void main()  {
 icone_armer=0; tempo=0;
 trisA =0x01; Portb=0; TMR0=0; adcon1=0x87; trisb=0x00; option_reg=0x07;
while(1) {
if (icone_armer==0) {  rb6_bit=0; rb7_bit=1;     // Initialiser le module VSM
   tempo=0; TMR0=0; mode_veille=0; }
if ((icone_armer==1)&&(tempo==0))
       {  rb6_bit=1; rb7_bit=0;                  // Démarrer le module VSM
if(INTCON.T0IF==1) {  i=i+1; j=……;  // Incrémenter j
             INTCON.T0IF=0; }
if(i==8)   {
  mode_veille=……; // Clignoter le voyant mode_veille
  i=0;  }
if(j ==……) {                      // Nombre d'itérations nécessaires correspondant à 30s
          Tempo=1; rb6_bit=0;     // Arrêter le module VSM
          mode_veille =……;        // Activer le voyant mode_veille
          ……;                     // Initialiser j à 0
                     }
}}}
```

2.2. Compiler, simuler puis tester sur maquette.
3. « Par pair, récapituler les nouveaux savoirs » (p.31) — « Compléter les phrases suivantes : »
   - « Pour programmer une temporisation, il faut : Configurer le registre …… en choisissant le fonctionnement du TIMER0 en mode …… et en fixant une pré-division. Déterminer le…… des itérations pour obtenir la temporisation désirée. Contrôler la fin du comptage en testant l'indicateur……du registre INTCON. »
   - « Le choix d'une ……égale à 255 [sic] permet de minimiser le nombre des itérations. » (la plus grande pré-division est 256)

##### Résumé — Timers (p.32–33), intégral

> **1 — De quoi s'agit-il ?** Le TIMER0 est un module intégré dans les microcontrôleurs de type PIC. C'est un compteur à 8 bits assurant la fonction comptage ou la fonction temporisation. (p.32)

**2 — Déroulement d'un cycle de comptage** (figure, p.32) : Horloge (int. ou ext.) (des impulsions) → [Compteur ou temporisateur ; Front : montant ou descendant ; Nombre de prédivisions] « Choisir » → Compteur TMR0 « Compter » → Fin de cycle de comptage « Contrôler ».

> **3 — De quelle manière ?** Pour exploiter le module TIMER0, il faut :
> choisir le mode de fonctionnement (compteur ou temporisateur) :
> * En mode compteur, le TIMER0 compte le nombre d'impulsions survenues sur la broche RA4/T0CKI (le TIMER0 utilise un signal d'horloge externe en provenance d'un capteur par exemple). Le nombre d'impulsions ainsi comptées représente le nombre d'évènements survenus.
> * En mode temporisateur, le TIMER0 utilise l'horloge interne du microcontrôleur en provenance d'un oscillateur relié à la broche OSC1/OSC2 (oscillateur à quartz par exemple). Le nombre d'impulsions ainsi comptées représente une durée bien déterminée.
> Choisir un front montant ou descendant pour le fonctionnement en mode compteur ; choisir une pré-division ; contrôler le comptage à chaque fin de cycle. (p.32)

**4 — Quel est le registre à configurer ? (p.32)** — « Registre de configuration du TIMER0 : Option_reg »

> Le registre Option_reg permet de choisir le mode de fonctionnement, le front et le prédiviseur. Ce choix se fait par programmation.

| Bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
|---|---|---|---|---|---|---|---|
| $\overline{RBPU}$ | INTEDG | T0CS | T0SE | PSA | PS2 | PS1 | PS0 |

- T0CS — Choisir l'horloge : 0 : oscillateur ; 1 : RA4/T0CKI.
- T0SE — Choisir un front : 0 : front montant ; 1 : front descendant.
- PSA, PS2–PS0 — Choisir un prédiviseur : PSA = 0 : avec prédivision ; PSA = 1 : sans prédivision.

**Schéma fonctionnel (p.33)** : Oscillateur OSC1/OSC2 → 1/4 → entrée 0 d'un multiplexeur ; RA4/T0CKI → porte OU exclusif avec T0SE → entrée 1 ; sélection par T0CS. La sortie va (a) au Prédiviseur (2,4,8,…,256, réglé par PS2 PS1 PS0) puis à l'entrée 0 d'un second multiplexeur, et (b) directement à son entrée 1 ; sélection par PSA. → Compteur TMR0 (données 8 bits) → Débordement → drapeau T0IF.

| PS2 PS1 PS0 | PREDIVISEUR |
|---|---|
| 0 0 0 | 2 |
| 0 0 1 | 4 |
| 0 1 0 | 8 |
| 0 1 1 | 16 |
| 1 0 0 | 32 |
| 1 0 1 | 64 |
| 1 1 0 | 128 |
| 1 1 1 | 256 |

> **5 — Comment programmer une temporisation ?** Pour programmer une temporisation il suffit de : - Configurer le registre Option_reg dans la partie configuration du programme principal ; - déterminer le nombre d'itérations pour obtenir la temporisation désirée ; - contrôler le comptage par l'exploitation du bit T0IF du registre INTCON. (p.33)

**6 — Quelle est la structure d'un programme contenant une temporisation ? (p.33)**

```c
// Déclaration
Char i ;  // Déclarer une variable i
// Fonction principale
void main {                      // [sic] parenthèses manquantes
// Configuration
Option_reg  = 0x07 ; // Mode temporisateur avec une pré-division par 256
// Initialisation
i=0 ; // Initialiser le compteur des itérations
TMR0 =0 ; // Initialiser TMR0
while(1) {
if ( intcon.T0IF==1) { // Contrôler le comptage
 intcon.T0IF=0 ;  // Mettre l'indicateur T0IF à 0
 i= i+1; // Incrémenter le compteur des itérations
}
if (i==…..)   i=0; } // Si on obtient le nombre d'itérations voulues on initialise i
```
(accolade fermante de `main` absente dans la source [sic])

**7 — Où cela se produit ? (p.33)** : détecter la présence et déterminer la position ou la vitesse d'objets (radar) ; mesurer la profondeur de l'océan (sonar). QR : Evaluation TH1_seq2.

##### Bornes de scope observées

**INCLUS** : TIMER0 compteur 8 bits, deux modes (p.32) ; Tc = 256·DIV·4/Fosc avec TMR0 initial = 0 (p.25) ; OPTION_REG bit à bit et table PS2–PS0 (p.32–33) ; schéma fonctionnel (p.33) ; scrutation de INTCON.T0IF et remise à zéro (p.26–33) ; comptage d'itérations (0,5 s : 8 ; 30 s : 458) (p.28–31) ; chronomètre VSM pour la mesure (p.25–31) ; adcon1=0x87 (utilisé, p.27–31).

**EXCLU (constaté)** : TIMER1/TIMER2 (seulement visibles dans la capture PTC) ; préchargement de TMR0 ≠ 0 et formule avec (256 − TMR0) ; temporisation par interruption T0IE (non mise en œuvre dans cette séquence, polling uniquement ; l'interruption Timer0 n'est citée que dans le logigramme de la séquence 1 ; le mode compteur est pratiqué au thème 3 d'après le sommaire) ; Delay_ms.

**Incertitudes / erreurs** :
- p.31 : « égale à 255 » [erreur source] (lire 256).
- p.27 : option_reg = 0x08 pour DIV = 1 (PSA = 1, sans prédivision ; la table p.33 commence à 2).
- p.27 : valeurs Tc_prat 259 / 4099 / 32764 = valeurs simulées, à ne pas confondre avec la théorie.
- p.28/30 : « Remise à zéro le l'indicateur » [sic].
- p.31 (programme 3) : [erreur source] pas de remise à 0 de i ni j dans le bloc d'initialisation, et le bloc `icone_armer==0` n'efface pas INTCON.T0IF (les programmes 1 et 2 le font) : la première itération peut être faussée ; recopié tel quel.
- p.33 : [erreur source] `void main {` (sans parenthèses) et accolade fermante de `main` absente.
- p.25 : capture PTC relue au zoom, plus de zone douteuse ; ses virgules sont des séparateurs de milliers.

#### Séquence 3 — Convertisseur Analogique Numérique (C.A.N) (p.34–43)

##### Activité 1 — Situation déclenchante : écran tactile (p.34–35)

QR : Cours TH1.

**Je prends en compte l'une des structures d'accueil (p.34)** :

> Lorsque l'utilisateur appuie sur une icône de l'écran tactile avec la pointe d'un stylet ou avec le doigt, deux tensions Vx et Vy se produisent. Le microcontrôleur identifie l'icône sélectionnée en déterminant ses coordonnées (X,Y) suite à la conversion des signaux Vx et Vy en grandeurs numériques. Une fois identifiée, le microcontrôleur tient en considération l'icône sélectionnée pour commander le système d'alarme.

**Figure 1** : synoptique partiel de l'écran tactile (« Menu principal, Page 1 sur 2 » : Armer, Utilisateurs, Planifications, État, Services).
**Figure 2 — « Principe de fonctionnement d'une dalle tactile »** : écran tactile (axes X et Y) avec icône Armer ; « Vx : Tension sur l'axe X » → **AN0** ; « Vy : Tension sur l'axe Y » → **AN1** ; « Signaux issus de l'icône « Armer » » ; sortie **RA2** → `icone_armer` « repérée (X,Y) ».

> Problématique : Comment fonctionne le module Convertisseur Analogique Numérique ? (p.35)

**J'analyse la situation — en petits groupes (p.35)** :

1. Compléter par : la conversion ; différence ; registre ; multiplexés.
   - « Quelle est la …… entre une entrée analogique et une entrée numérique? »
   - « Comment s'effectue ……analogique/numérique? »
   - « Quels sont les ports ……dans un microcontrôleur? »
   - « Y a-t-il un …… à configurer lors de la conversion analogique numérique? »
2. Compléter les hypothèses par : une bibliothèque ; conversion ; ADCON1.
   - H1 : « La …… A/N nécessite la configuration d'un registre approprié. »
   - H2 : « Le registre…… permet la configuration des entrées analogiques et numériques de certains ports du microcontrôleur. »
   - H3 : « le compilateur MikroC PRO offre …… prédéfinie pour effectuer la conversion. »
3. Autres hypothèses. ……
4. Plan d'action (activités, recherches, cours ; vérification des hypothèses ; nouveaux savoirs et évaluations).

##### Activité 2 — Détermination des tensions issues des axes X et Y (p.35–36)

« Se référer à "Aide à l'activité 2" » (QR).

1. « En se référant au schéma structurel (figure 3), exprimer puis calculer la valeur de la tension Vx. » ……

**Figure 3 (p.35)** : Vcc = 5V → potentiomètre (partie haute **R1 = 720**, partie basse **R2 = 280**) → GND ; curseur → **RA0/AN0** (broche 2) du PIC16F876A ; Vx mesurée entre curseur et GND.

2. « En se référant au schéma structurel (figure 4), exprimer puis calculer la valeur de la tension Vy. » …… (p.36)

**Figure 4 (p.36)** : Vcc = 5V, **R3 = 320** (haut), **R4 = 680** (bas), curseur → **RA1/AN1** (broche 3) ; Vy entre curseur et GND.

(Brochage visible du PIC16F876A : 1 MCLR, 2–7 RA0–RA5, 9 OSC1, 10 OSC2, 11–18 RC0–RC7, 21–28 RB0–RB7.)

##### Activité 3 — Conversion Analogique/Numérique des tensions Vx et Vy (p.36–38)

QR : Aide à l'activité 3.

> Les tensions Vx et Vy, obtenues à la suite d'un appui sur l'icône « Armer », sont converties en valeurs numériques par le module Convertisseur Analogique Numérique (C.A.N) intégré dans le microcontrôleur. Ce convertisseur possède une résolution de 10 bits. (p.36)

**1. Étude du C.A.N** — « On donne l'algorithme 1 et le schéma de simulation (figure 5) assurant la conversion d'une tension Uc issue d'un potentiomètre en signal numérique. Le résultat de la conversion est affiché en binaire sur les ports B et C. »

```text
Algorithme 1 (p.36)
Déclaration des variables
Fonction principale
Début
Configuration des registres
Initialisation du convertisseur
Boucle infinie
  Début
// Lecture du résultat de la conversion de la tension Uc
  N ← valeur lue par le C.A.N sur le canal 2
// Affichage du résultat de la conversion en binaire
   PortB ← ADRESL
   PortC ← ADRESH
   Fin boucle
Fin fonction principale
```

1.1. Traduire l'algorithme 1 en MikroC (programme 1). (p.37)

```c
unsigned int N;
void main() {
   TRISA  = ………………;
   TRISC  = ………………;
   TRISB  = ………………;
   ADC_init();
   ADCON1 =0x80;
while(1) {
 N = ADC_Get_Sample(……);
   PORTB = ………………;
   PORTC = ………………;
      }
 }
```

**Figure 5 (p.37)** : +5V → potentiomètre R = 1k (curseur 100 %) → masse ; curseur → **RA2/AN2** (broche 4) ; voltmètre affichant +5,00 V, tension Uc ; **RB0–RB7 → ADRESL** (affichage 1 1 1 1 1 1 1 1) ; **RC0–RC7 → ADRESH** (affichage 0 0 0 0 0 0 1 1).

1.2. Saisir le programme sur MikroC. 1.3. Simuler le montage de la figure 5.
1.4. Agir sur le potentiomètre ; pour différentes valeurs de Uc, relever N en binaire puis le convertir en décimal :

| Uc(V) | 0 | 1,40 | 2,50 | 3,40 | 5 |
|---|---|---|---|---|---|
| N₍₂₎ | …… | …… | …… | …… | …… |
| N | …… | …… | …… | …… | 1023 |

1.5. Exprimer N en fonction de Uc. ……
1.6. « Fixer la tension Uc à 3,4V. » Remplacer ADCON1=0x80 par ADCON1=0x00, compiler, simuler et relever N (p.37–38).

| ADCON1 | ADRESH | ADRESL |
|---|---|---|
| (80)₁₆ = (**1**0000000)₂ | 0 0 0 0 0 0 0 1 | 1 0 1 1 1 0 0 0 |
| (00)₁₆ = (**0**0000000)₂ | … … … … … … … … | … … … … … … … … |

[erreur source] (vérifiée au zoom, deux lectures) : la ligne 0x80 imprimée vaut 440 (≈ 2,15 V), alors que 1023 × 3,4/5 ≈ 695 = 00000010 10110111. Ne pas reprendre ces bits.

2. « Par pair, récapituler les nouveaux savoirs » (p.38) — termes : analogique ; dix ; à droite ; convertir ; binaire ; à gauche ; ADRESL.
   - « Le Convertisseur Analogique Numérique (C.A.N) : Analogic Digital Converter (A.D.C) permet de …… la tension …… comprise entre 0 et 5V en un nombre binaire sur …… bits compris entre 0 et 1023. »
   - « Le résultat de la conversion est enregistré dans deux registres ADRESH et …… de 8 bits chacun. »
   - « Si ADFM = 1 (bit 7 du registre ADCON1= 1) alors le résultat de la conversion est justifié …… »
   - « Si ADFM = 0 (bit 7 du registre ADCON1= 0) alors le résultat de la conversion est justifié …… »

##### Activité 4 — Programmation d'une icône tactile (p.38–41)

> Lorsque l'icône « Armer » est actionnée, le système d'alarme est activé. (p.38)

```text
Algorithme
/* Si (icône « Armer » est actionnée) alors activer le mode veille
du système d'alarme sinon le système d'alarme est en mode hors service */
Si (icone_armer =1) alors mode_veille ← 1
sinon mode_veille ← 0
```

Données (p.38) :
- « La relation entre une tension V et son résultat de conversion N est : **N = 1023 . V/5** »
- Coordonnées « angle supérieur gauche » et « angle inférieur droit » de l'icône « Armer » (figure, axes l'axe X / l'axe Y) : **(PX1 = 50, PY1 = 230)** et **(PX2 = 80, PY2 = 200)**.
- **Px = Nx . (240/1023)** ; **Py = Ny . (320/1023)**.

1. En déduire Ny, Vy, Nx, Vx :

| Px (pixel) | 50 | 80 |
|---|---|---|
| Nx | …… | …… |
| Vx (V) | …… | …… |

| Py (pixel) | 200 | 230 |
|---|---|---|
| Ny | …… | …… |
| Vy (V) | …… | …… |

2. Compléter l'algorithme 2 (détection d'un appui sur l'icône « Armer ») (p.39) :

```text
Algorithme 2
Déclaration des variables
Fonction principale
Début
Configuration des registres
Initialisation des ports
Boucle infinie
   Début
   // Lecture du résultat de la conversion de la tension Vx
Nx ← valeur lue par le C.A.N sur le canal 0
   // Lecture du résultat de la conversion de la tension Vy
Ny ← valeur lue par le C.A.N sur le canal 1
Px ← ……   // Calcul de Px
Py ← ……   // Calcul de Py
// Condition d'activation de l'icône « Armer »
Si ((Px>…..) et (Px<…..)) et ((Py>…..) et (Py<…..)) alors icone_ armer ←…..
sinon  icone_ armer ←……
Fin si
   Fin boucle
Fin fonction principale
```

3. Traduire en MikroC (programme 2) et saisir :

```c
unsigned int Px,Py,Nx,Ny;
sbit icone_armer at PortB.B0;
void main()
{
  TRISA  = 0xFF; ADCON1 = 0x80;
  TRISB  = 0;
  PortB=0;
    while(1) {
      Nx = ……;      Ny = ……;
      Px = (240.0/1023.0)*Nx;      Py = ……;
      if (( Px>50 ….. Px<80) ….. ( Py>200 …..Py<230)) icone_armer =…..;
      else ……;
      }
}
```

4. Vérifier le fonctionnement avec la figure 6 (simulation puis maquette). (p.40)

**Figure 6** : RV1 1k (27 %) entre masse et +5V, curseur Vx → RA0/AN0 (voltmètre +1,35 V) ; RV2 1k (68 %) entre +5V et masse, curseur Vy → RA1/AN1 (voltmètre +3,40 V) ; **RB0** → témoin `icone_Armer` (1).

5. « Les coordonnées de l'icône « Armer » de l'écran tactile peuvent être affichées par un afficheur LCD. » Compléter le programme 3 pour afficher les coordonnées et commander la sortie « icone_armer ». (p.40–41) QR : Aide à l'activité 4. Photo : LCD 16x2.

**Figure 7 (p.40)** : RV1 (33 %) → RA0, Vx = +1,65 V ; RV2 (69 %) → RA1, Vy = +3,45 V ; RB0 → `icone_Armer` (1) ; **LCD1 LM016L** : RC0→RS, RC1→E, RC2→D4, RC3→D5, RC4→D6, RC5→D7 ; VSS et RW à la masse ; VDD et VEE à +5V ; D0–D3 non reliées ; affichage « Px= 79 / Py= 220 ».

```c
int Px,Py,Nx,Ny;
char Pxtxt[7];
char Pytxt[7];
sbit icone_Armer at PortB.B0;
// Connexion des broches de Lcd
sbit LCD_RS at RC0_bit;
sbit LCD_EN at RC1_bit;
sbit LCD_D4 at RC2_bit;
sbit LCD_D5 at RC3_bit;
sbit LCD_D6 at RC4_bit;
sbit LCD_D7 at RC5_bit;
// Configuration du registre TRISC
sbit LCD_RS_Direction at TRISC0_bit;
sbit LCD_EN_Direction at TRISC1_bit;
sbit LCD_D4_Direction at TRISC2_bit;
sbit LCD_D5_Direction at TRISC3_bit;
sbit LCD_D6_Direction at TRISC4_bit;
sbit LCD_D7_Direction at TRISC5_bit;

void main()
{
  TRISA=0xFF;   ADCON1 = 0x80;  TRISB=0;
  PortB=0;
  lcd_init();     lcd_cmd(_lcd_cursor_off);     lcd_cmd(_lcd_clear);
 while(1)
    {
     Nx = ADC_Read(0);
     Ny = ADC_Read(1);
     Px = (240.0/1023.0)*Nx;
     Py = (320.0/1023.0)*Ny;
     ……(Px,Pxtxt);              // Conversion en texte de Px
     ……(1,1,"Px=");             // Afficher "Px=" à la ligne 1 et colonne 1
     lcd_out(1,4,Pxtxt);        // Afficher la valeur de Px à la ligne 1 et colonne 4
     intTostr(……,……);           // Conversion en texte de Py
     lcd_out(….,….,"Py=");      // Afficher "Py=" à la ligne 2 et colonne 1
     lcd_out(……,……,……);         // Afficher la valeur de Py à la ligne 2 et colonne 4
     if (( Px>50 && Px<80) &&( Py>200 &&Py<230))  icone_Armer =1;
     else icone_Armer =0;
     }
 }
```

##### Résumé — Convertisseur Analogique Numérique (p.42–43), intégral

> **1 — De quoi s'agit-il ?** Le Convertisseur Analogique Numérique (C.A.N ou A.D.C) permet de convertir une grandeur analogique (tension Ue image d'une grandeur physique : température, vitesse, ….) en une valeur numérique (nombre N) afin d'être traitée et/ou affichée. Certains microcontrôleurs intègrent un C.A.N. Ceux de type PIC de la famille Mid-Range (milieu de gamme) possède [sic] une résolution sur 10 bits. (p.42)

**2 — Déroulement d'un cycle de conversion** (figure) : Grandeur physique → Capteur (« Convertir ») → CAN (PIC) (« Traiter ») → Préactionneurs, Console d'affichage (« Agir »).

> **3 — De quelle manière ?** Pour exploiter la fonction conversion, il faut : - choisir un microcontrôleur qui intègre un module C.A.N ; - brancher le signal analogique issu d'un capteur ou d'un potentiomètre de consigne sur une broche multiplexée en modes analogique et numérique.
> Dans le programme principal il faut : - Configurer le registre ADCON1 ; - initialiser le module C.A.N ; - démarrer la conversion sur le canal adéquat et lire le résultat. (p.42)

**4 — Quel est le registre à configurer ?** « Registre de configuration d'un convertisseur : ADCON1 »

> Le registre ADCON1 permet le contrôle de la configuration du PORTA et/ou PORTE en mode analgique [sic] ou numérique et de justifier le résultat de la conversion à gauche ou à droite. Ce choix se fait par programmation pour les PIC16F87X.

| Bit7 | bit6 | bit5 | bit4 | bit3 | bit2 | bit1 | bit0 |
|---|---|---|---|---|---|---|---|
| ADFM | - | - | - | PCFG3 | PCFG2 | PCFG1 | PCFG0 |

- ADFM : = 0 : Justification à gauche ; = 1 : Justification à droite.
- bits 6–4 : Bits non implantés.
- PCFG3..0 : = 0000 : PortA analogique ; = 011x : PortA numérique.

**5 — Comment programmer une conversion ?** (p.42–43)

> Pour programmer une conversion analogique numérique, il suffit de (d') : - Configurer le registre ADCON1 dans la partie configuration du programme principal ; - initialiser le module C.A.N ; - démarrer la conversion et lire le résultat sur le canal adéquat.

**Schéma « Cas du PIC16F877A » (p.43)** : entrées AN0 à AN7 (codes canal 000 à 111) → commutateurs (multiplexeur, commandé par `ADC_read( canal )`) → « Tension d'entrée » → bloc **ADC** (activé par `ADC_init( )`) ; référence commutable VDD/VSS ou VREF+/VREF- ; sortie → ADRESH, ADRESL (bit ADFM).

```c
// PortA analogique et justification à droite     ADCON1 = 0x80;
// PortA analogique et justification à gauche     ADCON1 = 0x00;
// PortA numérique — Exemple : ADCON1 = 0x86; ou bien ADCON1 = 0x87;
```

**6 — Quelle est la structure d'un programme contenant une conversion A/N ?**

```c
// Déclaration
unsigned int N ;
void main () {  // Fonction principale
// Initialisation
ADC_init() ;
// Configuration
ADCON1 = 0x……. ;
while (1) { // Boucle infinie
// Démarrer la conversion
N=ADC_read(canal) ;
……   }
 }
```

**7 — Où cela se produit ?** Station météo connectée ; tableau de bord d'une voiture. QR : Evaluation TH1_seq3.

##### Bornes de scope observées

**INCLUS** : C.A.N 10 bits, N de 0 à 1023 pour 0–5 V, N = 1023·V/5 (p.38) ; diviseur de tension du potentiomètre (p.35–36) ; ADRESH/ADRESL, justification ADFM (p.37–38, 42) ; ADCON1 : ADFM, PCFG (0000 et 011x seulement) (p.42) ; canaux AN0–AN7 (16F877A, p.43) ; ADC_init, ADC_Get_Sample, ADC_Read (p.37, 41, 43) ; affichage LCD 4 bits (lcd_init, lcd_cmd, lcd_out, intToStr) (p.40–41) ; coordonnées d'une icône (mise à l'échelle N → pixels) (p.38–41).

**EXCLU (constaté)** : ADCON0 ; temps d'acquisition / de conversion, horloge ADC ; quantum (ni « pas de quantification » ni le mot « quantum ») ; approximations successives et structure interne du C.A.N ; autres codes PCFG ; VREF externes (seulement dessinées) ; interruption de fin de conversion ; CNA.

**Incertitudes / erreurs** :
- p.38 : [erreur source] ligne ADCON1 = 0x80 à 3,4 V fausse (voir ci-dessus).
- p.42 : [erreur source] « bits 6–4 non implantés » est exact pour le PIC16F87X, mais sur le 16F876A/877A utilisé par le manuel le bit 6 d'ADCON1 est ADCS2 (horloge du C.A.N) ; il vaut 0 dans toutes les valeurs du manuel (0x00, 0x80, 0x86, 0x87), donc sans effet ici. [connaissance de l'auditeur, hors manuel]
- p.34 : la figure 2 sort `icone_armer` sur RA2, alors que les programmes la mettent sur RB0 (p.39, 41).
- p.36 : algorithme 1 lit le « canal 2 » (RA2, cohérent avec figure 5), bien que l'activité porte sur Vx/Vy.
- p.37 vs p.41/43 : deux fonctions de lecture (ADC_Get_Sample, ADC_Read).
- p.43 : ADC_init() placé avant ADCON1 dans la structure type.
- p.41 : `intTostr` (casse de la source ; MikroC : IntToStr), `_lcd_cursor_off`, `_lcd_clear` en minuscules.

#### Projet et auto-évaluation du thème 1 (p.44–47)

##### Je réalise mon projet (p.44–46)

> Remarque : Les projets proposés sont à titre indicatif. Les élèves peuvent choisir leurs propres projets ou bien l'enseignant peut fournir des projets. (p.44)

**« Système d'alarme » — schéma (p.44)**, PIC16F876A :
- RV1 1k (30 %) → Vx (+1,50 V) → RA0/AN0 ; RV2 1k (68 %) → Vy (+3,40 V) → RA1/AN1 ; icône `icone_armer` : **(1.1 < Vx < 1.7)** et **(3.1 < Vy < 3.6)** ;
- entrée logique `detect_intrusion` → RB0/INT ;
- RC0 → témoin `icone_armer` ; RC1 → témoin `mode_veille` ; bloc **ALARME** : RC2 → R1 220 → LED D1 `voyant_flash` → masse ; RC3 → `sirene` → masse ;
- MCLR : R2 10k au +alimentation et bouton poussoir « Init » vers la masse ;
- compteur_temps : RC6/TX → CE, RC7/RX → RST (CLK non relié), affichage 30.014942 s.
- QR : Phase d'intégration, Vidéo1 TH1_seq3. Aucun cahier des charges textuel ni question.

**Questions d'un P.C.E (p.45)** : « Un projet commun encadré (P.C.E) devrait répondre à plusieurs questions, telles que : » 1. but du projet ; 2. membres et responsabilités ; 3. délais et échéances ; 4. ressources et allocation ; 5. évaluation et mesure ; 6. gestion des conflits ; 7. prise et communication des décisions ; 8. communication entre membres ; 9. obstacles et imprévus ; 10. clôture et critères de réussite. Puis : « Répondre à ces questions permettra de clarifier les objectifs, les responsabilités, les délais et les attentes pour tous les membres de l'équipe, et permettra de mettre en place une structure solide pour le projet. Cela contribuera également à minimiser les risques et à maximiser les chances de réussite du projet. » QR : Savoir plus.

**Fiche de candidature à un projet (p.46)** : à remplir par chaque membre, copie à l'enseignant. Colonnes Exemple / Fiche : membres (responsable, rapporteur, membre) ; projet (exemple « projet n°01 : Concevoir et réaliser une maquette à base de circuits intégrés permettant de mettre en œuvre le fonctionnement d'un système d'alarme. ») ; étapes (recherche documentaire ; choix technologiques ; conception : dessins, schémas, programmes ; réalisations) ; partage équitable des tâches ; bilan des actions (dates et objets des rencontres présentielles, réunions à distance) ; outil de communication réfléchi et argumenté (PowerPoint, posters, vidéo, autre). Le portfolio, manuscrit et individuel, contient la fiche, les activités, difficultés, solutions, recommandations et composantes du projet.

##### Grille d'auto-évaluation (p.47)

Degrés : 5 Excellent, 4 Très bien, 3 Passable, 2 Insuffisant, 1 Faible (pictogrammes 98 %, 85 %, 50 %, 35 %, 15 %).
- CD1.7 : « J'ai réussi à programmer un microcontrôleur. » ; « J'ai réussi à faire un choix correct et argumenté d'un microcontrôleur. »
- CD2.7 : « J'ai réussi à mettre en œuvre un système technique piloté par une carte électronique à base de microcontrôleur. » ; « … une maquette didactique pilotée par une carte… »
- CD3.7 : « J'ai réussi à traduire un cahier des charges de fonctionnement d'un système en un algorithme. » ; « … en un programme. »
- Compétences de vie et éducations à… : esprit critique pour un choix argumenté du microcontrôleur ; communication claire dans le groupe et la classe ; prise de décisions efficace ; expression claire, courte, adaptée aux interlocuteurs.

#### Note transversale

- p.44 : plage Vx 1,1–1,7 V alors que Px 50–80 donne environ 1,04–1,67 V (N = 1023·V/5, Px = N·240/1023) ; Vy 3,1–3,6 V contre 3,125–3,59 V pour Py 200–230 (arrondis de la source). [calcul du lecteur]

### Thème 2 — Logique combinatoire (p.48–79)

#### Ouverture du thème 2 (p.48)

FONCTION TRAITER — THÈME 2 LOGIQUE COMBINATOIRE.

> Le thème "Logique combinatoire" permettra aux apprenants d'approfondir leurs savoirs et savoir-faire relatifs à la résolution de problèmes de logique combinatoire, d'enrichir, davantage, leurs habiletés relatives à la conception, la réalisation et l'exploitation de systèmes combinatoires.

> CD 1.5 Résoudre un problème de logique combinatoire. CD 2.5 Réaliser un montage à base de circuits combinatoires et analyser le fonctionnement. CD 3.5 Lire et décoder le schéma du circuit de commande d'un système combinatoire et en rendre compte.

Compétences de vie : Résolution de problèmes. Prise de décision. Communication.

> 1 PRÉREQUIS : Fonction combinatoire. Mise en oeuvre d'une fonction combinatoire. Système combintoire [sic].
> 2 SAVOIRS ET SAVOIR-FAIRE NOUVEAUX : Circuits combinatoires : Additionneur, Comparateur, Multiplexeur/Démultiplexeur, U.A.L. Applications : Solution câblée, Solution programmée.
> 3 CONDITIONS MATÉRIELLES NÉCESSAIRES : Logiciels. Systèmes techniques. Maquettes didactiques.
> 4 CRITÈRES D'ÉVALUATION : Analyse réussie d'un circuit combinatoire. Identification et mise en oeuvre réussies d'un circuit combinatoire intégré. Mise en oeuvre réussie d'une solution programmée. Participation active. Respect total des règles de communication.



#### Contenu du thème 2 (p.49)

Tableau « CONTENU DU THÈME 2 » : « Situation déclenchante de chaque séquence : Activité N°1 » ; « Présenter l'objet d'apprentissage : J'observe, j'analyse la situation et je fixe un plan d'action et les étapes à suivre. » Démarche : Apprentissage (Je développe, J'applique, Je consolide mes acquis) ; Évaluation (J'évalue mes acquis) ; Intégration (Je réinvestis → « J'intègre mes acquis et je réalise mon P.C.E (Projet Commun Encadré) »).

| Séquence | Bloc | Activités | CDi.j | Supports |
| --- | --- | --- | --- | --- |
| SÉQUENCE 1 : Circuits combinatoires | Additionneur | Activités N° 2 et 3 | CD1.5, CD2.5, CD3.5 | Ressources numériques ; Logiciels ; Microcontrôleurs ; Maquettes didactiques ; Ordinateurs ; Vidéoprojecteur ; Etc… |
| | Comparateur | Activité N° 4 | | |
| | Multiplexeur / Démultiplexeur | Activités N° 5, 6, 7 | | |
| | U.A.L | Activités N° 8, 9 | | |

« Liens des ressources numériques » : QR « Evaluation TH2 », « Projet n°01 » à « n°04 », « DATASHEET des C.I ».

> **Remarque :** Les circuits combinatoires ne feront pas l'objet d'un cours. Ils seront utilisés selon l'application. (p.49)

(La page d'ouverture du thème — compétences CD 1.5 / 2.5 / 3.5, prérequis, savoirs et savoir-faire nouveaux, critères d'évaluation — est la p.48, transcrite avec le lot précédent sous le titre « Page 48 — ouverture du Thème 2 ».)

#### Séquence 1 — Circuits combinatoires (p.50–79)

##### Activité 1 — Situation déclenchante : gestion d'autonomie de distance (p.50–52)

- **Système / support** : ordinateur de bord d'une voiture (gestion d'autonomie de distance).
- Ressources : QR « Vidéo1 TH2_seq1 », « Aide à l'activité 1 ».

**J'observe l'objet d'apprentissage** (p.50), verbatim :

> L'ordinateur de bord de la voiture (figure 1), enregistre et calcule les valeurs telles que la distance, la consommation du carburant et la vitesse moyenne durant la conduite. Il indique la distance approximative qui peut être parcourue avec ce qu'il reste du carburant dans le réservoir. On donne ci-dessous (figure 2) le schéma synoptique simplifié de la gestion d'autonomie de distance.

- **Figure 1** : photo d'un tableau de bord (compteur km/h, compte-tours, jauges, voyants).
- **Figure 2** (synoptique) : Nc « Distance relative à un complément de carburant en Km » et Na « Distance autonomie initiale en Km » → **FP1** → Nt « Distance autonomie totale en Km » ; Nt et Np « Distance parcourue en Km » → **FP2** → Nr « Distance restante à parcourir en Km » ; Nr et Nm « Distance autonomie minimale en Km » → **FP3** → « Voyant témoin ».

> **Nr (Distance restante à parcourir) :** c'est le nombre de kilomètres pouvant être parcourus avec le reste du carburant détecté dans le réservoir. **Na (Distance autonomie initiale) :** c'est le nombre de kilomètres déjà parcourus. **Np (Distance parcourue) :** c'est la distance parcourue par la voiture à partir de la dernière remise à zéro de l'ordinateur de bord. **Nt (Distance autonomie totale) :** c'est la distance totale qui pourrait être parcourue par la voiture. **Nc (Distance relative à un complément de carburant) :** c'est la distance correspondant à un complément de carburant. **Nm (Distance autonomie minimale) :** dès que l'autonomie est inférieure à une certaine valeur minimale (Nm=30 km par exemple), un voyant témoin s'allume. (p.50)

Note : la définition de Na (« kilomètres déjà parcourus » pour une « autonomie initiale ») paraît incohérente avec son nom [sic] [erreur source].

**Figure 3 (p.51)** — « un exemple simplifié de la carte électronique assurant la gestion d'autonomie de distance » :
- Saisie par interrupteurs (entre Vcc et la sortie), chaque sortie tirée à la masse par résistance (4 réseaux « 8 x 10K ») : Nc = c0…c7 ; Na = a0…a7 ; Np = p0…p7 ; Nm = m0…m7.
- Additionneurs 74283 (A0..A3 broches 5, 3, 14, 12 ; B0..B3 broches 6, 2, 15, 11 ; S0..S3 broches 4, 1, 13, 10 ; C0 broche 7 ; C4 broche 9) :
  - **U1** (poids faibles) : A = c0..c3, B = a0..a3, C0 à la masse, C4 → C0 du 74283 des poids forts (A = c4..c7, B = a4..a7, C4 non relié).
  - **U2** (poids faibles) : A = S de U1, B = $\overline{p0..p3}$, C0 = Vcc, C4 → C0 du 74283 des poids forts (A = S des poids forts de l'étage 1, B = $\overline{p4..p7}$, C4 non relié).
- 8 inverseurs sur p0..p7 (deux boîtiers, broches 1→2, 3→4, 5→6, 13→12, 11→10, 9→8 puis 1→2, 3→4).
- Comparateurs 7485 (A0..A3 broches 10, 12, 13, 15 ; B0..B3 broches 9, 11, 14, 1 ; entrées A<B 2, A=B 3, A>B 4 ; sorties QA<B 7, QA=B 6, QA>B 5) :
  - **U3** (poids faibles) : A = S0..S3 de U2 (poids faibles), B = m0..m3, A=B (3) à Vcc, A<B (2) et A>B (4) à la masse ; ses sorties 7, 6, 5 vont aux entrées 2, 3, 4 du second 7485.
  - Second 7485 (poids forts) : A = S des poids forts, B = m4..m7 ; QA<B (7) → LED « Lampe témoin » + résistance 220 à la masse.

**Problématique (p.52)** :

> Quelles sont les structures électroniques qui conduisent à la gestion d'autonomie de distance pour éviter les pannes sèches?

**Idée n° 1** : « Ecrire devant chaque fonction le terme qui convient : Multiplexeur ; soustracteur ; comparateur ; transcodeur ; additionneur. » — FP1 : Cette fonction nécessite un circuit …… ; FP2 : …… ; FP3 : ……

**Idée n° 2** : « Compléter la phrase ci-dessous par les mots suivants : combinatoire ; cahier des charges ; logique combinatoire ; fonction combinatoire ; microcontrôleur. » — « Pour résoudre un problème de ……, il faut utiliser un circuit intégré …… afin de répondre aux exigences déclarées dans un …… ou programmer un …… en vue d'illustrer une ……. »

**J'analyse la situation — En petits groupes** :
1. Compléter par « logique combinatoire ; circuits ; opérations arithmétiques » : Quelles sont les …… réalisées par les fonctions FP1, FP2 et FP3 ? / Quels sont les …… qui peuvent réaliser ces opérations? / Quelle est la différence entre …… et circuit combinatoire?
2. Compléter les hypothèses par « circuit logique ; logique combinatoire ; circuit combinatoire ; décomposition. Ajouter d'autres hypothèses si elles vous paraîtront nécessaires. » — H1 « Le choix d'un …… est une étape nécessaire pour l'analyse d'un ……. » ; H2 « Le fonctionnement d'un système de …… est décrit par une …… en plusieurs blocs fonctionnels. » ; H3 ……
3. « Le plan d'action, ci-dessous, aide à la recherche des réponses argumentées aux questions posées et à la vérification des hypothèses. » : réalisation des activités, recherches d'informations, cours,… ; vérification des hypothèses ; formulation des nouveaux savoirs et évaluations.

##### Activité 2 — I. Gestion du niveau du carburant dans le réservoir : étude de la fonction FP1 (p.53–58)

QR « Aide à l'activité 2 ».

**1. Mise en œuvre du circuit intégré 74283** (p.53) : « La fonction FP1 est assurée par le circuit intégré 74283. On donne ci-dessous le schéma de câblage correspondant. » En petits groupes.

1.1. « A l'aide d'un logiciel de simulation, d'un simulateur ou d'une maquette, câbler le montage ci-dessous (figure 4) et vérifier le fonctionnement du circuit intégré 74283. »

**Figure 4** : Vcc = 5 V ; interrupteurs a0..a3 (Nc) → A0..A3 (broches 5, 3, 14, 12) ; b0..b3 (Na) → B0..B3 (6, 2, 15, 11) ; interrupteur C0 → C0 (7) ; tirages à la masse 4 x 10K (a) et 5 x 10K (b et C0) ; sorties S0..S3 (4, 1, 13, 10) et C4 (9) → 5 LED (C4, S3, S2, S1, S0 : « Nt ») avec 5 x 220 à la masse. Vignettes : « THUMB SWITCH-HEX » affichant F pour Nc et pour Na ; photo d'une « ROUE CODEUSE ».

1.2. « Compléter le tableau ci-dessous : »

| C0 | a3 | a2 | a1 | a0 | b3 | b2 | b1 | b0 | C4 | S3 | S2 | S1 | S0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | …… | …… | …… | …… | …… |
| 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | …… | …… | …… | …… | …… |

(Opérande A = Nc, opérande B = Na, opérande S = Nt.)

1.3. « Déduire le rôle du circuit intégré 74283. » ……

1.4. « Identifier les différentes broches du circuit intégré 74283 en complétant le tableau ci-après. » (p.54)

| Désignation | N° de broche | Fonction |
| --- | --- | --- |
| A(0…3) | …… | Bits de l'opérande A |
| B(0…3) | 6, 2, 15, 11 | …… |
| C0 | …… | Retenue à l'entrée |
| C4 | …… | …… |
| S(0…3) | …… | Bits du résultat de l'addition en binaire |

1.5. « Le circuit intégré 74283 fait partie de la famille TTL. Proposer une référence de circuit intégré de la famille C-MOS assurant la même fonction que le circuit 74283 puis préciser sa tension d'alimentation. » ……

**2. Mise en cascade des circuits intégrés 74283** (p.54) : « On désire étendre les nombres Nc et Na à 8 bits lors de la réalisation de la fonction FP1 avec le circuit intégré 74283. »

2-1. « Donner le nombre de circuits intégrés 74283 nécessaires pour effectuer cette opération. » ……

2-2. « Compléter sur la figure 5 le schéma de câblage correspondant. » — **Figure 5** : interrupteurs b0..b7 (Na) et a0..a7 (Nc) depuis Vcc, réseaux 8 x 10K à la masse ; deux 74HC283 (U1 à droite, U2 à gauche). Déjà tracés : a0..a7 vers les entrées A de U1 et U2 ; sorties S0..S3 de U1 et U2 vers les LED (9 x 220 ; LED C8, S7…S0 : « Nt »). À compléter : liaisons des b0..b7 vers les entrées B (amorces en pointillés), C0, C4, liaison C8 ; une masse est dessinée près de la broche 7 de U1.

2.3. « En petits groupes : A l'aide d'un logiciel de simulation, d'un simulateur ou d'une maquette, câbler le montage de la figure 5 et vérifier son fonctionnement en complétant les tableaux ci-après pour Nc = 41(10) et Na = 66(10). »

Tableaux à compléter (p.55), toutes cases vides (……) : « Nc » a7 a6 a5 a4 a3 a2 a1 a0 ; « Na » b7 b6 b5 b4 b3 b2 b1 b0 ; « Nt » C8 S7 S6 S5 S4 S3 S2 S1 S0.

**3. Mise en œuvre d'une solution à base de microcontrôleur** (p.55) :

> Une solution programmée peut être envisagée pour déterminer la distance autonomie totale Nt à partir des valeurs de Nc (distance relative à un complément de carburant) et Na (distance autonomie initiale). On propose d'utiliser le microcontrôleur 16F877A et le langage MikroC comme langage de programmation. On suppose que les nombres Nc et Na sont des mots binaires à 8 bits chacun et que Nt est un mot binaire à 9 bits (le neuvième bit étant la retenue sortante du résultat de l'addition des nombres Nc et Na). On donne à la figure 6 le schéma de simulation relatif à cette application.

**Figure 6** : PIC16F877A (U1) ; Nt sur 9 voyants (barre) : poids fort sur RA0 (broche 2), les 8 autres sur RB0..RB7 (33–40) ; Nc (8 bits) sur RC0..RC7 (15, 16, 17, 18, 23, 24, 25, 26) ; Na (8 bits) sur RD0..RD7 (19, 20, 21, 22, 27, 28, 29, 30).

3.1. « L'affichage du résultat de l'addition des nombres Nc et Na est en binaire. Compléter, en MikroC, le programme ci-après. » (p.55–56)

```c
int  Nt;                                   // Déclaration de la variable Nt
char Na ……………………;                          // Déclaration de la variable Na
…………………… at PORTC;                          // Déclaration de la variable Nc
void main() {                              // Début du programme principal

TRISC=0x……; TRISD=0x……;                    // Configuration des registres
TRISA.B0=…… ; TRISB=……;

PORTB=……;   ……………=0;                        // Initialisation des portB et portA
while (1) {                                // Début de la boucle tant que
 Nt= ………………………………;                          // Calcul du nombre Nt

 PORTB=……; …………=Nt >>8 ;                    /* Affichage de la valeur de Nt en binaire sur 9 bits */
 }                                         // Fin de la boucle tant que
}                                          // Fin du programme principal
```

3.2. « En petits groupes : Saisir le programme précédent à l'aide du compilateur MikroC puis simuler son fonctionnement à l'aide d'un logiciel de simulation. » 3.3. « Sur maquette d'expérimentation, vérifier le fonctionnement du système. » (photo d'une maquette de développement, p.56).

**4. Mise en œuvre de la fonction FP1 par le circuit intégré 4560** (p.56–58) : « La fonction FP1 est assurée maintenant par le circuit intégré 4560. On donne à la figure 7 le schéma de câblage correspondant. »

4.1. « A l'aide d'un logiciel de simulation, d'un simulateur ou d'une maquette, câbler le montage de la figure 7 et vérifier le fonctionnement du circuit intégré 4560. »

**Figure 7 (p.57)** : interrupteurs a0..a3 (Nc) → A1..A4 (broches 15, 1, 3, 5) du **4560** (U2) ; b0..b3 (Na) → B1..B4 (14, 2, 4, 6) ; interrupteur C0 → CI (7) ; tirages 4 x 10K et 5 x 10K ; S1..S4 (13, 12, 11, 10) et CO (9) → LED S0..S3, C4 (5 x 220) « Nt ». Deux décodeurs **4511** (A 7, B 1, C 2, D 6, LT 3, BI 4, LE/STB 5 ; QA..QG : 13, 12, 11, 10, 9, 15, 14 ; 7 x 220 → afficheur 7 segments) : « Unités » reçoit S1..S4 ; « Dizaines » reçoit CO sur A, B C D à la masse ; LT et BI à Vcc, LE à la masse. Encadré « NB : On peut utiliser des afficheurs BCD » (CO sur le bit de poids faible des dizaines, S1..S4 sur les unités).

4.2. « Compléter le tableau ci-dessous : » (opérande S = sortie de U2 : 4560)

| C0 | a3 | a2 | a1 | a0 | b3 | b2 | b1 | b0 | C4 | S3 | S2 | S1 | S0 | Dizaines | Unités |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | …… | …… | …… | …… | …… | …… | …… |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 1 | 1 | …… | …… | …… | …… | …… | …… | …… |

4.3. « Déduire le rôle du circuit intégré 4560. » ……

4.4. « Identifier les différentes broches du circuit intégré 4560 en complétant le tableau suivant : »

| Désignation | N° de broche | Fonction |
| --- | --- | --- |
| A(1…4) | 15, 1, 3, 5 | Bits de l'opérande A en BCD |
| B(1…4) | …… | …… |
| CI | …… | Retenue à l'entrée |
| CO | …… | …… |
| S(1…4) | …… | Bits du résultat de l'addition en BCD |

4.5. « Compléter le schéma de câblage de la figure 8 afin d'additionner en BCD deux nombres Na et Nc à deux digits chacun. » — **Figure 8 (p.58)** : interrupteurs b0..b7 (Na), a0..a7 (Nc), réseaux 8 x 10K ; deux 4560 (U1 à droite, U2 à gauche) ; trois décodeurs 4511 avec afficheurs « Centaines », « Dizaines », « Unités » (7 x 220). Déjà tracés : a0..a3 → A1..A4 de U1, b4..b7 → B1..B4 de U2 ; les autres liaisons sont à compléter (amorces en pointillés pour a4..a7 et b0..b3).

5. « Par pair, récapituler les nouveaux savoirs » : 8 lignes pointillées.

##### Activité 3 — Étude de la fonction FP2 (p.58–61)

QR « Aide à l'activité 3 ».

**1. Mise en œuvre avec le circuit intégré 74283** (p.58) :

> La distance restante à parcourir Nr s'exprime par la relation suivante: Nr = Nt – Np

1.1. « Donner l'expression de Nr en utilisant la notation en complément à 2. » ……

1.2. « Compléter le schéma de câblage donné à la figure 9 pour obtenir la distance restante à parcourir Nr (utiliser un format à 8 bits y compris le bit de signe). »

**Figure 9 (p.59)** : interrupteurs b0..b7 (Np) et a0..a7 (Nt), réseaux 8 X 10K ; deux 74283 (U1 droite, U2 gauche) ; 8 inverseurs dont les sorties sont reliées aux entrées B0..B3 des deux circuits ; a0..a7 reliés aux entrées A ; sorties S → 8 LED S0..S7 (8 X 220) « Nr ». À compléter : entrées des inverseurs (b0..b7), C0, C4.

1.3. « En petits groupes : … câbler le montage de la figure 9 et compléter le tableau ci-dessous. »

| | a7 | a6 | a5 | a4 | a3 | a2 | a1 | a0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Nt | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |

| | b7 | b6 | b5 | b4 | b3 | b2 | b1 | b0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Np | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 |

Nr : S7 S6 S5 S4 S3 S2 S1 S0 — tous à compléter (……).

**2. Mise en œuvre d'une solution à base de microcontrôleur** (p.59–60) :

> Une solution programmée peut être envisagée pour déterminer la distance autonomie restante Nr à partir des valeurs de Nt (distance autonomie totale) et Np (distance parcourue). On propose d'utiliser le microcontrôleur 16F877A et le langage MikroC comme langage de programmation. On suppose que les nombres Nt, Np et Nr sont des mots binaires à 8 bits chacun. On donne à la figure 10 le schéma de simulation relatif à cette application.

**Figure 10** : PIC16F877A ; Nr (8 voyants) sur PORTB (RB0..RB7, broches 33–40) ; Nt (8 bits) sur PORTC (RC0..RC7) ; Np (8 bits) sur PORTD (RD0..RD7). [erreur source] : les 8 fils de Nr sont imprimés légèrement décalés par rapport aux broches RB0..RB7 (aucun fil exactement en face de la broche 33) ; les 8 bits de Nr occupent bien tout le PORTB.

2.1. « En petits groupes : L'affichage du résultat de la soustraction des nombres Nt et Np est en binaire. Compléter, en MikroC, le programme suivant : »

```c
char ………………………… ;            // Déclaration de la variable Nr
char ………………………… ;            // Déclaration de la variable Nt
……………… Np at PORTD ;           // Déclaration de la variable Np
void main() {

TRISB=…………… ; TRISC=0x……… ;    // Configuration des registres
TRISD=0x……………… ;

……………………… ;                    // Initialisation du portB à 0
while (1) {                     // Boucle infinie
……………………… ;                    // Calcul du nombre Nr
……………………… ;                    // Affichage en binaire de la valeur de Nr
}                               // Fin boucle infinie
}                               // Fin du programme
```

2.2. « Saisir le programme précédent … MikroC … simuler son fonctionnement … » 2.3. « Sur maquette d'expérimentation, vérifier le fonctionnement du système. » (p.61)

3. « En petits groupes, synthétisons les nouveaux savoirs » : lignes pointillées (p.61).

##### Activité 4 — Étude de la fonction FP3 (p.61–65)

QR « Aide à l'activité 4 ».

**1. Mise en œuvre du circuit intégré 7485** (p.61) : « La fonction FP3 est assurée par le circuit intégré 7485. On donne à la figure 11 le schéma de câblage correspondant. »

**Figure 11** : 74HC85 (U1) ; Nr = a0..a3 → A0..A3 (10, 12, 13, 15) ; Nm = b0..b3 → B0..B3 (9, 11, 14, 1) ; entrées de cascade A<B (2), A=B (3), A>B (4) reliées à trois interrupteurs (A<B, A=B, A>B) depuis Vcc ; tirages 4 x 10K (a) et 6 x 10K (b0..b3 et les trois interrupteurs de cascade, 7 résistances dessinées [sic] [erreur source]) ; sorties QA<B (7), QA=B (6), QA>B (5) → LED Q(A<B), Q(A=B), Q(A>B) avec 3 x 220. Vignettes « THUMB SWITCH-HEX » Nr et Nm (F).

1.1. « En petits groupes : A l'aide d'un logiciel de simulation, d'un simulateur ou d'une maquette, câbler le montage donné à la figure 11 et vérifier le fonctionnement du circuit 7485. »

1.2. « Compléter le tableau ci-après par l'état logique des sorties QA>B, QA=B et QA<B. » (p.62)

| a3 | a2 | a1 | a0 | b3 | b2 | b1 | b0 | A>B | A=B | A<B | Q(A>B) | Q(A=B) | Q(A<B) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 1 | …… | …… | …… |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 1 | …… | …… | …… |
| 0 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | …… | …… | …… |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | …… | …… | …… |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | …… | …… | …… |
| 1 | 0 | 1 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | …… | …… | …… |

(a = opérande A (Nr), b = opérande B (Nm) ; A>B, A=B, A<B = entrées de mise en cascade.)

1.3. « Déduire le rôle du circuit intégré 7485. » ……
1.4. « Comparer les résultats trouvés précédemment avec ceux figurant sur la fiche technique du circuit intégré 7485 (voir "Aide à l'activité 4"). » ……
1.5. « Compléter les phrases suivantes par les termes: entrées de mise en cascade ; des sorties ; logique haut. » — « D'après les résultats obtenus et la fiche technique du circuit intégré 7485, si (A3=B3) et (A2=B2) et (A1=B1) et (A0=B0), l'état …… dépend de l'état logique des ……. » / « La sortie QA=B (broche 6) ne prend 1 que si l'entrée de mise en cascade A=B (broche 3) est au niveau ……. »
1.6. « Identifier les différentes broches du circuit intégré 7485 en complétant le tableau suivant : »

| Désignation | N° de broches | Fonction |
| --- | --- | --- |
| A(0…3) | 10, 12, 13,15 | Bits de l'opérande A |
| B(0…3) | …… | …… |
| A<B, A=B, A>B | …… | …… |
| QA<B, QA>B, QA=B | …… | …… |

1.7. « Le circuit intégré 7485 fait partie de la famille TTL. Proposer une référence de circuit intégré de la famille C-MOS assurant la même fonction que le circuit 7485. » ……

**2. Mise en cascade des circuits intégrés 7485** (p.62) : « On désire étendre les nombres Nr et Nm à 8 bits lors de la réalisation de la fonction FP3 avec le circuit intégré 7485. » 2.1. « Donner le nombre de circuits intégrés 7485 nécessaires pour effectuer cette opération. » …… 2.2. « Compléter le schéma de câblage de la figure 12 correspondant. »

**Figure 12 (p.63)** : interrupteurs b0..b7 (Nm), a0..a7 (Nr), réseaux 8 x 10K ; deux 7485 (U1 à droite, U2 à gauche). Déjà tracés : a0..a3/b0..b3 → U1, a4..a7/b4..b7 → U2 ; sortie QA<B (7) de U2 → LED « Voyant témoin » + 220 à la masse. Un symbole Vcc et un symbole masse sont placés près des entrées de cascade de U1. À compléter : entrées de cascade et liaisons entre U1 et U2.

2.3. « En petits groupes : … câbler le montage de la figure 12 et vérifier son fonctionnement en complétant le tableau suivant pour Nr = 71(10) et Nm = 30(10) puis pour Nr = 25(10) et Nm = 30(10). » — tableau vide à 2 lignes : a7…a0 (Nr) | b7…b0 (Nm) | Sortie « Voyant témoin ».

**3. Mise en œuvre d'une solution à base de microcontrôleur** (p.63–65) :

> On se propose de compléter le programme ci-après assurant la comparaison de deux mots binaires Nr et Nm à 8 bits chacun et d'afficher le résultat sur trois diodes LEDs : H1, H2 et H3. ♦ Si Nr > Nm alors H1=1, H2=0 et H3=0. ♦ Si Nr = Nm alors H1=0, H2=1 et H3=0. ♦ Si Nr < Nm alors H1=0, H2=0 et H3=1. Une entrée de validation EV est reliée à la broche RE0 permet d'autoriser la comparaison. (p.63)

**Figure 13 (p.64)** : PIC16F877A ; H1 sur RA0 (2), H2 sur RA1 (3), H3 sur RA2 (4) ; EV sur RE0 (8) ; Nr sur RB0..RB7 (33–40) ; Nm sur RC0..RC7.

3.1. « En se référant à la description du fonctionnement du comparateur et à la figure 13, compléter le programme ci-dessous par les instructions convenables afin d'assurer la comparaison des deux nombres Nr et Nm et de commander les LEDs H1, H2 et H3. » (p.64–65)

```c
char Nr at ……………… ;
char Nm ……………… ;
……………… at PORTA.B0 ;        // Déclaration des variables
sbit  H2  at  PORTA.B1 ;     // Nr, Nm, H1, H3 et EV
……………… at PORTA.B2 ;
……………… at PORTE.B0 ;
void main()
{                            // Début du programme
……………… ; ……………… ;            // Configuration des portB et portC en entrées
……………… ; ADCON1=7 ;          // Configuration du portE en entrées numériques
……………… ;                    // Configuration du portA en sorties
……………… ;                    // Initialisation du portA à 0
while (1)                    // Boucle infinie
{                            // Début de la boucle infinie
while(EV==1) {               // Tanque EV=1
if (…………………)
 {H1=0; H2=1; H3=0;}         // Commande de H2
if (…………………)
{H1=1; H2=0; H3=0;}          // Commande de H1
if (…………………)
{H1=0; H2=0; H3=1;}          // Commande de H3
}}}                          // Fin du programme
```

3.2. « Saisir le programme précédent à l'aide du compilateur MikroC puis simuler… » 3.3. « Sur maquette d'expérimentation, vérifier le fonctionnement du système. » (p.65)

#### II — Gestion d'autres fonctions électroniques dans une voiture (p.65–70)

##### Activité 5 — Étude de la fonction multiplexage (p.65–67)

QR « Vidéo2 TH2_seq1 ».

**J'observe l'objet d'apprentissage** (p.65), verbatim :

> De nos jours, les fonctions électroniques sont très présentes dans les véhicules. L'ajout de fonctions nécessite plus de câblages. L'augmentation du nombre de fonctions électroniques (options) dans l'automobile engendre l'augmentation du nombre de fils. Le schéma classique de câblage par une communication entre boîtiers électroniques peut embarquer plus de 4000 mètres de fils d'où la nécessité d'adopter une solution pour réduire le nombre de fils et minimiser le poids.

> **Problématique :** Quelle solution électronique utilisée pour répondre à ce besoin?

« En petits groupes : Essayons de répondre aux questions suivantes : Comment simplifier l'architecture électrique des véhicules? Comment augmenter le nombre de fonctions et réduire le nombre de câbles? Par quel moyen peut-on regrouper plusieurs fonctions électroniques (options) dans un seul boîtier? »

**1. Etude comparative entre le câblage classique et le câblage multiplexé** (p.65) : « La figure 14 représente le schéma synoptique de deux solutions proposées » — **Figure 14** : « Câblage conventionnel » (8 interrupteurs depuis Vcc, chacun relié par son propre fil à une LED) ; « Câblage multiplexé » (8 interrupteurs → Calculateur ; un seul fil ; Calculateur → 8 LED).

**1.1. Etude du câblage conventionnel** (p.66) : « La figure 15 représente un exemple de schéma de câblage classique de quelques fonctions électroniques dans une voiture. »

**Figure 15** : boutons BT0..BT7 depuis Vcc (résistances R0..R7 à la masse) ; « 8 fils conducteurs » ; BT0..BT5 → LED D0..D5 (R00..R05 à GND ; pictogrammes : clignotant gauche, clignotant droit, feu antibrouillard, trois voyants rouges) ; BT6 (bouton-poussoir) → relais RL2 (12 V, « Klaxon », BAT2 12 V) ; BT7 → relais RL1 (12 V, « Essuie-glace » : moteur 12 V, BAT1 12 V). « Déterminer : a- Le nombre des entrées : …… b- Le nombre des sorties : …… c- Le nombre de fils conducteurs reliant les entrées aux sorties : …… »

**1.2. Etude du câblage multiplexé** (p.66) : « La figure 16 représente un exemple de schéma de câblage multiplexé assurant les fonctions électroniques obtenues par la figure 15. »

**Figure 16** : horloge H → CKB (1) d'un **74LS93** (U3 ; CKA 14 non relié ; R0(1) 2 et R0(2) 3 à la masse) ; QB (9), QC (8), QD (11) → entrées de sélection A, B, C du multiplexeur et du démultiplexeur. **MUX 74151** (U1) : E (7) à la masse ; A 11, B 10, C 9 ; X0..X7 (4, 3, 2, 1, 15, 14, 13, 12) ← BT0..BT7 ; Y (5) → « 1 fil conducteur » ; $\overline{Y}$ (6) non reliée. **DMUX 74138** (U4) : A 1, B 2, C 3 ; E1 (6) ← Y du MUX ; E2 (4), E3 (5) à la masse ; sorties actives à l'état bas Y0..Y7 (15, 14, 13, 12, 11, 10, 9, 7) ; Y0..Y5 → D0..D5 (R00..R05 à Vcc) ; Y6 → relais RL2 (klaxon) ; Y7 → relais RL1 (essuie-glace), bobines à Vcc. « a- Déterminer : Le nombre des entrées : …… ; des sorties : …… ; de fils conducteurs reliant les entrées aux sorties : …… »

b- « Prélever la référence des deux circuits U1 et U4 et préciser le nombre des entrées et des sorties de chacun d'eux. » (p.67) — Référence de U1 : …… ; Nombre d'entrées de données : …… ; Nombre de sortie(s) : …… ; Référence de U4 : …… ; « Nombre d'entrée : 1 (E1) ; » Nombre de sorties : ……
c- « Préciser l'avantage du deuxième montage (figure 16) par rapport au premier (figure 15). » ……

(Pas de page « Résumé » de cours pour le multiplexage : voir la remarque p.49.)

##### Activité 6 — Mise en œuvre du circuit intégré 74151 (p.67–68)

QR « Aide à l'activité 6 ». En petits groupes.

1. « Câbler le montage ci-dessous (figure 17) sur un simulateur numérique ou le saisir à l'aide d'un logiciel de simulation puis observer son fonctionnement. »

**Figure 17** : **74HC151** (U2) ; BT0..BT7 (Vcc) → X0..X7 (broches 4, 3, 2, 1, 15, 14, 13, 12), 8 x 10K à la masse ; interrupteurs A, B, C → A 11, B 10, C 9 (3 x 10K) ; $\overline{E}$ (7) à la masse ; Y (5) → LED S + 220 ; $\overline{Y}$ (6) non reliée. Photo « Simulateur logique ».

2. « Compléter la table de fonctionnement ci-dessous. »

| CBA | BT7 | BT6 | BT5 | BT4 | BT3 | BT2 | BT1 | BT0 | S |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 000 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | … |
| 001 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | … |
| 010 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | … |
| 011 | 1 | 1 | 1 | 1 | 0 | 1 | 1 | 1 | … |
| 100 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | … |
| 101 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | … |
| 110 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | … |
| 111 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | … |

3. « Mettre l'entrée $\overline{E}$ au niveau logique 1, manipuler A, B et C et déduire le rôle de cette entrée. » (p.68) ……
4. « Compléter les phrases ci-dessous par l'un des termes suivants afin d'identifier le rôle des broches du circuit intégré 74151 : entrées de données ; entrées de sélection ; sortie du circuit 74151. » — A, B et C : …… ; X0, X1, X2, X3, X4, X5, X6, X7 : …… ; Y : ……
5. « Conclure sur le rôle du circuit Intégré 74151 en complétant le paragraphe ci-dessous par les termes suivants : la sortie Y ; multiplexeur ; sélection ; commutateur ; combinatoire ; 2³ entrées de données ; X0 ; 010 ; X1 ; sortie. »
> Le circuit intégré 74151 est un circuit …… utilisé pour aiguiller 8 = …… vers une seule ……. Suivant l'état des 3 entrées de …… (CBA), …… recopie l'une des entrées de données X0 ou …… jusqu'à X7. Le circuit intégré 74151 est appelé …… 8 vers 1 (Mux 8 vers 1). (p.68)

Exemples : « Si CBA = 000 alors Y = …… ; Si CBA = …… alors Y = X2. » — « Le multiplexeur joue le rôle d'un …… à plusieurs positions orientant ainsi une information d'entrée parmi plusieurs vers la sortie. »

6. « Compléter l'équation logique de la sortie Y du multiplexeur 8 vers 1 en fonction des entrées de données et de sélection. » — $Y = \overline{C}.\overline{B}.\overline{A}.X_0$ + …… + …… + …… + …… + …… + …… + $C.B.A.X_7$

##### Activité 7 — Mise en œuvre du circuit intégré 74138 (p.68–70)

QR « Aide à l'activité 7 ». En petits groupes.

1. « A l'aide d'une maquette, d'un simulateur ou d'un logiciel de simulation, câbler le logigramme de la figure 18. »

**Figure 18 (p.69)** : **74HC138** (U1) ; interrupteurs A, B, C (Vcc, 3 x 10K) → A 1, B 2, C 3 ; E1 (6) à Vcc ; E2 (4), E3 (5) à la masse ; Y0..Y7 (15, 14, 13, 12, 11, 10, 9, 7, actives à 0) → LED Q0..Q7, 8 x 220 à la masse.

2. « Vérifier le fonctionnement du montage précédent en complétant le tableau ci-dessous. (La sortie active prend un niveau logique 0). »

| CBA | 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Sortie active | Q0 | …… | …… | …… | …… | …… | …… | …… |

Note : avec des sorties actives à 0 et les LED câblées vers la masse (cathode côté résistance), la LED de la sortie « active » est éteinte et les sept autres allumées (observation de lecteur, non dite par le manuel).

3. « Mettre l'entrée $\overline{E_2}$ au niveau logique 1, manipuler A, B et C puis conclure. » …… 4. Idem pour $\overline{E_3}$. ……
5. « Les deux entrées $\overline{E_2}$ et $\overline{E_3}$ permettent de …… le circuit. Ce sont des entrées de …… actives au niveau ……. »
6. « … identifier le rôle des broches du circuit intégré 74138 : entrée de donnée ; entrées de sélection ; sorties du circuit 74138 ; entrées de validation. » — A, B, C : …… ; Y0…Y7 : …… ; $\overline{E_2}$, $\overline{E_3}$ : …… ; E1 : ……
7. (p.70) « Conclure sur le rôle du circuit Intégré 74138 en complétant le paragraphe ci-dessous par les termes suivants : une sortie ; l'entrée de donnée ; démultiplexeur ; 3 entrées de sélection; combinatoire; commutateur ; entrées de validation ; multiplexage. »
> Le circuit intégré 74138 est un circuit …… utilisé pour aiguiller …… E1 vers l'une des huit sorties Y0, Y1, Y2,..., Y7. Selon l'état logique des …… (CBA), …… parmi les huit est active. Exemples : ♦ Si CBA = 000 alors Y0 = 0 (Seule la sortie Y0 est active) ; ♦ Si CBA = 010 alors Y2 = 0 (Seule la sortie Y2 est active). Les deux entrées $\overline{E_2}$ et $\overline{E_3}$ permettent de valider le circuit. Ce sont des ……. Le circuit intégré 74138 est appelé …… 1 vers 8 (DMUX 1 vers 8). Il joue le rôle d'un …… à plusieurs positions orientant ainsi l'information d'entrée vers une sortie choisie. Le démultiplexage est la fonction inverse du ……. (p.70)

#### III — Mise en œuvre d'une unité arithmétique et logique (U.A.L) (p.70–73)

##### Activité 8 — Mise en œuvre du circuit intégré 74381 (p.70–72)

QR « Aide à l'activité 8 ».

> Le calculateur (figure 19) assurant le pilotage et le contrôle des fonctions électroniques dans une voiture est généralement construit autour d'une Unité Arithmétique et Logique (U.A.L). Cette unité permet d'effectuer des opérations de calcul arithmétiques (addition, soustraction, …) et des opérations logiques (ET, OU, XOR, …). (p.70)

**Figure 19** : photo « Calculateur ».

1. « En petits groupes : … câbler le logigramme de la figure 20. »

**Figure 20 (p.71)** : **74LS381** (U1) ; A0..A3 (broches 3, 1, 19, 17) et B0..B3 (4, 2, 18, 16) par interrupteurs depuis Vcc (8 x 10K) ; Cn (15), S0 (5), S1 (6), S2 (7) par interrupteurs (4 x 10K) ; F0..F3 (8, 9, 11, 12) → LED F0..F3 (4 x 220) ; $\overline{G}$ (13), $\overline{P}$ (14) non reliées.

2. « Compléter le tableau ci-dessous en indiquant l'état des sorties F3F2F1F0. »

| Cn S2 S1 S0 | A3 A2 A1 A0 | B3 B2 B1 B0 | F3 F2 F1 F0 | Nom de la fonction réalisée | Type de la fonction réalisée |
| --- | --- | --- | --- | --- | --- |
| 0 0 1 1 | 0 1 1 0 | 0 1 1 0 | …… | …… | …… |
| 1 0 1 0 | 1 0 0 0 | 0 1 1 1 | …… | …… | …… |
| 0 1 1 0 | 0 1 1 0 | 0 1 1 1 | …… | …… | …… |
| 1 1 1 0 | 0 1 1 0 | 0 1 1 1 | …… | …… | …… |
| 1 0 0 1 | 0 1 1 0 | 1 1 1 0 | …… | …… | …… |

3. « En se référant au document constructeur du circuit intégré 74381 : » préciser le nom et le type de la fonction réalisée ; vérifier les résultats ; « Identifier le rôle des différentes broches du circuit intégré 74381 en complétant le tableau ci-après. » (la table de fonctions du 74381 n'est pas imprimée dans le manuel : elle est renvoyée au document constructeur)

| N° de la broche | Désignation | Fonction |
| --- | --- | --- |
| …… | …… | Bits de l'opérande B |
| …… | A3 A2 A1 A0 | …… |
| …… | …… | Retenue à l'entrée |
| 5, 6, 7 | …… | …… |
| …… | F3 F2 F1 F0 | …… |

##### Activité 9 — Mise en œuvre d'une UAL à base de microcontrôleur (p.72–73)

> Le microcontrôleur de type PIC 16F877A est utilisé pour réaliser des opérations arithmétiques et logiques. Soient A et B deux mots binaires à 4 bits et F le résultat de l'opération effectuée. A = (A3A2A1A0)2 et B = (B3B2B1B0)2 et F = (C4F3F2F1F0)2 où C4 étant la retenue sortante. Les entrées de sélection des opérations à réaliser sont affectées aux bits RE0, RE1, RE2 du PORTE. On donne à la figure 21, le schéma de simulation relatif à cette application. Le tableau ci-dessous résume le fonctionnement de l'UAL à concevoir. (p.72)

**Figure 21** : PIC16F877A ; 3 « Entrées de sélection » sur RE0, RE1, RE2 (8, 9, 10) ; A sur RC0..RC3 ; B sur RD0..RD3 ; « Résultat: F » (5 voyants) sur RB0..RB4.

| RE2 | RE1 | RE0 | Opérations |
| --- | --- | --- | --- |
| 0 | 0 | 1 | A AND B |
| 0 | 1 | 0 | A OR B |
| 0 | 1 | 1 | A XOR B |
| 1 | 0 | 0 | A + B |
| 1 | 0 | 1 | A - B |
| 1 | 1 | 0 | A * B |
| 1 | 1 | 1 | A / B |

(La combinaison 000 n'est pas listée.) [erreur source] : le résultat F est limité à 5 bits (C4F3F2F1F0, RB0..RB4 seuls en sortie), alors que A * B de deux mots de 4 bits peut atteindre 225 (8 bits) ; l'affichage n'est exact que pour un produit ≤ 31.

1. « En petits groupes : En se référant au tableau qui résume le fonctionnement de l'U.A.L et au schéma de câblage (figure 21), compléter le programme en MikroC permettant de réaliser les différentes opérations arithmétiques et logiques. **N.B :** Utiliser des fonctions spécifiques (routines) pour chaque opération. »

Programme à compléter (p.73, deux colonnes) :

```c
char A,B,E,Fc;

void ET_logique ()
{ Fc= ………………………… ;    }
void OU_logique ()
{ Fc= ………………………… ;   }
void OU_exclusive ()
{Fc= ………………………… ;    }
void addition ()
{Fc= ………………………… ;    }
void soustraction ()
{Fc= …………………………;    }
void multiplication ()
{Fc= ………………………… ;    }
void division ()
{Fc= ………………………… ; }
void main()
{
  ADCON1=0x17;
// Suite du programme
TRISB=0B11100000; TRISC=255;
TRISD=255;TRISE=7;
 PORTB=0;
 while (1)
  {
   A= (PORTC & 0X0F);
   B=(PORTD & 0X0F);
   E= PORTE;
   PORTB=Fc;
   if (E==…..) ET_logique();
   if (E==…..) OU_logique();
   if (E==…..) OU_exclusive ();
   if (E==4) ……………………
   if (E==5) ……………………
   if (E==6) ……………………
   if (E==7) ……………………
  }
}
```

2. « Saisir le programme précédent à l'aide du compilateur MikroC puis simuler… » 3. « Sur maquette d'expérimentation, vérifier le fonctionnement de l'U.A.L » (photo de la maquette). (p.73)

##### Résumé — Séquence 1 « Circuits combinatoires » (p.74–77, transcription intégrale)

**1. Addition binaire** (p.74)

> Un additionneur complet 4 bits (4-bit binary full adder) permet d'additionner 2 nombres de 4 bits (A=A4A3A2A1, B=B4B3B2B1) et éventuellement la retenue à l'entrée (CI).

> A4, A3, A2, A1, B4, B3, B2, B1 et CI constituent les entrées de l'additionneur et CO, S4, S3, S2, S1 représentent les bits du résultat de l'addition en binaire (CO : retenue à la sortie représentant le bit de poids le plus fort et S1 : bit de poids le plus faible du résultat).

**Symboles** (symbole Σ, groupes P = mot A bits 0..3, Q = mot B bits 0..3, Σ = sortie 0..3, CI, CO) :
- « Additionneur complet 4 bits (Famille TTL) » : entrées du mot binaire A : A1, A2, A3, A4 ; mot B : B1…B4 ; retenue à l'entrée C0 (CI) ; sorties du mot binaire S : Σ1, Σ2, Σ3, Σ4 ; retenue à la sortie C4 (CO).
- « Additionneur complet 4 bits (Famille CMOS) » : A0…A3 ; B0…B3 ; Cin ; S0…S3 ; Cout.

**Mise en cascade de deux additionneurs à 4 bits** (p.74)

> Pour additionner deux nombres de plus de 4 bits, il faut associer en cascade plusieurs additionneurs de 4 bits. La mise en cascade consiste à relier la retenue de sortie du circuit (LSQ) avec la retenue d'entrée du circuit (MSQ).

Figure : LSQ (A = a3a2a1a0, B = b3b2b1b0, CI = Cin, sorties S3S2S1S0) ; sa CO → « cascade » → CI du MSQ (A = a7a6a5a4, B = b7b6b5b4, sorties S7S6S5S4, CO = Cout) ; « SORTIES ». Légende : « MSQ : Quartet du poids le plus fort. LSQ : Quartet du poids le plus faible. »

**2. Comparaison binaire** (p.74–75)

> Il s'agit de comparer deux nombres binaires A et B pour indiquer en sortie si A > B ; A < B ou A = B.

> Le circuit intégré 7485 est un comparateur 4 bits, c'est-à-dire qu'il effectue la comparaison de deux nombres de 4 bits chacun. De plus, il dispose de 3 entrées notées (=), (>) et (<) qui autorisent la mise en cascade de plusieurs circuits comparateurs de même type.

**Symbole** (p.75) :

> Pour le circuit intégré 7485, il faut que l'entrée (A=B) du circuit LSQ soit reliée à Vcc.

Brochage du symbole « TTL 7485 » : A0 10, A1 12, A2 13, A3 15 ; B0 9, B1 11, B2 14, B3 1 ; entrées de mise en cascade A<B 2, A=B 3, A>B 4 ; sorties de comparaison QA<B 7, QA=B 6, QA>B 5 ; « Boîtier DIL 16 broches ; Broche 16 : Vcc (tension alimentation) ; Broche 8 : GND (masse) ».

**Mise en cascade de deux comparateurs à 4 bits** : U1 : 7485 (LSQ, a3a2a1a0 / b3b2b1b0) : A<B (2) et A>B (4) à la masse, A=B (3) à Vcc ; ses sorties Q(A<B) 7, Q(A=B) 6, Q(A>B) 5 → entrées A<B 2, A=B 3, A>B 4 de U2 : 7485 (MSQ, a7a6a5a4 / b7b6b5b4) ; sorties de U2 (7, 6, 5) = « Résultat de la comparaison » A<B, A=B, A>B. Cartouche : A : a7…a0 ; B : b7…b0.

**3. Multiplexage** (p.75)

> Le multiplexage consiste à envoyer sur une même ligne de transmission des informations provenant de sources différentes.

> Le multiplexeur désigné généralement par (MUX) est un circuit logique ayant plusieurs entrées de données (N) et une seule sortie communiquant ces données.

> L'aiguillage de l'entrée de données désirée vers la seule sortie est conditionné par la combinaison de (n) entrées de sélection (appelées aussi entrées d'adresse ou d'aiguillage). Avec N = 2ⁿ.

« Exemple : Mux 4 vers 1 » : symbole MUX (4 vers 1) D0..D3, sélection BA, sortie Y ; équivalent : commutateur rotatif commandé par BA. « Si BA = 00 alors Y = D0 ; Si BA = 01 alors Y = D1 ; Si BA = 10 alors Y = D2 ; Si BA = 11 alors Y = D3 ».

**4. Démultiplexage** (p.75–76)

> Le démultiplexage consiste à aiguiller une information série provenant d'une seule et unique entrée vers des sorties différentes.

> Le démultiplexeur (DMUX) est un circuit logique ayant une entrée de données et plusieurs sorties (N).

> L'aiguillage de la donnée vers l'une des (N) sorties est conditionné par la combinaison de (n) entrées de sélection (appelées aussi entrées d'adresse ou d'aiguillage). Avec N = 2ⁿ.

« Exemple : Dmux 1 vers 4 » (p.76) : entrée D, sélection BA, sorties Y0..Y3 ; commutateur équivalent. « Si BA = 00 alors Y0 = D ; 01 alors Y1 = D ; 10 alors Y2 = D ; 11 alors Y3 = D ».

**5. Multiplexage & Démultiplexage** (p.76) : MUX (4 vers 1) D0..D3 → une ligne → DMUX (1 vers 4) Y0..Y3, sélection BA commune. « Si BA = 00 alors Y0 = D0 ; 01 alors Y1 = D1 ; 10 alors Y2 = D2 ; 11 alors Y3 = D3 ».

**Où cela se produit ?**

> Transmission sur fibre optique : Découpage en temps entre les différentes connexions.

(Figure : « Support cuivre » → MUX → « Fibre optique » → DEMUX → « Support cuivre ».)

> Multiplexage dans les automobiles : En exploitant le multiplexage, les constructeurs ont pu diminuer la quantité de câbles présents dans une voiture.

(Deux voitures en transparence : câblage dense / câblage réduit.)

> Multiplexage dans les réseaux de télécommunication : L'interconnexion IP utilise le multiplexage et le démultiplexage dans les réseaux télécoms.

(Figure : un nuage central relié par des flèches doubles à des ordinateurs, téléphones et serveurs.)

**6. Unité Arithmétique et Logique** (p.77)

> L'Unité Arithmétique et Logique ( U.A.L ou A.L.U: Arithmetic and Logic Unit) est un circuit combinatoire capable d'effectuer une grande variété d'opérations logiques et arithmétiques.

> L'U.A.L existe sous forme de circuit intégré indépendant, ou integrée dans d'autres circuits numériques spécialisés tels que les microprocesseurs ou les microcontrôleurs.

> L'unité arithmétique et logique, dispose de : Deux entrées de données A et B sur lesquelles on présente les données à traiter, «les opérandes». Une sortie F donnant le résultat de l'opération effectuée. Des entrées de sélection permettant le choix de l'opération à effectuer. Un indicateur donnant l'état du résultat après exécution de l'opération. (Drapeau qui indique s'il ya eu une erreur : division par zéro , résultat négatif, dépassement de capacité...)

**Symbole & brochage** : symbole UAL (données B et A, entrée de sélection, indicateur, résultat F). Brochage 74381 (20 broches) : 1 A1, 2 B1, 3 A0, 4 B0, 5 S0, 6 S1, 7 S2, 8 F0, 9 F1, 10 GND ; 11 F2, 12 F3, 13 $\overline{G}$, 14 $\overline{P}$, 15 Cn, 16 B3, 17 A3, 18 B2, 19 A2, 20 VCC. QR « Evaluation TH2 » (p.77).

##### Je réalise mon projet (p.78)

> On propose 4 exemples de projets à réaliser et à mettre en œuvre. **Remarque :** Ces projets sont à titre indicatif. Les élèves peuvent choisir leur propre projet ou bien l'enseignant peut fournir d'autres projets. (p.78)

> **Projet n°1 :** Gérer l'autonomie de distance d'une voiture et assurer les fonctions FP1, FP2 et FP3. Envisager une solution câblée (voir le schéma synoptique donné à la figure 2 et le schéma de câblage donné à la figure 3). **Projet n°2 :** Gérer l'autonomie de distance d'une voiture et assurer les fonctions FP1, FP2 et FP3. Envisager une solution programmée (voir le schéma synoptique donné à la figure 2 et le schéma de câblage donné à la figure 22). **Projet n°3 :** Réaliser et mettre en œuvre une carte électronique à base de microcontrôleur simulant les fonctions d'une UAL élémentaire (se limiter, au maximum, à quatre opérations). **Projet n°4:** Réaliser et mettre en œuvre une carte électronique à base de microcontrôleur décrivant la fonction comparaison binaire.

> **Cahier de charges du projet N°02 :** La carte électronique donnée à la figure 22 est à base du microcontrôleur de type PIC 16F877A qui assure : - l'addition des deux nombres (NC) et (Na) pour établir le nombre (Nt), - la soustraction des nombres (Nt) et (Np) pour retrouver le nombre (Nr), - la comparaison des nombres (Nr) et (Nm) afin d'actionner le voyant témoin si (Nr)< (Nm), - l'affichage du nombre (Nr) sur trois afficheurs à 7 segments. (p.78)

**Figure 22 (carte électronique, p.78)** : PIC16F877A ; Na (a0..a7) sur RB0..RB7 ; Nc (c0..c7) sur RC0..RC7 ; Np (p0..p7) sur RD0..RD7 (interrupteurs vers Vcc, tirages à la masse) ; RA0..RA3 → entrées A..D d'un décodeur **7447** (BI/RBO, RBI, LT à Vcc ; QA..QG, 7 x 220) → 3 afficheurs 7 segments « Centaines, Dizaines, Unités » multiplexés ; RE0, RE1, RE2 → (1k) bases de trois transistors **2N2907** (émetteurs à Vcc, collecteurs vers les communs des afficheurs Unités, Dizaines, Centaines resp.) ; RA5 → « Lampe temoin » + résistance à la masse.
Note : aucune entrée pour Nm n'est dessinée sur la figure 22 (la valeur minimale serait à fixer dans le programme — le manuel ne le dit pas).
QR « Projet n°1 » à « Projet n°4 ».

##### Grille d'auto-évaluation — Thème 2 (p.79)

Degrés d'appréciation : 5 Excellent, 4 Très bien, 3 Passable, 2 Insuffisant, 1 Faible (jauges 98 %, 85 %, 50 %, 35 %, 15 %). Cases vides.

**Compétences disciplinaires attendues**
- **CD 1.5** : Résoudre un problème de logique combinatoire. — J'ai réussi à identifier un circuit combinatoire.
- **CD 2.5** : Réaliser un montage à base de circuits combinatoires et analyser le fonctionnement — J'ai réussi à analyser un circuit combinatoire. / à mettre en œuvre un circuit combinatoire intégré. / à mettre en œuvre une solution programmée.
- **CD 3.5** : Lire et décoder le schéma du circuit de commande d'un système combinatoire et en rendre compte. — J'ai réussi à lire / à décoder le schéma d'un circuit de commande d'un système combinatoire.

**Les compétences de vie et les éducations à…** : J'ai bien travaillé avec les autres en comprenant et en respectant leur diversité. / J'ai appris à prendre les décisions d'une manière efficace. / J'ai exprimé mes idées d'une manière claire, courte et dans un langage adapté à mes différents interlocuteurs.

##### Bornes de scope observées — Séquence 1 « Circuits combinatoires » (p.50–79)

**INCLUS** : additionneur binaire 4 bits (74283, p.53–54, 74) et mise en cascade (p.54, 74) ; additionneur BCD 4560 et affichage par décodeur 4511 (p.56–58) ; soustraction en complément à 2 avec 74283 + inverseurs, format 8 bits avec bit de signe (p.51, 58–59) ; comparateur 4 bits 7485 et cascade (p.61–63, 74–75) ; multiplexage/démultiplexage : 74151 (Mux 8 vers 1, équation de Y), 74138 (DMUX 1 vers 8, validation), câblage multiplexé (p.65–70, 75–76) ; U.A.L 74381 (p.70–72, 77) ; solutions programmées MikroC sur PIC16F877A (addition p.55–56, soustraction p.59–60, comparaison p.63–65, UAL p.72–73) ; équivalents TTL/CMOS (p.54, 62) ; circuits 74LS93 (vu seulement comme générateur d'adresses, p.66), 7447 et multiplexage d'afficheurs (seulement sur la figure 22 du projet, p.78).

**EXCLU** (constaté dans la plage) : pas de synthèse de fonctions combinatoires (tables de Karnaugh, simplification) ; pas de structure interne en portes de l'additionneur/comparateur (ni demi-additionneur) ; pas de réalisation de fonctions logiques à l'aide d'un multiplexeur ; pas de codeurs/transcodeurs étudiés pour eux-mêmes (le terme « transcodeur » n'est qu'un distracteur p.52) ; la table de fonctions du 74381 n'est pas imprimée ; aucun rappel écrit sur le complément à 2 ni sur le BCD (le Résumé ne traite ni la soustraction ni le BCD). Remarque officielle p.49 : « Les circuits combinatoires ne feront pas l'objet d'un cours. Ils seront utilisés selon l'application. » (un « Résumé » p.74–77 existe néanmoins).

**Incertitudes** : entrées des inverseurs de la figure 9 et emplacements exacts des points de connexion des figures 5, 8, 12 (schémas à compléter) décrits au niveau fonctionnel ; couleur/brochage de la roue codeuse non lisible (sans enjeu).

### Thème 3 — Logique séquentielle (p.80–123)

#### Ouverture du thème 3 (p.80) — « FONCTION TRAITER »

> Le thème «Logique séquentielle» permettra aux apprenants d'approfondir leurs savoirs et savoir-faire relatifs à la résolution de problèmes de logique séquentielle, d'enrichir, davantage, leurs habiletés relatives à la conception, la réalisation et l'exploitation de systèmes séquentiels. (p.80)

**COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES ATTENDUES** :
> CD 1.5 — Résoudre un problème de logique séquentielle. CD 2.5 — Réaliser un montage à base de circuits séquentiels et analyser le fonctionnement. CD 3.5 — Lire et décoder le schéma du circuit de commande d'un système séquentiel et en rendre compte.

**COMPÉTENCES DE VIE VISÉES** : Résolution de problèmes. Prise de décision. Communication.

**LOGIQUE SEQUENTIELLE** :
> 1. PRÉREQUIS : Systèmes séquentiels. Fonction comptage. GRAFCET. Mise en oeuvre d'une solution programmée.
> 2. SAVOIRS ET SAVOIR-FAIRE NOUVEAUX : * Compteurs/Décompteurs integrés synchrones : Fonction comptage/décomptage. Outil de description. Mise en cascade. Applications: Solution câblée. Solution programmée. * GRAFCET synchronisé : GRAFCET de Conduite. Grafcets de Tâches. Synchronisation de grafcets.
> 3. CONDITIONS MATÉRIELLES NÉCESSAIRES : Logiciels. Systèmes techniques. Maquettes didactiques.
> 4. CRITÈRES D'ÉVALUATION : Choix correct et argumenté d'un circuit séquentiel. Analyse réussie d'un circuit séquentiel. Identification et mise en oeuvre réussies d'un circuit séquentiel. Mise en oeuvre réussie d'une solution programmée. Coopération active. Respect total des règles de communication.

#### Contenu du thème 3 (p.81)

Même gabarit que p.49. « SÉQUENCE 1: Compteurs/Décompteurs synchrones intégrés » : Activités N° 2 à 11 ; « SÉQUENCE 2: GRAFCET synchronisé » : Activités N°2, 3, 4. CDi.j : **CD1.7, CD2.7, CD3.7** (en contradiction avec CD 1.5 / 2.5 / 3.5 de la p.80 [sic] [erreur source]). Supports : Ressources numériques, Logiciels, Microcontrôleurs, Maquettes didactiques, Ordinateurs, Vidéoprojecteur, etc… QR : « Evaluation TH3_seq1 », « Evaluation TH3_seq2 », « Projet n°01 TH3 », « Cours TH3 ».

#### Séquence 1 — Compteurs/décompteurs intégrés synchrones (p.82–103)

##### Activité 1 — Situation déclenchante : les compteurs du tableau de bord (p.82–83)

QR « Cours TH3 », « Vidéo1 TH3_seq1 ». **Support** : tableau de bord d'une voiture (**Figure 1**, photo).

**J'observe l'objet d'apprentissage** (p.82), verbatim :

> Quatre compteurs sont mis en avant sur le tableau de bord d'une voiture (figure 1): Un compteur de vitesse : Il indique la vitesse actuelle. Un compte-tours : il indique le nombre de tours par minute du moteur. Cette information permet au conducteur de savoir quand passer au rapport supérieur ou inférieur lors de la conduite d'une voiture à boîte manuelle. Un compteur kilométrique : Il indique le nombre total de kilomètres parcourus par le véhicule depuis sa mise en circulation. Souvent, ce compteur est précédé de l'abréviation « ODO » sur le tableau de bord. « ODO » est le diminutif du mot « odomètre », signifiant « distance parcourue par le véhicule». Ce compteur est très important durant toute la durée de vie de l'automobile. En effet, il permet de prévoir la prochaine visite chez le garagiste pour l'entretien du véhicule, qu'il s'agisse d'une vidange ou d'une révision. Les kilométrages à respecter pour ces entretiens sont indiqués par le constructeur du véhicule. A noter qu'en plus du nombre de kilomètres parcourus depuis le dernier entretien, il faut également surveiller la durée écoulée. Par exemple, une vidange peut être préconisée par le constructeur tous les 10 000 km ou tous les ans. Un compteur journalier : Il indique la distance parcourue depuis un certain point. Sa remise à zéro est manuelle. La plupart du temps, ce compteur est précédé du mot « Trip » sur le tableau de bord. Le conducteur du véhicule peut utiliser cette remise à zéro quand il le souhaite, en fonction de l'utilisation qu'il décide de faire de ce compteur. Il pourrait être utilisé pour calculer la distance parcourue lors d'un voyage ou la consommation de carburant.

> **Problématique :** Quand va-t-on faire une visite du garagiste pour faire l'entretien d'un véhicule et ne pas endommager son moteur? (p.83)

**J'analyse la situation — En petits groupes** (p.83)
1. Compléter par : « L'indication ; circuits ; quoi ; d'autres fonctions ; compteur ; comptage ; nombre ; solutions technologiques. » — La date de l'entretien de la voiture dépend-elle du …… de kilomètres parcourus? / …… du compteur kilométrique permet-elle de prévoir la date du prochain entretien? / Comment fonctionne un ……? / De …… un compteur à t-il besoin pour compter? / Comment réaliser la fonction ……? / Quelles sont les …… utilisées pour réaliser la fonction comptage? / Quels …… peut-on utiliser pour assurer la fonction comptage? / Y a-t-il …… pouvant être réalisées par un compteur?
2. Compléter les hypothèses par : « séquentiel ; la remise à zéro (RAZ) ; fonction ; circuits intégrés ; bascules. » — H1 « Un compteur est un circuit …… à base de ……. » ; H2 « Les compteurs sont réalisés par des …… spécifiques. » ; H3 « Les circuits intégrés réalisant la …… comptage sont dotés de plusieurs entrées telle que……. »
3. « Proposer d'autres hypothèses si elles vous paraîtront nécessaires. » ……
4. « Le plan d'action, ci-dessous, aide à la recherche des réponses argumentées aux questions posées et à la vérification des hypothèses. » : activités, recherches d'informations, cours,… ; vérification des hypothèses ; formulation des nouveaux savoirs et évaluations.

#### I — Solution câblée (p.83–94)

##### Activité 2 — Étude du circuit intégré 4510 (p.83–88)

**1. Mise en œuvre du circuit intégré 4510** (p.83). En petits groupes.

1.1. « A l'aide d'un logiciel de simulation, d'un simulateur, d'une maquette ou d'une plaque à essai, câbler le montage de la figure 2 ci-après. »

**Figure 2 (p.84)** : **4510** dessiné en symbole CEI « CTR DIV 10 » : MR (CT=0), U/$\overline{D}$ (M1), $\overline{CE}$ (G2), PL (C3), CP (G1,2 + / $\overline{1}$,2 −) ; sortie $\overline{TC}$ (1,2CT=9 ; $\overline{1}$,2CT=0) non reliée ; entrées P0..P3 (3D, poids [1] [2] [4] [8]) et sorties Q0..Q3. Commandes depuis Vcc : MR (bouton-poussoir), U/$\overline{D}$ (interrupteur), $\overline{CE}$ (interrupteur), PL (bouton-poussoir), CP (bouton-poussoir), 5 x 10K à la masse. P0 et P2 à Vcc, P1 et P3 à la masse. Q0..Q3 → 4 x 220 → LED Q0..Q3. (Aucun numéro de broche n'est indiqué.) « NB : Sur maquette, prévoir un circuit anti-rebonds à l'entrée CP. »

1.2. « Déduire le modulo de ce compteur : …… »

1.3. « Pour les quatre étapes suivantes, compléter le tableau ci-dessous afin d'identifier le rôle des différentes broches du CI 4510. »

**Etape 1**

| $\overline{CE}$ | MR | U/$\overline{D}$ | PL | Fonctionnement |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | Compteur modulo 10 |
| 0 | 0 | 0 | 0 | …… |

J'identifie : U/$\overline{D}$ est une ……

**Etape 2**

| $\overline{CE}$ | MR | U/$\overline{D}$ | PL | Fonctionnement |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | Compteur modulo 10 |
| 0 | 1 | 1 | 0 | Pendant le fonctionnement du compteur, basculer l'entrée MR à 1 Logique puis relever l'état logique des sorties. Q3Q2Q1Q0 = …… |

J'identifie : MR est une …… active au niveau logique ……

**Etape 3**

| $\overline{CE}$ | MR | U/$\overline{D}$ | PL | Fonctionnement |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | Compteur modulo 10 |
| 1 | 0 | 1 | 0 | Pendant le fonctionnement du compteur, basculer l'entrée $\overline{CE}$ à 1 Logique, que constatez-vous ? …… |

J'identifie : $\overline{CE}$ est une …… active au niveau logique ……

**Etape 4**

| $\overline{CE}$ | MR | U/$\overline{D}$ | PL | Fonctionnement |
| --- | --- | --- | --- | --- |
| 0 | 0 | 1 | 0 | Compteur modulo 10 |
| 0 | 0 | 1 | 1 | Pendant le fonctionnement du compteur, basculer l'entrée PL à 1 Logique puis relever l'état logique des sorties. Q3Q2Q1Q0 = …… = …… |

J'identifie : PL est une …… active au niveau logique ……

1.4. (p.85, QR « Aide à l'activité 2 ») « En se référant aux chronogrammes du circuit intégré 4510 fourni par le constructeur : a- Vérifier les résultats obtenus expérimentalement. b- Cocher alors la (les) réponse(s) correcte(s) : » (les chronogrammes ne sont pas imprimés)
- ☐ L'entrée de remise à zéro (MR) fonctionne indépendamment du signal d'horloge.
- ☐ L'entrée de remise à zéro (MR) fonctionne en présence d'un front montant du signal d'horloge.
- ☐ L'entrée de chargement parallèle (PL) fonctionne indépendamment du signal d'horloge.
- ☐ L'entrée de chargement parallèle (PL) fonctionne en présence d'un front montant du signal d'horloge.

**2. Applications à base du circuit intégré 4510** (p.85–86) — en petits groupes :

> Sachant qu'un tour effectué par la roue de la voiture correspond à 5 impulsions fournies par le capteur à effet Hall,

2.1. « Déduire le modulo du compteur à concevoir pour compter le nombre d'impulsions nécessaires pour effectuer un tour. » …… 2.2. « Déduire le cycle de comptage. » …… 2.3. « S'agit-il d'un compteur à cycle complet ou incomplet ? » …… 2.4. « Compléter le montage de la figure 3 afin de concevoir le compteur désiré et d'afficher le cycle de comptage. »

**Figure 3** : 4510 (CTR DIV 10) ; horloge H → CP ; PL et P0..P3 à la masse ; Q0..Q3 → afficheur 7 segments BCD (4 fils) ; MR, U/$\overline{D}$, $\overline{CE}$ non reliés ; symbole Vcc disponible ; porte ET **4081** (entrées 1, 2 ; sortie 3) non reliée.

2.5. « Modifier le montage de la figure 3 afin d'obtenir un décompteur de même modulo (figure 4). » …… (2 lignes)

**Figure 4 (p.86)** : même 4510 avec horloge sur CP, afficheur BCD ; MR à la masse ; 4081 : entrée 5 ← Q3, entrée 6 ← Q0, sortie 4 en pointillés (à relier) ; U/$\overline{D}$, $\overline{CE}$, PL, P0..P3 à compléter.

**3. Mise en cascade des circuits intégrés 4510** (p.86–88) — en petits groupes.

3.1. « On désire concevoir un compteur journalier qui compte le nombre de kilomètres parcourus par une voiture. » (photo : compteur, TRIP 70.3, ODO 48386 km)
a- « Déterminer le modulo du compteur à concevoir et son cycle de comptage pour parcourir 100 Km (on suppose que l'horloge fournit une impulsion à chaque kilomètre). » Modulo : …… Cycle : ……
b- « Est-il possible d'utiliser un seul CI 4510 pour réaliser le compteur désiré? Si non, déterminer le nombre de C.I 4510 à utiliser. » ……
c- « Compléter le montage de la figure 5 par les liaisons nécessaires permettant : » le fonctionnement en mode compteur ; « l'incrémentation du compteur à chaque impulsion fournie par le signal d'horloge et la mise en cascade synchrone des circuits intégrés 4510 » ; la validation du compteur ; l'initialisation du compteur par le bouton poussoir RAZ ; « le raccordement des entrées de programmation aux niveaux logiques convenables. »

**Figure 5 (p.87)** : deux 4510 « Unités » et « Dizaines » (sorties Q0U..Q3U et Q0D..Q3D) ; deux 4511 (LT, BI à Vcc ; LE/$\overline{STB}$ à la masse ; 7 x 220) → afficheurs « Unités », « Dizaines » ; horloge → CP des Unités seulement ; bouton RAZ (Vcc) + 10 k à la masse ; symboles Vcc et masse près de chaque 4510 ; les autres liaisons sont à tracer.

3.2. « Compléter le montage de la figure 6 par les liaisons nécessaires afin de concevoir un compteur qui compte 24 Km. Prévoir une mise en cascade asynchrone et un bouton RAZ. »

**Figure 6** : mêmes blocs ; P0..P3 des deux 4510 à la masse ; $\overline{CE}$ (G2) des Unités à la masse (liaison verte) ; horloge H → CP des Unités ; porte OU (entrées 1, 2 ; sortie 3) : entrée 1 ← bouton RAZ (+10 k), entrée 2 ← sortie 3 d'une porte ET 4081 dont les entrées 1 et 2 sont à désigner (……).

3.3. « On désire concevoir un décompteur modulo 100 à base du C.I 4510. »
a- « Déterminer le cycle de décomptage. S'agit-il d'un décompteur à cycle complet ou incomplet? » Cycle de décomptage: …… Cycle : ……
b- « Déterminer le nombre de C.I 4510 à utiliser. » (p.88) ……
c- « Compléter le montage de la figure 7 par les liaisons nécessaires permettant : » le fonctionnement en décompteur ; la validation ; la décrémentation à chaque impulsion et la mise en cascade synchrone ; le raccordement des entrées de programmation ; l'initialisation par un bouton **init**.
**Figure 7** : comme la figure 5, avec bouton « Init » (+10 k) au lieu de RAZ, horloge H → CP des Unités.

##### Activité 3 — Étude du circuit intégré 4516 (p.88–89)

QR « Aide à l'activité 3 ». « Se référer aux chronogrammes donnés dans le document constructeur du C.I 4516. » (chronogrammes non imprimés)

1. « Identification des broches du circuit intégré 4516 — Compléter le tableau ci-dessous : » (p.88)

| Intervalles | MR | PL | $\overline{CE}$ | U/$\overline{D}$ | Fonction |
| --- | --- | --- | --- | --- | --- |
| [T0,T1] | …… | …… | …… | …… | …… |
| [T2,T3] | 0 | 0 | 0 | 1 | Compteur modulo 16 |
| [T3,T4] | …… | …… | …… | x | …… |
| [T5,T6] | …… | …… | …… | …… | …… |
| [T6,T7] | …… | …… | …… | …… | …… |

2. Caractéristiques du 4516 (p.89). 2.1. « En se référant aux chronogrammes du circuit intégré 4516, cocher la ou (les) réponse(s) correcte(s). » (mêmes quatre propositions MR / PL indépendants de l'horloge ou sur front montant que p.85)
2.2. « Comparer les caractéristiques des deux circuits intégrés en complétant le tableau suivant : »

| | Type (binaire/BCD) | Mode de RESET (synchrone/asynchrone) | Mode de chargement (synchrone/asynchrone) |
| --- | --- | --- | --- |
| CI 4510 | …… | …… | …… |
| CI 4516 | …… | …… | …… |

2.3. « Conclure sur les caractéristiques et le brochage des deux circuits intégrés 4510 et 4516. » ……

##### Activité 4 — Étude du circuit intégré 74193 (p.89–91)

QR « Aide à l'activité 4 ».

1. Identification des broches. En petits groupes. 1.1. « A l'aide d'un logiciel de simulation, d'un simulateur, d'une maquette ou d'une plaque à essai, câbler le montage de la figure 8 puis compléter le tableau ci-après. NB : Sur maquette, prévoir des circuits anti-rebonds aux entrées UP et DOWN. »

**Figure 8 (p.89)** : 74193, symbole « CTRDIV16 » : CLR (CT=0), UP (2+, G1), DN (1−, G2), $\overline{PL}$ (C3), $\overline{CO}$ (1CT=15), $\overline{BO}$ (2CT=0) non reliées ; entrées A, B, C, D ([1] [2] [4] [8]) ; sorties QA..QD → 4 x 220 → LED Q0..Q3. CLR : bouton-poussoir vers Vcc ; UP et DOWN : interrupteurs vers Vcc (10 K à la masse) ; $\overline{PL}$ : bouton-poussoir vers la masse avec 10 K vers Vcc ; C à Vcc, A, B, D à la masse. (La source imprime « D0WN » avec un zéro sur la figure [sic].) [erreur source] : les figures 9 et 10 notent les retenues $\overline{1}$CT=15 et $\overline{2}$CT=0 (horloge à l'état bas) ; les barres manquent sur la figure 8.

Tableau (p.90) :

| UP | DOWN | CLR | $\overline{PL}$ | Fonctionnement |
| --- | --- | --- | --- | --- |
| ↑ | 1 | 0 | 1 | Compteur modulo 16 |
| ↑ | 0 | 0 | 1 | …… |
| 1 | ↑ | 0 | 1 | …… |
| 0 | ↑ | 0 | 1 | …… |
| X | X | 0 | 0 | …… |
| X | X | 1 | X | …… |

1.2. « En se référant aux chronogrammes du CI 74193, conclure sur le fonctionnement de ce circuit en complétant le tableau suivant : »

| UP | DOWN | CLR | $\overline{PL}$ | Fonction |
| --- | --- | --- | --- | --- |
| ↑ | 1 | 0 | 1 | Compteur binaire |
| …… | …… | …… | …… | Décompteur binaire |
| …… | …… | …… | …… | Chargement |
| …… | …… | …… | …… | Remise à zéro |
| …… | …… | …… | …… | Blocage |

2. Applications à base du 74193. 2.1. « Compléter le montage de la figure 9 afin d'obtenir un compteur modulo 24. »

**Figure 9 (p.90)** : deux 74193 (CTRDIV16) en cascade à réaliser — sorties Q0..Q3 (premier) et Q4..Q7 (second) → 8 LED (8 x 220) ; bouton « Init » (+10 k) → entrée 2 d'une porte NON-OU (entrées 2, 3 ; sortie 1) ; porte ET (entrées 1, 2 à désigner ……, sortie 3) → entrée 3 de la porte NON-OU ; horloge, symboles Vcc et masse près de chaque compteur ; liaisons à tracer.

2.2. (p.91) « Compléter le montage de la figure 10 afin d'obtenir un décompteur modulo 24. »
**Figure 10** : comme la figure 9 (deux 74193, Init + 10 k, porte NON-OU 2,3→1, 8 LED Q0..Q7) ; la porte ET à 2 entrées (1, 2 → 3) reçoit les sorties de deux portes ET à 4 entrées (1, 2, 4, 5 → 6 et 9, 10, 12, 13 → 8) dont les 8 entrées sont à désigner (……).

##### Activité 5 — Étude comparative entre les circuits intégrés 74192 et 74193 (p.91)

QR « Aide à l'activité 5 ».
1. « En se référant au document constructeur, compléter le tableau suivant par ce qui convient : - Mode : synchrone ou asynchrone. - Activation : niveau haut, niveau bas, front montant ou front descendant. - Type : Binaire ou BCD. »

| Référence du CI | Type | Remise à zéro : N° de la broche | Mode | Activation | Chargement : N° de la broche | Mode | Activation |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 74192 | …… | …… | …… | …… | …… | …… | …… |
| 74193 | …… | …… | …… | …… | …… | …… | …… |

2. « Conclure … en complétant la phrase ci-dessous par l'un des termes suivants : binaire; BCD; modulo; brochage. » — « Les deux circuits 74192 et le 74193 ont le même …… . La seule différence entre eux est le …… : le premier est modulo 10 (……) et le deuxième est modulo 16 (……). »

##### Activité 6 — Étude du circuit intégré 74160 (p.92–93)

QR « Aide à l'activité 6 ».
**1. Identification du CI 74160.** 1.1. « En se référant aux chronogrammes du circuit intégré 74160, cocher la ou (les) réponse(s) correcte(s). » (chronogrammes non imprimés)
- ☐ Le circuit 74160 est un compteur/décompteur BCD.
- ☐ Le circuit 74160 est un compteur binaire.
- ☐ Le circuit 74160 est un compteur décimal.
- ☐ L'entrée de remise à zéro ($\overline{CLR}$) fonctionne indépendamment du signal d'horloge.
- ☐ L'entrée de remise à zéro ($\overline{CLR}$) fonctionne en présence d'un front montant du signal d'horloge.
- ☐ L'entrée de chargement parallèle ($\overline{LOAD}$) fonctionne indépendamment du signal d'horloge.
- ☐ L'entrée de chargement parallèle ($\overline{LOAD}$) fonctionne en présence d'un front montant du signal d'horloge.
- ☐ L'entrée de chargement parallèle ($\overline{LOAD}$) est active au niveau haut.
- ☐ L'entrée de remise à zéro ($\overline{CLR}$) est active au niveau haut.
- ☐ Les entrées ($\overline{CLR}$) et ($\overline{LOAD}$) sont actives au niveau bas.
- ☐ Les entrées (ENT) et (ENP) sont des entrées de validation actives au niveau haut.
- ☐ La broche (RCO) est une sortie de mise en cascade qui fournit un front descendant à la fin du cycle de comptage.

1.2. « Conclure sur les caractéristiques du circuit intégré 74160 en complétant le tableau » : CI 74160 — Type (binaire/BCD) …… ; Mode de RESET (synchrone/asynchrone) …… ; Mode de chargement …….

**2. Applications à base du CI 74160** (p.92–93) : « Compléter les montages ci-dessous afin d'obtenir un compteur modulo 8. Prévoir deux solutions : »
2.1. « 1ère solution : Utilisation de la broche $\overline{CLR}$ pour le recyclage du compteur. » — **Figure 11** : décodeur 74LS47 (U2 : A 7, B 1, C 2, D 6 ← Q0..Q3 ; BI/RBO 4, RBI 5, LT 3 à Vcc ; QA..QG 13, 12, 11, 10, 9, 15, 14 ; 7 x 220 ; afficheur à anode commune à Vcc) ; 74160 « CTR DIV10 » ($\overline{CLR}$ CT=0, $\overline{LOAD}$ M1/M2, ENT G3, ENP G4, CLK C5, RCO 3CT=9 ; A..D, QA..QD → Q0..Q3) ; bouton Init (Vcc) + 10 k → entrée 2 d'une porte NON-OU **74HC02** (2, 3 → 1) ; horloge, symboles Vcc et masse à relier.
2.2. « 2ème solution : Utilisation de la broche $\overline{LOAD}$ pour le recyclage du compteur. » — **Figure 12** : mêmes blocs ; $\overline{CLR}$ à Vcc ; porte NON-OU (5, 6 → 4) étiquetée « 74LS47 » [sic] [erreur source : référence d'un décodeur, incohérente avec une porte NON-OU ; la figure 11 imprime 74HC02] ; entrée 5 ← Init, entrée 6 ← sortie 12 d'une porte ET à 3 entrées **74HC11** (1, 2, 13 à désigner ……).

**3. Mise en cascade des C.I 74160** (p.93) : « Compléter la figure 13 par les liaisons nécessaires pour obtenir un compteur modulo 24. » — **Figure 13** : deux 74160 « Dizaines » (Q0D..Q3D) et « Unités » (Q0U..Q3U), $\overline{CLR}$ à Vcc ; deux 74LS47 + afficheurs ; Init + porte NON-OU (2, 3 → 1) ; porte ET à 3 entrées (1, 2, 13 → 12 → entrée 3 de la NON-OU) : entrée 1 déjà désignée **Q0U**, les deux autres à désigner (……).

##### Activité 7 — Étude du circuit intégré 74163 (p.94)

QR « Aide à l'activité 7 ». « Se référer aux chronogrammes du circuit intégré 74163. »
1. « Identification des broches … Compléter le tableau suivant par ce qui convient : - Mode : synchrone ou asynchrone. - Activation : niveau haut, niveau bas, front montant ou front descendant. »

| Broche | Fonction | Activation | Mode |
| --- | --- | --- | --- |
| CLK | …… | …… | (barré) |
| $\overline{LOAD}$ | …… | …… | …… |
| $\overline{CLR}$ | …… | …… | …… |
| ENT et ENP | …… | …… | (barré) |
| D C B A | …… | …… | (barré) |
| QD QC QB QA | …… | …… | (barré) |
| RCO | …… | …… | (barré) |

2. « Application à base du circuit intégré 74163 — Compléter la figure 14 par les liaisons nécessaires pour obtenir un compteur modulo 46. »
**Figure 14** : deux 74163 « CTR DIV16 » ($\overline{CLR}$ 5CT=0, $\overline{LOAD}$, ENT, ENP, CLK, RCO 3CT=15 ; sorties Q0..Q3 et Q4..Q7) ; 8 LED Q0..Q7 + résistances ; Init + 10 k → entrée 2 d'une porte NON-OU (2, 3 → 1) ; porte ET à 4 entrées (1, 2, 4, 5 à désigner …… ; sortie 6) → entrée 3 de la NON-OU.

#### II — Solution programmée (p.95–101)

> On propose dans cette partie d'exploiter le compteur TIMER0 ou une procédure d'interruption pour concevoir un compteur ou un décompteur de différents modulos. (p.95)

##### Activité 8 — TIMER0 en mode compteur (compteur modulo 5) (p.95–96)

QR « Aide à l'activité 8 », « Capteur à effet Hall ».

> Le capteur à effet Hall fournit 5 impulsions lorsque la roue d'une voiture effectue un tour. On propose de concevoir un compteur modulo 5 qui s'incrémente à chaque front montant détecté par le capteur à effet Hall relié à la broche RA4 du microcontrôleur 16F876A. (p.95)

1. « Compléter le tableau suivant afin de configurer le registre option_reg. »

| $\overline{RBPU}$ | INTEDG | T0CS | T0SE | PSA | PS2 | PS1 | PS0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | …… | …… | …… | 0 | 0 | 0 |

2. « En se référant à la description faite précédemment, au schéma de simulation (figure 15) et au tableau ci-dessus, compléter le programme ci-après afin de concevoir le compteur désiré et d'afficher le cycle de comptage par un afficheur à 7 segments. »
**Figure 15** : PIC16F876A ; capteur à effet Hall (bouton vers Vcc, R 10k à la masse) → RA4/T0CKI (broche 6) ; RB0..RB3 (21–24) → afficheur BCD. « NB : Le capteur à effet Hall est remplacé par un bouton poussoir. » Photo : « Capteur à effet Hall pour la lecture de la vitesse. »

```c
void main ( )
{
TRISB=0 ;
TRISA=63 ;
option_reg = 0b…………………… ;
TMR0 = ….. ; // Initialiser le TMR0 à 0
while (1)
{
PORTB=………. ; // Afficher le cycle de comptage
if (TMR0==…....) TMR0=…... ; // Compteur modulo 5
}
}
```

3. « Saisir le programme précédent à l'aide du compilateur MikroC puis simuler son fonctionnement… » 4. « Sur maquette d'expérimentation ZITOPIC ou autres, vérifier le fonctionnement du compteur. » (p.96, photo)

##### Activité 9 — TIMER0 en mode compteur : modulo supérieur à 256 avec pré-division et affichage multiplexé (p.96–98)

QR « Aide à l'activité 9 ».

> Le compteur journalier compte le nombre de kilomètres parcourus par la voiture d'un point de départ à un point d'arrivée. Le conducteur peut à tout moment initialiser ce compteur à 0 en appuyant sur un bouton RAZ. On suppose que le capteur à effet Hall fournit 256 impulsions à chaque kilomètre parcouru par la voiture. (p.96)

1. « Compléter le tableau suivant afin de configurer le registre option_reg. »

| $\overline{RBPU}$ | INTEDG | T0CS | T0SE | PSA | PS2 | PS1 | PS0 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 1 | …… | 0 | …… | …… | …… | …… |

2. (p.97) « En se référant à la description faite au préalable, au schéma de simulation (figure 16) et au tableau précédent, compléter le programme suivant afin de concevoir le compteur désiré et afficher en kilomètres la distance parcourue par la voiture. »

```c
sbit RAZ at ……………………… ;
char unit, diz, cent, mil ;
int i , n ;
void main ( )
{
TRISB=………………… ; TRISC=………………… ; TRISA=………………… ;
adcon1=………………………………;
option_reg = 0b…………………………. ;
TMR0 = …………… ; // Initialiser le TMR0 à 0
n=0; i=…….....; // Initialiser des variables n et i à 0
PORTC=0b………………………………… ; // Éteindre tous les afficheurs
while (1)
{
     if (TMR0 == 10)
                {
                TMR0=0 ; n=n+1;
                 }
     if (RAZ==…………)
               {
               TMR0=0 ; n=0; // Remise à zéro manuelle du compteur journalier
               }
     i=TMR0 + n * 10 ;   /* Compteur, à base de TMR0, dont le modulo peut être supérieur à 256 */
     unit  = i % 10 ;               // Identifier le chiffre des unités de la variable i
     diz  = (i / 10) %10 ;          // Identifier le chiffre des dizaines de la variable i
     cent = ………………………… ;            // Identifier le chiffre des centaines de la variable i
     mil  = …………………………;             // Identifier le chiffre des milliers de la variable i
  // Affichage des unités
  portb=unit;    portc=0b1110;    delay_ms(5);
  portc=0b1111 ;  delay_ms(1) ;
// Affichage des dizaines
  portb=………………………..; portc=0b………………………..;    delay_ms(5);
  portc=0b……………………… ; delay_ms(1);
// Affichage des centaines
  portb=……………………… ; portc=0b…………………;    delay_ms(5);
  portc=0b…………………… ; delay_ms(1);
// Affichage des milliers
  portb=……………………… ; portc=0b……………………;    delay_ms(5);
  portc=0b…………………… ; delay_ms(1);
} }
```

**Schéma de simulation — Figure 16 (p.98)** : PIC16F876A ; bouton « Raz » (Vcc, 10k à la masse) → RA0 (2) ; capteur à effet Hall (bouton vers Vcc + résistance à la masse) → RA4/T0CKI (6) ; RB0..RB3 → décodeur **7447** (BI/RBO, RBI, LT à Vcc ; 7 x 220) → 4 afficheurs « Milliers, Centaines, Dizaines, Unités » ; RC3 (14), RC2 (13), RC1 (12), RC0 (11) → (1k) transistors 2N2907 Q1 (milliers), Q2 (centaines), Q3 (dizaines), Q4 (unités), émetteurs à Vcc. « NB : On peut utiliser un signal d'horloge CLOCK de fréquence f=256 Hz au lieu du capteur pour simuler le montage de la figure 16. »

##### Activité 10 — TIMER0 en mode compteur : décompteur modulo 30 (p.98–99)

QR « Aide à l'activité10 ».

> Certaines voitures disposent, sur leur tableau de bord, d'un afficheur qui affiche la distance autonomie restante (Nr). En effet, dès que l'autonomie est inférieure à une certaine valeur minimale (distance autonomie minimale (Nm) qui est généralement égale à 30 km), un voyant témoin s'allume et le nombre de kilomètres pouvant être parcourus avec le reste du carburant détecté dans le réservoir est affiché. On propose alors de concevoir un décompteur modulo 30 à base du TIMER0 pour décompter le nombre de kilomètres estimés à parcourir avec le reste du carburant dans le réservoir. On suppose dans cette activité que le capteur à effet Hall fournit 128 impulsions à chaque kilomètre parcouru par la voiture. (p.98)

1. option_reg à compléter : $\overline{RBPU}$=1, INTEDG=1, T0CS ……, T0SE 0, PSA ……, PS2 ……, PS1 ……, PS0 …….
2. « … compléter le programme suivant afin de concevoir le décompteur désiré et d'afficher la distance autonomie restante (la valeur de Nr). » (p.99)

```c
unsigned short Nr ;
void main ( )
{
TRISC=………………… ;  TRISA=………………… ;
option_reg = 0x…………………………. ;
TMR0 = ………………… ; // Initialiser le TMR0 à 0
while (1)
{
 Nr=……………………… ;
 PORTC = Dec2Bcd(Nr) ; /* Convertir Nr de type décimal en BCD et l'afficher sur le PortC */
     if (…………………………)
                {
                TMR0=0 ; Nr=29 ;
                }
}
}
```

**Figure 17** : PIC16F876A ; capteur à effet Hall (bouton vers Vcc, R 10k) → RA4/T0CKI (6) ; RC0..RC3 → afficheur BCD « Unités », RC4..RC7 → « Dizaines » (affichage initial 29). « NB : On peut utiliser un signal d'horloge CLOCK au lieu du capteur pour simuler le montage de la figure 17. »

##### Activité 11 — Décompteur modulo 30 à partir d'une procédure d'interruption (p.100–101)

QR « Aide à l'activité 11 ».

> On propose de concevoir un décompteur modulo 30 qui décompte le nombre de kilomètres pouvant être parcourus avec le reste du carburant (décompter le nombre Nr). On suppose dans cette activité que le capteur à effet Hall fournit 128 impulsions à chaque kilomètre parcouru par la voiture. En se référant à la description faite précédemment et au schéma de simulation (figure 18), compléter le programme suivant afin de concevoir le décompteur désiré et d'afficher la distance autonomie restante (la valeur de Nr). Une procédure d'interruption est envisagée pour réaliser le décompteur souhaité. (p.100)

```c
signed int Nr,j ;
void main ( )
{
TRISC=0 ;
intcon=………………… ;  // Activer l'interruption sur RB0
j=…………………………… ; //Initialiser le compteur des impulsions à 0
Nr = ………………………. ; // Initialiser le décompteur du nombre Nr à 29
while (1)
{
 ……………………………….. ;  /* Convertir Nr de type décimal en BCD et l'afficher sur le PortC */
     if (Nr < 0)
                {
                Nr=29 ;
                }
}
}
void ………………………  // Déclaration d'une procédure d'interruption
{
j=…………………… ;  // Incrémenter j
………………………………..  // Si j= 128 impulsions
          {
          Nr=……………. ;  // Décrémenter Nr
          j= ………………… ;  // Initialiser j à zéro
          }
intcon=………………… ;  // Réactiver l'interruption sur RB0
}
```

> NB : On peut utiliser un signal d'horloge CLOCK de fréquence f=128 Hz au lieu du capteur pour simuler le montage de la figure 18. (p.100)

**Figure 18 (p.101)** : PIC16F876A ; capteur à effet Hall (bouton vers Vcc, R 10k) → RB0/INT (21) ; RC0..RC3 → « Unités », RC4..RC7 → « Dizaines » (29). Photo d'un tableau de bord (0 km/h, autonomie 498 km, 7.3 L/100km, 281 km).

##### Résumé — Séquence 1 « Compteurs/décompteurs intégrés synchrones » (p.102–103, transcription intégrale)

**1. Fonctions d'un compteur intégré synchrone** (p.102)

> Les constructeurs de Circuits Intégrés proposent un grand nombre de compteurs intégrés binaires ou décimaux, synchrones ou asynchrones présentant une variété de fonctions.

| FONCTIONS | DESIGNATIONS |
| --- | --- |
| Entrée de remise à zéro | CLR (CLeaR) ; MR (Master Reset) ; RAZ (Remise A Zéro) |
| Entrée de validation (Autorisation de comptage) | EN (ENable : validé) ; CTEN (CompT ENable :validé) ; CE(Chip Enable), E, CI, ENT et ENP |
| Entrées de données (de programmation) | A, B, C, D ; P0, P1, P2, P3 ; D0, D1, D2, D3 |
| Entrée de chargement parallèle | LOAD (Charger) ; PL (Parallel Load) ; PE (Parallel Enable) |
| Entrée de sélection comptage ou décomptage | U/$\overline{D}$ (Comptage/Décomptage) ; D/$\overline{U}$ (Décomptage/Comptage) |
| Entrée d'horloge | UP (Comptage) ; DOWN (Décomptage) ; CP (Clock Pulse) ; CLK (Clock) |
| Entrée de sélection binaire ou décimal | B/$\overline{D}$ |
| Sorties de retenue pour la mise en cascade | CO (Carry Output : sortie fin de comptage) ; BO (Borrow Output : sortie fin de décomptage) ; TC (Terminal Count) ; RCO (Ripple Carry Output) |
| Sorties du compteur/décompteur | QA, QB, QC, QD ; Q0, Q1, Q2, Q3 |

**2. Différents modes de remise à zéro**

> La remise à zéro peut être : synchrone (active sur niveau logique de l'entrée de commande et en présence d'un front actif de l'horloge) ; asynchrone (active sur niveau logique de l'entrée de commande et indépendamment de l'horloge).

QR « Evaluation TH3_seq1 » (p.102).

**3. Différents modes de chargement** (p.103)

> Le chargement peut être : synchrone (actif sur niveau logique de l'entrée de commande et en présence d'un front actif de l'horloge) ; asynchrone (actif sur niveau logique de l'entrée de commande et indépendamment de l'horloge).

**4. Recyclage d'un compteur ou décompteur à cycle incomplet**

- « **Cas de chargement asynchrone** : Cycle de comptage ou de décomptage : valeur initiale → valeur finale | valeur suivante (« Mot de recyclage ») », avec retour de la « valeur suivante » vers la valeur initiale.
- « **Cas de chargement synchrone** : valeur initiale → valeur finale (« Mot de recyclage ») », avec retour de la valeur finale vers la valeur initiale.

**5. Mise en cascade des compteurs synchrones**

> La mise en cascade des compteurs synchrones sert à augmenter leurs modulos.

- **Mise en cascade asynchrone** (figure) : trois étages (U/$\overline{D}$, PL, P0..P3, « Entrée de validation de comptage », « Sortie fin comptage », CLK, Q0..Q3) ; lignes communes « Contrôle de direction de Comptage/Décomptage », « Ligne de chargement », « Ligne de validation » (reliée à l'entrée de validation de chaque étage) ; « Horloge » → CLK de l'étage 1 seulement ; « Sortie fin comptage » d'un étage → CLK de l'étage suivant.
- **Mise en cascade synchrone** : mêmes lignes de direction et de chargement ; « Horloge » commune aux CLK des trois étages ; « Ligne de validation » → étage 1 ; « Sortie fin comptage » d'un étage → « Entrée de validation de comptage » de l'étage suivant.

##### Bornes de scope observées — Séquence 1 « Compteurs/décompteurs intégrés synchrones » (p.82–103)

**INCLUS** : 4510 (BCD, cycle, broches, modulo 5, décompteur, cascade synchrone et asynchrone, p.83–88) ; 4516 (p.88–89) ; 74193 et 74192 (p.89–91) ; 74160 (p.92–93) ; 74163 (p.94) ; cycle complet/incomplet et recyclage (CLR ou LOAD/PL) (p.85–103) ; remise à zéro et chargement synchrones/asynchrones (p.102–103) ; décodeurs 4511, 74LS47, 7447, afficheurs multiplexés ; TIMER0 en mode compteur, option_reg, pré-division, modulo > 256 (p.95–99) ; interruption externe RB0/INT (p.100–101) ; PIC16F876A, MikroC.

**EXCLU** (constaté) : pas de synthèse de compteurs à partir de bascules (ni tables de transition, ni équations J-K) — les bascules n'apparaissent que dans l'hypothèse H1 (p.83) ; pas de compteurs asynchrones à bascules ; les chronogrammes des CI ne sont pas imprimés (renvoi au document constructeur / « Aide à l'activité ») ; registres à décalage non traités ; TIMER0 en mode temporisateur non traité.

**Incertitudes** : figures à compléter (5, 6, 7, 9, 10, 13, 14) décrites au niveau des blocs ; les symboles Vcc/masse isolés sont des amorces de câblage ; numéros de broches des symboles CEI (4510, 74193, 74160, 74163) non imprimés sur les schémas.

Numéro imprimé vérifié sur p.104 et p.105 : aucun décalage entre `pNNN.png` et la page imprimée.


#### Séquence 2 — GRAFCET synchronisé (p.104–123)

##### Activité 1 — Situation déclenchante : système de TRI (p.104–110)

**J'observe l'objet d'apprentissage (p.104)** :

> Le système de tri (figure 1) est inspiré d'une application industrielle réelle. Il est commandé par un ordinateur via le logiciel EDUGRAF. Ce logiciel est conçu pour la simulation et l'implantation de GRAFCETs.
> Ce système est destiné à effectuer le tri des pièces cylindriques de matériaux et de couleurs différents. Il est composé de trois sous-systèmes :
> • Un magasin (G1) de forme cylindrique (repère 1) contenant des pièces à trier ;
> • un convoyeur à bande (repère 2) entraîné par un motoréducteur ;
> • quatre zones de tri (repère 3) : les trois premières zones sont équipées chacune d'un vérin à double effet pour orienter les pièces vers les goulottes (G2, G3 et G4).

**Figure 1 (p.104)** : photo de la maquette « DOLANG AUT1007A Système De Tri » (plaque du pupitre) — magasin G1 (repère ①, avec vérin V1 en bas), convoyeur à bande (②) entraîné par le moteur M, goulottes G2, G3, G4, G5 (repère ③), vérins V2, V3, V4 sous le convoyeur ; pupitre à voyants et boutons à droite. QR codes « Cours TH3 », « Vidéo1 TH3_seq2 », « Aide à l'activité 1 ».

> Deux structures de GRAFCETs peuvent décrire le fonctionnement du système de tri. (p.104)

**Figure 2 — GRAFCET structure 1 : GRAFCET classique (p.105)** (étape 0 initiale ; retour vers 0)

| Étape | Action | Transition de sortie |
|---|---|---|
| 0 (initiale) | — | SB1.SQ1 |
| 1 | YV1 | SQ6 |
| 2 | — | SQ5 |
| 3 | KA1 | divergence en OU (4 branches ci-dessous) |
| 4 | KA1, YV2 | entrée : $SQ4.\overline{SQ2}.\overline{SQ3}$ ; sortie : SQ13 |
| 5 | KA1, YV3 | entrée : $SQ4.\overline{SQ2}.SQ3$ ; sortie : SQ13 |
| 6 | KA1, YV4 | entrée : $SQ4.SQ2.\overline{SQ3}$ ; sortie : SQ13 |
| 7 | KA1 | entrée : $SQ4.SQ2.SQ3$ ; sortie : SQ13 |

Convergence en OU après les quatre SQ13 puis retour à l'étape 0. Accolades : étapes 1–2 « Positionnement d'une pièce » ; étape 3 « Déplacement de la pièce » ; étapes 4–7 « Aiguillage des pièces ».

**Figure 3 — GRAFCET structure 2 : GRAFCET synchronisé (p.105)** (chaque GRAFCET boucle sur son étape initiale)

| GRAFCET | Étape initiale → suite |
|---|---|
| GCT | **1** —(SB1.SQ1)→ 2 « Positionnement » —(X8)→ 3 « Déplacement » —(X10)→ 4 « Aiguillage » —(X13+X16+X19+X22)→ 1 |
| GT1 | **5** —(X2)→ 6 [YV1] —(SQ6)→ 7 —(SQ5)→ 8 —(X3)→ 5 |
| GT2 | **9** —(X3)→ 10 [KA1] —(X1)→ 9 |
| GT3 | **11** —($X4.SQ4.\overline{SQ2}.\overline{SQ3}$)→ 12 [YV2] —(SQ13)→ 13 —(X1)→ 11 |
| GT4 | **14** —($X4.SQ4.\overline{SQ2}.SQ3$)→ 15 [YV3] —(SQ13)→ 16 —(X1)→ 14 |
| GT5 | **17** —($X4.SQ4.SQ2.\overline{SQ3}$)→ 18 [YV4] —(SQ13)→ 19 —(X1)→ 17 |
| GT6 | **20** —($X4.SQ4.SQ2.SQ3$)→ 21 (sans action) —(SQ13)→ 22 —(X1)→ 20 |

**Travail demandé (p.106)** — texte verbatim :

> En utilisant le logiciel EDUGRAF, ouvrir un par un les deux fichiers des deux structures 1 et 2, puis faire fonctionner le système de tri et observer le fonctionnement en temps réel. Quelles conclusions tirez-vous?

(7 lignes `……` ; QR « Guide EDUGRAF »)

> **Problématique :** Comment deux structures différentes de GRAFCETs aboutissent à un même fonctionnement? (p.106)

**J'analyse la situation — En petits groupes :**

1. Compléter les questions suivantes par les termes : `élémentaires ; le dialogue ; rôle ; plusieurs ; structure 2.`
   - Comment le GRAFCET …… donne le même fonctionnement que le GRAFCET structure 1?
   - Pourquoi le GRAFCET structure 2 présente …… GRAFCETs ……?
   - Quel est le …… de chaque GRAFCET élémentaire de la structure 2?
   - Comment s'effectue …… entre les différents GRAFCETs élémentaires?

**Idée n°1 (p.106)** : Compléter le tableau en identifiant la tâche de chaque GRAFCET.

| GRAFCET | | Tâche associée au GRAFCET |
|---|---|---|
| Structure 1 : GRAFCET classique | | Positionner, déplacer et aiguiller des pièces. |
| Structure 2 : GRAFCET synchronisé | GCT | Coordonner entre les GRAFCETs GT1 ,…, GT6. |
| | …… | Positionner. |
| | GT2 | …… |
| | …… | Aiguiller une pièce de type 1. |
| | …… | Aiguiller une pièce de type 2. |
| | GT5 | …… |
| | …… | Aiguiller une pièce de type 4. |

**Idée n°2 (p.107)** : Compléter le tableau en comparant les deux structures de GRAFCET.

| Questions | Hypothèse (texte à trous) |
|---|---|
| - Quel est le GRAFCET le mieux structuré? - Quel est le GRAFCET le plus simple à lire et à déchiffrer? - Quel est le GRAFCET le plus simple à traduire en langage informatique? - Quel est le GRAFCET qui facilite mieux l'intervention et la maintenance ou le repérage d'une panne en cas de défaillance? | « Le GRAFCET …… est un GRAFCET décomposé en sept GRAFCETs élémentaires. Chaque GRAFCET est facile à lire, à déchiffrer, à traduire en un …… et à implanter dans un API (par exemple). Il facilite aussi le repérage et l'intervention immédiate en …… de l'un des sous-systèmes. » |

2. (p.107–109) Compléter pour chaque tâche, **la description, les signaux de commande** et **le choix technologique associé**. Chaque tâche est accompagnée de son GRAFCET (figures 4 à 9, identiques à la figure 3).

- **Tâche de positionnement (GT1)** (fig.4, p.107)
  - Description : « Sortie et retour de la tige du …… commandé par le …… pour positionner une pièce sur le ……
  - Signaux de commande : * du début de la tâche : …… * de l'information fin de tâche : …… * de l'initialisation de la tâche : ……
  - Choix technologique : * préactionneurs : …… * capteurs : ……
- **Tâche de déplacement (GT2)** (fig.5, p.107–108)
  - Description : « La rotation du …… commandé par …… pour entraîner le …… en rotation, permet de déplacer les pièces. Le moteur reste en rotation jusqu'à ……
  - Signaux : * du début de la tâche : …… * de l'information fin tâche : …… * de l'initialisation de la tâche : ……
  - Choix : * préactionneurs : …… * capteurs : -
- **Tâche d'aiguillage de la pièce de type 1 (GT3)** (fig.6, p.108)
  - « L'aiguillage de la pièce de type 1 (……) vers la goulotte G2 s'effectue par …… L'action de la pièce triée sur le capteur …… provoque …… du cycle.
  - Signaux : début : signal logique …… ; information fin de tâche : signal logique …… ; initialisation : signal logique ……
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche d'aiguillage de la pièce de type 2 (GT4)** (fig.7, p.108)
  - « L'aiguillage de la pièce de type 2 (plastique-rouge) vers la goulotte G3 est assuré par …… L'action de la pièce triée sur le capteur …… provoque …… du cycle.
  - Signaux : début : …… ; fin de tâche : signal logique …… ; initialisation tâche : signal logique ……
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche d'aiguillage de la pièce de type 3 (GT5)** (fig.8, p.108–109)
  - « L'aiguillage de la pièce de type 3 (métallique-noir) vers la goulotte G4 est assuré par le …… L'action de la pièce triée sur le capteur …… provoque l'initialisation du cycle.
  - Signaux : début : signal logique …… ; fin de tâche : signal logique …… ; initialisation : signal logique ……
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche d'aiguillage de la pièce de type 4 (GT6)** (fig.9, p.109)
  - « L'aiguillage de la pièce de type 4 (……) est assuré par un dispositif mécanique vers la goulotte G5. L'action de la pièce triée sur le capteur …… provoque ……
  - Signaux : début : signal logique …… ; fin de tâche : signal logique …… ; initialisation : signal logique ……
  - Choix : préactionneurs :- ; capteurs : ……

3. (p.109) Pour le GRAFCET GCT, compléter les phrases suivantes par les termes convenables — **GRAFCET de coordination (GCT)** (fig.10, identique à GCT de la fig.3) :
   - Description : « Il …… les six tâches. C'est un GRAFCET coordinateur de tâches. »
   - Signaux de coordination : * Lancement des tâches: …… * Fin de tâches : ……
   - Choix technologique associé : * actionneurs :- * capteurs : ……

4. (p.109) Compléter la modélisation du GRAFECT [sic] synchronisé (GRAFCET structure 2) — **figure 11** : à gauche bloc « GCT / GRAFCET de Coordination des tâches » ; barre haute « Lancement des tâches », trois flèches descendantes : X2 → [……] « GRAFCET de la tâche « Positionnement » » ; …… → [GT2] « GRAFCET de la tâche « Déplacement » » ; …… → [GT3, GT4, GT5, GT6] « GRAFCETs des tâches « Aiguillage » » ; barre basse « Fin de tâches » recevant X8 (positionnement), …… (déplacement), X13+X16+X19+X22 (aiguillage).

5. (p.110) Compléter les phrases par l'un des termes proposés afin de conclure sur la méthode générale de synchronisation entre le GCT et les GT. **Termes proposés :** réceptivité; s'initialiser; coordinateur; pilotage; supplémentaire; signaler; achevé; première; enchaîne.

> ■ La synchronisation entre les GRAFCETs tâches nécessite l'ajout d'un autre GRAFCET appelé **GRAFCET de coordination tâche** permettant leur ……
> ■ Le GRAFCET tâche attend à sa …… transition qu'une (ou plusieurs) étape du GRAFCET …… soit active pour enclencher son exécution.
> ■ Une fois enclenché, le GRAFCET tâche …… ses étapes sans rien de particulier.
> ■ Quand le traitement du GRAFCET tâche est terminé, une étape …… sans action reste active pour …… au GRAFCET coordinateur que le traitement est ……
> ■ L'état logique de cette étape est utilisé dans une …… du GRAFCET coordinateur pour qu'il puisse prendre en compte l'achèvement de la tâche.
> ■ L'évolution du GRAFCET coordinateur permet au GRAFCET tâche de …… pour un prochain traitement.

##### Activité 2 — Situation déclenchante : robot (p.110–115)

**J'observe l'objet d'apprentissage (p.110)** :

> Le système robot (figure 12) est inspiré d'une application industrielle réelle. Il est commandé par un ordinateur via le logiciel EDUGRAF. Ce logiciel est conçu pour la simulation et l'implantation de GRAFCETs.
> Ce système est destiné à effectuer le transfert des pièces entre les zones A et B.
> Il possède 5 degrés de liberté:
> Le bras : tourner, monter et descendre, avancer et reculer ;
> La main : tourner, fermer et ouvrir.
> Deux structures de GRAFCETs peuvent décrire le fonctionnement du robot.

**Figure 12** : photo — compresseur, maquette robot sous carter avec zones A (droite) et B (gauche), bureau avec unité centrale, écran EDUGRAF et imprimante. QR « Aide à l'activité 2 », « Vidéo2 TH3_seq2 ».

**Figure 13 — structure 1 : GRAFCET classique « GRAFCET PC » (p.111)**

| Étape | Actions | Commentaire | Réceptivité suivante |
|---|---|---|---|
| 0 (initiale) | — | | SB1.SQA |
| 1 | YV4 | Avance du bras | SQ5 |
| 2 | YV4, YV3 | Descente du bras | SQ4 |
| 3 | YV4, YV3, YV5 | Fermeture pince | SQ9 |
| 4 | YV4, YV5 | Montée du bras | SQ3 |
| 5 | YV4, YV5, 1YV2 | Déplacement de A vers B | SQ2 |
| 6 | YV4, YV5, YV3 | Descente du bras | SQ4 |
| 7 | YV4, YV5, YV3 | Attente | SB2 |
| 8 | YV4, YV3 | Ouverture pince | SQ10 |
| 9 | YV4 | Montée du bras | SQ3 |
| 10 | — | Recul du bras | SQ6 |
| 11 | 1YV1 | Déplacement de B vers A | SQ1 → étape 0 |

**Figure 14 — structure 2 : GRAFCET synchronisé, GRAFCET de coordination GCT (p.111)** (étape 0 initiale)

0 —(SB1.SQA)→ 1 « Avance du bras » —(X14)→ 2 « Descente du bras » —(X18)→ 3 « Fermeture pince » —(X23)→ 4 « Montée du bras » —(X20)→ 5 « Déplacement de A vers B » —(X28)→ 6 « Descente du bras » —(X18)→ 7 « Attente » —(SB2)→ 8 « Ouverture pince » —(X25)→ 9 « Montée du bras » —(X20)→ 10 « Recul du bras » —(X12)→ 11 « Déplacement de B vers A » —(X30)→ 0.

**Figure 15 — GRAFCETs tâches (p.112)** (chacun boucle sur son étape initiale)

| GRAFCET | Évolution |
|---|---|
| GT1 : Avance/Recul du bras | **12** —(X1 « Avance du bras »)→ 13 [YV4] —(SQ5)→ 14 [YV4] —(X10 « Recul du bras »)→ 15 —(SQ6)→ 12 |
| GT2 : Descente/Montée du bras | **16** —(X2+X6 « Descente du bras »)→ 17 [YV3] —(SQ4)→ 18 [YV3] —(X4+X9 « Montée du bras »)→ 19 —(SQ3)→ 20 —(X5+X10)→ 16 |
| GT3 : Fermeture/Ouverture pince | **21** —(X3 « Fermeture pince »)→ 22 [YV5] —(SQ9)→ 23 [YV5] —(X8 « Ouverture pince »)→ 24 —(SQ10)→ 25 —(X9)→ 21 |
| GT4 : Déplacement de A vers B | **26** —(X5 « Déplacement de A vers B »)→ 27 [1YV2] —(SQ2)→ 28 —(X11 « Déplacement de B vers A »)→ 29 [1YV1] —(SQ1)→ 30 —(X0)→ 26 |

**Travail demandé (p.112)** :

> En utilisant le logiciel EDUGRAF, ouvrir, un par un, les deux fichiers des deux structures 1 et 2, puis faire fonctionner le robot et observer le fonctionnement en temps réel. Quelles conclusions tirez-vous?

(2 lignes `……`, QR « Guide Edugraf »)

> **Problématique :** Comment deux structures différentes de GRAFCETs aboutissent à un même fonctionnement ? (p.112)

1. (p.112) Compléter par les termes `élémentaires ; le dialogue ; rôle ; plusieurs ; structure 2.` — mêmes quatre questions à trous qu'à l'activité 1.

**Idée n°1 (p.112)** — tableau :

| GRAFCET | | Tâche associée |
|---|---|---|
| Structure 1 : GRAFCET classique | | - Avancer/Reculer bras. - Descendre/Monter bras. - Fermer/Ouvrir pince. - Déplacer la base de A vers B ou de B vers A. |
| Structure 2 : GRAFCET synchronisé | GCT | Coordonner entre les GRAFCETs GT1 ,..., GT4. |
| | …… | Avancer/Reculer bras. |
| | GT2 | …… |
| | …… | Fermer/Ouvrir pince. |
| | …… | Déplacer la base de A vers B ou de B vers A. |

**Idée n°2 (p.113)** : mêmes quatre questions comparatives qu'à l'activité 1. Hypothèse à trous :

> Le GRAFCET …… est un GRAFCET décomposé en cinq GRAFCETs élémentaires. Chaque GRAFCET est facile à lire, à déchiffrer, à traduire en un …… et à implanter dans un API (par exemple). Il facilite aussi le repérage et l'intervention immédiate en …… de l'un des sous-systèmes.

2. (p.113–114) Compléter pour chaque tâche, la description, les signaux de commande et le choix technologique associé (GRAFCETs figures 16 à 19, reprises de la figure 15).

- **Tâche Avance/Recul du bras (GT1)** (p.113, fig.16)
  - Description : « Avance et recul du bras par le …… commandé par le …… ……
  - Signaux : * X1 pour …… et X10 …… * …… : information fin d'avance. * …… : initialisation de la tâche.
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche Descente/Montée du bras (GT2)** (p.113, fig.17)
  - « Descente et montée du bras par le …… commandé par le distributeur monostable ……
  - Signaux : * X2 ou X6 pour …… et X4 ou X9 …… * …… : information fin de la descente. * …… : information fin de la montée. * …… : initialisation de la tâche.
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche Fermeture/Ouverture pince (GT3)** (p.114, fig.18)
  - « Fermeture et ouverture de la pince par le …… commandé par le distributeur ……
  - Signaux : * X3 pour …… de la pince et X8 pour …… de la pince. * …… : information fin de la fermeture. * …… : information fin de l'ouverture. * …… : initialisation de la tâche.
  - Choix : préactionneurs : …… ; capteurs : ……
- **Tâche déplacement de la base (GT4)** (p.114, fig.19)
  - « Déplacement de la base par le …… commandé par le distributeur……
  - Signaux : * X5 pour le déplacement de la base de …… et X11 pour le déplacement de la base de …… * …… : information fin du déplacement de A vers B. * …… : information fin du déplacement de B vers A. * …… : initialisation de la tâche.
  - Choix : préactionneurs : …… ; capteurs : ……

3. (p.114) Compléter, pour le GCT, les phrases — **GRAFCET de coordination de tâches (GCT)** :
   - Description : « Il …… les quatre tâches. C'est un GRAFCET coordinateur de tâches. »
   - Signaux de coordination : * Lancement des tâches: …… * Fin de tâches : ……
   - Choix technologique associé : * actionneurs : - * capteurs et boutons du pupitre: ……

4. (p.115) La **figure 20** reproduit le GCT de la figure 14. Compléter la modélisation du GRAFECT [sic] synchronisé (structure 2) — **figure 21** : GCT à gauche ; barre « Lancement des tâches » avec 4 flèches : X1 / …… → GT1 « Avance/Recul » ; X2 + X6 / …… → [……] « Descente/Montée » ; …… / …… → GT3 « Fermeture/Ouverture » ; …… / …… → GT4 « Déplacement de la base » ; barre « Fin de tâches » : X12 / …… (GT1) ; …… / …… pour les trois autres.

##### Activité 3 — Mode de sécurité du robot (p.116–117)

Photo p.116 : capteur **BS** (bouton poussoir actionné par le capot) monté sur le montant du carter.

1. Mettre le robot en marche.
   - 1.1. Au cours de son fonctionnement normal, ouvrir le capot et décrire le comportement du système. Texte à trous : « L'ouverture du capot libère le bouton poussoir (**BS**) provoquant ainsi la coupure totale de l'énergie …… et de l'énergie …… Le robot revient immédiatement à une position bien déterminée « position vide ou assise ». »
   - 1.2. Laisser le capot ouvert et appuyer sur le bouton départ cycle **SB1**. Que remarque-t-on ? « Le robot reste …… dans sa position précédente. »
   - 1.3. Fermer le capot. Que remarque-t-on ? « Le robot se …… et prend la position …… décrite par le cahier des charges. »
   - 1.4. Déduire l'intérêt du bouton BS. « Le bouton poussoir (BS) est un bouton de ……, il assure la sécurité des …… et des ……. »
2. En se référant à « Aide à l'activité 3 » (QR), compléter les GRAFCETs de sécurité GS (figure 22), de conduite GC (figure 23) et l'équation de la réceptivité **R01** du GCT (figure 24).

**Figure 22 — GRAFCET de sécurité (GS)** (p.116) :
- Étape **0** (initiale), deux cases d'action : « GC {10} » et « …… » — commentaire « Forçage en situation initiale » (la source écrit `GC {10}` sans le préfixe `F/`).
- Transition 0→1 : $\overline{BS}$.
- Étape 1 : « Lancement du GRAFCET de conduite GC ».
- Transition 1→0 : …… « Défaillance ».

**Figure 23 — GRAFCET de conduite (GC)** (p.117) :

| Étape | Action / commentaire | Transition(s) de sortie |
|---|---|---|
| 10 (initiale) | — | …… → 11 |
| 11 | « Maintenance » | Acq → 12 |
| 12 | [……] action conditionnée par $\overline{SQ1}$, « Mise de la PO en état initial » | CI.(M/A).DP → 13 |
| 13 | « Arrêt en état initial » | divergence en OU : Aut.Dcy → 14 ; Man → 15 |
| 14 | « Lancement du GCT » | …… → 13 |
| 15 | « Mode de vérification » | Acq → 12 |

**Légende (p.117)** verbatim :

> Acq : Bouton d'acquittement permettant de réinitialiser une ou plusieurs étapes actives du GRAFCET.
> CI : Conditions initiales.
> SB1 : Bouton de départ cycle.
> Aut : Mode automatique.
> Man : Mode manuel.
> M/A : Interrupteur d'alimentation ou de coupure de l'énergie électrique.
> DP : Dispositif d'alimentation en énergie Pneumatique.

**Figure 24 — GCT** (p.117) : étape **20** (initiale) —( ……SB1.SQA « R01 » )→ 21 « Avance du bras » → … (pointillés) … → **32** « étape de synchronisation fin des tâches » —(……)→ 20.

**Figure 25** : photos — interrupteur **M/A** (ON/OFF, à côté de la prise secteur et de l'USB) ; dispositif **DP** (manodétendeur-filtre et vanne pneumatique).

##### Activité 4 — Programmation d'un GRAFCET synchronisé (p.118–119)

1. « En se référant à "Aide à l'activité 1" et à la figure 26, compléter le programme ci-dessous correspondant au GRAFCET synchronisé (structure 2 page 105). » (p.118)

**Figure 26 — schéma de simulation** :
- **PIC16F876A** : broches 9 OSC1/CLKIN, 10 OSC2/CLKOUT, 1 MCLR/Vpp/THV. Sorties : RB0 (21) → YV1 ; RB1 (22) → KA1 ; RB2 (23) → YV2 ; RB3 (24) → YV3 ; RB4 (25) → YV4 ; RB5–RB7 libres. Entrées : RC0 (11) ← SB1 ; RC1 (12) ← SQ1 ; RC2 (13) ← SQ6 ; RC3 (14) ← SQ5 ; RC4 (15) ← SQ4 ; RC5 (16) ← SQ3 ; RC6 (17) ← SQ2 ; RC7 (18) ← SQ13.
- **Partie opérative dessinée** : magasin G1 avec capteur SQ1 ; vérin poussoir (fins de course SQ6 / SQ5) sur distributeur YV1 ; portique de détection avec SQ2, SQ3, SQ4 ; goulottes G2–G5 ; trois vérins d'aiguillage (SQ8/SQ7, SQ10/SQ9, SQ12/SQ11) sur distributeurs YV2, YV3, YV4 (commande électrique, rappel par ressort) ; capteur SQ13 en bout de convoyeur ; moteur M du convoyeur commandé par le contact du relais KA1 ; bouton poussoir SB1.

**Programme (p.118–119)**, recopié avec ses pointillés :

```c
sbit SB1 at RC0_bit; sbit SQ1 at RC1_bit;
sbit SQ6 at RC2_bit; sbit SQ5 at RC3_bit;
sbit SQ4 at RC4_bit; sbit SQ3 at RC5_bit;
sbit SQ2 at RC6_bit; sbit SQ13 at RC7_bit;
sbit YV1 at RB0_bit; sbit KA1 at RB1_bit;
sbit YV2 at RB2_bit; sbit ..........................................;
sbit YV4 at RB4_bit;
bit x1,x2,x3,x4,x5,x6,x7,x8,x9,x10,x11,x12,
    x13,x14,x15,x16,x17,x18,x19,x20,........................;

void tache1(){ // Tâche de positionnement (GT1)
if(x5 && x2) {x5=0; x6=1;}
if(x6 && SQ6) {x6=0; x7=1;}
if(x7 && SQ5) {..........................................}
if(.........................................) {x8=0; x5=1;}
YV1=x6;
          }
void tache2(){ // Tâche de déplacement (GT2)
if(x9 && x3) {............................................}
if(.....................................) {x10=0; x9=1;}
KA1=.............;
          }
void tache3(){ //Tâche d'aiguillage de la pièce de type 1 (GT3)
if(x11&&x4 && SQ4&&(!SQ2)&&(!SQ3)) {x11=0; x12=1;}
if(............................................) {x12=0; x13=1;}
if(x13 && x1) {....................................}
YV2=x12;
          }
void tache4(){ // Tâche d'aiguillage de la pièce de type 2 (GT4)
if (x14&&x4&& SQ4&&(!SQ2)&&SQ3) {x14=0; x15=1;}
if (x15 && SQ13) {x15=0; x16=1;}
if (x16 && x1) {x16=0; x14=1;}
YV3=...............................;
          }
void tache5(){ //Tâche d'aiguillage de la pièce de type 3 (GT5)
if (x17&&x4&&SQ4&&SQ2&&(!SQ3)) {...........................................}
if (x18 && SQ13) {x18=0; x19=1;}
if (.................................................) {x19=0; x17=1;}
YV4=x18;
          }
void tache6(){ // Tâche d'aiguillage de la pièce de type 4 (GT6)
if (.........................................................................................) {x20=0; x21=1;}
if (x21 && SQ13) {x21=0; x22=1;}
if (x22 && x1) {................................................}
          }

void main() {
TrisB=0x00; TrisC=0x..................;
PortB=0;
x1=.........; x2=0; x3=0; x4=0; x5=.........; x6=0; x7=0; x8=0;
x9=.........; x10=0;
x11=.........; x12=0; x13=0; x14=.........; x15=0; x16=0;
x17=.........; x18=0; x19=0; x20=.........; x21=0; x22=0;

while (1) {
// GRAFCET de coordination (GCT)
if (x1 && SB1 && SQ1) {x1=0; x2=1;}
if (..............................................) { x2=0; x3=1;}
if (x3 && x10) { x3=0; x4=1;}
if (x4 && (x13||x16||...................................................)) {x4=0;x1=1;}

tache1(); // Appel tâche de positionnement (GT1)
tache2(); // ........................................................................
tache3(); // Appel tâche d'aiguillage de la pièce de type 1 (GT3)
tache4(); // Appel tâche d'aiguillage de la pièce de type 2 (GT4)
tache5(); // Appel tâche d'aiguillage de la pièce de type 3 (GT5)
tache6(); // Appel tâche d'aiguillage de la pièce de type 4 (GT6)
}
}
```

2. « Saisir le programme précédent à l'aide du compilateur MikroC puis simuler son fonctionnement à l'aide d'un logiciel de simulation. » (p.119)

##### Résumé (p.120–121) — transcription intégrale

**1 Dialogue entre GCT et GT** (p.120)

> - Une tâche démarre suite à un ordre provenant d'un GRAFCET de niveau supérieur. Elle s'exécute de manière autonome et elle envoie une réponse lorsqu'elle prend fin.
> - Le dialogue entre GRAFCET de coordination et GRAFCET tâche est basé sur le principe suivant:
> Appel (1) → Exécution (2) → Réponse (3) → Initialisation (4)

**Figure (p.120)** : à gauche « GRAFCET de coordination : GCT » — étape 1, transition X14, étape 2, suite en pointillés. À droite « GRAFCET tâche : GT » — étape initiale 10 (« étape initiale de la Tâche »), transition X1 (« Condition de lancement de la tâche : signal logique X1 =1 »), étape 11, …, étape 14, transition « $\overline{X1}$ ou X2 » (« Condition de fin de la tâche : l'ordre provient de GCT »), retour à 10. Flèches : (1) « Appel — Ordre : début de la Tâche » (étape 1 → transition X1) ; (3) « Réponse — Information : fin de la Tâche » (étape 14 → transition X14) ; (4) « Initialisation — Ordre : fin de la Tâche » (étape 2 → transition de fin) ; (2) « Exécution » le long des étapes 11 à 14. Texte de la phase 2 :

> "Description de la tâche : - Tâche en cours d'exécution. - Cette phase ne peut pas être contrôlée par le GCT. - Seule le GRAFCET de sécurité peut contrôler cette phase."

(`Seule le` [sic])

> "Tâche d'attente d'une réponse, elle envoie une information logique X14 au GCT "

(sic : la phrase désigne l'étape 14, d'attente.)

**2 Hiérarchisation** (p.120–121)

> L'émission d'un ordre de forçage d'un GRAFCET sur un autre implique une hiérarchie entre ces deux GRAFCETs.
> - Le premier GRAFCET est appelé GRAFCET de surveillance ou de sécurité (GS). Il gère l'énergie sur la P.O et les procédures de sécurité.
> - Le second GRAFCET est appelé GRAFCET de conduite (GC). Il gère les modes de marche et d'arrêt.

**Schéma de hiérarchie** : quatre blocs empilés — **GS** « /* Niveau SURVEILLANCE — Gestion de l'énergie sur la P.O. */ » ; flèche « /* ordre sans forçage » vers **GC** « /* Niveau CONDUITE — Gestion de modes de marches et d'arrêts */ » ; « /* coordination sans forçage » vers **GCT** « /* Niveau PRODUCTION — Coordination des tâches de la production */ » ; « /* coordination sans forçage » vers **GT** « /* Tâches */ ». Flèches en pointillés « /* ordres de forçage */ » : de GS vers GC, GCT et GT ; de GC vers GCT.

> - Le GRAFCET (GS) est hiérarchiquement supérieur au GRAFCET (GC).
> - Le GRAFCET (GC) est hiérarchiquement supérieur au GRAFCET (GCT).
> - Le GRAFCET (GS) force le GRAFCET (GC) mais (GC) ne peut pas forcer (GS).
> - Le GRAFCET (GS) force (GC) et (GCT).
> - (GC) force (GCT) mais (GCT) ne peut forcer ni (GC) ni (GS). (p.121)

**3 Exemple : GRAFCET de sécurité (GS)** (p.121)

GRAFCET : étape initiale 0 avec deux actions de forçage « GC {10} » et « GCT {20} » (« situation de forçage ») —($\overline{ARU}$)→ étape 1 —(ARU)→ retour à 0.

> - Lorsque l'étape 0 est active, les GRAFCETs de conduite (GC) et de coordination de tâches (GCT) sont forcés en situation initiale : les étapes 10 et 20 respectivement des GRAFCETS de conduite (GC) et de coordination de tâches (GCT) sont forcées à un. Le système enchaîne ses actions normalement (marche automatique du système) si le bouton ARU n'est pas enfoncé ($\overline{ARU}$ = 1).
> - En cas de défaillance et lorsque le bouton d'arrêt d'urgence (ARU ) est actionné (ARU = 1), l'étape 0 du GRAFCET de sécurité est réactivée et les GRAFCETs de conduite (GC) et de coordination de tâches (GCT) sont forcés en situation initiale.
> - Après réparation ou maintenance et déverrouillage de "ARU", le système enchaîne ses actions ( l'étape 1 du (GS) est active ).

**4 Arrêt d'urgence** (p.121)

> L'arrêt d'urgence provoque une mise hors énergie des actionneurs, l'arrêt immédiat de tout processus en cours.

Tableau à trois colonnes illustrées : « bouton poussoir d'arrêt d'urgence avec clé. » (boîtier jaune, coup-de-poing rouge « EMERGENCY STOP », clés) ; « Bouton d'arrêt d'urgence sur un tableau de commande. » (photo) ; « Symbole électrique du bouton d'arrêt d'urgence. » (contact à ouverture commandé par un coup-de-poing à accrochage). QR « Evaluation TH3_seq2 ».

##### Je réalise mon projet (p.122)

> Remarque : Les projets proposés sont à titre indicatif. Les élèves peuvent choisir leurs propres projets ou bien l'enseignant peut fournir des projets.

« **Réalisation d'une carte de commande du monte charge à base d'un microcontrôleur 16F84A** (programmation en MikroC d'un GRAFCET synchronisé) ». Figures : photo du monte-charge ; photo de la carte (repères RL-MON, RL-DES, MON, COM, DES) et typon (« Carte de commande et typon »).

**Schéma de simulation de la carte de commande du monte charge** :
- PIC16F84A : 16 OSC1/CLKIN, 15 OSC2/CLKOUT, 4 MCLR. RA0 (17) → LED verte MON (R1 = 220) et entrée 1B du ULN2003A ; RA1 (18) → LED rouge DES (R2 = 220) et 2B ; les deux résistances à la masse. RA2 (1) ← E2 ; RA3 (2) ← E1 ; RA4/T0CKI (3) ← E0 (capteurs d'étage). RB0/INT (6) libre ; RB1 (7) ← CY1 ; RB2 (8) ← CY2 ; RB3 (9) ← CY3 ; RB4 (10) ← MAN-AUTO ; RB5 (11) ← AE0 ; RB6 (12) ← AE1 ; RB7 (13) ← AE2.
- ULN2003A : COM (9) au 12 V ; 1C (16) → bobine RL-MON ; 2C (15) → bobine RL-DES ; 3B–7B / 3C–7C non utilisés.
- Moteur Mt entre les communs des deux contacts inverseurs de RL-MON et RL-DES ; chaque inverseur commute entre 12 V et la masse (au repos : masse).
- Monte-charge dessiné avec moteur Mt en tête et capteurs E0, E1, E2 (cabine en E0).

##### Grille d'auto-évaluation (p.123) — « Thème3_Seq 2 »

Degrés : 5 Excellent (98 %), 4 Très bien (85 %), 3 Passable (50 %), 2 Insuffisant (35 %), 1 faible (15 %).
- **CD 1.5: Résoudre un problème de logique séquentielle.** J'ai réussi à faire une description optimale d'un système technique en fonctionnement par un GRAFCET synchronisé.
- **CD 2.5 : Réaliser un montage à base de circuits séquentiels et analyser le fonctionnement.** j'ai réussi à mettre en œuvre un circuit séquentiel. / J'ai réussi à piloter un système technique par un GRAFCET au moyen d'un logiciel approprié ou par une carte programmée.
- **CD 3.5 : Lire et décoder le schéma du circuit de commande d'un système séquentiel et en rendre compte.** J'ai réussi à traduire un cahier des charges fonctionnel en un GRAFCET synchronisé.
- **Les compétences de vie et les éducations à…** : J'ai coopéré d'une manière active avec les membres du groupe. / J'ai développé souvent mon esprit critique dans des situations de débat autour du choix d'une solution. / j'ai argumenté à chaque fois mes réponses à l'enseignant ou à mes collègues. / J'ai respecté les règles de sécurité mentionnées pendant toutes les manipulations. / J'ai bien travaillé avec les autres en comprenant et en respectant leur diversité. / J'ai appris à prendre les décisions d'une manière efficace. / J'ai exprimé mes idées d'une manière claire, courte et dans un langage adapté à mes différents interlocuteurs.

##### Bornes de scope observées (séquence 2)

**INCLUS** : GRAFCET classique vs synchronisé sur un même cahier des charges (p.104–105, 110–112) ; GRAFCET de coordination de tâches (GCT) et GRAFCETs tâches (GT), signaux de lancement / fin / initialisation par variables d'étape Xi (p.105–115, résumé p.120) ; choix préactionneurs/capteurs par tâche ; divergence en OU dans la structure classique (p.105) et dans le GC (p.117) ; mode de sécurité, GS et GC, forçage `GC {10}`, `GCT {20}`, hiérarchie GS > GC > GCT > GT (p.116–117, 120–121) ; arrêt d'urgence (p.121) ; modes Aut / Man (p.117) ; traduction d'un GRAFCET synchronisé en MikroC (une fonction par tâche, variables bit d'étape) (p.118–119) ; EDUGRAF, simulation.

**EXCLU (constaté)** : pas de cours théorique sur les règles d'évolution ni sur la syntaxe normalisée `F/` du forçage ; pas de divergence en ET ni d'étapes d'attente formalisées autrement ; pas de macro-étapes, d'encapsulation, de GEMMA ; pas de temporisations ni de compteurs dans cette séquence ; pas de programmation Ladder/API (l'API n'est que cité).

**Incertitudes / points à signaler** : « GRAFECT » [sic] (p.109, p.115) ; `GC {10}` sans préfixe `F/` (p.116, p.121) ; résumé p.120 : « Seule le GRAFCET de sécurité » [sic] ; la figure p.120 note la fin de tâche « $\overline{X1}$ ou X2 ».  Numérotation des étapes différente entre les activités : GCT 0–11 et tâches 12–30 (p.111–115), puis GS 0–1, GC 10–15, GCT 20–32 (p.116–117).

### Thème 4 — Amplificateurs linéaires intégrés (fonction TRAITER, p.124–157)

#### Ouverture du thème (p.124)

> Le thème "Amplificateur linéaire intégré" permettra aux apprenants d'approfondir leurs savoirs relatifs à l'étude des Amplificateurs Linéaires Intégrés, d'enrichir, davantage, leurs habiletés relatives à la conception, la réalisation et l'étude des circuits à base d'A.L.I en vue de résoudre un problème de traitement et de transmission des signaux.

**COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES ATTENDUES** :
> CD 1.8 — Concevoir ou choisir un montage à base d'A.L.I en réponse à un besoin.
> CD 2.8 — Réaliser un montage ou une carte électronique à base d'A.L.I et analyser son fonctionnement.
> CD 3.8 — Lire et représenter le schéma électronique d'une carte de commande à base d'A.L.I et en rendre compte.

**COMPÉTENCES DE VIE VISÉES** : Résolution de problèmes. Esprit critique. Communication.

**AMPLIFICATEURS LINÉAIRES INTÉGÉRS** [sic] :
1. **Prérequis** : encadré VIDE dans le manuel (vérifié au zoom).
2. **Savoirs et savoir-faire nouveaux** : * Amplificateur Linéaire Intégré : Présentation. Caractéristiques. Opérateurs analogiques. Comparateur à hystérésis. Applications.
3. **Conditions matérielles nécessaires** : Logiciels. Cartes de traitement des signaux. Maquettes didactiques. Oscilloscope. G.B.F. Alimentation stabilisée.
4. **Critères d'évaluation** : Identification correcte d'un montage à base d'A.L.I. Mise en oeuvre réussie d'un montage à base d'A.L.I. Analyse pertinente des données d'un montage à base d'A.L.I. Solution du problème correcte et optimale. Prise de décision efficace. Respect total des règles de communication.

**Contenu du thème 4 (p.125)** : situation déclenchante = Activité N°1 ; « J'observe, j'analyse la situation et je fixe un plan d'action et les étapes à suivre. » SÉQUENCE 1 : Amplificateur linéaire intégré — **Régime linéaire** : activités 2 à 7 ; **Régime saturé** : activités 8 à 12. CD1.8, CD2.8, CD3.8. Supports : ressources numériques, logiciels, microcontrôleurs, maquettes didactiques, ordinateurs, vidéoprojecteur, GBF, oscilloscope, alimentations stabilisées, fils de raccordement, etc. Intégration : « J'intègre mes acquis et je réalise mon P.C.E (Projet Commun Encadré). » QR : « Projet : Fabrication d'une enceinte Bluetooth », « Evaluation TH4 », « Cours TH4 ».

#### Séquence 1 — Amplificateur linéaire intégré (p.126–157)

##### Activité 1 — Situation déclenchante : enceinte Bluetooth (p.126–127)

> Les enceintes Bluetooth (Figure 1) sont devenues aujourd'hui un moyen aisé et pratique de disposer d'un très bon son en toutes circonstances via la fonction Bluetooth d'un téléphone portable ou d'une tablette.
> Une fois le module Bluetooth est connecté à une tablette ou à un téléphone portable, l'enceinte Bluetooth amplifie le son pour écouter plus confortablement de la musique ou bien la radio. (p.126)

> **Problématique :** Comment fabriquer ma propre enceinte Bluetooth? (p.126)

- Figure 1 : photos d'enceintes du commerce (JBL, Bose…).
- **Idée n°1** : constitution — figure 2 « Eléments de base d'une enceinte Bluetooth » : téléphone → signal Bluetooth → module Bluetooth, amplificateur audio (circuit **LM386**), batterie Li-ion, chargeur Li-ion, haut-parleurs. Figure 3 « Equipements d'une enceinte Bluetooth » : prise jack, module bluettoh [sic], interrupteur, batterie Li-ion, H.P gauche, amplificateur, H.P droite, chargeur Li-ion.
- **Idée n°2 (p.127)** — figure 4, schéma de principe : « Entrée auxiliaire » et « Module Bluetooth » → « Amplificateur » → deux « Haut-parleurs » ; « Batterie Li-ion » alimente (DC POWER) le module, l'amplificateur et reçoit le « Chargeur Li-ion » (« Entrée USB »). QR « savoir plus Batterie (Li-ion) ».

**J'analyse la situation — En petits groupes (p.127) :**

1. Compléter par les termes : `œuvre ; amplification ; caractéristiques ; électronique.`
   - Quel est le rôle de la fonction ……?
   - Par quel composant …… peut-on réaliser cette fonction?
   - Quelles sont les principales …… du composant qui assure la fonction amplification?
   - Comment mettre en …… un montage amplificateur?
2. Répondre (lignes `……`) :
   - Quels sont les composants électroniques de base constituant une enceinte Bluetooth ?
   - Pour bien écouter de la musique, peut-on connecter directement le module Bluetooth au haut-parleur ? pourquoi ?
   - D'après la séquence vidéo, quelle est la solution adoptée par le constructeur de l'enceinte pour réaliser la fonction amplification ?

##### Activité 2 — Étude de la fonction amplification (p.127–129)

1. « Lancer le logiciel ISIS-demo et ouvrir le fichier « ALI_audio ». On obtient sur l'écran de l'ordinateur le schéma de montage à base du circuit intégré LM386 (figure 5). »

**Figure 5 (p.128)** : source AUDIO → entrée e+ (tension **Ve** par rapport à la masse) ; entrée e− reliée à la masse par **R1 = 1 k** ; contre-réaction entre la sortie et e− par le potentiomètre **RV = 100 k** (réglé à 50 %, curseur relié à e−) ; alimentation +Vcc / −Vcc ; sortie **Vs** → haut-parleur (SPEAKER) relié à la masse ; oscilloscope : voie C sur Ve, voie D sur Vs.

- 1.1. Lancer la simulation et visualiser Ve et Vs à l'oscilloscope.
- 1.2. « Régler les sensibilités des voies C, D et de la base de temps (figure 7). On obtient les oscillogrammes représentés à la figure 6. » **Figure 7** : voie C = « 5 » (position V), voie D = 0.2 V, base de temps = 1m (ms). **Figure 6** : deux signaux audio de même forme, Vs (vert) d'amplitude à l'écran environ 1,8 fois celle de Ve (magenta), sans déphasage. [erreur source] Le « 5 » de la voie C est bien imprimé, repère sur la graduation 5 du côté V (confirmé au zoom, figures 6 et 7) : avec 5 V/div sur C et 0,2 V/div sur D, Vs serait environ 14 fois plus PETITE que Ve, ce qui contredit l'amplification demandée en 1.2.b et le montage (R1 = 1 k, RV = 100 k). Ne pas tirer d'amplification chiffrée de ces réglages.
  - a. Comparer la forme des deux signaux : « Ve et Vs …… »
  - b. Comparer les amplitudes, conclure : « L'amplitude de Vs est plus …… que l'amplitude de Ve. » « Le montage ainsi simulé a permis d'obtenir un signal de sortie …… grâce à l'utilisation d'un composant électronique **U1** appelé **Amplificateur Linéaire Intégré (A.L.I)**. »
2. Compléter le paragraphe et le modèle fonctionnel avec : `faible ; l'amplitude ; amplifie ; amplifier; grande ; même ; faible amplitude.`
   > « Le signal audio à l'entrée du circuit est de …… amplitude. Pour cela, on a besoin d'un circuit électronique appelé « ampli » ou amplificateur qui …… (augmente) …… de ce signal. D'où, à partir d'un signal électrique de ……, un amplificateur électronique reproduit le …… signal avec une amplitude plus ……
   - **Figure 8 (p.129)** — modèle fonctionnel : bloc « …… » ; entrée « Signal électrique de faible amplitude » ; contrôles « Marche/arrêt » et « WE » ; sortie « Signal électrique amplifié » ; processeur « Amplificateur électronique ».
3. Se référer à « Aide à l'activité 2 » (QR).
   - 3.1. Compléter les deux symboles de l'A.L.I (**figure 9**) : symbole triangulaire (entrées + et −, deux broches d'alimentation, sortie) et symbole rectangulaire normalisé (triangle ▷ et ∞ imprimés ; repères des entrées à compléter) ; toutes les bornes et flèches de tension (vers la masse) sont en `……`.
   - 3.2. Compléter : « Un A.L.I présente essentiellement : Une …… notée par ( e⁺ ) ; une entrée inverseuse notée par ( …… ) ; une …… notée par ( S ) ; une …… notée par ( +Vcc ); une polarisation négative notée par ( …… ). La polarisation de l'A.L.I peut être …… ou …… »
   - 3.3. Préciser les régimes de fonctionnement d'un A.L.I : ……
   - 3.4. Caractéristiques d'un A.L.I idéal, tableau à compléter :

| $V_d = V_{e^+} - V_{e^-}$ (régime linéaire) | Ze | Zs | $i^+ = i^-$ | Ads |
|---|---|---|---|---|
| …… | …… | …… | …… | ∞ |

##### Activité 3 — Les calculateurs et les opérateurs analogiques (p.130–134)

**Calculateur analogique (p.130)** :

> Un calculateur analogique (Figure 10) est constitué d'un ensemble de modules électroniques (et/ou électromécaniques) interconnectés pour modéliser un problème à résoudre. Il constitue un outil générique de résolution d'équations différentielles.
> Son principe consiste à représenter les variables de ces équations par des tensions électriques et les opérateurs mathématiques par des opérateurs analogiques connectés conformément aux équations du système différentiel.
> Les calculateurs analogiques sont souvent utilisés dans les systèmes de contrôle des moteurs pour effectuer des tâches de commande et de régulation en temps réel.

(Figure 10 : photo d'un calculateur analogique.)

**Exemple : Module de gestion thermique des batteries de véhicules électriques (p.130)** :

> La température joue un rôle primordial dans l'efficacité et la sécurité des batteries. Pour cette raison, la batterie du véhicule est équipée d'un module de gestion thermique (figure 12), qui mesure d'une façon continue la température de la batterie à l'aide du capteur LM35 et intervient lorsqu'il est nécessaire pour maintenir cette température (Tbat ) entre deux valeurs limites Tmin=20°C et Tmax=40°C pour lesquelles la batterie fonctionne de manière optimale : 20°C < Tbat < 40°C.
> Le capteur de température LM35 délivre à sa sortie une tension VLM proportionnelle à la valeur de la température de la batterie Tbat (exprimée en °C) : VLM= k.Tbat , avec k= 10 mV/°C.
> Tensions de polarisation : Vcc = 12V et -Vcc = 0V.
> On prend Vmin = 2V pour Tmin = 20°C et Vmax = 4V pour Tmax = 40°C.

(Figure 11 : capteur LM35, boîtier à 3 pattes.)

**Figure 12 (p.131) — module de gestion thermique** :
- **U1 LM35** (capteur, alimenté 12 V, affiche 60.0), sortie VOUT = **VLM** → entrée + de U2.
- **U2** (±12 V) : amplificateur non inverseur, **R1 = 1 k** (entrée − à la masse), **R2 = 9 k** (contre-réaction) ; sortie **VT**.
- Pont diviseur 12 V — **R3 = 8 k** — **R4 = 2 k** — **R5 = 2 k** — masse : nœud R3/R4 = **Vmax**, nœud R4/R5 = **Vmin**.
- **U3** (±12 V) : + = VT, − = Vmax → **Vs1** → **R6 = 5 k** → base de **Q1 2N2219** → bobine du relais **KA1 (12 V)** avec diode de roue libre **D3** ; contact KA1 alimentant la LED **D1** (rouge, « Voyant témoin (Refroidir batterie) ») + **R7 = 220**.
- **U4** (±12 V) : + = Vmin, − = VT → **Vs2** → **R8 = 5 k** → base de **Q2 2N2219** → relais **KA2** (diode **D4**) ; contact KA2 → LED **D2** (verte, « Voyant témoin (Chauffer batterie) ») + **R9 = 220**.
- ⚠ Le texte p.130 dit « −Vcc = 0V » alors que le schéma alimente U2, U3, U4 en ±12 V [incohérence de la source].

« Simuler le montage de la figure 12 et conclure sur la fonction assurée par chaque circuit en complétant les phrases par les termes : comparer ; amplifier; Vmax; Vmin. » (p.131)
- Le circuit U2 permet d'…… le signal d'entrée 10 fois : VT = 10.VLM ;
- le circuit U3 permet de …… le signal VT à une tension de référence …… ;
- le circuit U4 permet de …… le signal VT à une tension de référence …….

**Les opérateurs analogiques (p.131)** :

> Les opérateurs analogiques sont à base d'Amplificateurs Linéaires Intégrés (A.L.I). Associés à des éléments passifs linéaires ou non, les A.L.I (généralement les C.I µA741) ont été conçus pour effectuer des opérations mathématiques dans les calculateurs analogiques : ils permettent d'implémenter facilement les opérations mathématiques de base comme l'addition, la soustraction, l'intégration, la dérivation et d'autres. Par la suite, l'amplificateur opérationnel est utilisé dans bien d'autres applications comme la commande des moteurs, la régulation de tension, les sources de courants ou encore les oscillateurs.
> Les principaux opérateurs analogiques, réalisés par un calculateur analogique, sont représentés à la figure 13 par leur montage et leur équation reliant la grandeur de sortie à la (aux) grandeur(s) d'entrée(s).

**Figure 13 (p.132)** — « Modules d'un calculateur analogique à base du circuit intégré µA741 ou autres. »

| Montage | Câblage | Équation imprimée |
|---|---|---|
| 1 | Ve —R1— e− ; R2 en contre-réaction ; e+ à la masse | $V_s = -\frac{R_2}{R_1}V_e$ |
| 2 | Ve1 —R1— e−, Ve2 —R1— e− ; R2 en contre-réaction ; e+ masse | $V_s = -\frac{R_2}{R_1}(V_{e2}+V_{e1})$ |
| 3 | e− à la masse par R1 ; R2 en contre-réaction ; Ve sur e+ | $V_s = (\frac{R_2}{R_1}+1)V_e$ |
| 4 | Ve1 —R— e+, Ve2 —R— e+ ; e− à la masse par R et relié à la sortie par R | $V_s = V_{e2}+V_{e1}$ |
| 5 | Ve1 —R1— e− ; R2 en contre-réaction ; Ve2 —R1— e+ ; R2 entre e+ et masse | $V_s = \frac{R_2}{R_1}(V_{e2}-V_{e1})$ |
| 6 | courant Ie sur e− ; R2 en contre-réaction ; e+ masse | $V_s = -R_2 \cdot I_e$ |
| 7 | Ve sur e+, Vref sur e− ; aucune contre-réaction ; ±Vcc | (voir ci-dessous) |
| 8 | R1 entre masse et e+ ; R2 entre sortie et e+ ; Ve sur e− | (voir ci-dessous) |
| 9 | Ve —R1— e+ ; R2 entre sortie et e+ ; e− à la masse | (voir ci-dessous) |

Montages 7, 8, 9 : $V_s = +V_{cc}$ si Vd > 0 ; $V_s = -V_{cc}$ si Vd < 0.

**En petits groupes (p.132–133) :**
1. Déterminer l'opération réalisée par le µA741, avec les termes `amplification ; comparaison ; addition (somme) ; soustraction ; conversion.`

| Montages | 1,3 | 5 | 4 | 2 | 6 | 7,8,9 |
|---|---|---|---|---|---|---|
| Opérations analogiques réalisées | …… | …… …… | …… | …… …… | …… | …… |

2. Quelle est la différence entre les montages 3 et 8 ? « Montage 3 : …… Montage 8 : …… »
3. Compléter le tableau (p.133) :

| Type des boucles | contre-réaction R vers l'entrée − (dessin) | réaction R vers l'entrée + (dessin) | aucune liaison (dessin) |
|---|---|---|---|
| Numéro de montage | Montages : 1,2,3,4,5,6 | Montages : 8, 9 | Montage : 7 |
| Sortie reliée à l'entrée (inverseuse, non inverseuse ou pas de liaison) | …… | …… | …… |
| Fonctionnement en boucle (ouverte ou fermée) | …… | …… | …… |
| Régime (linéaire ou saturé) | linéaire | …… | …… |

**I- ÉTUDE DES OPÉRATEURS ANALOGIQUES (p.133)** :

> Les appareils ci-dessous (figure 14) sont utilisés pour la suite des activités.
> - Le Générateur Basse Fréquence (GBF) permet de délivrer des signaux triangulaires ou sinusoïdaux ou rectangulaires de fréquence variable appliqués aux entrées des A.L.I.
> - L'oscilloscope permet de visualiser les signaux aux entrées et à la sortie de l'A.L.I.
> - L'alimentation stabilisée permet d'alimenter les A.L.I par une tension continue symétrique ou asymétrique pour assurer leur polarisation.

Figure 14 : photos alimentation stabilisée, GBF, oscilloscope. Figure 15 (p.134) : photo du banc câblé.

##### Activité 4 — Étude du montage 1 (p.134–135)

**1. Étude pratique**
- 1.1. « A l'aide d'un logiciel de simulation, d'un simulateur ou d'une maquette, câbler le montage de la figure 16. On prendra : R1 = 1kΩ , R2 = 2kΩ et Ve : signal sinusoïdal d'amplitude 1V et de fréquence 250Hz. ±Vcc = ±12V. » **Figure 16** : GBF (Ve) —R1— e− ; R2 en contre-réaction ; e+ masse ; oscilloscope voie X sur Ve, voie Y sur Vs.
- 1.2. Visualiser Ve et Vs à l'oscilloscope.
- 1.3. Mesurer pour un instant donné : « Ve = …… , Vs = …… »
- 1.4. Trouver la relation entre Vs et Ve : « Vs = …… »
- 1.5. Déduire l'amplification en tension Av = Vs / Ve : ……
- 1.6. « Le signal de sortie Vs est de même …… que le signal d'entrée Ve mais inversé et …… deux fois. » ; « Le signal de sortie Vs est en …… de phase par rapport à Ve. »
- 1.7. Déduire le nom de ce montage : ……
- 1.8. Représenter sur la **figure 17** l'oscillogramme de Vs (grille Ve(V), Vs(V) / t(ms), sinusoïde Ve déjà tracée, deux périodes, sans graduations chiffrées) et sur la **figure 18** la caractéristique de transfert Vs = f(Ve) (grille vierge, axes Ve(V), Vs(V)).
- 1.9. « Faire augmenter l'amplitude de Ve de manière à avoir Vemax > 6V. Conclure. » ……

**2. Interprétation et analyse** — « L'A.L.I est supposé parfait (idéal). » (**figure 19** : même montage 1)
- 2.1. Établir l'expression de Vs en fonction de Ve, R1 et R2. ……
- 2.2. En déduire Av = Vs/Ve en fonction de R1 et R2. ……
- 2.3. Pour R1 = 1kΩ, R2 = 2kΩ, calculer Av. ……

**3. Récapitulons les nouveaux savoirs (p.135)** :

> Un montage à base d'A.L.I fonctionne comme un amplificateur inverseur :
> - S'il fonctionne en régime …… ; - si le signal Ve est appliqué à l'entrée …… ; - si la valeur de Vs ne dépasse pas les tensions de saturation : …… < Vs < ……
> Le montage est dit : amplificateur inverseur si R2 …… R1. Le montage est dit : inverseur si R2 …… R1. Le montage est dit : atténuateur si R2 …… R1.

##### Activité 5 — Étude du montage 2 (p.136–137)

**1. Étude pratique** : « Le montage 2 est obtenu en appliquant une deuxième tension sur l'entrée inverseuse du montage 1, comme l'indique la figure 20. On prendra : R1 = R2 = R = 1kΩ, Ve1 : signal sinusoïdal d'amplitude 1V et de fréquence 250Hz et Ve2 : signal sinusoïdal d'amplitude 2V et de même fréquence que Ve1, ±Vcc = ±12V. »
- 1.1. Câbler le montage (**figure 20** : sources Ve2 et Ve1, chacune via une résistance R1 vers e− ; R2 en contre-réaction ; e+ masse ; oscilloscope A = Ve2, B = Ve1, C = Vs).
- 1.2. Visualiser Ve1, Ve2, Vs.
- 1.3. Mesurer : « Ve1 = ……, Ve2 = ……, Vs = …… »
- 1.4. Relation : « Vs = …… »
- 1.5. Nom du montage : ……
- 1.6. Représenter l'oscillogramme de Vs (**figure 21** : grille Ve1(V), Ve2(V), Vs(V) / t(ms) ; Ve1 (bleu) et Ve2 (vert, amplitude double) tracées en phase, deux périodes).

**2. Interprétation et analyse (p.137)** — A.L.I idéal ; **figure 22** (sommateur inverseur).
- 2.1. « En appliquant la loi de Kirchhoff, établir l'expression de Vs en fonction de Ve1, Ve2, R1 et R2. » ……
- 2.2. « Pour R1 = R2 = R, déduire l'expression de Vs en fonction de Ve1 et Ve2 et le nom du montage. » ……

**3. Récapitulons les nouveaux savoirs (p.137)** :

> Un montage à base d'A.L.I fonctionne comme un sommateur inverseur :
> - S'il fonctionne en régime …… ; - si les deux signaux Ve1 et Ve2 sont appliqués à l'entrée …… ; - si la valeur de Vs ne dépasse pas les tensions de saturation: …… < Vs < …… - si les résistances utilisées ont la …… valeur.

##### Activité 6 — Étude du montage 3 (p.137–138)

- 1.1. Câbler le montage de la **figure 23** (Ve sur e+ ; e− : R1 à la masse, R2 vers la sortie ; ±Vcc ; oscilloscope X = Ve, Y = Vs). « On prend : R1 = 1kΩ , R2 = 2kΩ et Ve : signal sinusoïdal d'amplitude 1V et de fréquence 250Hz. »
- 1.2. Visualiser Ve et Vs.
- 1.3. « Ve = …… et Vs = …… »
- 1.4. « Vs = …… » (relation entre Vs et Ve)
- 1.5. « Av = Vs / Ve = …… »
- 1.6. « Le signal de sortie Vs est de …… que le signal d'entrée Ve mais …… fois. » ; « Le signal de sortie Vs est en …… par rapport à Ve. »
- 1.7. Nom du montage : ……
- 1.8. Représenter Vs (**figure 24** : Ve sinusoïdale tracée, deux périodes, grille Ve(V), Vs(V) / t(ms)).

**2. Interprétation et analyse (p.138)** — A.L.I idéal ; **figure 25** (montage 3).
- 2.1. Par la loi de Kirchhoff, établir Vs en fonction de Ve, R1 et R2. ……
- 2.2. En déduire Av = Vs/Ve en fonction de R1 et R2. ……
- 2.3. « En se référant à la figure 12, vérifier l'expression de VT=f(VLM). » ……

**3. Récapitulons** :

> Un montage à base d'A.L.I fonctionne comme un amplificateur non inverseur : - S'il fonctionne en régime …… ; - si le signal Ve est appliqué à l'entrée …… ; - si la valeur de Vs ne dépasse pas les tensions de saturation : …… < Vs < ……

##### Activité 7 — Étude du montage 4 (p.139–140)

« Le montage 4 est obtenu en appliquant une deuxième tension sur l'entrée non inverseuse du montage 3, comme l'indique la figure 26. On prend : R1 = R2 = R = 1kΩ, Ve1 : signal sinusoïdal d'amplitude 1V et de fréquence 250Hz et Ve2 : signal sinusoïdal d'amplitude 2V et de même fréquence que Ve1, ±Vcc = ±12V. »
- **Figure 26** : Ve2 et Ve1, chacune par R vers e+ ; e− : R à la masse et R vers la sortie ; oscilloscope A = Ve2, B = Ve1, C = Vs.
- 1.1 câbler ; 1.2 visualiser ; 1.3 « Ve1 = …… , Ve2 = …… , Vs = …… » ; 1.4 « Vs = …… » ; 1.5 nom du montage …… ; 1.6 tracer Vs sur la **figure 27** (Ve1 amplitude 1 et Ve2 amplitude double tracées en phase).
- **2.** « L'A.L.I est supposé parfait (idéal). En appliquant la loi de Kirchhoff, établir l'expression de Vs en fonction de Ve1 et Ve2. » (**figure 28**) ……
- **3. Récapitulons (p.140)** :

> Un montage à base d'A.L.I fonctionne comme un sommateur non inverseur : - S'il fonctionne en régime …… ; - si les deux signaux Ve1 et Ve2 sont appliqués à l'entrée …… ; - si la valeur de Vs ne dépasse pas les tensions de saturation: …… < Vs < …… - si les résistances utilisées ont la …… valeur.

##### Activité 8 — Étude du montage 5 (p.140–141)

- 1.1. Câbler la **figure 29** : Ve1 —R1— e− ; R2 en contre-réaction ; Ve2 —R1— e+ ; R2 entre e+ et masse ; oscilloscope A = Ve1, B = Ve2, C = Vs. « On prend : R1 = 1kΩ , R2 = 3kΩ , Ve1 : signal sinusoïdal d'amplitude 1V et de fréquence 250Hz et Ve2 : signal sinusoïdal d'amplitude 2V et de fréquence 250Hz. ±Vcc = ±12V. »
- 1.2 visualiser ; 1.3 « Ve1 = …… , Ve2 = …… , Vs = …… » ; 1.4 « Vs = …… » ; 1.5 nom du montage …… ; 1.6 tracer Vs (**figure 30** : Ve1 et Ve2 en phase, amplitude de Ve2 double).
- **2.** A.L.I idéal ; par la loi de Kirchhoff, établir Vs en fonction de Ve1, Ve2, R1 et R2 (**figure 31**). ……
- **3. Récapitulons (p.141)** :

> Un montage à base d'A.L.I fonctionne comme un amplificateur de différence : - S'il fonctionne en régime …… ; - si les deux signaux Ve1 et Ve2 sont appliqués l'un sur l'entrée …… et l'autre sur l'entrée non inverseuse. - si la valeur de Vs ne dépasse pas les tensions de saturation: …… < Vs < …… - si les résistances R1et R2 n'ont pas les …… valeurs .
> Si R1 = R2, le montage est un ……

(Notes : la page « Contenu » p.125 range l'activité 8 sous « Régime saturé » alors qu'elle traite un montage linéaire [incohérence de la source]. Le montage 6 (conversion courant-tension) de la figure 13 ne fait l'objet d'aucune activité : il ne revient qu'au résumé p.153.)

**II- ÉTUDE DES COMPARATEURS (p.142)**

##### Activité 9 — Étude du montage 7 (p.142–143)

- 1.1. Câbler la **figure 32** : Ve (GBF) sur e+, Vref (source continue) sur e− ; ±Vcc ; oscilloscope A = Ve, B = Vref, C = Vs. « On prend : Ve : signal sinusoïdal d'amplitude 10V et de fréquence 250Hz et Vref : signal continu de valeur 5V. ±Vcc = ±12V. »
- 1.2. Visualiser Ve, Vref, Vs.
- 1.3. Tracer Vs(t) sur la **figure 33** (sinusoïde Ve, deux périodes, et droite Vref déjà tracées ; grille Ve(V), Vref(V), Vs(V) / t(ms), sans graduations chiffrées).
- 1.4. « Déterminer graphiquement la valeur de Ve, notée par VB, pour laquelle la tension de sortie bascule de +12V à -12V ou inversement. » « Ve = VB = …… Que représente cette valeur? ……
- 1.5. « Commenter l'allure de Vs en précisant sa valeur dans les cas suivants : si Ve > 5V alors Vs = …… ; si Ve < 5V alors Vs = …… ; si Ve …… 5V alors Vs bascule de +12V à -12V ou inversement. »

- 1.6. « Déduire le tracé de la caractéristique de transfert Vs = f(Ve) sur le graphe de la figure 34. » (p.143 ; grille vierge, axes Ve(V), Vs(V))
- 1.7. « Garder les mêmes tensions d'entrées Ve(t) et Vref. Polariser maintenant le circuit par une alimentation asymétrique (+12V, 0V). Représenter par une autre couleur la caractéristique de transfert Vs = f(Ve) sur le graphe de la figure 34. »

**2. Interprétation et analyse (p.143)** — A.L.I idéal ; **figure 35** (Ve sur e+, Vref sur e−, Vd entre e+ et e−, ±Vcc).
- 2.1. « Exprimer Vs en fonction de Vd et Ads. » Vs = ……
- 2.2. « Sachant que Ads est toujours positive, discuter le signe de Vs » : Si Vd > 0 alors Vs …… ; Si Vd < 0 alors Vs ……
- 2.3. « Exprimer Vd en fonction de Ve et Vref. » Vd = ……
- 2.4. Compléter : Si Vref > Ve alors Vd …… et Vs = …… ; Si Vref < Ve alors Vd …… et Vs = …… ; Si Vref = Ve alors Vd …… et Vs bascule de +Vcc à -Vcc ou inversement.

**3. Récapitulons (p.143)** :

> L'A.L.I. fonctionne en régime …… car il n'ya pas de boucle de retour.
> Le montage ainsi étudié compare la tension Ve appliquée à l'entrée …… à une tension de seuil (Vref). Il est alors appelé : …… non …… à simple ……
> Si la tension Ve est appliquée à l'entrée inverseuse, le montage réalise un ……

**4.** « En se référant au schéma du module de gestion thermique des batteries (figure 12), identifier le nom des montages à base des circuits U3 et U4. » U3 : …… ; U4 : ……

##### Activité 10 — Étude du montage 8 (p.144–145)

- 1.1. Câbler la **figure 36** : Ve sur e− ; e+ : R1 à la masse, R2 vers la sortie ; oscilloscope X = Ve, Y = Vs. « On prendra : R1 = 1kΩ , R2 = 2kΩ et Ve : signal sinusoïdal d'amplitude 8V et de fréquence 250Hz. ±Vcc = ±12V. »
- 1.2 visualiser ; 1.3 tracer Vs(t) (**figure 37** : Ve tracée, deux périodes, repère « 4 » sur l'axe des tensions, amplitude 8 V).
- 1.4. « Déterminer graphiquement les valeurs (Vh, Vb) de Ve pour lesquelles la tension de sortie bascule respectivement de +12V à -12V et inversement. » Vh = …… , Vb = …… ; « Que représentent ces valeurs? » ……
- 1.5. « Si Ve croit de -8V à 8V alors Vs=+12V puis bascule à …… pour Ve = …… = …… » ; « Si Ve décroit de 8V à -8V alors Vs=-12V puis …… à +12V pour Ve = …… = …… »
- 1.6. Tracer Vs = f(Ve) (**figure 38** : grille, repères 4 sur les deux axes).
- **2.** A.L.I idéal (**figure 39** : Vd entre e+ et e−). 2.1 « Exprimer Vd en fonction de Ve, R1, R2 et Vs. » …… 2.2 « Pour quelle valeur de Vd, la tension Vs bascule de +Vcc à –Vcc ou inversement ? » …… 2.3 « Déduire les expressions des tensions de seuils Vh et Vb en fonction de R1, R2 et Vcc. » …… 2.4 « Pour R1 = 1kΩ , R2 = 2kΩ et Vcc = 12V, calculer les valeurs de Vh et Vb. » ……
- **3. Récapitulons** :

> L'A.L.I fonctionne en régime …… car la sortie est reliée à l'entrée non inverseuse. La tension Ve est appliquée à l'entrée …… Les deux tensions de seuils sont …… par rapport à zéro. Le montage ainsi étudié est appelé : ……

##### Activité 11 — Étude du montage 9 (p.146–148)

- 1.1. Câbler la **figure 40** : Ve —R1— e+ ; R2 entre sortie et e+ ; e− à la masse ; oscilloscope X = Ve, Y = Vs. « On prendra : R1 = 1kΩ , R2 = 3kΩ et Ve : signal sinusoïdal d'amplitude 8V et de fréquence 250Hz. ±Vcc = ±12V. »
- 1.2 visualiser ; 1.3 tracer Vs(t) (**figure 41** : Ve tracée, repère « 4 »).
- 1.4. Déterminer graphiquement Vh, Vb (« bascule respectivement de +12V à -12V et inversement ») : Vh = …… , Vb = …… ; « Que représentent ces valeurs? » [erreur source] Le « respectivement » est recopié du montage 8 : pour ce montage NON inverseur, Vs passe de -12V à +12V en Vh et de +12V à -12V en Vb (question 1.5 et résumé p.154).
- 1.5. « Si Ve croit de -8V à 8V alors Vs = -12V puis bascule à +12V pour Ve = …… = …… » ; « Si Ve décroit de 8V à -8V alors Vs=+12V puis …… à -12V pour Ve = …… = …… »
- 1.6. Tracer Vs = f(Ve) (**figure 42** : grille, repères 4).
- **2.** A.L.I idéal (**figure 43**). 2.1 « Exprimer Vd en fonction de Ve, R1, R2 et Vs. » 2.2 « Pour quelle valeur de Vd, la tension Vs bascule de +Vcc à –Vcc ou inversement? » 2.3 « Déduire les expressions des tensions de seuils Vh et Vb en fonction de R1, R2 et Vcc. » 2.4 « Pour R1 = 1kΩ , R2 = 3kΩ et Vcc = 12V, calculer les valeurs de Vh et Vb. » (lignes ……)
- **3. Récapitulons (p.148)** :

> L'A.L.I fonctionne en régime …… car la sortie est reliée à l'entrée non inverseuse. La tension Ve est appliquée à l'entrée …… Les deux tensions de seuils sont …… par rapport à zéro. Le montage ainsi étudié est appelé : ……


##### Activité 12 — Étude du montage astable (p.148–149)

- 1.1. Câbler la **figure 44** : « On prend : R1 = 5kΩ, R2 = 10kΩ, C1=400nF et ±Vcc = ±12V. » Condensateur **C1 = 400 nF** entre e− et masse (tension **Vc**) ; **RV1 = 10 k** (potentiomètre monté en résistance variable) entre sortie et e− ; **R1 = 5 k** entre sortie et e+ ; **R2 = 10 k** entre e+ et masse ; oscilloscope B = Vc, C = Vs. La figure place −Vcc en haut et +Vcc en bas : ce n'est pas une erreur, le symbole est simplement retourné (entrée − en haut), comme U2 de la figure 12 (−12V en haut). ⚠ Confirmé au zoom : ici R1 est la résistance de réaction et R2 va à la masse, l'INVERSE du montage 8 (p.144–145) et du résumé p.155. Avec les repères de la figure 44, le rapport du pont est donc R2/(R1+R2) = 2/3, et NON R1/(R1+R2) = 1/3 : la figure 45 le confirme (Vc bascule à environ ±7 V pour Vs ≈ ±10,5 V). Ne jamais appliquer la formule du résumé p.155 aux valeurs de la figure 44 sans échanger R1 et R2.
- 1.2. Visualiser Vc et Vs et vérifier les allures (figure 45).
- 1.3. Compléter : « Le signal de la tension Vc(t) représente des …… et des …… successives du condensateur C : - Au moment de la charge du condensateur C, la tension Vs(t) est égale à …… - Au moment de la décharge du condensateur C, la tension Vs(t) est égale à …… » ; « Le signal de sortie Vs(t) est de forme …… et …… » (p.149)
- 1.4. Déterminer graphiquement : Vh = …… ; Vb = …… ; TH = …… ; TL = …… ; T = ……
- 1.5. « Manœuvrer le potentiomètre RV1, observer la variation du signal de sortie Vs(t) et conclure sur le rôle du potentiomètre dans le montage. » ……

**Figure 45** (« ANALOGUE ANALYSIS ») : ordonnée de −15 à 15 (pas 5), abscisse 320m à 360m (pas 10m, en s). Vs (rouge) créneau entre environ +10,5 et −10,5 ; Vc (bleu) charges/décharges exponentielles entre environ +7 et −7. Le tracé commence vers 318 ms (avant la graduation 320m), avec Vc = 0 ; fronts de Vs lisibles vers 322 (↓), 328,4 (↑), 334,5 (↓), 340,9 (↑), 347 (↓), 353,3 (↑), 359,5 ms (↓) (lecture graphique approximative).

**2. Récapitulons (p.149)** :

> Un montage astable est un …… autonome qui délivre une tension périodique de forme …… Le mot astable veut dire qu'il n'y a pas d'état stable d'où l'alternance d'états hauts et d'états bas.
> Un montage Astable est constitué d'un circuit capacitif et d'un comparateur …… à double …… polarisé par une alimentation symétrique. Les …… et …… successives du condensateur provoquent le changement de l'état de la sortie du comparateur. La tension de sortie du montage présente donc …… niveaux de tension : - Au moment de la charge du condensateur, la tension de sortie du montage est égale à …… - Au moment de la décharge du condensateur, la tension de sortie du montage est égale à ……

##### Activité 13 — Solution programmée (Comparateur analogique) (p.150–151)

**Solution programmée en utilisant le microcontrôleur 16F876A** (QR « Aide à l'activité 13 »)

> On donne : - la fiche technique des comparateurs intégrés du microcontrôleur 16F876A (voir "Aide à l'activité 13"); - la description du fonctionnement du comparateur à programmer ; - le schéma de simulation à base d'un PIC16F876A (figure 46); - le programme incomplet en MikroC qui assure le fonctionnement de ce comparateur.
> **1. Description** : Le comparateur analogique à programmer permet de comparer deux tensions analogiques : - La 1ère tension (Ue), appliquée à l'entrée non inverseuse VIN+ (broche RA2 du PIC), est une tension sinusoïdale d'amplitude 5V et de fréquence f = 250Hz. - La 2ème tension (Vref), appliquée à l'entrée inverseuse VIN- (broche RA1 du PIC), est une tension continue variable de 0 à 5V. La sortie du comparateur est récupérée sur la broche RA5 du PIC. Le mode de fonctionnement choisi : deux comparateurs indépendants avec sortie non inversée.

- 2.1. Saisir sous ISIS-démo le montage **figure 46** : PIC16F876A ; Ue (Vmax = 5V ; f = 250Hz) sur RA2/AN2 ; potentiomètre 1 k (entre 5 V et masse, « 0 < Vref < 5V ») curseur sur RA1/AN1, avec voltmètre ; RA5/AN4/SS/C2OUT = Vs ; oscilloscope A = Ue, B = Vs, C = Vref.
- 2.2. « En se référant à "Aide à l'activité 13", configurer le registre CMCON permettant de programmer le comparateur analogique désiré. »

| Bit 7 | Bit 6 | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 |
|---|---|---|---|---|---|---|---|
| C2OUT | C1OUT | C2INV | C1INV | CIS | CM2 | CM1 | CM0 |
| …… | …… | …… | …… | …… | …… | …… | …… |

- 2.3. Compléter le programme MikroC :

```c
void main()                  // Fonction principale
{
   TRISA=0x...............;  // Configurer PortA
   CMCON=0x...............;  // Configurer le comparateur analogique
   while (1)
          {
                             // Boucle vide infinie
          }
}
```

- 2.4. Simuler et visualiser Ue, Vref, Vs. 2.5. « Interpréter les résultats obtenus et déduire le nom du comparateur. » ……
- 2.6. « Dans le but d'obtenir un comparateur inverseur à simple seuil sans modifier le schéma de simulation de la figure 46, donner la nouvelle valeur du registre CMCON. » CMCON = 0X……;
- **3. Récapitulons** :

> La solution programmée consiste à exploiter les comparateurs analogiques …… dans certains microcontrôleurs et développer un …… approprié. La configuration du registre …… est indispensable pour …… le mode de fonctionnement des comparateurs à utiliser.

##### Résumé (p.152–155) — transcription intégrale

(Titres courants « AMPLICATEURS LINÉAIRES INTÉGRÉS », « AMPLICATEUR LINÉAIRE INTÉGRÉ » [sic].)

**1 Qu'est-ce qu'un amplificateur opérationnel ?** (p.152)

> Un amplificateur opérationnel est un dispositif électronique permettant d'amplifier une différence de tension. Il est également appelé « Ampli Op » ou AOP, ou encore A.L.I, pour « Amplificateur Linéaire Intégré ».

**2 Symboles d'un A.L.I**

> Deux symboles sont généralement utilisés pour représenter un A.L.I :

Symbole ① (triangle) et symbole ② (rectangle avec ▷ ∞), chacun avec : « Entrée non inverseuse » (+), « Entrée inverseuse » (−), « S Sortie », « Alimentation positive +V », « Alimentation négative -V ».

**3 Brochage du circuit intégré µA741** (boîtier 8 broches)

| Broche | Fonction |
|---|---|
| 1 | Offset |
| 2 | Entrée inverseuse (E-) |
| 3 | Entrée non inverseuse (E+) |
| 4 | Alimentation négative (-V) |
| 5 | Offset |
| 6 | Sortie (S) |
| 7 | Alimentation positive (+V) |
| 8 | Non connectée (NC) |

**4 Polarisation**

| Polarisation symétrique (deux sources en série, point milieu à la masse) | Polarisation asymétrique (une source) |
|---|---|
| +V = +Vcc ; -V = -Vcc | +V = +Vcc ; -V = 0 |

**5 Montages fondamentaux : Fonctionnement en régime linéaire** (p.153)

> La sortie de l'A.L.I est reliée à l'entrée inverseuse : fonctionnement en boucle fermée avec réaction négative.

| Nom et montage | Câblage (figure) | Équation |
|---|---|---|
| Amplificateur inverseur | Ve —R1— e− ; R2 sortie→e− ; e+ masse | $V_s = -\frac{R_2}{R_1}V_e$ ; $A_v = -\frac{R_2}{R_1}$ |
| Amplificateur non inverseur | Ve sur e+ ; R1 e−→masse ; R2 sortie→e− | $V_s = (1+\frac{R_2}{R_1})V_e$ ; $A_v = (1+\frac{R_2}{R_1})$ |
| Sommateur non inverseur | Ve1, Ve2 par R vers e+ ; R1 e−→masse ; R2 sortie→e− | $V_s = \frac{R_2+R_1}{2R_1}(V_{e2}+V_{e1})$ ; Si R2=R1 : $V_s = V_{e2}+V_{e1}$ (sommateur non inverseur) |
| Amplificateur sommateur inverseur | Ve1, Ve2 par R1 vers e− ; R2 sortie→e− ; e+ masse | $V_s = -\frac{R_2}{R_1}(V_{e2}+V_{e1})$ ; Si R2=R1 : $V_s = -(V_{e2}+V_{e1})$ (sommateur inverseur) |
| Convertisseur courant-tension | source de courant Ie sur e− ; R sortie→e− ; e+ masse | $V_s = -R\,I_e$ |
| Suiveur de tension | sortie reliée directement à e− ; Ve sur e+ | $V_s = V_e$ ; $A_v = 1$ |
| Amplificateur différentiel | Ve1 —R1— e− ; R2 sortie→e− ; Ve2 —R1— e+ ; R2 e+→masse | $V_s = \frac{R_2}{R_1}(V_{e2}-V_{e1})$ ; Si R2=R1 : $V_s = V_{e2}-V_{e1}$ (soustracteur) |

**6 Montages fondamentaux : Fonctionnement en régime saturé** (p.154)

> L'A.L.I fonctionne en boucle ouverte (cas du comparateur à simple seuil) ou en boucle fermée avec une boucle de retour sur l'entrée non inverseuse (cas du comparateur à double seuils).

| Nom et montage | Équations | Caractéristique de transfert |
|---|---|---|
| Comparateur non inverseur simple seuil (Ve sur e+, Vref sur e−) | $V_d = V_e - V_{ref}$ ; Vs=+Vcc si Ve>Vref ; Vs=-Vcc si Ve<Vref | marche montante en Ve = Vref, de -Vcc à +Vcc ; axe de -Vemax à +Vemax |
| Comparateur inverseur simple seuil (Vref sur e+, Ve sur e−) | $V_d = V_{ref} - V_e$ ; Vs=+Vcc si Ve<Vref ; Vs=-Vcc si Ve>Vref | marche descendante en Vref |
| Comparateur non inverseur à double seuils (Ve —R1— e+ ; R2 sortie→e+ ; e− masse) | $V_d = \frac{R_1}{R_1+R_2}V_s + \frac{R_2}{R_1+R_2}V_e$ ; $V_h = \frac{R_1}{R_2}V_{cc}$ ; $V_b = -\frac{R_1}{R_2}V_{cc}$ | cycle d'hystérésis : montée vers +Vcc en Vh (Ve croissant), descente vers -Vcc en Vb (Ve décroissant) |
| Comparateur inverseur à double seuils (Ve sur e− ; R1 e+→masse ; R2 sortie→e+) | $V_d = \frac{R_1}{R_1+R_2}V_s - V_e$ ; $V_h = \frac{R_1}{R_1+R_2}V_{cc}$ ; $V_b = -\frac{R_1}{R_1+R_2}V_{cc}$ | cycle d'hystérésis inversé : descente vers -Vcc en Vh (Ve croissant), remontée vers +Vcc en Vb |
| Multivibrateur astable (p.155 ; C entre e− et masse, R sortie→e− ; R1 e+→masse ; R2 sortie→e+) | $V_d = \frac{R_1}{R_1+R_2}V_s - V_c$ ; $V_h = \frac{R_1}{R_1+R_2}V_{cc}$ ; $V_b = -\frac{R_1}{R_1+R_2}V_{cc}$ | cycle d'hystérésis Vs(Vc) entre Vb et Vh, ±Vcc |

**7 Solution programmée** (p.155)

> - La solution programmée consiste à exploiter les comparateurs analogiques intégrés dans certains microcontrôleurs et développer un programme approprié.
> - La configuration du registre CMCON est indispensable pour choisir le mode de fonctionnement des comparateurs à utiliser.

**Registre CMCON** : Bit 7 C2OUT, Bit 6 C1OUT, Bit 5 C2INV, Bit 4 C1INV, Bit 3 CIS, Bit 2 CM2, Bit 1 CM1, Bit 0 CM0.

> - C1OUT et C2OUT : sorties comparateurs C1 et C2.
> - C1INV et C2INV : bit d'inversion de l'état des sorties des comparateurs.
> - CIS : bit de multiplexage des entrées RA0/RA3 et RA1/RA2.
> - CM2, CM1 et CM0 : bits de choix du mode de fonctionnement des deux comparateurs

**Extrait de la datasheet du PIC 16F87XA** : (a) symbole d'un comparateur VIN+ / VIN− / Output, avec chronogramme : VIN+ alternative (rampes à sommets arrondis), VIN− constante, sortie à l'état haut quand VIN+ > VIN−. (b) « Two Independent Comparators, CM2:CM0 = 010 » : C1 : VIN− = RA0/AN0 (A), VIN+ = RA3/AN3 (A), sortie C1OUT ; C2 : VIN− = RA1/AN1 (A), VIN+ = RA2/AN2 (A), sortie C2OUT. QR « Evaluation TH4 ».

##### Je réalise mon projet (p.156)

> Remarque : Les projets proposés sont à titre indicatif. Les élèves peuvent choisir leurs propres projets ou bien l'enseignant peut fournir des projets.
> **Projet : Fabrication d'une enceinte Bluetooth** — On propose de réaliser et de mettre en œuvre une enceinte Bluetooth à base de circuit intégré LM386.

« Constitution d'une enceinte Bluetooth » : reprise des figures 2 et 3 (« Eléments de base… », « Equipements… ») ; QR « Projet TH4 ».

##### Grille d'auto-évaluation (p.157) — « Thème 4 »

Degrés : 5 Excellent, 4 Très bien, 3 Passable, 2 Insuffisant, 1 Faible.
- **CD1.8 : Concevoir ou choisir un montage à base d'A.L.I en réponse à un besoin.** J'ai réussi à étudier des montages à base d'A.L.I supposé idéal.
- **CD2.8 : Réaliser un montage ou une carte électronique à base d'A.L.I et analyser son fonctionnement.** J'ai réussi à exploiter un document technique, schéma structurel, maquette et les nouvelles technologies pour identifier une fonction à base d'A.L.I. / J'ai réussi à réaliser et mettre en œuvre un montage à base d'A.L.I permettant de générer un signal d'horloge. / J'ai réussi à visualiser et analyser les signaux à l'entrée et à la sortie des étages d'amplification d'une carte à base d'A.L.I.
- **CD3.8 : Lire et représenter le schéma électronique d'une carte de commande à base d'A.L.I et en rendre compte.** J'ai proposé un montage à base d'A.L.I répondant aux exigences d'un cahier des charges.
- **Les compétences de vie et les éducations à…** : J'ai développé souvent mon esprit critique dans des situations de débat autour d'une proposition correcte d'un montage à base d'A.L.I. / J'ai respecté les règles de communication avec les membres du groupe et mon groupe classe.

##### Bornes de scope observées (Thème 4, séquence 1)

**INCLUS** : fonction amplification et modèle fonctionnel (p.127–129) ; symboles, bornes, régimes, caractéristiques idéales (p.129, 152) ; brochage µA741 et polarisations symétrique/asymétrique (p.152) ; amplificateur inverseur (p.134–135), sommateur inverseur (p.136–137), non inverseur (p.137–138), sommateur non inverseur (p.139–140), différentiel/soustracteur (p.140–141) ; convertisseur courant-tension (seulement figure 13 p.132 et résumé p.153) et suiveur (seulement résumé p.153) ; loi de Kirchhoff pour établir les équations ; comparateur à simple seuil (p.142–143), à hystérésis inverseur et non inverseur (p.144–148) ; astable (p.148–149, 155) ; comparateur intégré du PIC16F876A, registre CMCON (p.150–151, 155) ; application : gestion thermique de batterie (LM35, p.130–131, 138, 143), enceinte Bluetooth (LM386).

**EXCLU (constaté)** : montages intégrateur et dérivateur (cités seulement p.131, non étudiés) ; oscillateurs sinusoïdaux ; monostable ; filtres ; bande passante, slew rate, tension/courant d'offset (broches « Offset » seulement nommées) ; ALI réel (CMRR) ; gain en dB ; formule de la période de l'astable (T, TH, TL lus graphiquement uniquement, aucune expression).

**Incertitudes / erreurs de la source** :
- [erreur source] p.128 fig.6 et 7 : voie C (Ve) réglée sur « 5 » (V), voie D (Vs) sur 0,2 V : incompatible avec une amplification (lecture confirmée au zoom).
- [erreur source] p.146 question 1.4 : sens de basculement de Vh et Vb inversé pour le montage 9 (voir activité 11).
- [à vérifier] p.150–151 / p.155 : l'activité 13 récupère la sortie sur RA5 (C2OUT), alors que l'extrait du résumé montre le mode CM2:CM0 = 010, sans mention de RA5. D'après la datasheet du PIC16F87XA (non imprimée ici, à consulter avant d'écrire une valeur de CMCON), le mode à deux comparateurs indépendants AVEC sorties sur broches est 011.
- p.130 « -Vcc = 0V » contre ±12 V sur le schéma p.131.
- p.125 : activité 8 (linéaire) rangée en « Régime saturé ».
- p.148 fig.44 : noms R1/R2 inversés par rapport au résumé p.155 (avec les formules du résumé, R1 = résistance vers la masse, soit la « R2 = 10 k » de la fig.44).
- p.124 « INTÉGÉRS » [sic], encadré Prérequis vide ; p.126 « bluettoh » [sic] ; « AMPLICATEUR(S) » [sic] en pied des p.152–155.

### Thème 5 — Systèmes triphasés équilibrés (p.158–203)

#### Page d'ouverture du thème (p.158 — page hors plage L4, jointe pour mémoire)

Bandeau : **FONCTIONS ALIMENTER ET CONVERTIR** — **THÈME 5 : SYSTÈMES TRIPHASÉS ÉQUILIBRÉS**

> Le thème “Systèmes triphasés équilibrés” permettra aux apprenants d’approfondir leurs savoirs relatifs aux réseaux et aux récepteurs électriques et d’enrichir, davantage, leurs habiletés relatives à l’étude, le choix, l’exploitation d’un réseau triphasé équilibré et sa mise en œuvre. (p.158)

**Composantes des compétences disciplinaires attendues :**
> CD 1.2 — Déterminer les caractéristiques d’une machine ou d’un montage électrique. (p.158)
> CD 2.2 — Mettre en œuvre une machine ou un montage électrique et analyser les grandeurs électriques ou mécaniques mises en jeu. (p.158)
> CD 3.2 — Décrire une machine électrique ou un montage électrique et en rendre compte. (p.158)

**Compétences de vie visées :** Prise de décision ; Communication.

**Systèmes triphasés équilibrés :**

> **1 Prérequis** : • Caractéristiques d’une machine ou d’un montage électrique. • Règles de sécurité électrique. • Mise en oeuvre d’un montage électrique et analyse des grandeurs électriques ou mécaniques mises en jeu. (p.158)
> **2 Savoirs et savoir-faire nouveaux** : * Réseau triphasé : • Tensions simples. • Tensions composées. * Moteurs asynchrones triphasés : • Principe. • Caractéristiques nominales. • Couplages. • Bilan des puissances, rendement. • Caractéristiques (électromécaniques, mécaniques). • Point de fonctionnement. • Critères de choix. • Commande et protection. • Mesure de puissances. (p.158)
> **3 Conditions matérielles nécessaires** : • Logiciels. • Systèmes techniques. • Maquettes didactiques. (p.158)
> **4 Critères d’évaluation** : • Application exacte des connaissances relatives à l’étude d’un réseau triphasé équilibré. • Application exacte des connaissances relatives à l’étude d’un moteur électrique triphasé. • Choix optimal d’un moteur électrique triphasé. • Choix optimal d’une chaine de commande et de protection d’un moteur électrique triphasé. • Mise en œuvre et analyse réussies des données d’un moteur électrique triphasé en fonctionnement. • Prise de décision efficace. • Application correcte des consignes de sécurité. (p.158)

Photo : maquette didactique « Maquette pour moteur asynchrone 3~ — Démarrage direct deux sens de rotation » (sectionneur porte-fusibles, boîte à boutons poussoirs, contacteurs KM1 et KM2, relais thermique, moteur asynchrone 3~).

#### Contenu du thème 5 (p.159)

| Situation déclenchante de chaque séquence : Activité N°1 | Présenter l’objet d’apprentissage : J’observe, j’analyse la situation et je fixe un plan d’action et les étapes à suivre. |
|---|---|
| Apprentissage (Je développe, J’applique, Je consolide mes acquis) ; Évaluation (J’évalue mes acquis) | **Séquence 1** : Systèmes triphasés équilibrés — Activités N°2 à 4. **Séquence 2** : Moteurs asynchrones triphasés — Activités N°2 à 9 |
| Intégration : Je réinvestis | J’intègre mes acquis et je réalise mon P.C.E (Projet Commun Encadré). |

CDI,J : CD1.2, CD2.2, CD3.2. Supports : ressources numériques, logiciels, microcontrôleurs, maquettes didactiques, ordinateurs, vidéoprojecteur, GBF, oscilloscope, alimentations stabilisées, fils de raccordement, etc.
Liens des ressources numériques (QR codes) : Evaluation TH5_seq1, Evaluation TH5_seq2, Cours TH5.

#### Séquence 1 — Réseau triphasé (p.160–166)

QR codes (p.160) : Cours TH5, Vidéo1 TH5_seq1, Vidéo2 TH5_seq1.

##### Activité 1 — Situation déclenchante (p.160–161)

**J’observe l’objet d’apprentissage**
> L’énergie électrique est produite puis transportée en triphasé par l'intermédiaire d'un réseau de lignes électriques aériennes ou souterraines. Ce réseau permet de transporter et de distribuer l'énergie électrique sur l'ensemble du territoire tunisien et même vers d'autres pays. (p.160)

**Figure 1** : Centrale électrique → Transformateur élévateur (imprimé « élevateur » [sic]) → Ligne de transport (pylônes, 3 conducteurs) → Transformateur abaisseur → Consommateurs (usine, maison), 230 V.

> **Problématique : Comment exploiter un réseau triphasé ?** (p.160)

**J’analyse la situation — En petits groupes**

1. Compléter les questions suivantes par les termes convenables : tensions ; réseau triphasé ; caractéristiques ; constitué.
   - Pourquoi utiliser le …… ?
   - De quoi le réseau triphasé est-il …… ?
   - Quelles sont les principales …… du réseau triphasé ?
   - Quelles sont les différentes …… dans un réseau triphasé ?

**Idée : Développons nos idées** (p.161)
> Le réseau triphasé présente …… fils électriques : …… phases et un ……. Les trois fils de phase engendrent des tensions alternatives ……, ce qui signifie que l’amplitude oscille et varie. Les trois phases qui composent le réseau triphasé sont …… (p.161)

##### Activité 2 — Étude du réseau triphasé (p.161–162)

**Conditions de réalisation — Consignes de sécurité :**
> ❖ Il est conseillé de travailler avec la très basse tension (TBT) dans le cas où le laboratoire est équipé d’un autotransformateur triphasé. ❖ Prendre les mesures de sécurité nécessaires si l’on travaille avec le réseau triphasé disponible au laboratoire. (p.161)

1. Compléter le branchement des deux voltmètres afin de mesurer les valeurs efficaces de la tension (V1) entre la phase 1 et le neutre et la tension (U12) entre la phase 1 et la phase 2.
   **Figure 2** : quatre lignes horizontales Phase 1 (R), Phase 2 (S), Phase 3 (T), Neutre (N) ; au-dessus, deux voltmètres V dont les deux bornes sont à raccorder (pointillés). Photo d'un multimètre « Voltmètre ».
2. En respectant les conditions de sécurité, mesurer les tensions entre phase et neutre (V1, V2, V3) et les tensions entre deux phases (U12, U23 et U31) et compléter le tableau suivant :

| Branchement | Tension | Branchement | Tension |
|---|---|---|---|
| Phase 1 et neutre | V1 = …… | Phase 1 et phase 2 | U12 = …… |
| Phase 2 et neutre | V2 = …… | Phase 2 et phase 3 | U23 = …… |
| Phase 3 et neutre | V3 = …… | Phase 3 et phase 1 | U31 = …… |

3. Comparer les valeurs efficaces des tensions V1, V2 et V3 entre elles. Comparer aussi les valeurs efficaces des tensions U12, U23 et U31 entre elles. Conclure. ……
4. Calculer les rapports des tensions suivants : $U_{12}/V_1$ = …… ; $U_{23}/V_2$ = …… ; $U_{31}/V_3$ = …… ;
5. Conclure (p.162) :
> Un réseau triphasé présente : ✓ Trois tensions V1, V2 et V3 mesurées entre l'une des …… et le …… sont appelées tensions …… Elles sont notées par la lettre …… ✓ Trois tensions U12, U23 et U31 mesurées entre …… sont appelées tensions …… Elles sont notées par la lettre …… Le rapport Tension composée / Tension simple = U/V …… ; donc U = …… V (p.162)

##### Activité 3 — Caractéristiques des tensions triphasées (p.162–165)

> Avec un logiciel de simulation, saisir puis simuler le montage de la figure 3 suivante : (p.162)

**Figure 3** : générateur « G 3~ » (V3PHASE) → phase1, phase2, phase3 vers les voies A, B, C d'un oscilloscope « oscillo » (voie D libre) ; neutre (bleu) relié à la terre ; voltmètre « V » (AC Volts, +88.8) entre phase1 et neutre ; voltmètre « U » (AC Volts) entre phase1 et phase2.

**1. Propriétés des tensions simples**

1.1. Visualiser, à l’aide de l’oscilloscope, les tensions simples : V1, V2 et V3.
**Figure 4** : lignes (L1) ou (R), (L2) ou (S), (L3) ou (T), Neutre (N) ; flèches v1, v2, v3 du neutre vers L1, L2, L3.

1.2. Compléter la représentation temporelle et vectorielle par ce qui convient :
**Figure 5** (représentation temporelle) : trois sinusoïdes de même amplitude sur ωt, gradué 0, π/3, 2π/3, π, 4π/3, 5π/3, 2π ; la courbe nulle croissante en 0 n'est pas nommée (`……`), v2 est nommée (nulle croissante en 2π/3), la troisième est à nommer (`……`, nulle croissante en 4π/3).
**Figure 6** (représentation vectorielle) : $\vec{V_1}$ horizontal vers la droite ; deux vecteurs `V……` à nommer (l'un à +120°, vers le haut-gauche, l'autre à −120°, vers le bas-gauche) ; cercle fléché avec un angle annoté 2π/3 (près du vecteur du haut) et deux angles à compléter (`……`) ; sens de rotation trigonométrique.

1.3. (p.163) A partir de la figure 5, déterminer : le déphasage entre v1 et v2 : …… ; le déphasage entre v2 et v3 : …… ; le déphasage entre v3 et v1 : …… .

1.4. Déduire les propriétés des trois tensions simples :
> Les tensions simples sont des grandeurs sinusoïdales : ✓ de même fréquence : f = …… ✓ de même valeur efficace : V = …… ✓ déphasées de (……) les unes par rapport aux autres. Les expressions instantanées des tensions simples sont alors : ✓ v1(t) = …… √2 sin (……πt + 0) ✓ v2(t) = …… √2 sin (……πt − ……) ✓ v3(t) = …… √2 sin (……πt − ……) (p.163)

1.5. Compléter le paragraphe par les termes suivants : équilibré ; nulle ; $\vec{0}$.
- La somme vectorielle des tensions est …… — $\vec{V_1}+\vec{V_2}+\vec{V_3}$ = ……
- A chaque instant la somme algébrique des tensions est …… .
- Les trois tensions simples : v1(t), v2(t) et v3(t) forment alors un système triphasé ……

**2. Propriétés des tensions composées**

**Figure 7** : mêmes 4 conducteurs ; v1, v2, v3 (neutre → phase) ; u12 flèche de L2 vers L1 (pointe sur L1) ; u23 de L3 vers L2 ; u31 de L1 vers L3 (pointe en bas, sur L3).

2.1. En se référant à la figure 7 et en appliquant la loi des mailles, exprimer les tensions composées u12, u23, u31 en fonctions [sic] des tensions simples v1, v2 et v3 : u12 = …… ; u23 = …… ; u31 = ……
2.2. Identifier sur la figure 8 les tensions composées u12, u23 et u31 puis déterminer le déphasage entre : u12 et v1 : …… ; u23 et v2 : …… ; u31 et v3 : …… .

**Figure 8** (p.164) : axe « Tensions » / ωt gradué 0, π/6, π/3, 2π/3, π, 4π/3, 5π/3, 2π ; trois sinusoïdes en trait plein v1, v2, v3 (nommées) et trois sinusoïdes en pointillés de plus grande amplitude (maxima au bord supérieur) avec trois étiquettes `……` à compléter en haut.

2.3. Compléter la représentation vectorielle des tensions composées.
**Figure 9** : à gauche, $\vec{V_1}$, $\vec{V_2}$, $\vec{V_3}$ à 2π/3 les uns des autres, $\vec{U_{12}}$ tracé (en avance de π/6 sur $\vec{V_1}$) avec la construction $-\vec{V_2}$ ; amorces en pointillés à partir des extrémités de $\vec{V_3}$ (vers la gauche) et de $\vec{V_2}$ (vers le bas-droite) pour construire U31 et U23. À droite, triangle des tensions composées déjà tracé : côtés $\vec{U_{12}}$, $\vec{U_{23}}$, $\vec{U_{31}}$, rayons en pointillés $\vec{V_1}$, $\vec{V_2}$, $\vec{V_3}$.

2.4. Déduire les propriétés des trois tensions composées :
> Les tensions composées sont des grandeurs sinusoïdales : ✓ de même fréquence : f = …… ✓ de même valeur efficace : U = …… ✓ déphasées de (……) les unes par rapport aux autres. Les expressions instantanées des tensions composées sont alors : ✓ U12(t) = …… √2 sin (……πt + ……) ✓ U23(t) = …… √2 sin (……πt − ……) ✓ U31(t) = …… √2 sin (……πt − ……) (p.164)

2.5. **Récapitulons les nouveaux savoirs** (p.165) :
> ✍ La tension composée est la différence de potentiel entre deux …… du réseau triphasé. ✍ Il existe trois tensions composées notées, en valeurs instantanées, par u12, …… et ……. Elles ont la …… fréquence que les tensions simples. ✍ Les tensions composées forment un système triphasé équilibré. Elles sont en avance de …… = …… par rapport aux tensions simples. (p.165)

##### Activité 4 — Carte mondiale des tensions simples (p.165)

> Dans la plupart des pays du monde, la tension simple varie entre 220 et 240 volts, alors qu’au Japon et en Amérique du Nord les valeurs de la tension simple fluctuent entre 100 et 127 volts. La carte du globe (figure 10), montre la répartition de la tension simple du réseau des différents pays du monde ainsi que la fréquence utilisée. (p.165)

**Figure 10** : planisphère coloré (hachures = plusieurs standards). Légende : 100 V 60 Hz ; 100 V 50 Hz ; 110 V 60 Hz ; 110 V 50 Hz ; 115 V 60 Hz ; 115 V 50 Hz ; 120 V 60 Hz ; 127 V 60 Hz ; 127 V 50 Hz ; 220 V 50 Hz ; 220 V 60 Hz ; 230 V 50 Hz ; 230 V 60 Hz ; 240 V 50 Hz ; 240 V 60 Hz.

> En se référant à la figure 10, compléter le tableau suivant : (p.165)

| Pays | Tension simple | Tension composée | Réseau triphasé |
|---|---|---|---|
| Tunisie | V = 230V | U = …… | Réseau : 230V / …… |
| Japan [sic] | V = 110V | U = …… | Réseau : 110V / …… |
| Mexique | V = 127V | U = …… | Réseau : 127V / …… |
| Chine | V = …… | U = 380V | Réseau : …… / 380V |
| Russie | V = 240V | U = …… | Réseau : 240V / …… |

Note `[erreur source]` (carte relue au zoom) : les valeurs imprimées pour le Japon (110 V) et la Russie (240 V) contredisent la carte, où le Japon est hachuré 100 V 60 Hz / 100 V 50 Hz et la Russie colorée 230 V 50 Hz.

##### Résumé — Séquence 1 (p.166, transcription intégrale)

> **1 Qu’est-ce qu’un système triphasé ?** Le triphasé est un système de trois tensions sinusoïdales de même fréquence, déphasées les unes par rapport aux autres. Le système triphasé est équilibré si les tensions (courants) sont déphasées les unes par rapport aux autres de 2π/3 et si elles ont la même valeur efficace. (p.166)
> **2 Tension simple** : On appelle tension simple (V) la tension mesurée entre une phase et le neutre. Le réseau triphasé dispose de 3 tensions simples : (p.166)

| $v_1(t)=V_{max}\sin(\omega t)$ | $v_2(t)=V_{max}\sin(\omega t-2\pi/3)$ | $v_3(t)=V_{max}\sin(\omega t-4\pi/3)$ |
|---|---|---|

> **3 Tension composée** : On appelle tension composée (U), la tension mesurée entre deux phases. Le réseau triphasé dispose de 3 tensions composées : (p.166)

| $u_{12}(t)=U_{max}\sin(\omega t+\pi/6)$ | $u_{23}(t)=U_{max}\sin(\omega t-\pi/2)$ | $u_{31}(t)=U_{max}\sin(\omega t-7\pi/6)$ |
|---|---|---|

> Relation entre U et V : $U=\sqrt{3}\,V$. Exemples de réseau triphasé : 220/380V - 380/660V - 230/400V. (p.166)
> **4 Représentation graphique** : Représentation temporelle et vectorielle des tensions simples et composées : (p.166)

- **Temporelle** : axe « Tensions » / ωt ; v1, v2, v3 en trait plein ; u12, u23, u31 en pointillés, d'amplitude supérieure. Graduations imprimées : 0, π/3, 2π/3, π, 4π/3, **4π/3** `[sic : la 2e devrait être 5π/3]`, 2π.
- **Vectorielle** : $\vec{V_1}$ (référence), $\vec{V_2}$, $\vec{V_3}$ à 2π/3 ; $\vec{U_{12}}=\vec{V_1}+(-\vec{V_2})$, $\vec{U_{23}}=\vec{V_2}+(-\vec{V_3})$, $\vec{U_{31}}=\vec{V_3}+(-\vec{V_1})$ (constructions en pointillés) ; angle π/6 entre $\vec{V_1}$ et $\vec{U_{12}}$.
- QR code « Evaluation TH5_seq1 ».

##### Bornes de scope observées — Séquence 1

- **INCLUS** : transport triphasé (p.160) ; phases/neutre, mesure de V et U (p.161) ; rapport U/V, $U=\sqrt3 V$ (p.162, 166) ; tensions simples et composées : expressions instantanées, représentation temporelle et vectorielle, déphasages, somme nulle, système équilibré (p.162–164, 166) ; loi des mailles (p.163) ; standards mondiaux tension/fréquence (p.165).
- **EXCLU** (constaté sur p.160–166) : récepteurs triphasés équilibrés et couplages étoile/triangle de charges, courants de ligne/de phase, puissances en triphasé (traités en séquence 2 pour le moteur), systèmes déséquilibrés, ordre des phases, production par alternateur, démonstration de $\sqrt3$ (seulement mesurée puis énoncée).
- **Incertitudes** : aucune.
- **Erreurs de la source** : « élevateur » (p.160) ; « Japan » (p.165) ; tableau p.165 en désaccord avec la carte (Japon 110 V au lieu de 100 V, Russie 240 V au lieu de 230 V) ; « en fonctions » (p.163) ; graduation 4π/3 doublée (p.166) ; p.163–164 les expressions à compléter sont écrites « sin(……πt …) » ; u12(t) écrit « U12(t) » en majuscule pour une valeur instantanée (p.164).

##### Grille d'auto-évaluation — Séquence 1 (p.167)

Tableau « Thème5_Seq 1 » — degrés d'appréciation : 5 Excellent (98 %), 4 Très bien (85 %), 3 Passable (50 %), 2 Insuffisant (35 %), 1 Faible (15 %). Colonnes vides à cocher.

**Compétences disciplinaires attendues**
- CD1.2 (déterminer les caractéristiques d'une machine ou d'un montage électrique) : « J'ai réussi à m'approprier les connaissances relatives aux réseaux triphasés équilibrés. »
- CD2.2 (mettre en œuvre … et analyser les grandeurs électriques ou mécaniques mises en jeu) : « J'ai réussi à appliquer d'une manière exacte les connaissances relatives à l'étude d'un réseau triphasé équilibré. »
- CD3.2 (décrire une machine électrique ou un montage électrique et en rendre compte) : « J'ai réussi à décrire un montage électrique en réseau triphasé équilibré. »

**Compétences de vie et les éducations à…** : respect des règles de communication avec les membres du groupe ; prise de décisions efficace ; expression claire, courte, adaptée aux interlocuteurs ; application correcte des consignes de sécurité.

#### Séquence 2 — Moteurs asynchrones triphasés (p.168–203)

##### Activité 1 — Situation déclenchante : pollution de l'environnement (p.168–169)

QR codes : Cours TH5, Aide à l'activité 1, Vidéo1 TH5_seq2, « Savoir plus (voiture électrique) ».

**Problème réel : Pollution de l'environnement — J’observe l’objet d’apprentissage**
> Le secteur des transports représente 23% des émissions de GES (Gaz à Effet de Serre), soit 7 milliards de tonnes de dioxyde de carbone environ, selon l'OCDE (L'Organisation de Coopération et de Développement Economiques). Les voitures sont responsables de 40% de ces émissions et leur nombre continue à augmenter : on devrait compter environ 2 milliards de véhicules en 2050. (p.168)

**Figure 1** : deux photos de pots d'échappement / embouteillage fumant.

> **Problématique : Quelles solutions technologiques faut-il adopter pour réduire la pollution de l’environnement causée par les voitures ?** (p.168)

**J’analyse la situation — Recherche de solution**
> La voiture électrique contribue à la préservation de l’environnement : les émanations sont inexistantes, tout comme la pollution sonore. (p.168)

**Mise en œuvre d’une solution — En petits groupes**

1. Répondre aux questions suivantes (p.168–169) :
   - Quel est le type du moteur utilisé dans une voiture électrique ? ……
   - Quels sont les avantages du moteur utilisé dans une voiture électrique ? ……
   - Quels sont les principaux éléments qui constituent ce moteur ? ……
   - Quel est le principe de fonctionnement de ce moteur ? ……
   - Comment assurer les mouvements d’avance et de recul d’une voiture électrique ? ……
2. Développons nos idées pour construire un nouveau savoir : ……

##### Activité 2 — Constitution et principe de fonctionnement d'un moteur asynchrone triphasé (p.169–172)

**Constitution**

> Identifier, à partir de la figure 2, les organes du moteur asynchrone triphasé en complétant le tableau ci-dessous par l’un des termes suivants : rotor, stator, ventilateur, plaque signalétique ; plaque à bornes ; arbre ; flasque ; roulement. (p.169)

**Figure 2** — vue éclatée d'un moteur asynchrone triphasé, repères : 1 (extrémité d'arbre traversant le flasque gauche), 8 (bague entre flasque et paquet rotorique), 2 (cylindre central sur l'arbre), 4 (boîtier sur le dessus de la carcasse), 5 (carcasse à ailettes), 3 (petite plaque sur le flanc de la carcasse), 6 (pièce noire à pales), 7 (capot). QR « Vidéo2 TH5_seq2 ».

| Repère | Désignation | Repère | Désignation |
|---|---|---|---|
| 1 | …… | 5 | …… |
| 2 | …… | 6 | …… |
| 3 | …… | 7 | …… |
| 4 | …… | 8 | …… |

**Principe de fonctionnement** (p.170)

> On considère la machine modulaire présentant trois bobines identiques dont les axes sont décalés géométriquement dans l’espace de 120° (2π/3) l’un par rapport à l’autre. (p.170)

1. Réaliser les deux expériences ci-dessous et indiquer vos constatations.
   - **Expérience n°1 (figure 3)** : « Placer une aiguille aimantée au centre de gravité des trois bobines. Alimenter les bobines par un réseau triphasé. » Constatation : L'aiguille se met à …… à une vitesse nommée **ns**.
   - **Expérience n°2 (figure 4)** : a- Remplacer l'aiguille aimantée par un disque métallique (en aluminium ou en cuivre). Constatation : Le disque se met à …… à une vitesse **n** légèrement …… à celle de l'aiguille. b- Isoler les bobines du réseau. Permuter deux phases puis alimenter de nouveau les bobines par le réseau triphasé. Constatation : Le disque …… de sens de rotation.
   - Figures 3 et 4 : photos de la machine modulaire « dms REF 2157 » (3 bobines à 120°, bornier BOBINE I, II, III) avec aiguille puis disque.
2. Conclure sur le principe de fonctionnement en complétant par les termes : stator ; asynchrone ; même ; rotation ; synchrone ; inférieure ; s'inverse ; tournant ; permutation ; rotor ; deux phases. (p.170–171)

> ✍ Trois bobines décalées géométriquement dans l’espace de 120° produisent un champ magnétique …… à une vitesse notée par **ns** et appelée vitesse de synchronisme. ✍ L’aiguille aimantée, placée dans un champ magnétique tournant, se met à tourner : ▪ dans le …… sens que celui du champ tournant, ▪ à la …… vitesse que celle du champ tournant. On dit que la rotation de l’aiguille est …… . ⇨ C’est le principe de fonctionnement d’un **moteur synchrone triphasé**. (p.170)
> ✍ Le disque métallique, placé dans un champ magnétique tournant, se met à tourner : ▪ dans le …… sens que celui du champ tournant ; ▪ à une vitesse (n) légèrement …… que celle du champ tournant (ns). On dit que la rotation du disque est …… ⇨ C’est le principe de fonctionnement d’un **moteur asynchrone triphasé**. ✍ Si on permute deux parmi les trois phases du réseau alors le sens de rotation du champ tournant …… ainsi que le sens de …… du disque. ✍ Dans le cas d’un moteur asynchrone triphasé, le disque est remplacé par le …… et les bobines sont logées dans les encoches du …… ✍ L’inversion du sens de rotation du moteur asynchrone triphasé se fait par la …… de …… du réseau. (p.171)

QR : « Animation champ tournant », « Aide à l'activité 2 ».

**Vitesse et glissement** (p.171)

1. Relever les indications écrites sur la plaque signalétique du moteur du laboratoire et compléter le tableau suivant :

| Moteur asynchrone triphasé | | |
|---|---|---|
| Type : …… | Réf : …… | Puissance : …… |
| Tensions : …… / …… | | Vitesse : …… |
| Courants : …… / …… | | cos φ (imprimé « cos_j » [sic]) : …… |

2. Déterminer la vitesse de synchronisme. ……
3. Calculer le glissement. ……
4. Calculer le nombre de paires de pôles. ……

**Couplage des enroulements statoriques** (p.171–172)

1. Indiquer le couplage du moteur du laboratoire à adopter sachant que le réseau disponible est 230V/400V – 50Hz. Justifier la réponse. ……
2. Compléter alors la figure 5 par les liaisons nécessaires afin de coupler les enroulements statoriques du moteur considéré.
   **Figure 5** : L1, L2, L3 arrivant sur U1, V1, W1 ; trois enroulements obliques ; rangée basse de bornes dans l'ordre **W2, U2, V2** ; enroulements U1→U2, V1→V2, W1→W2 (la fin du 3e revient à la borne W2 par un conducteur en bas).
3. Positionner les barrettes de liaison sur la plaque à bornes de la figure 6 pour coupler les enroulements statoriques du moteur du laboratoire.
   **Figure 6** : plaque à bornes : ligne haute U1, V1, W1 (reliées à L1, L2, L3) ; ligne basse W2, U2, V2 ; photo d'une plaque à 6 bornes et d'une barrette.
4. Sur la plaque à bornes du moteur, réaliser pratiquement le couplage convenable.
5. Brancher le moteur au réseau et le mettre en fonctionnement (étape réalisée par le professeur).
6. Arrêter le moteur, permuter deux phases quelconques puis remettre le moteur sous tension et le faire fonctionner. Observer et conclure. ……
7. On désire changer le couplage du moteur du laboratoire.
   - 7.1. Compléter alors la figure 7 (identique à la figure 5) par les liaisons nécessaires afin de changer le couplage.
   - 7.2. Positionner les barrettes de liaison sur la plaque à bornes de la figure 8 (identique à la figure 6) pour changer le couplage.
   - 7.3. Que se passe-t-il si on change le couplage du moteur du laboratoire ? ……

##### Activité 3 — Bilan de puissances et caractéristiques d'un MAS triphasé : banc LEROY SOMER (p.173–177)

QR « Aide à l'activité 3 ».
> Banc d’essais des machines LEROY SOMER. On considère le banc d’essais des machines LEROY SOMER ci-après : (p.173)

**Figure 9** : photo du banc. **Figure 10** : schéma légendé : dynamo tachymètre, frein à poudre, capteur de force, moteur d'essai à C.A (moteur asynchrone triphasé), moteur d'essai à C.C, carter de protection.

> **Conditions de réalisation de l’activité** : ☞ Le circuit de puissance et le circuit de commande sont préalablement câblés et le moteur n’entraîne aucune charge. ☞ Les six extrémités des enroulements du stator sont accessibles. Le couplage n’est pas réalisé. ☞ Le réseau triphasé disponible dans le laboratoire : 230V / 400V - 50Hz. (p.173)

**I- Grandeurs caractérisant le moteur triphasé et couplage des enroulements statoriques**

1. La plaque signalétique du moteur asynchrone est représentée ci-contre. Compléter le tableau par le nom de chaque grandeur.
   **Figure 11** (plaque) : LEROY SOMER, 3~ A1S/6, N° 688499 SE 003, IP 20, IK08, cl. F, 40 °C, S S1, 11 kg ; colonnes V | Hz | min⁻¹ | kW | cos φ | A : **△ 380 | 50 | 1440 | 0,30 | 0,66 | 1,00** ; « PTO ».

| 380V | 50 Hz | 1440 tr/min | 0.3 KW | 0.66 | 1A |
|---|---|---|---|---|---|
| …… | …… | …… | …… | …… | …… |

2. Comment doit-on coupler les enroulements du moteur sur le réseau 230/400V : …… (p.174)
3. Sur la plaque à borne du moteur, coupler les enroulements statoriques. **Figure 12** : plaque à bornes du module LEROY SOMER : bornes d'entrée U1, V1, W1 (+ borne de terre jaune), sorties dans l'ordre W2, U2, V2 ; enroulements dessinés croisés (U1→U2, V1→V2, W1→W2).

**II- Essai à vide** (p.174)

1. Mesure des grandeurs caractéristiques du moteur :
   - 1.1. En présence du professeur, câbler le moteur en insérant les modules de mesure MODMECA et MODELEC, le mettre en marche (fonctionnement à vide) puis compléter le tableau. **Figure 13** : photos des modules MODMECA 3 (affichages P(W), n(min⁻¹), T(N.m)) et MODELEC 3 (P(W), Ie(A), I(A), U(V)).

| Pa0 (W) | I0 (A) | n0 (tr/min) |
|---|---|---|
| …… | …… | …… |

   - 1.2. Mettre le moteur hors tension et mesurer, à l'aide d'un ohmmètre, la résistance entre deux phases du stator. R = ……
2. A partir des grandeurs mesurées, déterminer :
   - 2.1. La vitesse de synchronisme et le nombre de paires de pôles. ns ≈ n0 = …… ; p = ……
   - 2.2. La valeur du facteur de puissance à vide cos φ0. ……
   - 2.3. La valeur des pertes par effet joule au stator à vide. pjs0 = ……
   - 2.4. Les pertes collectives (supposées constantes) du moteur puis les pertes fer dans le stator pfs et les pertes mécaniques pm qui sont supposées égales. pc = …… ; pfs = pm = ……

**III- Essai en charge nominale** (p.174–175)

1. Alimenter le moteur et le faire fonctionner à vide.
2. Régler le frein à poudre de manière que le moteur atteint [sic] son point de fonctionnement nominal (I = In).
3. Relever le couple utile Tu, la puissance absorbée Pa et la vitesse de rotation n.

| I(A) | n(tr/min) | Tu(Nm) | Pa(W) |
|---|---|---|---|
| 1 | …… | …… | …… |

4. Calculer : 4.1. le facteur de puissance nominal ; 4.2. la puissance transmise au rotor Ptr ; 4.3. le couple électromagnétique Tem ; 4.4. la puissance mécanique P' ; 4.5. la puissance mécanique utile Pu. (tous ……)
5. Reporter les valeurs sur le bilan de puissance en charge nominale.
   **Figure 14** : chaîne `…=…` → [Stator] → `…=…` → [Rotor] → `P' = …` → [Arbre] → `…=…` ; pertes sortant vers le bas : Stator : `pjs = …` et `… = …` ; Rotor : `pjr = …` ; Arbre : `pm = …`.

**IV- Caractéristiques du moteur** (p.175–177)

> Démarrer le moteur en couplage triangle. Le moteur est chargé par le frein à poudre. (p.175) QR « Frein à poudre ».

1. Tableau de valeurs : en agissant sur le potentiometre [sic] du frein à poudre, faire varier la charge et relever Tu et n.

| I(A) | 0,2 | …. | …. | …. | 1 |
|---|---|---|---|---|---|
| Tu(Nm) | …… | …… | …… | …… | …… |
| n(tr/min) | …… | …… | …… | …… | …… |

2. Caractéristique électromécanique : 2.1. Tracer I = f(n) sur la **figure 15** (papier millimétré vierge, axes I(A) / n(tr/min), sans graduations). 2.2. (p.176) Faire apparaître les points de fonctionnement nominal N et à vide V, prélever leurs coordonnées : N (…… , ……) ; V (…… , ……).
3. Caractéristique mécanique : 3.1. Tracer Tu = f(n) (**figure 16**, millimétré vierge Tu(Nm) / n(tr/min)). 3.2. Indiquer N et V, coordonnées : N (…… , ……) ; V (…… , ……) (p.177). 3.3. Décrire la courbe obtenue au voisinage du point de fonctionnement au régime nominal. ……

##### Activité 4 — Bilan de puissances et caractéristiques : banc BOYUAN811 (p.177–181)

> Banc d’essai BOYUAN811. On considère le banc d’essai BOYUAN811 représenté ci-dessous (p.177)

**Figure 17** : photo + schéma : moteur à courant continu — capteur de couple (afficheur 75.00 N.m) — frein magnétique — moteur asynchrone triphasé ; mise à la terre PE ; panneau danger électrique. QR « Aide à l'activité 4 ».

> **Conditions de réalisation de l’activité** : Le banc nécessite une alimentation triphasée équipée d’un fil neutre et d’un fil de terre pour la protection de l’utilisateur. Ce système fonctionne en autonomie (indépendamment de l’ordinateur). L’ordinateur est utilisé seulement pour télécharger un nouveau projet ou profil. (p.177)

**I- Grandeurs et couplage** (p.177–178)

1. Relever les caractéristiques indiquées sur la plaque signalétique du moteur (**figure 18** : photo du moteur) :

| Tension | Intensité | Puissance | Fréquence | Vitesse |
|---|---|---|---|---|
| …… | …… | …… | …… | …… |

2. Comment doit-t-on [sic] coupler les enroulements du moteur sur le réseau du laboratoire ? …… (p.178)

**II- Essai à vide** (p.178)

1. 1.1. Démarrer le moteur à vide sans coupler le frein magnétique (Agir sur le courant d'excitation pour que la vitesse soit égale à 1500tr/min) puis remplir :

| P0 (W) | I0 (A) | n0 (tr/min) |
|---|---|---|
| …… | …… | …… |

   **Figure 19** : écran de supervision (moteur CC, capteur de couple, frein magnétique, moteur triphasé ; réglages courant excitation +/−, courant frein +/−, vitesse de rotation (tr/min), chronométrage).
   1.2. Mesurer la résistance entre deux bornes du stator : R = ……
2. Déterminer : 2.1. ns = …… ; p = …… 2.2. cos φ0 …… 2.3. pjs0 = …… 2.4. les pertes collectives (supposées constantes) puis pfs et pm supposées égales : pc = …… ; pfs = pm = ……

**III- Essai en charge nominale** (p.178–179)

1. Démarrer le moteur à vide puis coupler le frein magnétique.
2. Agir sur la valeur du frein pour que le moteur fonctionne en régime nominal (I = In).
3. Prélever les valeurs :

| P(W) | n(tr/min) | Tu(Nm) | I(A) |
|---|---|---|---|
| …… | …… | …… | …… |

4. Calculer : 4.1. facteur de puissance ; 4.2. Ptr ; 4.3. Tem ; 4.4. P' ; 4.5. Pu. (……)
5. Reporter sur le bilan de puissance (**figure 20**, identique à la figure 14). (p.179)

**IV- Caractéristiques du moteur** (p.179–181)

1. En faisant varier la valeur du frein magnétique autour du point de fonctionnement nominal, remplir :

| Frein | I(A) | Pa(W) | n(tr/min) | Tu(Nm) |
|---|---|---|---|---|
| …… | In/4 = …… | …… | …… | …… |
| …… | In/2 = …… | …… | …… | …… |
| …… | In = …… | …… | …… | …… |

2. 2.1. Tracer I = f(n) (voir **figure 21**, millimétré vierge I(A)/n(tr/min)). 2.2. Points N et V : N (…… , ……) ; V (…… , ……).
3. 3.1. Tracer Tu = f(n) (**figure 22**, millimétré vierge) (p.180). 3.2. N (…… , ……) ; V (…… , ……). 3.3. (p.181) Décrire la courbe au voisinage du point de fonctionnement au régime nominal. ……

##### Activité 5 — Bilan de puissances et caractéristiques : simulation d'un MAS triphasé (p.181–185)

QR « Aide à l'activité 5 ».
> Simulation d’un moteur asynchrone triphasé. NB : ✓ La réalisation de l’activité nécessite l’utilisation du logiciel MAS. ✓ Le couplage du moteur alimenté en triphasé peut être changé. Par défaut, il est couplé en triangle. ✓ Le moteur est freiné. Par défaut, la charge du moteur est un frein à poudre qui permet de régler la valeur du moment du couple. (p.181)
> Au niveau de l'arbre, trois grandeurs sont mesurées : - Le glissement g exprimé en % ; - la fréquence de rotation n exprimée en tours par minutes ; - le moment du couple sur l'arbre Tu exprimé en Newtons mètres. (p.181)

**I- Grandeurs caractérisant le moteur triphasé**

1. Lancer le logiciel MAS.
   **Figure 23** : Onduleur (f = 50 Hz, v1 = 133 V, « v1 : tension simple », bouton Marche, sorties 1, 2, 3, N) ; ampèremètre (8,53 A) sur la ligne 1 ; wattmètre tri (681 W) ; voltmètre (230 V) entre les lignes 2 et 3 ; « Machine asynchrone triphasée — Couplage triangle » ; charge : frein à poudre, T = 0 ; mesures : g = 0,173 %, n = 1497 tr/min, T = 0 N.m. Boutons « Tracer une courbe », « Changement couplage », menu « Choix de la charge ».
   **Plaque signalétique (en vert)** : 230 V / 400 V ; 16,3 A / 9,4 A ; 50 Hz ; 1410 tr/min ; cos phi = 0,94 ; P = 4760 W.
2. La plaque signalétique est représentée en vert sur la figure 23. Compléter par le nom des grandeurs physiques :

| 230V | 400V | 16.3A | 9.4A | 1410 tr/min | 4760W |
|---|---|---|---|---|---|
| …… | …… | …… | …… | …… | …… |

3. Préciser les grandeurs mesurées par : le voltmètre ? …… l'ampèremètre ? …… le wattmètre ? ……

**II- Essai à vide** (p.182)

> Dans cette simulation, la machine asynchrone fonctionne en moteur et elle est couplée en triangle. Elle est alimentée par un onduleur triphasé permettant de générer des tensions triphasées dont on peut faire varier : ▪ la fréquence f ; ▪ la valeur efficace d'une tension simple V1. (p.182)

1. Régler les paramètres du réseau pour alimenter le moteur en couplage triangle. On prend : **f = 50 Hz, V1 = 133 V**.
2. Lancer la simulation (bouton marche de l'onduleur) en fixant Tu = 0 (fonctionnement à vide).
3. Relever l'intensité en ligne I0, la puissance active absorbée Pa0, le glissement g0 et la fréquence de rotation à vide n0.

| I0(A) | Pa0(W) | g0(%) | n0(tr/min) | U(V) |
|---|---|---|---|---|
| …… | …… | …… | …… | 230 |

4. Calculer cos φ0. 5. Préciser la valeur de la fréquence de synchronisme. 6. Calculer le nombre de paires de pôles (p) du stator.
7. « Au stator, la puissance perdue est due aux pertes dans le fer pfs et aux pertes Joules pjs0. Calculer pjs0. On prendra **r = 1,5 Ω** avec r la résistance d'un enroulement du stator. »
8. Calculer les pertes collectives pc (supposées constantes).
9. En déduire pm et pfs en admettant qu'elles soient égales. (tous ……)

**III- Essai en charge nominale** (p.183)

1. Alimenter le moteur sous tension et fréquence nominales avec un couplage triangle.
2. Régler le frein à poudre afin que le moteur atteigne son point de fonctionnement nominal (n = 1410 tr/min).
   **Figure 24** (écran en charge) : f = 50 Hz, v1 = 133 V ; A = 16,5 ; W = 6200 ; V = 230 ; g = 5,97 % ; n = 1410 ; T = 33 N.m.
3. Relever :

| n(tr/min) | Tu(Nm) | g(%) | Pa(W) | I(A) | U(V) |
|---|---|---|---|---|---|
| 1410 | …… | …… | …… | …… | …… |

4. Calculer : 4.1. facteur de puissance nominal ; 4.2. Ptr ; 4.3. Tem ; 4.4. P' ; 4.5. Pu. (……)
5. Reporter sur le bilan de puissance (**figure 25**, identique à la figure 14).

**IV- Caractéristiques du moteur** (p.184–185)

**Figure 26** : même écran que la figure 24 (16,5 A ; 6200 W ; 230 V ; 5,97 % ; 1410 tr/min ; 33 N.m).

1. Tableau de valeurs. > NB : La fréquence et la tension d’alimentation sont maintenues constantes. (p.184) 1.1. Alimenter sous tension et fréquence nominales, couplage triangle, charge = frein à poudre. 1.2. Relever I et n en faisant varier la charge :

| Tu(Nm) | 0 | 5 | 10 | 15 | 20 | 25 | 30 | 35 |
|---|---|---|---|---|---|---|---|---|
| I(A) | …… | …… | …… | …… | …… | …… | …… | …… |
| n(tr/min) | …… | …… | …… | …… | …… | …… | …… | …… |

2. 2.1. Tracer I = f(n) (**figure 27**, millimétré vierge).
   2.2. (p.185) Points N (…… , ……) et V (…… , ……).
3. 3.1. Tracer Tu = f(n) (**figure 28**, millimétré vierge). 3.2. N (…… , ……) ; V (…… , ……). 3.3. Décrire la courbe au voisinage du point de fonctionnement au régime nominal. ……

##### Activité 6 — Démarrage des moteurs asynchrones triphasés : station de lavage de voitures (p.186–187)

QR « Aide à l'acticité 6 » [sic], « Vidéo3 TH5_seq2 ».

**J’observe l’objet d’apprentissage**
> La figure ci-contre représente une station de lavage de voitures équipée principalement de cinq moteurs asynchrones triphasés : - Un moteur M1 pour l’avance et le recul du portique qui supporte deux rouleaux verticaux et un rouleau horizontal ; - un moteur M2 pour la montée et la descente du rouleau horizontal; - un moteur M3 associé à un mécanisme permettant la rotation des trois rouleaux ; - deux moteurs M4 et M5 (non représentés) entrainant les brosses de lavage des jantes. Ces moteurs sont alimentés par un réseau triphasé équilibré 230V/400V-50Hz. (p.186)

**Figure 29** : photo d'un lavage + schéma : portique sur deux rails ; voiture ; rouleaux vertical(aux) et horizontal ; M3 en haut (rotation), M2 sur le côté (flèche verticale) avec capteurs de position S20 (haut) et S21 (bas) ; M1 en bas (flèche horizontale) ; capteur S1 sur le rail côté droit (portique en position initiale), S3 côté gauche (fin de course avance), S2 capteur de présence (sous la voiture) ; voyant vert ; flèche « Recul portique » vers la droite, « Avance portique » vers la gauche.

> **Problématique : - Quels procédés faut-il adopter pour démarrer les moteurs asynchrones triphasés ? - Comment choisir les appareils utilisés dans la chaine de commande et de protection des moteurs asynchrones triphasés ?** (p.186)

**J’analyse la situation — Mise en œuvre d’une solution (en petits groupes)** (p.187)

1. Compléter par : un seul sens de marche ; deux sens de marche.

| Moteur M1 | Moteur M2 | Moteur M3 |
|---|---|---|
| …… | …… | …… |

2. 2.1. Quelles sont les fonctions à assurer par les appareils utilisés dans une chaîne de commande et de protection d'un moteur ? …… 2.2. Comment inverser le sens de rotation d'un moteur asynchrone triphasé ? ……
3. Citer un type de procédé de démarrage. ……

##### Activité 7 — Démarrage direct (p.187–192)

QR « Aide à l'acticité 7 » [sic].
> NB : Conditions de réalisation : ☞ Les six extrémités des enroulements du stator du moteur du laboratoire sont accessibles. Le couplage n’est pas réalisé. ☞ Le câblage du circuit de puissance et du circuit de commande sont incomplets. Le moteur n’entraîne aucune charge. (p.187)

**I- Démarrage direct à un seul sens de marche**

> Le moteur M4 présente les caractéristiques suivantes : 230V/400V – 50Hz ; 5,9A/3,4A ; 1,5Kw [sic]. (p.187)

1. On adopte pour ce moteur le démarrage direct à un seul sens de marche. Justifier le choix de ce procédé de démarrage. ……
2. En se référant à « Aide à l'activité 7 » et à la figure 32, compléter sur la figure 30 les schémas du circuit de commande et de puissance du moteur M4.

**Figure 30** (p.188, QR « animation un seul sens »)
- **Circuit de puissance** : réseau L1, L2, L3 → sectionneur porte-fusibles **Q** (pôles 1-2, 3-4, 5-6, contacts auxiliaires repérés 14 et 24, côté F2) → emplacement **KM1** (1-2, 3-4, 5-6, contacts à dessiner) → emplacement **F1** (1-2, 3-4, 5-6, à dessiner) → **M 3~** (U1, V1, W1), PE.
- **Alimentation de la commande** : depuis L1 et L2 → fusibles **F2** → contacts de Q → transformateur **T 400 V / 24 V, 63 VA**, PE ; secondaire : un fil vers la ligne haute de commande, l'autre = **N** (ligne basse).
- **Circuit de commande** : F1 (95-96, NF) → S0 (arrêt d'urgence, NF, 1-2) → S1 (poussoir rouge NF, 1-2) → [segment à compléter] → S2 (poussoir vert NO, 1-2) → bobine KM1 (A1-A2) → N. À droite de S2, avec pointillés `…….`, un contact NO **13-14** non désigné et non raccordé (auto-maintien à placer). Branches : F1 (97-98, NO) → **H3** (orange, « Défaut moteur ») ; **H1** (rouge, « Sous tension ») alimentée directement ; contact **2KM1** (23-24, NO) → **H2** (vert, « Marche moteur »).

**Figure 31** : photo du câblage sur maquettes (moteur, contacteur, boutons, multimètre). **Figure 32** : prise triphasée → sectionneur porte fusibles → contacteur → relais thermique → moteur asynchrone triphasé (U1, V1, W1), conducteur de terre vert de la prise au moteur.

3. Quel est le rôle de la mise à la terre ? ……
4. (p.189) Compléter la désignation ou le nom des composants du circuit de commande :

| Désignation | Nom |
|---|---|
| …… | Bouton d'arrêt d'urgence |
| S1 | …… |
| …… | Bouton poussoir « marche » |
| …… | Bobine du contacteur |
| 1KM1 | …… |
| …… | Voyant de signalisation « présence tension » |
| H2 | …… |
| …… | Voyant de signalisation « surcharges lentes » |

5. Compléter la désignation, le nom ou le rôle des composants du circuit de puissance et leurs caractéristiques :

| Désignation | Nom | Fonction ou rôle | Caractéristiques |
|---|---|---|---|
| Q | Sectionneur porte fusibles | …… | …… |
| KM1 | …… | Commander le moteur à distance | …… |
| …… | Relais thermique | …… | …… |

6. Câbler les deux circuits conformément aux schémas de la figure 30 et vérifier leur fonctionnement en présence du professeur.
7. En se référant au synoptique de dépannage (QR « Synoptique de dépannage ») et en cas d'anomalie constatée, déduire la cause de la panne dans le circuit câblé, rechercher cette panne puis effectuer le dépannage et l'essai. ……

**II- Mesure de puissances** (p.189–190)

> Le moteur fonctionne à vide. On désire mesurer la puissance active absorbée par le moteur par deux méthodes. (p.189)

1. Compléter sur les schémas du circuit de puissance, pour chaque méthode, le branchement du (des) wattmètre(s) et du voltmètre mesurant la tension composée.
   **Figure 33** (p.190) : deux schémas : L1, L2, L3, N ; ampèremètre A en série sur L1 ; disjoncteur magnétothermique **Q** (pôles 1-2, 3-4, 5-6, déclencheurs thermiques et magnétiques « I> ») ; moteur M 3~ (U1, V1, W1), PE.
   - « Méthode d'un seul wattmètre » : voltmètre V à raccorder (bornes en pointillés), wattmètre **W1** en série sur la ligne U1 (circuit tension à raccorder).
   - « Méthode de deux wattmètres » : **WA** en série sur la ligne U1, **WB** sur la ligne V1 (circuits tension à raccorder).
2. En présence du professeur, câbler chaque montage et prélever les indications :

| Méthode d'un seul wattmètre | | | Méthode de deux wattmètres | |
|---|---|---|---|---|
| P1 = …… | U = …… | I0 = …… | PA = …… | PB = …… |

3. Calculer pour chaque méthode la puissance active Pa0, la puissance réactive Q0 et la puissance apparente S0 absorbées par le moteur (QR « Détermination de P, Q, S ») :

| Un seul wattmètre | | | Deux wattmètres | | |
|---|---|---|---|---|---|
| Pa0 | S0 | Q0 | Pa0 | Q0 | S0 |
| …… | …… | …… | …… | …… | …… |

4. Discuter en plénière les résultats obtenus. ……

**III- Démarrage direct à deux sens de marche** (p.190–192)

> Le moteur M1 présente les caractéristiques suivantes : 230V/400V – 50Hz ; 10,2A/5.9A ; 3Kw [sic]. (p.190)

1. On adopte le démarrage direct à deux sens de marche pour le moteur M1. Justifier le choix. ……
   - 1.1. Que doit-on ajouter au circuit de puissance de la figure 30 pour inverser le sens de rotation du moteur M1 ? ……
   - 1.2. (p.191) Compléter sur la figure 34 : le circuit de puissance par les liaisons nécessaires pour inverser le sens de rotation et le symbole du sectionneur porte fusibles ; le circuit de commande par les contacts et les désignations qui manquent.

**Figure 34**
- **Puissance** : L1, L2, L3 → **Q** (1-2, 3-4, 5-6, symbole des pôles à dessiner ; contact auxiliaire 13-14) → **KM1** et, en parallèle, **KM2** (verrouillage mécanique ∇ entre les deux) → **F1** (relais thermique) → M 3~ (U1, V1, W1), PE. Aval de KM2 : une seule liaison dessinée (la borne 2 rejoint la sortie de la borne 2 de KM1 sur la ligne L1/U1) ; les sorties 4 et 6 de KM2 restent en pointillés (à compléter).
- **Commande** : alimentation entre L2 (via F2 puis Q 13-14) et L1 (fil de retour) ; F1 95-96 → S0 1-2 → S1 1-2 → nœud → S2 (NO, 1-2) en parallèle avec **1KM1** (13-14) → `………` (contact à placer) → **KM1** (A1-A2) ; S3 (NO, 1-2) en parallèle avec `………` (à compléter) → `………` → **KM2** (A1-A2) ; verrouillage ∇ entre les bobines KM1 et KM2.

**Figure 35** : prise triphasée → sectionneur porte fusibles → « Conctacteur Sens1 » / « Conctacteur Sens2 » [sic] → relais thermique → moteur asynchrone. `[erreur source]` : les trois conducteurs en aval du contacteur Sens2 rejoignent ceux du contacteur Sens1 dans le même ordre (rouge sur rouge, noir sur noir, gris sur gris), sans permutation de deux phases ; câblé ainsi, le moteur ne changerait pas de sens. Le croisement correct est celui du résumé p.201. QR « Animation deux sens de marche ».

2. (p.192) Identifier les composants utilisés dans ce montage :

| Désignation | Nom | Rôle ou fonction |
|---|---|---|
| KM1 , KM2 | …… | Commander le moteur dans les deux sens |
| ∇ | Verrouillage mécanique | …… |
| 1KM1 | …… | Assurer l'auto-alimentation de la bobine du contacteur KM1 |
| 1KM2 | Contact d'auto-alimentation | …… |
| …… | Contacts de verrouillage électrique | …… |

3. Câbler les deux circuits conformément aux schémas de la figure 34 et vérifier leur fonctionnement en présence du professeur.

##### Activité 8 — Démarrage étoile-triangle à un seul sens de marche (p.192–195)

QR « Vidéo4 TH5_seq2 », « Aide à l'activité 8 ».
> Le moteur M3 porte sur sa plaque signalétique les indications suivantes : 400V/690V- 50Hz ; 12A/7A ; 6KW. Ce moteur est couplé sur un réseau 230V/400V- 50Hz. Les caractéristiques Tu=f(n) et I=f(n) du moteur M3 dans le cas de démarrage direct couplé en étoile et dans le cas de démarrage direct couplé en triangle sont représentées respectivement par les figures 36 et 37. (p.192)

**Figure 36** — Tu, Tr (N.m, 0 à 80, pas 10) en fonction de n (tr/mn : 375, 750, 1125, 1500) :
- Tu triangle : ≈ 60 à n = 0, maximum ≈ 78 vers 1100, chute à 0 à 1500 ;
- Tu étoile : ≈ 20 à n = 0, maximum ≈ 32 vers 1000, 0 à 1500 ;
- couple résistant Tr : ≈ 10 à n = 0, ≈ 12 à 375, croissant jusqu'à ≈ 61 vers 1800 ; coupe Tu étoile vers (1200 ; 28) et Tu triangle vers (1450 ; 42).

**Figure 37** — I (A) en fonction de n ; graduations imprimées 8, 16, 24, 32, 40, 48, 56, **74** `[sic : attendu 64]` :
- courant triangle : ≈ 48 A à n = 0, ≈ 24 A vers 1125, 0 à 1500 ;
- courant étoile : ≈ 16 A à n = 0, ≈ 8 A vers 1125, 0 à 1500.

1. (p.193) Pour chaque mode de couplage, en se référant aux figures 36 et 37, compléter en : précisant les couples de démarrage Tdλ et Td△ ; prélevant les courants de démarrage Idλ et Id△ ; déduisant les courants de phase Jdλ et Jd△ ; indiquant la tension que peut supporter un enroulement ; précisant la tension appliquée à chaque enroulement.
   **Schémas** : couplage étoile (L1, L2, L3 ; courant de ligne Idλ, courant d'enroulement Jdλ, tension composée U, tension V aux bornes d'un enroulement) ; couplage triangle (Id△, Jd△, U, V indiquée sur un enroulement).

| Fonctionnement en couplage étoile | Fonctionnement en couplage triangle |
|---|---|
| Couple de démarrage Tdλ = …… | Couple de démarrage Td△ = …… |
| Courant de démarrage Idλ = …… | Courant de démarrage Id△ = …… |
| Courant de démarrage Jdλ = …… | Courant de démarrage Jd△ = …… |
| Tension pouvant être supportée par un enroulement …… V | Tension pouvant être supportée par un enroulement …… V |
| Tension aux bornes d'un enroulement …… V | Tension aux bornes d'un enroulement …… V |

2. Conclure sur les courants de démarrage en calculant les rapports Id△/IN△ et Id△/Idλ (IN△ : courant nominal pour un couplage triangle). Id△/IN△ = …… = …… ; Id△/Idλ = …… = ……
> **Conclusion** : ✍ Couplé en triangle, le courant de démarrage est …… plus …… que celui du fonctionnement nominal. ✍ Le courant de démarrage en étoile est trois fois plus …… que celui du démarrage en triangle. (p.193)

3. (p.194) Peut-on adopter un démarrage direct à ce moteur couplé en triangle ? Justifier la réponse et conclure. ……
4. « On désire limiter les risques causés par l'appel du courant fort lors du démarrage direct. »
   - 4.1. Déduire un procédé de démarrage en cochant la case convenable : ☐ Démarrer le moteur en couplage triangle puis basculer vers un couplage étoile. ☐ Démarrer le moteur en couplage étoile puis basculer vers un couplage triangle.
   - 4.2. Discuter le choix de la solution adoptée. Qu'appelle-t-on ce procédé ? ……
5. Le basculement du couplage étoile au couplage triangle est assuré par deux contacteurs KM2 et KM3 (voir figure 38). Compléter le circuit de commande de la figure 39 (désignation des bobines KM2 et KM3) et le circuit de puissance de la figure 39 (liaisons pour raccorder KM2 et KM3).

**Figure 38** : réseau triphasé → disjoncteur magnétothermique (moteur) → contacteur de ligne (avec bloc temporisateur) → contacteur de couplage △ et contacteur de couplage λ (bornes amont pontées, en haut ; bornes aval reliées à la rangée basse de la plaque à bornes) → plaque à bornes du moteur asynchrone triphasé.

**Figure 39** (p.195, QR « Animation démarrage Y/D »)
- **Puissance** : L1, L2, L3 → disjoncteur magnétothermique **Q** (1-2, 3-4, 5-6) → **KM1** (bornes amont numérotées 2, 4, 6 `[sic : attendu 1, 3, 5]`, aval 2, 4, 6) → U1, V1, W1 du moteur M 3~ (PE). Sorties U2, V2, W2 déjà reliées aux bornes aval 6, 4, 2 (respectivement) de **KM2** et de **KM3** ; les bornes amont 1, 3, 5 de KM2 et KM3 sont en pointillés (à raccorder) ; verrouillage mécanique ∇ entre KM2 et KM3.
- **Commande** : entre L2 (via fusible **F2**) et L1 ; S0 (NF, bornes imprimées **95-96** `[sic : numérotation d'un contact de relais thermique]`) → S1 (NF, 1-2) → nœud → S2 (NO, 1-2), en parallèle avec la branche **1KM1** (13-14) → KM1 ; après S2, **1KM3** (13-14). Branche gauche : **2KM1** (temporisé NF, 55-56) → **2KM2** (NF, 61-62) → bobine A1-A2 désignée `……` ; branche centrale (depuis le nœud 1KM3 / 1KM1) : **3KM1** (temporisé NO, 67-68) → **2KM3** (NF, 61-62) → bobine désignée `……` ; ∇ entre ces deux bobines ; branche droite : bobine temporisée **KM1** (A1-A2).

6. (p.195) Identifier les composants électriques utilisés pour réaliser un démarrage étoile triangle :

| Désignation | Nom | Rôle ou fonction |
|---|---|---|
| …… | Contacteur de ligne | Commander le moteur à distance |
| KM2 | …… | Coupler les enroulements en triangle |
| KM3 | Contacteur du couplage λ | …… |
| 2KM1, 3KM1 | Contacts temporisés | …… |

##### Activité 9 — Critères de choix des composants d'une chaîne de commande et de protection d'un MAS triphasé (p.196–197)

> Le choix d’un moteur asynchrone triphasé dépend de nombreux critères tels que : ▪ Le réseau d’alimentation ; ▪ la machine entraînée ; ▪ le type de démarrage ; ▪ la vitesse de rotation ; ▪ le mode de couplage ; etc… (p.196)
> Nous cherchons à choisir la référence du moteur **M4** capable d’entraîner les brosses de lavage des jantes. En se référant aux documents constructeurs, (voir codes QR ci-dessous), choisir : - Une référence convenable au moteur triphasé M4 ; - les appareils nécessaires au circuit de démarrage direct. (p.196)

Les catalogues sont uniquement en QR (Moteurs, Relais, Fusibles, Sectionneurs, Contacteurs) : aucune donnée de catalogue imprimée.

**Étape n°1 : Choix du moteur**

| Référence | Puissance nominale (KW) | Vitesse nominale (tr/min) | Couple nominal (Nm) | Courant nominal (A) | Facteur de puissance (4/4) | Rendement (4/4) | Rapport du courant (Id/In) | Rapport du couple (Td/Tn) |
|---|---|---|---|---|---|---|---|---|
| …… | …… | …… | …… | …… | …… | …… | …… | …… |

**Étape n°2 : Choix du relais thermique**

| Relais thermique | Fonction | Zone de réglage du relais | Accessoires associés au relais |
|---|---|---|---|
| Ref : …… | …… | …… | …… / …… |

(p.197) Texte verbatim :
> * Fusibles aM (accompagnement Moteur) : Les fusibles de type aM sont principalement utilisés pour la protection des moteurs. Ils sont conçus pour résister aux courants de démarrage élevés des moteurs électriques. * Fusibles gG : Les fusibles de type gG sont généralement utilisés pour la protection des circuits de distribution et de puissance. Ils sont adaptés pour la protection générale des installations électriques. (p.197)

Photo : trois cartouches marquées « 32 A », « 500 V~ », « I₁ = 120 kA », « 14 x 51 » (exemple : le tableau de l'étape n°3 demande une taille 10x38).

**Étape n°3 : Choix des fusibles**

| Fusibles | Fonction | Type | Calibre | Taille cartouches fusibles (mm) |
|---|---|---|---|---|
| Ref : …… | …… | aM | …… | 10x38 |

**Étape n°4 : Choisir le sectionneur porte fusibles**

| Sectionneur tripolaire | Fonction | Type de raccordement | Calibre | Taille cartouches fusibles (mm) |
|---|---|---|---|---|
| Ref : …… | …… | par vis-triers [sic] | …… | …… |

**Étape n°5 : Choix du contacteur KM1**

| Contacteur tripolaire | Fonction | Puissance | Tension d'alimentation bobine |
|---|---|---|---|
| Ref : …… | …… | …… | 24V alternative-50Hz |

##### Résumé — Séquence 2 (p.198–202, transcription intégrale)

**1 Constitution d’un moteur asynchrone triphasé** (p.198)
> Un moteur asynchrone triphasé se compose de deux parties principales : le stator et le rotor. ▪ Le stator est constitué de trois bobines couplées en étoile ou en triangle. Ces bobines, alimentées par un réseau triphasé, créent un champ magnétique tournant à la vitesse de synchronisme (ns). ▪ Le rotor tourne à une vitesse (n) légèrement inférieure à (ns). (p.198)

Figure (photo éclatée légendée) : Carcasse, Boîte à bornes, Stator bobiné (partie fixe), Roulements à billes, Flasque arrière, Plaque signalétique, Rotor (partie tournante), Flasque avant.

**2 Glissement g** (p.198)
> ▪ Le glissement (g) est défini par : (p.198)

$$g=\frac{\Omega_s-\Omega}{\Omega_s}=1-\frac{\Omega}{\Omega_s}=\frac{n_s-n}{n_s}=1-\frac{n}{n_s}$$

> Avec : Ω = 2.π.n ; Ωs = 2.π.ns. ▪ **ns = f/p** avec f : fréquence du réseau en Hertz (généralement **f = 50Hz**) ; ns : vitesse de synchronisme en tours par seconde ; p : nombre de paires de pôles du stator. (p.198)
> Remarque : g est un nombre positif, sans unité et inférieur à 1. Il est exprimé en pourcent. ☞ Au Démarrage, n = 0 ⇨ g= 1. ☞ A vide, n0 ≈ ns ⇨ g ≈ 0 (p.198)

**3 Inversion du sens de rotation d’un moteur asynchrone triphasé** (p.198)
> On inverse deux phases parmi trois. (p.198)

Figures : plaque à bornes U1, V1, W1 / W2, U2, V2 (barrette horizontale reliant W2, U2, V2) : « Sens 1 » (L1→U1, L2→V1, L3→W1) ; « Inversion de sens » (L1→U1, L2 et L3 croisées).

**4 Vitesse de synchronisme** (p.198)

| Moteur (Nbre de pôles) | 2p | p (Nbre de paires de pôles) | ns (tr/mn) |
|---|---|---|---|
| bipolaire | 2 | 1 | 3000 |
| tétrapolaire | 4 | 2 | 1500 |
| héxapolaire [sic] | 6 | 3 | 1000 |
| octopolaire | 8 | 4 | 750 |

**5 Couplage des enroulements statoriques** (p.199)

| Couplage | Liaison des enroulements | Barrettes de liaison | Equations |
|---|---|---|---|
| **étoile** | L1, L2, L3 → courants de ligne i1, i2, i3 ; courants d'enroulement j1, j2, j3 ; tensions v1, v2, v3 aux bornes des enroulements, point commun N. « Chaque enroulement est soumis à la tension simple » | plaque : L1, L2, L3 en haut ; les trois bornes du bas reliées horizontalement | $U=\sqrt{3}\,V$ ; $I = J$ |
| **triangle** | courants i1, i2, i3 ; j (j12, j23, j31 sur le triangle ; j1, j2, j3 sur le schéma linéaire) ; tensions u12, u23, u31. « Chaque enroulement est soumis à la tension composée » | plaque : trois barrettes verticales | $U = V$ ; $I=\sqrt{3}\,J$ |

Note : en triangle, le « V » de « U = V » désigne la tension aux bornes d'un enroulement, pas la tension simple.

**6 « Couplage des enroulements statoriques »** `[sic : le contenu porte sur la mesure des puissances]` (p.199)

| Méthode d’un seul wattmètre (Présence du fil neutre pour la mesure de P) | Méthode de deux wattmètres (Absence du fil neutre) |
|---|---|
| $P = 3P_1$ | $P = P_1 + P_2$ ; $Q=\sqrt{3}\,(P_1-P_2)$ |
| W1 : courant sur R, tension entre R et N ; récepteur triphasé équilibré (R, S, T, N) | W1 : courant sur R, tension entre R et T ; W2 : courant sur S, tension entre S et T ; récepteur triphasé équilibré, N non raccordé |

**7 Puissances mises en jeu** (p.199)

| Puissance | Désignation | Unité | Formule (étoile ou triangle) |
|---|---|---|---|
| Active | P | W | $3\,V J\cos\varphi=\sqrt{3}\,U I\cos\varphi$ |
| Réactive | Q | VAR | $3\,V J\sin\varphi=\sqrt{3}\,U I\sin\varphi$ |
| Apparente | S | VA | $3\,V J=\sqrt{3}\,U I$ |

Triangle des puissances (P horizontal, Q vertical, S hypoténuse, angle φ) et formules : $S=\sqrt{P^2+Q^2}$ ; $Q=P\tan\varphi$ ; $\cos\varphi=P/S$ ; $\sin\varphi=Q/S$.

**8 Bilan de puissances** (p.200)
> Pertes mises en jeu : pfs : pertes fer dans le stator. pjs : pertes par effet Joule dans le stator. pjr : pertes par effet Joule dans le rotor. pm : pertes mécaniques. pc : pertes constantes. (p.200)
> Couples : Tem : couple électromagnétique $T_{em}=P_{em}/\Omega_s$. Tu : couple utile $T_u=P_u/\Omega$. (p.200)
> Puissances mises en jeu : Pa : puissance absorbée par le moteur. Ptr = Pem : puissance transmise au rotor. P’ : puissance mécanique. Pu : puissance utile. Résistances : r : résistance d’un enroulement statorique. R : résistance entre deux bornes (phases). (p.200)

Diagramme de flux (Stator | Rotor) :

| Grandeur | Formules imprimées |
|---|---|
| Pertes constantes | pc = pfs + pm = Pa0 − pjs0 |
| Pa | $\sqrt{3}\,U I\cos\varphi$ ; Pa = 3.P1 (méthode 1 Watt.) ; Pa = P1 + P2 (méthode 2 watt.) |
| pjs | (3/2).R.I² (Δ et Y) ; 3.r.J² (Δ et Y) ; 3.r.I² (Y) ; r.I² (Δ) |
| Ptr | Tem.Ωs ; Pa − (pjs + pfs) |
| pjr | g.Ptr |
| P' | Tem.Ω ; Pu + pm ; Ptr.(1−g) |
| Pu | Tu.Ω ; Ptr(1−g) − pm ; Pa − Σpertes |

**9 Caractéristique mécanique et point de fonctionnement** (p.200)
Figure : axes Tu (N.m) / n (tr/mn). Courbe Tu = f(n) partant de Td (« Point de démarrage »), creux, maximum, puis branche quasi linéaire descendante **Tu = a.n + b** (pointillé rouge) jusqu'à n0 = ns (« Point de fonctionnement à vide »). Droite du couple résistant **Tr = k.n** ; intersection P = « Point de fonctionnement en charge », de coordonnées (n, Tu).

**10 Démarrage direct à un seul sens de marche** (p.201)
> Le stator est branché directement sur le réseau d’alimentation triphasé. (p.201)

- Puissance : L1, L2, L3 → sectionneur porte-fusibles **Q** → **KM1** → relais thermique **F1** → M 3~ (U1, V1, W1, PE).
- Commande : L2 → fusible **F1** `[sic : repère F1 déjà pris par le relais thermique]` → contact **F** (95-96) `[sic]` → S0 (« bouton arrêt d'urgence », NF 1-2) → S1 (« bouton poussoir arrêt », NF 1-2) → [S2 (« bouton poussoir marche », NO 1-2) // **1KM1** (13-14, « contact de maintien (d'auto-alimentation) »)] → **KM1** (A1-A2) → N.

**11 Démarrage direct à deux sens de marche** (p.201)
> L’inversion du sens de marche est obtenue par la permutation de 2 fils de phases d’alimentation, le troisième restant inchangé. On inverse ainsi le sens du champ tournant, et par conséquent le sens de rotation du rotor. (p.201)

- Puissance : Q → KM1 et KM2 en parallèle (verrouillage mécanique ∇) → F1 → M. En sortie de KM2 : borne 2 → U1, borne 4 → W1, borne 6 → V1 (deux phases permutées).
- Commande : L2 → F2 → Q (13-14) → F1 (95-96) → S0 → S1 → nœud → [S2 // 1KM1 (13-14)] → **2KM2** (61-62) → **KM1** ; [S3 // 1KM2 (13-14)] → **2KM1** (61-62) → **KM2** ; retour L1. Légendes : « contacts de maintien (d'auto-alimentation) » (1KM1, 1KM2), « contacts de verrouillage électrique » (2KM2, 2KM1) ; ∇ entre bobines.

**12 Démarrage étoile triangle à un seul sens de marche** (p.202)
> Principe : ▪ Premier temps : mise sous tension et couplage en étoile des enroulements statoriques. Le moteur démarre à tension réduite (tension simple). ▪ Deuxième temps : suppression du couplage étoile et mise en couplage triangle. Le moteur est alimenté à pleine tension (tension composée). (p.202)

**Circuit de puissance et circuit de commande** :
- Puissance : disjoncteur magnétothermique Q → KM1 (« Contacteur de ligne ») → U1, V1, W1. **KM2 = « Contacteur du couplage (△) »** (amont 1, 3, 5 pris en aval de KM1 sur W1, V1, U1 respectivement ; aval 2, 4, 6 sur W2, V2, U2) — `[erreur source]` : tel que dessiné, chaque pôle de KM2 relie les deux bouts du même enroulement (W1–W2, V1–V2, U1–U2) et le court-circuite ; le couplage triangle exige U1–W2, V1–U2, W1–V2 (barrettes verticales, p.199). Ne pas reprendre ce câblage ; **KM3 = « Contacteur du couplage (Y) »** (amont 1, 3, 5 pontés entre eux ; aval sur W2, V2, U2) ; ∇ entre KM2 et KM3.
- Commande : L2 → F2 → S0 (95-96) → S1 → nœud → [S2 … // 1KM1 (13-14)] ; après S2 : 2KM1 (55-56, temporisé NF) → 2KM2 (61-62) → bobine **KM3** ; 1KM3 (13-14) en aval de S2, rejoignant le fil de 1KM1 → 3KM1 (67-68, temporisé NO) → 2KM3 (61-62) → bobine **KM2** ; bobine temporisée **KM1** ; retour L1. Légendes : « Contacts temporisés » (2KM1, 3KM1), « Contacts de verrouillage électrique » (2KM2, 2KM3).

**Caractéristiques mécanique et électromécanique** :
- Tu(n) : « cas du démarrage direct » (départ Tdd) ; « cas du démarrage étoile triangle » : départ Tdd/3, courbe étoile, basculement à **0,85 ns** (saut vertical vers la courbe directe) jusqu'à n0 = ns ; « couple résistant » croissant, coupant la courbe étoile vers 0,85 ns.
- I(n) : direct (départ Idd) ; étoile-triangle : départ Idd/3, saut à 0,85 ns vers la courbe directe, fin au courant à vide I0 à n0 = ns.
> Tdd : couple de démarrage direct. Td = Tdd/3 : couple de démarrage étoile triangle. Idd : courant de démarrage direct. Id = Idd/3 : courant de démarrage étoile triangle (p.202)

QR « Evaluation TH5_seq2 ».

##### Grille d'auto-évaluation — Séquence 2 (p.203)

« Thème 5_seq2 », mêmes degrés (5 Excellent … 1 Faible), cases vides.
- CD1.2 : « J'ai réussi à m'approprier les connaissances relatives aux moteurs asynchrones triphasés à cage. »
- CD2.2 : « J'ai réussi à mesurer les grandeurs électriques et/ou mécaniques d'un moteur asynchrone triphasé. » ; « J'ai réussi à analyser les caractéristiques mécaniques et/ou électromécaniques d'un moteur asynchrone triphasé. »
- CD3.2 : « J'ai réussi à traiter les circuits de commande et de puissance. »
- Compétences de vie : règles de communication (membres du groupe et groupe de classe) ; prise de décisions efficace ; expression claire et courte ; application correcte des consignes de sécurité.

Aucune page « Je réalise mon projet » entre p.158 et p.204 (l'intégration / P.C.E n'est que mentionnée p.159).

##### Bornes de scope observées — Séquence 2

- **INCLUS** : constitution (p.169, 198) ; champ tournant, synchrone/asynchrone, inversion de sens (p.170–171, 198) ; ns = f/p, glissement, paires de pôles (p.171, 198) ; plaque signalétique (p.171, 173, 181) ; couplages étoile/triangle, barrettes, relations U/V, I/J (p.171–172, 193, 199) ; essais à vide et en charge, bilan des puissances et pertes, rendement non demandé explicitement (p.174–183, 200) ; caractéristiques I = f(n), Tu = f(n), points N et V, point de fonctionnement avec couple résistant (p.175–185, 200) ; puissances P, Q, S, méthodes à un et deux wattmètres (p.189–190, 199) ; démarrage direct 1 et 2 sens, verrouillages, auto-maintien, protection (p.187–192, 201) ; démarrage étoile-triangle (p.192–195, 202) ; choix moteur, relais thermique, fusibles aM/gG, sectionneur, contacteur (p.196–197).
- **EXCLU** (constaté) : autres procédés de démarrage (résistances statoriques, autotransformateur, rotorique, démarreur électronique) ; variation de vitesse / onduleur (l'onduleur ne sert qu'en simulation, p.182) ; freinage électrique ; rotor bobiné (seule la « cage » est nommée p.203, sans description de la cage) ; fonctionnement en génératrice ; fem/tensions induites, lois de Lenz-Faraday (le principe reste expérimental) ; formule explicite du rendement (le terme figure p.158 et dans la fiche moteur p.196, sans formule dans le résumé) ; calcul/réglage détaillé des protections ; démarrage étoile-triangle à deux sens.
- **Incertitudes** : lectures graphiques des figures 36–37 approchées ; contenu des QR (aides, catalogues, synoptique de dépannage) non accessible.
- **Erreurs / particularités de la source** : « acticité » (p.186, 187) ; « 1,5Kw / 3Kw » (p.187, 190) ; graduation 74 au lieu de 64 (fig. 37, p.192) ; « Conctacteur » (p.191) ; « moteur atteint » (p.174) ; « potentiometre » (p.175) ; « doit-t-on » (p.178) ; KM1 amont numéroté 2-4-6 (p.195, 202) ; S0 numéroté 95-96 sans contact F1 dans la commande étoile-triangle (p.195, 202) ; F1/F mal repérés (p.201) ; titre du § 6 du résumé erroné (p.199) ; « héxapolaire » (p.198) ; « vis-triers » (p.197) ; relais thermique absent du schéma Y/△ (protection par disjoncteur magnétothermique) ; **contacteur triangle KM2 mal câblé dans le schéma de puissance du résumé (p.202)** : U1–U2, V1–V2, W1–W2 au lieu de U1–W2, V1–U2, W1–V2 ; **figure 35 (p.191) sans croisement de phases** en aval du contacteur Sens2.

### Thème 6 — Moteur à courant continu à excitation indépendante (FONCTION CONVERTIR)

#### Ouverture du thème (p.204–205)

**p.204** — bandeau « FONCTION CONVERTIR », « THÈME 6 — MOTEUR À COURANT CONTINU À EXCITATION INDÉPENDANTE ». Verbatim :

> Le thème “Moteur à courant continu à excitation indépendante” permettra aux apprenants d’approfondir leurs savoirs relatifs aux moteurs à courant continu et d’enrichir, également, leurs habiletés relatives à l’étude, le choix et la commande d’un moteur à courant continu en vue d’entraîner un effecteur d’un système technique.

**COMPOSANTES DES COMPÉTENCES DISCIPLINAIRES ATTENDUES :**

> CD 1.2 — Déterminer les caractéristiques d’une machine ou d’un montage électrique.
> CD 2.2 — Mettre en œuvre une machine ou un montage électrique et analyser les grandeurs électriques ou mécaniques mises en jeu.
> CD 3.2 — Décrire une machine électrique ou un montage électrique et en rendre compte.

**COMPÉTENCES DE VIE VISÉES :** Prise de décision. Communication. (Photo d'un poste de TP : alimentation stabilisée, deux machines, multimètres, tachymètre.)

**1 PRÉREQUIS**

> • Caractéristiques d’une machine ou d’un montage électrique.
> • Règles de sécurité électrique.
> • Mise en oeuvre d’un montage électrique et analyse des grandeurs électriques ou mécaniques mises en jeu.

**2 SAVOIRS ET SAVOIR-FAIRE NOUVEAUX**

> \* Moteur à courant continu à excitation indépendante
> • Schéma équivalent.
> • Bilan énergétique et rendement.
> • Caractéristiques électriques et mécaniques.
> • Point de fonctionnement.
> • Variation de la vitesse: - solution câblée - solution programmée
> • Applications.

**3 CONDITIONS MATÉRIELLES NÉCESSAIRES**

> • Logiciels. • Maquettes didactiques. • Appareils de mesure des grandeurs électriques et/ou mécaniques. • Alimentation stabilisée 5A.

**4 CRITÈRES D’ÉVALUATION**

> • Identification correcte et choix justifié d’un moteur à courant continu.
> • Mise en œuvre réussie d’un moteur à courant continu.
> • Conception correcte d’une carte d’interface de commande d’un moteur à courant continu.
> • Coopération active.
> • Solution du problème correcte et optimale.
> • Exercice de l’esprit critique avec pertinence.
> • Négociation argumentée.
> • Produit créatif.
> • Prise de décision efficace.
> • Respect des règles de sécurité.
> • Respect total des règles de communication.

**p.205 — CONTENU DU THÈME 6**

| Phase | Contenu |
| --- | --- |
| Situation déclenchante : Activité N°1 | Présenter l’objet d’apprentissage : J’observe, j’analyse la situation et je fixe un plan d’action et les étapes à suivre. |
| Apprentissage (Je développe, J’applique, Je consolide mes acquis) et Évaluation (J’évalue mes acquis) | Séquence 1 : Moteur à courant continu à excitation indépendante — « Bilan et caractéristiques » : Activités N°2 à 5 ; « Variation de vitesse » : Activités N°6 et 7. CDI.J : CD1.2, CD2.2, CD3.2. Supports : ressources numériques, logiciels, maquettes didactiques, ordinateurs, vidéoprojecteur, oscilloscope, microcontrôleurs, alimentations stabilisées, fils de raccordement, etc. |
| Intégration (Je réinvestis) | J’intègre mes acquis et je réalise mon P.C.E (Projet Commun Encadré). |

**LIENS DES RESSOURCES NUMÉRIQUES** (p.205) : deux QR codes, « Evaluation TH6 » et « Cours TH6 » (aucune URL imprimée).

#### Séquence 1 — Moteur à courant continu à excitation indépendante (p.206–233)

##### Activité 1 — Situation déclenchante : démarrage des voitures (p.206–207)

QR « Vidéo1 TH6 ». Sous-titre : « Problème réel : démarrage des voitures ». « J’observe l’objet d’apprentissage » (p.206) :

> En 1910, Henry Leland, fondateur de la marque Cadillac, apprenait la mort d’un conducteur suite à un retour de manivelle (manœuvre avortée) lors du démarrage d’une voiture. Il demandait à des ingénieurs d’inventer un système de démarrage pour remplacer la manivelle (figures 1 et 2).

- Figure 1 : photo noir et blanc d'une personne démarrant une voiture à la manivelle. Figure 2 : avant d'une voiture ancienne bleue.

> **Problématique :** Quelle solution technologique était adoptée pour démarrer le moteur en évitant les risques causés par l’utilisation de la manivelle ? (p.206)

« J’analyse la situation — En petits groupes » :

1. Cherchons ensemble des solutions …… (3 lignes) (p.206)
2. Répondre aux questions suivantes (p.207) :
   - Quelle est la source d’alimentation du démarreur ? ……
   - Quelle est la nature du signal (continu ou alternatif) fourni par la source d’alimentation du démarreur ? ……
   - Quel est le type du moteur (démarreur) utilisé ? ……
3. Compléter la figure ci-dessous par les principaux constituants d’un moteur à courant continu. (p.207)

**Figure 3** (p.207) : vue écorchée d'un démarreur. Légendes imprimées : solénoïde, noyau plongeur, fourchette, roue-libre, pignon, volant moteur. Un cadre rouge pointillé entoure le moteur ; 3 flèches à légender (`……`) désignent : (a) la pièce cuivrée à lames à gauche, (b) la partie centrale cylindrique feuilletée portant le bobinage, (c) l'enroulement jaune périphérique.

##### Activité 2 — Bilan énergétique : banc à deux machines couplées (p.207–213)

QR « Aide à l’activité 2 » (p.207), « Aide bilan de puissances » (p.208).

**I- Banc d'essais des moteurs électriques** (p.207) :

> Le banc d’essais (figure 4) est constitué de :
> - Deux machines à courant continu couplées. Ces deux machines sont identiques l’une est utilisée comme moteur et l’autre est utilisée comme générateur ;
> - Un rhéostat de courant nominal supérieur au courant nominal du générateur.

**Figure 4** (photo) : deux « Moteur à Courant Continu », induit (Armature) entre bornes S1+ et S2−, « Aimants Permanents ». Plaque signalétique lisible au zoom : **Modèle : ELC136802 ; Tension : 24VDC ; Puissance : 48W ; Vitesse : 1000tr/min ; Intensité : 2A**.

**Figure 5 — « Modèle du banc d’esais » [sic]** (p.208) : « Alimentation réglable (Un, In) du moteur utilisé » → énergie électrique → MACHINE 1 (induit, inducteur) → énergie mécanique de rotation (couple et vitesse) → MACHINE 2 (induit, inducteur) → énergie électrique → Charge (rhéostat).

> La machine 1 : fonctionne en moteur à courant continu.
> La machine 2 : fonctionne en générateur à courant continu et alimente une charge résistive. (p.208)

**II- Caractéristiques nominales du moteur à courant continu** (p.208)

**Figure 6** : source continue (+/−) → ampèremètre A en série (courant I) → moteur M (induit seul, aucun inducteur dessiné) ; voltmètre V en parallèle (tension U, flèche vers le haut) ; arbre commun M–G, vitesse n0 mesurée au tachymètre (vignette) ; génératrice G reliée par l'interrupteur K à un rhéostat Rh.

1. A partir de la plaque signalétique, relever les caractéristiques nominales : tableau Un | In | n : `…… | …… | ……`
2. Quel est le type du moteur ? ……
3. Quelle est alors la valeur de la puissance absorbée par l’inducteur P_ai : ……

**III- Essai à vide** — « L’interrupteur k étant ouvert » (p.208–209)

1. Câbler le montage de la figure 6 :

> ■ Alimenter le moteur par une tension constante Un en utilisant une alimentation stabilisée (Un, In).
> ■ Utiliser un voltmètre pour mesurer la tension aux bornes de l’induit, un ampèremètre pour mesurer l’intensité du courant et un tachymètre optique à affichage numérique pour mesurer la vitesse du moteur.

2. Relever le courant de l’induit I0 et la vitesse du moteur n0. Tableau : Un | I0 | n0 | T_u0 : toutes cases `……`
3. Mesurer, à chaud, la résistance R aux bornes de l’induit en utilisant un ohmmètre. ……
4. Calculer : 4.1 La puissance absorbée à vide P_a0. 4.2 Les pertes par effet Joule induit à vide p_jI0. 4.3 Les pertes constantes p_c. 4.4 Représenter le schéma équivalent de l’induit (cadre vide). (p.209)

**IV- Bilan de puissances** (p.209–210)

1. A partir des caractéristiques nominales du moteur et des valeurs trouvées ci-dessus, déterminer : 1.1 puissance absorbée P_a ; 1.2 pertes par effet Joule induit p_jI ; 1.3 puissance électromagnétique P_em ; 1.4 moment du couple électromagnétique T_em ; 1.5 moment du couple de pertes T_p ; 1.6 moment du couple utile T_u ; 1.7 puissance utile P_u. (tout `……`)
2. Reporter les valeurs nominales trouvées sur le bilan de puissances (**Figure 7**, p.210) : flèche de flux avec entrée `Pa = ……`, première dérivation vers le bas `…. = ……`, puissance intermédiaire `…. = ……`, seconde dérivation vers le haut `…. = ……`, sortie `Pu = ……`.

**V- essai en charge** — « Fermer l’interrupteur k » (p.210)

> NB : pour l’essai en charge utiliser une charge réglable (un rhéostat).

1. Faire varier la charge en agissant sur le curseur du rhéostat. Pour chaque valeur du courant de l’induit I (voir tableau), relever la valeur de la vitesse du moteur.

| I (A) | In/4 = …… | In/2 = …… | 3In/4 = …… | In = …… |
| --- | --- | --- | --- | --- |
| n (tr/min) | …… | …… | …… | …… |
| Tu (Nm) | …… | …… | …… | …… |

2. Détermination du moment du couple utile Tu pour I = In/4 : 2.1 Pa ; 2.2 pertes par effet Joule induit PjI ; 2.3 Pem ; 2.4 Tem (p.211) ; 2.5 Déduire Tu ; 2.6 Placer la valeur de Tu dans le tableau. 3. Refaire le même travail pour les autres valeurs de I. (p.210–211)

4. **Caractéristique de vitesse n = f(I) à U = C^te** (p.211) : 4.1 tracer n = f(I) sur la **figure 8** (papier millimétré vierge ; axes n(tr/min) avec coupure d'axe // et I(A), sans graduations) ; 4.2 Conclure et interpréter. ……
5. **Caractéristique du couple Tu = f(I) à U = C^te** (p.212) : 5.1 tracer la caractéristique électromécanique Tu = f(I) (**figure 9**, grille vierge Tu(Nm) / I(A)) ; 5.2 Conclure ……; 5.3 Déduire le tracé de la caractéristique Tem = f(I).
6. **Caractéristique mécanique Tu = f(n) à U = C^te** (p.212–213) : 6.1 tracer Tu = f(n) (**figure 10**, p.213, grille vierge Tu(Nm) / n(tr/min), coupure // sur l'axe n) ; 6.2 Conclure ……

##### Activité 3 — Bilan énergétique : banc d’essai des machines LEROY SOMER (p.213–217)

QR « Aide à l’activité 3 » (p.213), « Aide bilan de puissances » (p.214).

**I- Banc d’essais des moteurs électriques** (p.213) :

> L’étude portera sur le banc représenté par la figure 11.

**Figure 11** (dessin) : Carter de protection ; Moteur d’essai à C.C ; Moteur d’essai à C.A ; Capteur de force ; Frein à poudre ; Dynamo tachymètre (de gauche à droite sur un même axe).

**II- Essai à vide** (p.214)

1. Verbatim :

> Réaliser le montage de la figure 12 et faire tourner le moteur sans aucune charge. Le potentiomètre qui contrôle le couple résistant (charge mécanique) exercé par le frein à poudre doit être à zéro (moteur à vide).

**Figure 12** (lue au zoom) :
- Bloc d'alimentation : « Inducteur 220V DC » (bornes + / −) et « Induit 0 - 275V DC » (+ / −).
- Cadre MODELEC : ampèremètre A (bornes 2A / 0A) en série dans le circuit inducteur ; ampèremètre A (20A / 0A) en série dans le circuit induit (borne + induit → 20A, 0A → borne + du moteur) ; voltmètre V (500V / 0V) en parallèle sur l'induit.
- Moteur M : enroulement inducteur séparé (excitation indépendante), induit + / −.
- Arbre M → frein à poudre (enroulement +/−) → dynamo tachymétrique DT.
- Cadre MODMECA : bornes « Frein + / − » (vers l'enroulement du frein), « Capteur de couple », « Dynamo tachymétrique ».

2. Mesurer puis remplir : Induit : U(V) | I0(A) | n0(tr/min) ; Inducteur : u(V) | i(A) — toutes cases `……`.
3. Mesurer à chaud à l’ohmmètre la résistance R de l’enroulement induit et r de l’enroulement inducteur : R = ……, r = ……
4. Calculer : 4.1 Les pertes par effet Joule induit et inducteur. 4.2 La puissance totale absorbée à vide par le moteur. 4.3 « La f.c.é.m. « E’0 » et en déduire le coefficient de proportionnalité « K » entre E’0 et la vitesse de rotation n0 (en tr/s). » (p.214) 4.4 Représenter le schéma équivalent du moteur (cadre vide, p.215).

**III- Essai en charge** (p.215)

> Compléter le tableau des valeurs en agissant sur le potentiomètre de contrôle du couple résistant (charge mécanique) exercé par le frein à poudre pour faire varier la charge. On maintient la tension appliquée à l’induit constante.

Tableau I(A) | U(V) | n(tr/min) | Tu(Nm) : 6 lignes, la 1re `I0 = ……`, quatre lignes vierges, la dernière `In = ……` ; toutes les autres cases `……`.

2. **n = f(I) à U = C^te et i = C^te** : 2.1 tracer sur la figure 13 (p.216, grille vierge, coupure // sur l'axe n) ; 2.2 Conclure et interpréter ……
3. **Tu = f(I) à U = C^te et i = C^te** : 3.1 tracer sur la figure 14 ; 3.2 Conclure …… ; 3.3 Déduire le tracé de Tem = f(I). (p.216)
4. **Tu = f(n) à U = C^te et i = C^te** : 4.1 tracer sur la figure 15 (grille vierge, coupure // sur l'axe n) ; 4.2 Conclure …… (p.217)

##### Activité 4 — Bilan énergétique : logiciel de simulation MCC.exe (p.217–221)

**I- Schéma de simulation — Figure 16** (p.217) :
- Machine 1 : induit alimenté par la source U1(V) via interrupteur I1 et ampèremètre A1 DC (affiche 0), voltmètre V1 DC (0) en parallèle ; inducteur alimenté par « U inducteur (V) » avec ampèremètre A2 DC (0) et voltmètre V2 DC (0).
- Machine 2 (couplée) : induit débitant sur un Rhéostat via interrupteur I2 ; inducteur alimenté par une source, ampèremètre A DC (affiche 1.2), voltmètre V DC (affiche 180).
- Afficheur1 « n en tr/min » (0) ; Afficheur2 « T en Nm » (0).

**II- Détermination de la résistance de l’induit** (p.218), QR « Aide bilan de puissances »

1. Lancer le logiciel en cliquant sur l’icône MCC placée sur le bureau puis OK.
2. « Mesure de la résistance R de l’induit de la machine 1 (moteur à CC) à rotor bloqué » : alimenter l’induit par une tension de 9 V ; cocher « rotor bloqué » (sous l’arbre du moteur) ; fermer l’interrupteur induit ; relever V1 et A1 : U = ……, I = …… ; ■ Déduire la valeur de R de l’induit de la machine1 …… ; ■ Donner le nom de la méthode utilisée ……
3. Représenter le schéma équivalent de l’induit à rotor bloqué (n = 0). (cadre vide)

**III- Essai en charge** (p.218)

1. Démarrer la Machine 1 (moteur) : décocher « rotor bloqué » ; « U inducteur (V) » : taper 180 V puis valider ; « U1 (V) » : taper 30 V puis valider ; fermer l’interrupteur Induit ; « U1 (V) » : taper 220 V puis valider.
2. Régler la machine 2 (génératrice) (p.219) : choisir le rhéostat 100 Ohms ; relever n et Tu pour I = I0 puis fermer l’interrupteur de **l’induit 2**.
3. Pour différentes positions du curseur du rhéostat, compléter :

| I (A) | I0 = …… | In/4 = …… | In/2 = …… | 3In/4 = …… | In = …… |
| --- | --- | --- | --- | --- | --- |
| n (tr/min) | …… | …… | …… | …… | …… |
| Tu (Nm) | 0 | …… | …… | …… | …… |

4. **n = f(I) à U = C^te et i = C^te** : 4.1 tracer (figure 17, grille vierge, coupure // sur n) ; 4.2 « Conclure sur les variations de la vitesse n du moteur en fonction du courant I absorbé par son induit. » …… (p.219)
5. **Tu = f(I)** (p.220) : 5.1 « Tracer la caractéristique de couple Tu=(I). » [sic : « f » omis] (figure 18, grille vierge) ; 5.2 Conclure sur les variations de Tu en fonction de I …… ; 5.3 « Déduire le tracé de la caractéristique du couple électromagnétique Tem(I) sur la figure 18. » ; 5.4 Pour I = 3In/4, déduire graphiquement Tem = ……, Tu = ……, Tp = ……
6. **Tu = f(n)** (p.221) : 6.1 tracer (**figure 19**). La grille porte déjà la « Caractéristique de la charge Tr(n) » : droite croissante, ne partant pas de l'origine (débute à l'extrême gauche vers 60 % de la hauteur de l'axe Tu et monte jusqu'au haut de la grille vers le milieu-droit) ; aucune graduation ; coupure // sur l'axe n.
   6.2 Déterminer les coordonnées du point de fonctionnement et la puissance utile : Tu = ……, n = ……, Pu = …… ; « Pour ce point de fonctionnement, relever à partir de la courbe Tu(I), la valeur de l’intensité du courant induit I. » I = ……
   6.3 Puissance absorbée Pa = …… ; 6.4 rendement en % η = ……

##### Activité 5 — Banc d’essais des moteurs électriques : BOYUAN811 (p.222–226)

QR « Aide à l’activité 5 ».

> L’étude porte sur le banc représenté ci-dessous (figure 20). (p.222)

**Figure 20** : photo ; Moteur à courant continu ; Capteur de couple ; Frein magnétique ; Moteur triphasé.

**I - Essai à vide** (p.222)

1. Mode opératoire verbatim :

> Enclencher le disjoncteur général (DZ47). Enclencher le bouton marche/arrêt d’urgence (SB). Cliquer sur le bouton sensitif intitulé (Moteur à courant continu), son passage au couleur rougeâtre indique que le moteur est sous tension. Dans la fenêtre de l’écran tactile, actionner les touches sensitives (+ et /ou -) relatives au courant d’excitation. Lire la vitesse dans la case située en bas à droite. Passer à la fenêtre des grandeurs par action sur la touche (détail) et relever les valeurs à vide.

2. Tableau : Induit U(V) | I0(A) | n0(tr/min) ; Inducteur u(V) | i(A) : `……`.
3. Mesurer à chaud R (induit) et r (inducteur) « par la méthode directe » : R = ……, r = ……
4. Calculer (p.223) : 4.1 pertes Joule dans l’induit ; 4.2 pertes Joule dans l’inducteur ; 4.3 puissance absorbée à vide par l’induit ; 4.4 par l’inducteur ; 4.5 puissance totale absorbée à vide ; 4.6 la f.c.é.m à vide « E’0 » ; 4.7 les pertes constantes ; 4.8 comparer la puissance absorbée à vide par l’induit avec les pertes constantes.
5. Que peut-on conclure ? ……

**II - Essai en charge** (p.223)

1. Mêmes manipulations (DZ47, SB, bouton « Moteur à courant continu », courant d’excitation, lecture de la vitesse), puis :

> Pour charger le moteur, il suffit de mettre en service le frein par action sur le bouton sensitif correspondant et faire varier la charge en agissant sur les boutons (+ et -) relatifs au courant frein.

2. Prendre quelques mesures et compléter (p.224) : lignes frein, I (A), n (tr/min), Tu (Nm), 4 colonnes, toutes `……`.
3. **Caractéristique de couple** : « C’est la courbe représentative du couple Tu en fonction du courant absorbé I par le moteur pour différentes charges. » 3.1 tracer Tu = f(I) à U=C^te, i=C^te (figure 21, grille vierge) ; 3.2 Commenter …… (p.224)
4. **Caractéristique de vitesse** : « C’est la courbe représentative de la vitesse n en fonction du courant absorbé I par le moteur pour différentes charges. » 4.1 tracer n = f(I) (figure 22, coupure // sur n) ; 4.2 Commenter …… (p.225)
5. **Caractéristique mécanique** : « C’est la courbe représentative du couple utile Tu en fonction de la vitesse n » ; 5.1 tracer Tu = f(n) (figure 23, p.226, coupure // sur n) ; 5.2 Commenter …… (p.225–226)

##### Activité 6 — Simulation d’un hacheur série (p.226–229)

QR « Aide à l’activité 6 ». **Figure 24 — Schéma de principe du hacheur série** (p.226) : source U (+ en haut) ; en série l'interrupteur électronique H (symbole de thyristor à double trait sur la gâchette, courant i_H, tension u_H fléchée vers la source) ; au nœud suivant la diode D en parallèle (cathode en haut ; tension u_D fléchée vers le bas, courant i_D vers le haut) ; tension v après le nœud ; puis bobine L (courant i, tension u_L) en série avec l'induit (cadre « Induit » : résistance R et f.c.é.m E', tensions R.i et E') ; u_M aux bornes de l'induit.

**I- Identification des constituants** (p.227) : « Identifier les composants électroniques qui constituent le hacheur série représenté par la figure 24. » …… / ……

**II- Étude d’un hacheur série alimentant un moteur à courant continu** (p.227) :

> Sur le logiciel de simulation changer la charge en appuyant sur le bouton " Changer la charge".
> Le hacheur alimente un moteur à courant continu sous une tension nominale U = 36V et avec une vitesse de rotation nominale n = 484 tr/min.

**Figure 25** (capture « Hacheur série par S. Bizet du lycée P. de Girard, Avignon » ; « Le transistor et la diode sont considérés parfaits ») : Rapport cyclique 0.25, Fréquence 500 Hz ; montage : transistor T (C, B, E) avec Rb et source v_BB, diode D, bobine L = 0 H, moteur avec frein (curseur FREIN mini/maxi), n = 484 tr/min ; boutons « Changer la charge », « Reprendre », « Ralentir », « Accélérer ». Relevés (axe des temps jusqu'à 0,002 s) : U moyenne 36, instantanée 36 ; v moyenne 9, instantanée 36 ; iD moyenne 0, instantanée 0 (graduation 2,875) ; i charge moyenne 0,7187, instantanée 2,875.

1. Régler f = 500 Hz et α = 0,25.
2. Pour L = 0 ; 0,1H ; 0,5H et 1H, observer sur une période T l’allure du courant i. Phrases à compléter (verbatim) :

> La bobine d’inductance L permet de …… les fluctuations (les ondulations) du courant dans …… On dit qu’elle lisse le courant. D’où le nom de bobine de ……
> Si l’inductance L diminue, les ondulations du courant dans l’induit ……
> Si l’inductance L augmente, les ondulations du courant dans l’induit ……

3. Régler le rapport cyclique α = 0,25. (p.228)
   3.1 Lancer la simulation et visualiser u(t) (alimentation), v(t) (charge), u_H(t) (commutateur électronique), i(t) (charge), i_H(t) (interrupteur H), i_D(t) (diode D).
   3.2 « Tracer l’oscillogramme de la tension aux bornes de l’interrupteur H et aux bornes de la charge. » **Figure 26** : deux repères vierges superposés, u_H(V) / t(ms) et v(V) / t(ms), sans graduations.
4. Pour différentes valeurs de α : 4.1 relever la tension moyenne <v> aux bornes du moteur :

| Rapport cyclique α | 0,25 | 0,5 | 0,75 | 1 |
| --- | --- | --- | --- | --- |
| Tension moyenne <v> | …… | …… | …… | …… |

   4.2 « Vérifier que la tension moyenne aux bornes du moteur est régie par la relation : <v> = α.U » ……
5. « Analyser le fonctionnement du hacheur et compléter le schéma équivalent du montage dans chaque intervalle de temps. » (p.228–229)

**❖ « 0 ≤ t < T »** [sic : manifestement $0 \le t < \alpha T$] (p.229) :

> L’interrupteur H est …… et la diode est …… Il y a transfert de l’énergie vers le moteur.
> u_H = …… v = …… i_H = …… i_D = ……

**Figure 27** : schéma de la figure 24 où H et D sont remplacés par des emplacements ouverts à compléter ; boucle pointillée orange passant par la source U, H, L et l'induit.

**❖ αT ≤ t < T** :

> L’interrupteur H est …… et la diode est ……
> u_H = …… v = …… i_H = …… i_D = ……
> Il n’y a pas d’échange d’énergie : C’est la phase de « roue libre » et la diode D est appelée …… Elle permet de …… l’interrupteur H lors de sa commutation.

**Figure 28** : même schéma, boucle pointillée orange passant par D, L et l'induit seulement.

6. « Par pair, récapituler les nouveaux savoirs » (p.229), encadré verbatim :

> ■ Un hacheur série est un convertisseur continu-continu. Il est constitué principalement par un …… électronique fonctionnant en commutation. Il délivre à sa sortie une …… unidirectionnelle de valeur moyenne …… d’expression <v> = V_moy = ……
> Avec : U étant la tension …… du hacheur série (continue constante), α étant le …… (0 ≤ α ≤ 1).
> ■ Si le rapport cyclique α varie alors V_moy varie et la vitesse du moteur à courant continu …… .

##### Activité 7 — Variateur de vitesse d’un moteur à courant continu d’entraînement des essuie-glaces d’une voiture (p.230–233)

**I- Présentation** (p.230) :

> On désire concevoir une carte électronique permettant de faire varier la vitesse du moteur d’entrainement des essuie-glaces d’une voiture.

**Figure 29** : commodo d'essuie-glace (A : positions 2, 1, ---, O, v ; B : molette ; C : commande) et photo d'un pare-brise.

**II- Solution câblée** — 1. Schéma : « On donne, à la figure 30, le schéma de simulation du variateur de vitesse ».

**Figure 30** (lue au zoom) :
- Alimentation : BAT1 15V et BAT2 15V en série, point milieu à la masse → +Vcc et −Vcc.
- ALI1 (TL081) : broche 3 (+) reliée à R2 (1 k) et R1 (1,5 k) ; R1 entre sortie (6) et broche 3 ; R2 entre la sortie V3 d'ALI2 (rebouclage) et la broche 3 ; broche 2 (−) à la masse ; 7 = +VCC, 4 = −VCC ; broches 1, 5 non connectées. Sortie = V2.
- ALI2 (TL081) : R4 (10 k) entre V2 et broche 2 (−) ; C1 (100 nF) entre sortie (6) et broche 2 ; broche 3 (+) à la masse ; alimentation imprimée : broche 4 = −VCC, broche 7 = +VCC. Sortie = V3.
- ALI3 (TL081) : broche 2 (−) = V3 ; broche 3 (+) = Vref ; broche 4 = −VCC, 7 = +VCC ; sortie (6) = V4.
- Diviseur : +VCC → R5 (3 k) → R6 (1 k) → masse. Commutateur rotatif SW1 (SW-ROT-4) : position 4 = +VCC ; position 3 = point R5/R6 ; position 2 = masse ; position 1 = −VCC. Commun → Vref (voltmètre par rapport à la masse) → ALI3 broche 3 et voie C de l'oscilloscope. (Curseur dessiné sur la position 2.)
- Sortie : V4 → R3 (10 k) → base de Q1 (2N2219) ; émetteur à la masse ; collecteur → moteur M → +24 V ; diode 1N4001 en antiparallèle sur M (cathode vers +24 V) ; voltmètre V aux bornes de M.
- Oscilloscope : A = V4, B = V3, C = Vref, D libre.

> Vref est une tension continue variable issue d’un commutateur à quatre positions (p.230)

2. Travail demandé :
2.1 Compléter (p.230) :

| | A.L.I.1 | A.L.I.2 | A.L.I.3 |
| --- | --- | --- | --- |
| Type de polarisation | …… | …… | …… |
| Régime de fonctionnement | …… | …… | …… |
| Nom du montage | …… | (case barrée) | …… |

2.2 « A l’aide d’un oscilloscope, visualiser les signaux v3(t), Vref(t) et v4(t) pour différentes positions du commutateur SW1. Que remarque-t-on? » …… (p.231)
2.3 Quel est le type du transistor Q1 ? ……
2.4 :

| V4 | Transistor Q1 (saturé / bloqué) | Moteur M (alimenté / non alimenté) |
| --- | --- | --- |
| +15V | …… | …… |
| −15V | …… | …… |

2.5 « Pour différentes positions du commutateur SW1, compléter le tableau ci-dessous : * En déterminant graphiquement le rapport cyclique α ; * en calculant la tension moyenne <v> aux bornes du moteur selon la relation <v> = 24. α. »

| Position de SW1 | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| α | …… | …… | …… | …… |
| <v> (V) | …… | …… | …… | …… |

**III- Solution programmée** (p.231), QR « Aide à l’activité 7 » :

> La variation de vitesse des essuie-glaces est assurée par un montage à base du microcontrôleur de type PIC 16F876A (voir figure 31).

**Figure 31** :
- Diviseur : +5V → R1 (1,5 k) → R2 (1,5 k) → R3 (3 k) → masse. SW1 (SW-ROT-4) : 4 = +5V, 3 = point R1/R2, 2 = point R2/R3, 1 = masse ; commun = Vref → RA0/AN0 (broche 2).
- LCD1 LM016L : VSS (1) et RW (5) à la masse ; VDD (2) et VEE (3) au 5 V ; RS (4) → RB0 (21) ; E (6) → RB1 (22) ; D4–D7 (11–14) → RB4–RB7 (25–28) ; D0–D3 libres.
- RC2/CCP1 (broche 13) → R4 (1 k) → base de Q1 (2N2219) et voie C de l'oscilloscope ; émetteur à la masse ; collecteur → moteur M → +24 V ; D1 1N4001 aux bornes de M. Ni quartz ni MCLR câblés sur le dessin.

1. Algorithme (p.232, « Algorithme 1 ») :

```
Déclaration des variables
Connexion de l’afficheur LCD
Fonction principale
Configuration des registres
Initialisation du convertisseur CAN
Initialisation de l’afficheur LCD
Initialisation du module PWM avec une fréquence 1000Hz

Boucle infinie
  Début boucle
    N ← résultat de la conversion
    Calcul de la valeur de la tension de référence (Vref)
    Calcul de la vitesse du moteur d’entrainement des essuie-glaces (n)
    Calcul de la valeur du rapport cyclique (k)
    Affichage de la valeur de Vref
    Affichage de la valeur de K
    Affichage de la valeur de la vitesse n
    Activer le module PWM
  Fin boucle
Fin programme.
```

2. Analyse de fonctionnement (p.232) :
2.1 Tableau « Canal du C.A.N | Sortie M.L.I » : …… | ……
2.2 « Le commutateur SW1 fournit à sa sortie la tension « Vref » comprise entre 0 et 5V. »
- a- « Le convertisseur C.A.N du microcontrôleur convertit cette tension en un nombre « N » sur 10 bits (N varie de 0 à 1023). Exprimer N en fonction de Vref. » ……
- b- « La vitesse de rotation (n) du moteur d’entraînement des essuie-glaces varie entre 0 et 3000tr/min. Exprimer n en fonction du résultat de la conversion N. » ……
- c- « La technique M.L.I. est utilisée pour faire varier la vitesse de rotation du moteur d’entraînement des essuie-glaces grâce à la variation du rapport cyclique k de 0 à 255. K étant le paramètre à faire passer dans la routine PWM1_set_duty (k). Exprimer K en fonction du résultat de conversion N. » ……

3. Programmation (p.232–233) : « compléter le programme ci-après afin de faire varier la vitesse des essuie- glaces. »

```c
// Déclaration des variables
unsigned int N,Vref,vitesse; unsigned char k;
char Vreftxt[2]; char vitessetxt[6]; char ktxt[4];
//Connexion de l’afficheur LCD
sbit LCD_RS at RB0_bit; sbit LCD_EN at RB1_bit;
sbit LCD_D4 at RB4_bit; sbit LCD_D5 at RB5_bit;
sbit LCD_D6 at RB6_bit; sbit LCD_D7 at RB7_bit;
sbit LCD_RS_Direction at TRISB0_bit;
sbit LCD_EN_Direction at TRISB1_bit;
sbit LCD_D4_Direction at TRISB4_bit;
sbit LCD_D5_Direction at TRISB5_bit;
sbit LCD_D6_Direction at TRISB6_bit;
sbit LCD_D7_Direction at TRISB7_bit;
// Fonction principale
void main() {
  ADCON1  = 0x…………..; //Configurer le PortA en mode analogique
  TRISC  = 0;
  …………………………..(1000);
  …………………………………….;
  lcd_init();
  lcd_cmd(_lcd_cursor_off);
  lcd_cmd(_lcd_clear);
  while(1) {
      // N ← résultat de la conversion
      N = …………………………………….;
      // Calcul
      …………………=N*5.0/1023.0;
      …………………=N*3000.0/1023.0;
      …………………=N*255.0/1023.0;
      //Affichage de la valeur de Vref
      wordTostr(Vref,Vreftxt); lcd_out(1,3,”Vref”);lcd_out(2,1,Vreftxt);
     //Affichage de la valeur de k
      byteTostr(k,ktxt);lcd_out(1,10,”…………”); lcd_out(2,8,……………);
      //Affichage de la valeur de la vitesse n
      wordTostr(vitesse,vitessetxt);lcd_out(1,16,”n”); lcd_out(2,12,Vitessetxt);
       // Activer le module PWM
      ……………_start();      PWM1_set_duty(………);
      }
}
```

4. « Compiler le programme et simuler son fonctionnement à l’aide d’un logiciel de simulation. » (p.233)

##### Bornes de scope observées (Séquence 1, p.206–233)

**INCLUS** : constituants du MCC (p.207) ; banc moteur–génératrice, rhéostat de charge (p.207–208) ; plaque signalétique (p.208) ; essai à vide, pertes constantes (p.208–209, 214, 222–223) ; mesure de R à chaud à l'ohmmètre (p.209, 214), « méthode directe » (p.222), essai à rotor bloqué (p.218) ; schéma équivalent (p.209, 215) ; bilan de puissances, Pem, couples Tem/Tp/Tu, rendement (p.209–210, 221) ; E' = K·n (p.214) ; caractéristiques n(I), Tu(I), Tem(I), Tu(n) (p.211–226) ; point de fonctionnement avec charge Tr(n) (p.221) ; hacheur série, roue libre, lissage, <v> = αU (p.226–229) ; variateur à ALI (générateur de signaux triangulaires + comparateur) et transistor (p.230–231) ; commande MLI par PIC 16F876A, CAN 10 bits, LCD (p.231–233).

**EXCLU** (constaté dans les activités) : moteurs à excitation série, shunt ou composée ; inversion du sens de rotation / pont en H ; réglage de vitesse par le flux (inducteur) ou par rhéostat de démarrage, aucun calcul du courant de démarrage ; fonctionnement en génératrice non étudié (la machine 2 sert de charge) ; hacheur parallèle ou réversible ; ondulation du courant non calculée ; choix/dimensionnement du transistor et de la diode non traités.

**Incertitudes / remarques** : contenu des QR codes non lu ; figures 8–10, 13–15, 17–18, 21–23, 26 sont des grilles vierges sans échelle ; figure 19 : droite Tr(n) sans graduation.

#### Résumé (cours officiel, p.234–235)

**p.234**

**① Constitution d’un moteur à courant continu**

> Le moteur à courant continu est un convertisseur d’énergie électrique en énergie mécanique. Il est constitué de deux parties principales :
> ➤ Une partie fixe appelée inducteur (ou stator). L’inducteur peut être à aimant permanent ou bobiné alimenté en courant continu. Il a pour rôle de créer un champ magnétique.
> ➤ Une partie mobile appelée induit (ou rotor). L’induit porte des conducteurs parcourus par un courant continu (alimentation du moteur).

**② Force contre électromotrice**

$E' = N.\phi.n$

> E’ : f.c.e.m s’exprime en Volt (V)
> N : nombre de conducteurs actifs de l’induit.
> n : fréquence (vitesse) de rotation s’exprime en (tr/s).
> Φ: flux magnétique crée [sic] sous un pôle par l'inducteur s’exprime en (Wb)

> N: Cte et φ = Cte , Soit Nφ = K = Cte , E' = K.n

**③ Schéma équivalent de l’induit** — figure : moteur M (courant I entrant, tension U) ≡ résistance R (tension R.I) en série avec la source E' ; U aux bornes de l'ensemble.

$U = E' + R.I$

> U : tension aux bornes de l’induit (V)
> E’ : f.c.e.m (V)
> R : résistance de l’induit (Ω)
> I : courant dans l’induit (A)

**④ Bilan de puissances** — schéma en flèche, deux cadres imbriqués : « Moteur à électroaimant » (tout le bilan) et « Moteur à aimant permanent » (partie à partir de PaI, sans l'inducteur).

| Grandeur (légende du schéma) | Expression imprimée |
| --- | --- |
| Puissance absorbée par l’induit | PaI = U.I |
| Puissance absorbée par le moteur | Pa = U.I + uex.iex |
| Puissance absorbée par l’inducteur | Pai = uex.iex |
| Pertes par effet Joule dans inducteur | Pji = rex.iex² ; Pji = uex.iex |
| Pertes par effet joule dans induit | PjI = R.I² |
| Puissance électromagnétique | Pem = U.I - R.I² ; Pem = E’.I ; Pem = Tem.Ω |
| Pertes collectives | pc = Tp.Ω ; pc = E’0.I0 |
| Puissance utile | Pu = Pem-pc ; Pu = Tu.Ω |

Rendement : $\eta = Pu / Pa$

> Pour déterminer les pertes collectives pc on réalise un **essai à vide**.

$pc = E'_0.I_0$ avec $E'_0 = U - R.I_0$

**p.235**

**⑤ Caractéristiques [imprimé « Caractérstiques » sic] d’un moteur à courant continu** (3 graphes, sans graduations)
- « Caractéristique de vitesse n = f(I) » : droite n(I) légèrement décroissante, partant du point (I0 « Courant à vide », n0 « Vitesse à vide »).
- « Caractéristique du couple Tu = f(I) » : deux droites croissantes parallèles. Tu(I) part de (I0, 0) ; Tem(I) au-dessus, prolongée en pointillés jusqu'à l'origine ; écart vertical constant = « Couple des pertes (Tp) » ; Tem(I0) = Tp.
- « Caractéristique mécanique Tu=f(n) » : droites décroissantes Tu(n) (coupe l'axe des n en n0, « Vitesse à vide ») et Tem(n) à sa droite ; écart = Tp ; Tem(n0) = Tp.

**⑥ Point de fonctionnement**

> Le point de fonctionnement se trouve sur l’intersection de la caractéristique mécanique du moteur et de la courbe qui caractérise le moment du couple résistant de la charge.

$Tu = Tr$

Figure : axes Tu(Nm), Tr(Nm) / n(tr/min) ; droite Tu(n) décroissante coupant l'axe en n0 ; courbe croissante Tr(n) « Couple résistant » issue de l'origine ; intersection P « Point de fonctionnement » d'abscisse n, d'ordonnée Tu=Tr.

**⑦ Hacheur série** — « Définition et symbole »

> Un hacheur série est un convertisseur statique « continu – continu ». Il permet d’obtenir une tension continue réglable à partir d’une tension continue fixe.

Symbole : source U (+/−) → bloc « Hacheur » barré d'une diagonale (« = » en entrée, « = » avec flèche de réglage en sortie) → tension v réglable → M.

**⑧ Schéma d’un hacheur série à transitor [sic]** — Figure : cadre « Hacheur » : « Circuit de commande » → base (i_B) d'un transistor NPN en série (collecteur côté source, u_H, i_H) ; diode D de roue libre en parallèle (cathode en haut, i_D) ; sortie v ; hors cadre : bobine L (courant i) en série avec M.

> ➤ D : diode de roue libre. Elle protège le transistor contre les surtensions provoquées par la bobine de l’induit.
> ➤ L : bobine de lissage. Elle permet de lisser le courant dans l’induit.
> ➤ Le circuit de commande permet de commander le transistor périodiquement.

**⑨ Caractéristiques et valeur moyenne de la tension** (QR « Evaluation TH6 »)

Rapport cyclique : $\alpha = t_f / T$. Tension Moyenne : $V_{moy} = \alpha.U$.

Chronogramme v(V) / t(ms) : v = U de 0 à αT (durée t_f, « Transistor saturé ») ; v = 0 de αT à T (« Transistor bloqué ») ; puis v = U (« Transistor saturé ») ; V_moy en trait pointillé horizontal sous U.

#### Grille d’auto-évaluation (p.236)

Échelle : 5 Excellent, 4 Très bien, 3 Passable, 2 Insuffisant, 1 Faible (tubes 98 %, 85 %, 50 %, 35 %, 15 %). Cases vides.

| Compétence | Critère (verbatim) |
| --- | --- |
| CD1.2 Déterminer les caractéristiques d’une machine ou d’un montage électrique. | J’ai réussi à m’approprier les connaissances relatives au moteur à courant continu. |
| CD2.2 Mettre en œuvre une machine ou un montage électrique et analyser les grandeurs électriques ou mécaniques mises en jeu. | J’ai réussi à analyser les caractéristiques d’un moteur à courant continu. |
| CD2.2 | J’ai réussi à choisir et mettre en œuvre une carte d’interface de commande d’un moteur à courant continu ; |
| CD2.2 | J’ai réussi à mettre en œuvre un variateur de vitesse d’un moteur à courant continu et analyser le fonctionnement |
| CD3.2 Décrire une machine électrique ou un montage électrique et en rendre compte. | J’ai réussi à concevoir une carte de commande d’un moteur à courant continu avec interface. |
| CD3.2 | J’ai réussi à développer un programme pour varier la vitesse d’un moteur à courant continu. |
| Compétences de vie et les éducations à… | J’ai respecté les règles de communication avec les membres du groupe et mon groupe classe. |
| idem | J’ai appris à prendre les décisions d’une manière efficace. |
| idem | J’ai exprimé mes idées d’une manière claire, courte et dans un langage adapté à mes différents interlocuteurs. |
| idem | J’ai appliqué correctement les consignes de sécurité. |

Aucune page « Je réalise mon projet » ni P.C.E. dans le thème 6 (on passe de l'activité 7 p.233 au résumé p.234), bien que le p.205 annonce le P.C.E.

#### Bibliographie et webographie (p.237)

**Bibliographie** : Manuel de cours, 4ème année de l’enseignement secondaire, CNP ; Manuel d’activités, idem ; Technologie des systèmes techniques, 7ème année technique Tome II, CNP ; Electronique 4ème, 5ème, 6ème et EM édition 1987, CNP ; Automatique tome 1 et 2, F.VASSEUR – J.AHETZ-ETCHEBER ; Précis d’électronique cours et exercices résolus, J.L.AZAM – Tome 2 ; Technologie et schémas d’électricité – niveau 2 travaux pratiques, HENRI NEY ; Electronique terminale F2, J.NIARD – Y.RENOUX – N.BASTIDE – R.MERAT ; Génie électrique, 4ème année sciences techniques, manuel d’activités, CNP ; idem, manuel de cours, CNP ; TST, 4ème année technique, manuel de cours, CNP ; TST, 4ème année technique, manuel d’activités, CNP.

**Webographie** :
- Le_moteur_asynchrone.html
- http://fabrice.sincere.pagesperso-orange.fr/#qcm.
- http://phys.free.fr/elec1.htm.
- http://fisik.free.fr/ressources/MoteurAsynchrone.pdf
- http://pv.meyne.free.fr/cours/numerique/Fonction_integree/fiche_333.htm
- https://sciencesappliquees.com/sti2d/sin/219-conversion-analogique-numerique-et-numerique-analogique
- https://www.technologuepro.com/cours-automate-programmable-industriel/Cours-Grafcet-notions-avancees.htm
- https://www.siloged.fr/cours/html/ssi_grafcet/index.html
- http://www.lab.cnrs.fr/cours_automatique/grafcet/sommaire.htm
- https://c.21-bal.com/category/Cours/
- https://c.21-bal.com/doc/51/index.html
- http://electronique.aop.free.fr/liste_aop.html
- https://design-and-enhanced-audio-systems.eu/index.html

#### Liens des ressources numériques (p.238–240)

Colonnes : N° | Description du fichier | Nom du fichier | Lien. Chaque lien a la forme `https://tech4elec.education.tn/ThemeX/doc/<fichier>` (PDF) ou `.../ThemeX/videos/<fichier>` (mp4), X = thème du fichier.

| N° | Description | Fichier (`.pdf` sauf mention) |
| --- | --- | --- |
| 1 | Evaluation Th1 seq1 | qr1_p11 |
| 2 | Evaluation Th1 seq2 | qr2_p11 |
| 3 | Evaluation Th1 seq3 | qr3_p11 |
| 4 | Projet 01 Th1 | qr5_p11 |
| 5 | Cours Th1 | qr6_p11 |
| 6 | Video1 Th1 seq1 | qr8_p12.mp4 |
| 7 | Aide à l'activité 2 seq1 | qr9_p14 |
| 8 | Annexe MikroC | qr10_p14 |
| 9 | Aide à l'activité 3 seq1 | qr11_p17 |
| 10 | Aide à l'activité 4 seq1 | qr12_p18 |
| 11 | Aide à l'activité 5 seq1 | qr13_p19 |
| 12 | Aide à l'activité 2 seq2 | qr16_p25 |
| 13 | Aide à l'activité 3 seq2 | qr17_p28 |
| 14 | Aide à l'activité 4 seq2 | qr18_p29 |
| 15 | Aide à l'activité 2 seq3 | qr21_p35 |
| 16 | Aide à l'activité 3 seq3 | qr22_p36 |
| 17 | Aide à l'activité 4 seq3 | qr23_p40 |
| 18 | Evaluation Th1 seq3 | qr24_p43 |
| 19 | Phase d'intégration | qr25_p44 |
| 20 | Video1 Th1 seq3 | qr26_p44.mp4 |
| 21 | Savoir plus | qr27_p45 |
| 22 | Evaluation Th2 | qr28_p49 |
| 23 | Projet01 Th2 | qr29_p49 |
| 24 | Projet02 Th2 | qr30_p49 |
| 25 | Projet03 Th2 | qr31_p49 |
| 26 | Projet04 Th2 | qr32_p49 |
| 27 | Datasheet des circuits intégrés | qr33_p49 |
| 28 | Video1 Th2 | qr34_p50.mp4 |
| 29 | Aide à l'activité 1 Th2 | qr35_p50 |
| 30 | Aide à l'activité 2 Th2 | qr36_p53 |
| 31 | Aide à l'activité 3 Th2 | qr37_p58 |
| 32 | Aide à l'activité 4 Th2 | qr38_p61 |
| 33 | Video2 Th2 | qr39_p65.mp4 |
| 34 | Aide à l'activité 6 Th2 | qr40_p67 |
| 35 | Aide à l'activité 7 Th2 | qr41_p68 |
| 36 | Aide à l'activité 8 Th2 | qr42_p70 |
| 37 | Evaluation Th2 | qr43_p77 |
| 38 | Evaluation Th3 seq1 | qr48_p81 |
| 39 | Evaluation Th3 seq2 | qr49_p81 |
| 40 | Projet1 Th3 | qr50_p81 |
| 41 | Cours Th3 | qr51_p81 |
| 42 | Video1 Th3 seq1 | qr53_p82.mp4 |
| 43 | Aide à l'activité 2 Th3 | qr54_p85 |
| 44 | Aide à l'activité 3 Th3 | qr55_p88 |
| 45 | Aide à l'activité 4 Th3 | qr56_p90 |
| 46 | Aide à l'activité 5 Th3 | qr57_p91 |
| 47 | Aide à l'activité 6 Th3 | qr58_p92 |
| 48 | Aide à l'activité 7 Th3 | qr59_p94 |
| 49 | Aide à l'activité 8 Th3 | qr60_p95 |
| 50 | Capteur a effet Hall | qr61_p95 |
| 51 | Aide à l'activité 9 Th3 | qr62_p96 |
| 52 | Aide à l'activité 10 Th3 | qr63_p98 |
| 53 | Aide à l'activité 11 Th3 | qr64_p100 |
| 54 | Video1 Th3 seq2 | qr67_p104.mp4 |
| 55 | Aide à l'activité 1 Th3 seq2 | qr68_p104 |
| 56 | Guide EDUGRAF | qr69_p106 |
| 57 | Aide à l'activité 2 Th3 seq2 | qr70_p110 |
| 58 | Video2 Th3 seq2 | qr71_p110.mp4 |
| 59 | Guide EDUGRAF | qr72_p112 |
| 60 | Aide à l'activité 3 Th3 seq2 | qr73_p116 |
| 61 | Projet fabrication d'une enceinte | qr75_p125.mp4 |
| 62 | Evaluation Th4 | qr76_p125 |
| 63 | Cours Th4 | qr77_p125 |
| 64 | Video1 Th4 | qr78_p126.mp4 |
| 65 | Savoir plus Batterie Li-ion | qr79_p127 |
| 66 | Aide à l'activité 2 Th4 | qr80_p129 |
| 67 | Aide à l'activité 13 Th4 | qr81_p150 |
| 68 | Projet Th4 | qr83_p156.mp4 |
| 69 | Evaluation Th5 seq1 | qr84_p159 |
| 70 | Evaluation Th5 seq2 | qr85_p159 |
| 71 | Cours Th5 | qr86_p159 |
| 72 | video1 Th5 seq1 | qr88_p160.mp4 |
| 73 | video2 Th5 seq1 | qr89_p160.mp4 |
| 74 | Aide à l’activité 1 Th5 seq2 | qr92_p168 |
| 75 | Savoir plus voiture TESLA | qr93_p168 |
| 76 | video1 Th5 seq2 voiture TESLA | qr94_p168.mp4 |
| 77 | video2 Th5 seq2 | qr95_p169.mp4 |
| 78 | Animation Champ tournant | qr96_p170.mp4 |
| 79 | Aide à l'activité 2 Th5 seq2 | qr97_p171 |
| 80 | Bilan de puissance Th5 | qr98_p173 |
| 81 | Frein à poudre | qr99_p175 |
| 82 | Vidéo Th5 seq2 | qr102_p186.mp4 |
| 83 | Aide à l'activité 7 | qr103_p187 |
| 84 | Animation un seul sens de marche | qr127_p188.mp4 |
| 85 | Synoptique de dépannage | qr104_p189 |
| 86 | Détermination de P Q S | qr105_p190 |
| 87 | Animation démarrage 2 sens | qr106_p191.mp4 |
| 88 | Vidéo 4 Th5 seq2 | qr107_p192.mp4 |
| 89 | Aide à l'activité 8 Th5 seq2 | qr108_p194 |
| 90 | Animation démarrage YD | qr109_p195.mp4 |
| 91 | Catalogue moteurs | qr110_p196 |
| 92 | Catalogue Relais | qr111_p196 |
| 93 | Catalogue Fusibles | qr112_p197 |
| 94 | Catalogue Sectionneurs | qr113_p197 |
| 95 | Catalogue Contacteurs | qr114_p197 |
| 96 | Evaluation Th6 | qr116_p205 |
| 97 | Cours Th6 | qr117_p205 |
| 98 | Video1 Th6 | qr118_p206.mp4 |
| 99 | Aide à l’activité 2 Th6 | qr119_p207 |
| 100 | Aide bilan de puissances Th6 | qr120_p208 |
| 101 | Aide à l'activité 3 Th6 | qr121_p213 |
| 102 | Aide à l'activité 5 Th6 | qr123_p222 |
| 103 | Aide à l'activité 6 Th6 | qr124_p226 |
| 104 | Aide à l'activité 7 Th6 | qr125_p231 |
| 105 | Aide à l'activité 6 Th5 seq2 | qr127_p186 |

#### 4e de couverture

Absente des fichiers : le troisième PDF (228461P03, 70 pages) se termine à la page imprimée 240 (fin du tableau des liens).

##### Bornes de scope observées (résumé, p.234–235)

**INCLUS** : constitution ; E' = N·φ·n = K·n (n en tr/s) ; U = E' + R·I ; bilan de puissances complet (aimant permanent et électroaimant) ; pertes collectives et essai à vide ; rendement ; caractéristiques n(I), Tu(I)/Tem(I), Tu(n)/Tem(n) ; point de fonctionnement ; hacheur série (définition, symbole, diode de roue libre, bobine de lissage, α = tf/T, Vmoy = α·U).

**EXCLU** (du résumé) : définition de Ω et relation Ω = 2πn non écrite ; expression de Tem en fonction de K et I (ex. Tem = K·I/2π) non donnée ; ALI, comparateur, MLI du PIC (traités en activité 7 mais absents du résumé) ; excitation série/shunt, inversion du sens, freinage, démarrage.

#### Erreurs manifestes et incertitudes

1. `[erreur source]` p.229 : « 0 ≤ t < T » au lieu de 0 ≤ t < αT.
2. p.220 : « Tu=(I) » au lieu de Tu=f(I).
3. `[erreur source]` p.233 (programme) : `Vref` est déclarée `unsigned int`, donc `N*5.0/1023.0` est tronqué à l'entier (3,75 V s'affiche 3) ; `char Vreftxt[2]` trop court pour wordToStr, qui écrit 5 caractères + terminateur (débordement) ; `Vitessetxt` (majuscule) alors que la variable est `vitessetxt` ; `lcd_cmd(_lcd_cursor_off)` recopié en minuscules. Ni la casse ni le comportement n'ont été vérifiés par compilation.
4. p.232–233 : l'algorithme écrit tantôt k tantôt K.
5. p.234–235 : « crée » (créé), « Caractérstiques », « transitor ». p.234 : « Pji = uex.iex » (les pertes Joule de l'inducteur égalent la puissance qu'il absorbe).
6. p.222–223 : « au couleur rougeâtre » [sic].
7. p.230 : sur la figure 30, les libellés d'alimentation d'ALI2 et ALI3 sont −VCC en broche 4 et +VCC en broche 7 (conforme) ; position dessinée du curseur SW1 (vers 2) non significative.
8. p.226 : H est dessiné avec un symbole de type thyristor, alors que p.227/235 en font un transistor.
9. p.206 : histoire du démarreur (Leland, « 1910 ») recopiée telle quelle, non vérifiée.
10. p.240 : deux numéros de fichier « qr127 » (lignes 84 et 105).
11. p.207 : la plaque porte « Puissance : 48W », soit exactement 24 V × 2 A : c'est la puissance absorbée, à ne pas prendre pour la puissance utile Pu.
12. p.227 : « l’intensité du courant i aux bornes de la charge » [sic : un courant traverse la charge].

## 3. Notes pédagogiques / méthode

### 3.1 La démarche que le manuel impose (p.6, p.8–9)

Le manuel ne propose pas un cours suivi d'exercices : **il est entièrement bâti en activités**, et
c'est la contrainte la plus structurante pour tout contenu tiré de cette fiche.

> Le manuel d'activités traite les thèmes du curriculum officiel en proposant des situations
> déclenchantes et significatives à partir d'un système réel et/ou de son dossier technique, d'un
> sous-système, d'une expérimentation, d'une simulation matérielle, d'une séquence
> audiovisuelle... On amène ainsi l'apprenant à suivre une démarche active adoptée par le
> curriculum afin de structurer ses connaissances et développer ses compétences de vie. (p.6)

> Ce manuel s'appuie sur l'étude des systèmes, sous-systèmes ou objets et sur l'analyse de leurs
> solutions technologiques par des activités. (p.9)

Le cycle d'apprentissage affiché p.9 articule quatre gestes — **Observation, Questionnement,
Expérimentation, Argumentation** — autour d'un « Système ou sous-système » placé au centre. Il se
lit en deux colonnes complémentaires :

| Manuel numérique (colonne « Lien ») | Manuel d'activités (colonne « Labo ») |
| ----------------------------------- | -------------------------------------- |
| Éléments de cours                   | Activités pratiques                    |
| Simulations                         | Manipulation                           |
| Corrections                         | Problème technologique                 |
| Directives et recommandations       | Étude de cas et synthèse               |

⚠️ **Conséquence directe pour la génération** : les **éléments de cours et les corrigés des
activités ne sont PAS dans le manuel papier** — ils vivent dans le manuel numérique, hébergé
ailleurs et accessible par liens « Url » et codes « QR » (p.7, p.8). Le manuel imprimé ne donne
donc, pour la quasi-totalité des activités, **que les énoncés, les documents et les zones de
réponse laissées vides** ; les seuls textes de cours qu'il porte sont les **Synthèses** de fin de
thème et les encadrés insérés dans les activités. Les réponses aux questions transcrites au §2
sont, sauf mention explicite, **absentes de la source** : elles se calculent, elles ne se
recopient pas — et une génération qui prétendrait les citer inventerait.

### 3.2 Ce que le manuel dit de lui-même (p.6–7)

> Le manuel scolaire est conçu de façon à respecter la progression des apprentissages et les
> thèmes du curriculum de technologie en quatrième année sciences techniques de génie mécanique.
> (p.6)

> Le manuel numérique complémente et enrichit son homologue imprimé. […] On y trouve les éléments
> de cours, les corrigés des activités, des animations adaptées, des capsules pédagogiques, des
> modélisations 2D et 3D, des maquettes numériques, des simulations, des programmes textuels et
> graphiques et tous autres fichiers jugés importants d'être utilisés par l'apprenant ou
> l'enseignant. (p.7)

> Ce manuel favorise l'activité pratique, la manipulation et l'étude de cas autour de problèmes
> technologiques. Il propose aussi des ressources hébergées dans un espace numérique, accessible
> en ligne et en téléchargement par des liens « Url » et des codes « QR ». (p.8)

### 3.3 Conventions de notation observées dans tout le manuel

- **Symbole de diamètre** : le manuel n'en imprime qu'un ; cette fiche le rend partout par **`Ø` (U+00D8)**. Les variantes `⌀` (U+2300) et surtout `∅` (U+2205 — le signe mathématique « ensemble vide ») ont été normalisées : elles venaient des lecteurs, pas de la source, et `∅` casse toute recherche en aval.
- **Espaces doubles de la source** : conservés là où le §6.2 les signale, normalisés ailleurs. La règle n'a pas été appliquée uniformément par les dix lecteurs — s'y fier pour un comptage de caractères serait imprudent.

- **Repères de nomenclature entre parenthèses** : une pièce est toujours désignée par son nom
  suivi de son repère — « Sabot (4) », « Levier de commande (12) », « Tige filetée (16) ».
- **Indices de couple cinématique** : une vitesse, une trajectoire ou une rotation relative porte
  en indice le couple des deux pièces concernées — `V(D17/18)` (vitesse du point D de la pièce 17
  par rapport à la pièce 18), `TD(17/18)`, `ω(12/18)`, `α(DED')`.
- **Échelles de tracé** données sous la forme `1 mm → 0,01 m/s`.
- **Chiffres occidentaux 0-9**, **virgule décimale** française, unités SI telles qu'imprimées
  (mm, N, N·m, tr/min, m/s, MPa).
- **Bandeau de compétences** en haut à gauche de chaque page d'activité (`CD 1.3`, `CD 2.3`…) et
  bandeau de thème centré, en couleur propre à chaque thème.

## 4. Chapitrage retenu (→ alimente `manifest/bac-techniques.json`)

L'unité de chapitre est l'**activité** du manuel, non le thème. Les six thèmes font 29 à 87
pages : un chapitre par thème donnerait une section de fiche que la génération devrait charger
en entier pour écrire un seul chapitre, ce que la charte tokens interdit (T-5 — l'unité de
travail est le chapitre, nourri par SA section). L'activité, elle, est l'unité réelle du
manuel : elle a son système support, son dossier technique et son travail demandé. La synthèse
de fin de thème est rattachée au dernier chapitre de son thème.

| #   | slug | notion | manuel élève (code · pages) |
| --- | ---- | ------ | --------------------------- |
| 1 | `01-analyse-fonctionnelle-micro-fraiseuse` | Analyse fonctionnelle interne d'un produit — Activité 1 : micro-fraiseuse. Chaînes fonctionnelles (chaîne d'énergie / chaîne d'information), diagramme F.A.S.T., fonctions techniques et solutions constructives | `228462` · p.12–18 |
| 2 | `02-analyse-fonctionnelle-imprimante-3d` | Analyse fonctionnelle interne d'un produit — Activité 2 : imprimante 3D. Chaînes fonctionnelles, F.A.S.T. et dossier technique | `228462` · p.19–30 |
| 3 | `03-analyse-fonctionnelle-micro-tour` | Analyse fonctionnelle interne d'un produit — Activité 3 : micro tour, puis synthèse du thème | `228462` · p.31–40 |
| 4 | `04-communication-technique-perceuse-sensitive` | Communication technique — Activité 1 : perceuse sensitive. Lecture d'un dessin d'ensemble, graphe de montage et de démontage, cotation fonctionnelle, dessin de définition | `228462` · p.41–50 |
| 5 | `05-communication-technique-poupee-mobile` | Communication technique — Activité 2 : poupée mobile. Lecture d'un dessin d'ensemble, graphe de montage et de démontage, cotation fonctionnelle, dessin de définition | `228462` · p.51–59 |
| 6 | `06-communication-technique-pince-de-soudage` | Communication technique — Activité 3 : pince de soudage par point. Lecture d'un dessin d'ensemble et cotation fonctionnelle | `228462` · p.60–74 |
| 7 | `07-communication-technique-machine-essai-traction` | Communication technique — Activité 4 : machine d'essai de traction, puis synthèse du thème | `228462` · p.75–86 |
| 8 | `08-assemblages-tete-universelle-fraiseuse` | Typologie des assemblages — ouverture du thème (p.87 : séquence, composantes des compétences, carte du manuel) puis Activité 1 : tête universelle de la fraiseuse. Liaisons mécaniques, assemblages, guidage en rotation | `228462` · p.87–103 |
| 9 | `09-assemblages-extrudeuse-pate-a-savon` | Typologie des assemblages — Activité 2 : extrudeuse de pâte à savon. Liaisons mécaniques, assemblages, guidage en rotation | `228462` · p.104–112 |
| 10 | `10-assemblages-chariot-elevateur` | Typologie des assemblages — Activité 3 : chariot élévateur à 3 roues, puis synthèse du thème | `228462` · p.113–128 |
| 11 | `11-transmission-embrayage-a-disque` | Transmission de puissance — Activité 1 : maquette d'embrayage à disque. Étude d'embrayage | `228462` · p.129–135 |
| 12 | `12-transmission-tour-parallele` | Transmission de puissance — Activité 2 : tour parallèle. Transmission de mouvement, embrayage, freinage, boîte de vitesses, transformation de mouvement | `228462` · p.136–154 |
| 13 | `13-transmission-boite-de-vitesses-engrenages-frein` | Transmission de puissance — Activité 3 : maquette de boîte de vitesses. Engrenages et frein | `228462` · p.155–162 |
| 14 | `14-transmission-fraiseuse-universelle` | Transmission de puissance — Activité 4 : fraiseuse universelle. Étude de frein, boîte de vitesses, transformation de mouvement vis-écrou | `228462` · p.163–180 |
| 15 | `15-transmission-moteur-a-explosion` | Transmission de puissance — Activité 5 : maquette moteur à explosion. Machine thermique, embrayage, boîte de vitesses, synchroniseur | `228462` · p.181–200 |
| 16 | `16-transmission-palan-electrique` | Transmission de puissance — Activité 6 : palan électrique à chaîne. Frein et limiteur de couple, train épicycloïdal, puis synthèse du thème | `228462` · p.201–215 |
| 17 | `17-torsion-banc-d-essai` | Comportement du solide déformable — ouverture du thème (p.216 : séquence, composantes CD 1.7 / CD 2.1, carte du manuel) puis Activité 1 : banc d'essai de torsion | `228462` · p.216–221 |
| 18 | `18-flexion-banc-d-essai` | Comportement du solide déformable — Activité 2 : banc d'essai de flexion | `228462` · p.222–226 |
| 19 | `19-sollicitations-composees-micro-tour` | Comportement du solide déformable — Activité 3 : micro tour, sollicitations composées | `228462` · p.227–232 |
| 20 | `20-sollicitations-composees-touret-a-meuler` | Comportement du solide déformable — Activité 4 : touret à meuler, sollicitations composées | `228462` · p.233–238 |
| 21 | `21-machine-de-torsion-de-limes-dentaires` | Comportement du solide déformable — Activité 5 : machine de torsion de limes dentaires | `228462` · p.239–244 |
| 22 | `22-grue-d-atelier` | Comportement du solide déformable — Activité 6 : grue d'atelier, puis synthèse du thème | `228462` · p.245–251 |
| 23 | `23-plasturgie-bateau-a-pedales` | Obtention des pièces — ouverture de l'AXE 3 et du thème (p.252 : séquence, composantes CD 3.9 / CD 2.6 / CD 2.8 / CD 2.7, carte du manuel) puis Activité : bateau à pédales, plasturgie | `228462` · p.252–256 |
| 24 | `24-projet-maquette-train-epicycloidal` | Obtention des pièces — Projet 1 : maquette de train épicycloïdal (dossier de réalisation guidée) | `228462` · p.257–280 |
| 25 | `25-projet-maquette-mecanisme-a-came` | Obtention des pièces — Projet 2 : maquette de mécanisme à came (dossier volontairement bref : modèle 3D, vue éclatée, dessin d'ensemble et nomenclature), puis les DEUX synthèses de fin de manuel — obtention des pièces (p.285-286) et plasturgie (p.287-288) | `228462` · p.281–288 |

> Les plages ci-dessus alimentent `chapter.manuel = { code, pages }` du manifeste. Le code
> `228462` désigne l'œuvre entière (2 tomes) : la pagination du manuel étant continue,
> une page imprimée y est non ambiguë sans préciser le tome.

## 5. Sources croisées

- **Guide enseignant** : **aucun**. Le catalogue CNP (`suivi/corpus-cnp.json`, 346 documents) ne
  porte, pour la matière 28 en 4ème année secondaire, que des manuels d'activités de rôle
  `eleve` : `228461` (génie électrique, 3 tomes) et `228462` (génie mécanique, 2 tomes). Aucun
  document de rôle `enseignant`. La règle de combinaison du README s'applique donc dans sa
  branche « une seule source disponible ⇒ elle fait référence ».
- **Manuel élève** : `228462` — « TECHNOLOGIE — Génie mécanique — Manuel d'activités — 4ème année
  Sciences Techniques » (CNP), 2 tomes, 288 pages, **source de scope ET de contenu** de cette
  fiche. Le chapitrage du §4 et ses plages de pages en sont tirés.
- **Manuel élève, seconde spécialité** : `228461` — « Génie électrique - Manuel d'activités », 3 tomes, 240 pages, source de scope
  et de contenu du § 2 bis et des chapitres 26 à 41.
- **Taybah** : aucun fichier école pour ce niveau/cette matière.
- **Divergences signalées** : sans objet — il n'y a qu'une source, donc aucune divergence
  guide ↔ manuel possible. Les incohérences **internes** au manuel, elles, sont consignées au §6.

## 6. Incertitudes / à revérifier

### 6.1 Ce que la source ne donne pas (et qu'il ne faut donc pas générer)

- **Les composantes numérotées des compétences disciplinaires.** Les bandeaux affichent `CD 1.3`,
  `CD 1.9`, `CD 2.3`… mais le manuel n'imprime **nulle part** le libellé de ces composantes. Ils
  sont transcrits tels quels ; les développer serait une invention. Un guide enseignant les
  porterait — il n'existe pas au corpus.
- **Les corrigés.** Ils sont dans le manuel numérique, pas dans le manuel imprimé (§3.1). Aucune
  réponse d'activité ne figure donc dans cette fiche, sauf là où le manuel imprime lui-même un
  résultat dans son énoncé ou dans une synthèse.
- **La progression trimestrielle.** Le manuel donne un ordre de thèmes, pas un calendrier. Aucun
  découpage par trimestre n'est transcrit, parce qu'aucun n'est imprimé.
- **Le curriculum officiel lui-même.** Le manuel s'y réfère (« le nouveau programme d'étude de
  technologie actuel », p.6) sans le reproduire. Le scope de cette fiche est donc celui du
  manuel, qui en est l'application, et non celui du texte curriculaire.

### 6.3 Contrôle indépendant (R-7) — deux passes, et ce que la seconde a appris de la première

Des contrôleurs à contexte vierge, n'ayant écrit aucune ligne de ce qu'ils relisaient, ont
confronté cette fiche **aux pages du manuel** — page ouverte d'abord, fiche lue ensuite.

**Première passe, par sondage.** 105 pages sur 288 (36 %), les six synthèses vérifiées mot à mot,
toutes les formules, les bornes de chaque chapitre. La moitié p.145–288 passe la barre (0 erreur
substantielle) ; la moitié p.1–144 la rate (3 substantielles, dont une invention). Le protocole
commande alors la re-lecture **intégrale** de la moitié fautive.

**Seconde passe, intégrale sur p.1–144.** Cinq contrôleurs, **133 pages ouvertes une par une**,
planches redressées et fils de rappel suivis jusqu'à leur point.

| Plage | Substantielles | De forme |
| ----- | -------------- | -------- |
| p.12–40 | 7 | 8 |
| p.41–64 | 4 | 12 |
| p.65–86 | 4 | 5 |
| p.87–112 | 3 | 9 |
| p.113–144 | 3 | 7 |

**Les 21 substantielles ont été corrigées**, ainsi que les 18 de la première passe.

**Ce que ces deux passes établissent, et qui vaut au-delà de cette fiche.** Le sondage avait
trouvé 3 défauts sur p.1–144 ; la relecture intégrale en a trouvé 21 — **sept fois plus**. Et ces
21 sont d'un seul genre : *un détail inventé là où le manuel imprime du vide*. Sept emplacements
en pointillés annoncés là où la page en porte cinq, quatre vis là où il y en a trois, un « effort
presseur » prêté à une simple flèche d'observation, une pièce « à ajouter » qui est déjà dessinée,
un actigramme A-0 attribué à sept pages qui n'en portent aucun. Le texte, lui, est excellent : les
verbatims, les 500 lignes de nomenclature, les arbres F.A.S.T. et les données chiffrées ont été
recoupés sans écart. **Ce qui casse, c'est la lecture des planches** — les repères sont bien lus,
mais regroupés par proximité sur une page tournée plutôt que suivis jusqu'à la vue qui les porte.

**Troisième passe, intégrale sur p.145–288 — ENTAMÉE, NON TERMINÉE.** La moitié que le sondage
avait déclarée propre a été rouverte page par page. Elle ne l'était pas.

| Plage | Pages ouvertes | Substantielles | Verdict |
| ----- | -------------- | -------------- | ------- |
| p.145–173 | 29 / 29 | **5** | SOUS LA BARRE |
| p.174–202 | 29 / 29 | 1 | au-dessus |
| p.203–231 | 13 / 29 | 1 | **interrompu** (limite de session) |
| p.232–259 | 7 / 28 | 0 à ce stade | **interrompu** (limite de session) |
| p.260–288 | 0 / 29 | — | **jamais ouvert** |

**78 pages sur 144 (54 %)**, et **7 substantielles corrigées**. Le sondage en annonçait **zéro**
sur cette moitié.

Le défaut le plus coûteux est du genre exact que la seconde passe avait isolé — *la lecture des
planches*, pas le texte. Sur le schéma cinématique p.173, la roue **Z₁₈** était rattachée à
l'arbre (15) au lieu de l'arbre (21). Deux preuves indépendantes le tranchent : la géométrie (les
roues du baladeur sont centrées sur la ligne de l'arbre 21) et l'arithmétique des entraxes
(Z₁₈+Z₃₃ = Z₁₉+Z₃₁ = 90, quand l'arbre 15 imposerait 68). Or les questions 4.a à 4.d de la p.174
demandent précisément les couples de roues en prise : **la fiche fabriquait un corrigé faux**, et
c'est le chapitre 14 (p.163–180) qui en aurait hérité. Les six autres : deux joncs comptés un
(p.199), cinq lignes d'arbres comptées quatre (p.149), 14 roues comptées 12 (bornes de scope), une
« épure cotée » sans cote (p.145), une « vue éclatée » qui est une vue assemblée (p.155), un
symbole d'embrayage à traits horizontaux là où la page en imprime des verticaux (p.212).

⚠️ **Ce qui reste dû, précisément.** **66 pages n'ont jamais été ouvertes par un contrôleur** :
**p.216–231**, **p.239–259** et **p.260–288**. Aux taux constatés, elles portent vraisemblablement
d'autres défauts du même genre. Tant qu'elles ne sont pas relues, le registre porte `complete` et
non `validee-r7`.

**La règle qu'il faut en tirer, et qui vaut au-delà de cette fiche** : un « au-dessus de la barre »
obtenu par sondage ne dit pas qu'une plage est saine — il dit qu'on ne l'a pas regardée. Sur les
deux moitiés de ce manuel, le sondage a rendu 3 et 0 substantielles ; l'intégrale a rendu 21 et 7.
**Il en détecte de l'ordre d'un septième.** Une génération lancée sur une plage seulement sondée
hérite donc des six septièmes restants.

### 6.2 Zones incertaines relevées à la transcription

**p.12–40**

- p.12 : le bandeau « THÈME » imprime **TYPOLOGIE DES ASSEMBLAGES**, alors que le bandeau
  « SÉQUENCE » de la même page, l'en-tête courant des p.13–40 et le sommaire p.4 donnent
  « Analyse fonctionnelle interne d'un produit ». Erreur de gabarit de la source (le thème affiché
  est celui de l'AXE 2, p.87-128) — transcrit tel quel, noté `[sic]`.
- p.14 : « Noix du chariot **longitidunal** » (rep. 12) — coquille pour « longitudinal », noté `[sic]`.
- p.14 : rep. 14 « Vis sans tête à six pans creux à téton long **ISO 4728**-M4×16 » — la norme
  usuelle pour une vis sans tête à téton long est ISO 4028 ; transcrit tel qu'imprimé, sans
  correction.
- p.17 vs p.18 : **FT4 porte deux libellés différents** — « Assurer les déplacements relatifs de
  l'outil et de la pièce. » (p.17) puis « Animer la pièce d'un mouvement de translation suivant
  (oy). » (p.18), alors que la p.18 annonce compléter « le diagramme F.A.S.T relatif à la fonction
  technique FT4 ». Contradiction interne de la source, transcrite telle quelle.
- p.16 / p.26 / p.35 : le même encadré « Situation déclenchante » est décliné avec **trois
  formulations différentes** de la même phrase — « satisfaire **aux fonctions** de service » (p.16),
  « satisfaire **une fonction** de service » (p.26), « satisfaire **chaque fonction** de service »
  (p.35). Les trois sont transcrites verbatim, aucune n'est harmonisée.
- p.20 : « **Catre** Micro-SD » — coquille pour « Carte », noté `[sic]`.
- p.24 : rep. 24, la référence moteur est imprimée coupée par un retour à la ligne
  (« SL42S- / TH34-1504A ») ; restituée « SL42STH34-1504A », identique aux rep. 12 et 17.
- p.25 : rep. 37 « Insert  M3x4 » comporte une **double espace** après « Insert » dans la source ;
  de même p.34 rep. 46 « Écrou à encoches  KM-M10 ». Conservées telles quelles.
- p.27 : « **Ficher** G-CODE : » — coquille pour « Fichier », transcrite telle quelle.
- p.39 : la définition de **Transmettre** s'achève sur « … engrenages, courroies, » — énumération
  **inachevée** dans le manuel (virgule finale, pas de point) ; rien n'est repris en p.40.
- p.15, p.21, p.22, p.23, p.33 : les planches de dessin d'ensemble ne portent **aucune cote
  chiffrée** ; seules les échelles sont indiquées. Les listes de repères données ci-dessus sont
  celles lisibles sur les lignes de rappel ; les planches p.21 et p.22 sont denses et un repère
  isolé pourrait avoir échappé au relevé, mais aucun n'a été lu de façon douteuse — aucun `[?]`
  n'a été posé.
- p.18 : la structure de l'arbre F.A.S.T rattache **FT421 à FT427 à la branche FT42** (lecture des
  traits de liaison). Le rendu graphique du manuel place ces sept blocs sur une seule verticale
  partant sous FT41 ; la lecture retenue est celle des connecteurs, pas celle de l'alignement.
- p.26 : sur la capture du pavé de déplacement, **deux des quatre boutons de pas sont masqués par
  la main** du doigt qui touche l'écran — seuls « 0.01mm » et « 10mm » sont lisibles ; les deux
  valeurs intermédiaires sont notées `[?]`, elles ne sont **pas** déduites. Les températures
  « 23/200 » et « 200/200 » (3e ligne de la page) sont, elles, nettes. Les libellés de menu
  partiellement recouverts dans la première capture (« Manual », « Preheat », « Z offset »,
  « Back ») ont été relevés sur la seconde capture de la même page, où ils sont dégagés.

**p.41–64**

- p.42 à p.64 : le bandeau de toutes les pages porte « DÉFINITION DES **ELEMENTS** D'UN PRODUIT »,
  sans accent sur « ELEMENTS » alors que « DÉFINITION » est accentué — transcrit tel quel, noté `[sic]`.
- p.42 : légende de la photo « **Etau** », sans accent (la mise en situation écrit « étau ») — `[sic]`.
- p.43 : annotation de la perspective « **Foureau (4) (crémaillère)** » — la nomenclature p.44 et
  tout le reste du manuel écrivent « Fourreau » — `[sic]`.
- p.47 et p.48 : le repère **23'** apparaît sur le filogramme et son tableau d'outillages
  (p.47, « Déposer le contre écrou (23') ») puis en tête de la figure de la p.48, alors que la
  nomenclature p.44 ne liste qu'un repère **23** (« Écrou hexagonal », Nbr. 2) et que le dessin
  d'ensemble p.43 ne porte, lui, que **23**. Le manuel désigne ainsi le second des deux écrous
  (contre-écrou) sans lui donner de ligne propre — signalé, non corrigé.
- p.48 et p.56 : les deux encadrés « Situation problème » écrivent « la détermination des **côtes**
  d'une pièce » au lieu de « cotes » ; p.56 écrit en outre « leurs chaînes de **côtes** » —
  transcrits tels quels, notés `[sic]`. Le corps des questions, lui, écrit bien « cotes ».
- p.48 : la même phrase encadrée est écrite « chai**n**es de cotes » (sans accent circonflexe) p.48
  et « cha**î**nes de côtes » p.56 — deux graphies pour la même formule, transcrites telles quelles.
- p.48 q.4 et p.57 q.5 : le manuel écrit « la chai**n**e de cotes » / « les chai**n**es de cotes »
  sans accent, alors que les questions 2 et 7 des mêmes pages écrivent « chaîne(s) » — transcrit tel quel.
- p.49 : le repère **8'** désigne le second roulement de la paire repérée **8** (Nbr. 2) à la
  nomenclature ; il n'a pas de ligne propre au tableau — signalé, non corrigé.
- p.49 : l'étiquette de la condition inférieure du schéma est partiellement recouverte par le
  filigrane ; elle se lit **JC** (cohérente avec la question 6 « La condition J<sub>C</sub> ») —
  aucun indice qu'un indice supplémentaire soit imprimé.
- p.53 : l'étape 9 de la préparation laisse le diamètre du foret en pointillés
  (« un foret de diamètre … mm ») — c'est le manuel qui ne le fixe pas, ce n'est pas une illisibilité.
- p.54 : la vis de manœuvre (10) est écrite « 35NiCr6 » à la nomenclature p.51 et « 35 Ni Cr 6 »
  dans la question — même désignation, deux graphies ; les deux sont transcrites telles quelles.
- p.55 : tableau des observations du filogramme, « **Liberer** le **forreau** (7) » — deux coquilles
  dans la même cellule (« Libérer », « fourreau ») — `[sic]`.
- p.57 q.7 : « Reporter les cotes fonctionnelles relatives **aux corps (4)** » — accord fautif pour
  « au corps (4) », pièce unique à la nomenclature — `[sic]`.
- p.60 : les légendes de la photo écrivent « **Eléctrode E1** » / « **Eléctrode E2** » alors que le
  dessin d'ensemble p.61 écrit « Electrode E1 » / « Electrode E2 » — `[sic]` sur les deux
  occurrences de la p.60.
- **p.63 : contradiction interne du manuel.** Le titre imprimé en tête de page est
  « **4. Description de fonctionnement de la pince de soudage par point** » — exactement le titre
  déjà utilisé pour la rubrique 2 de la p.60 — alors que la page ne contient qu'un tableau de
  **nomenclature** (repères 1 à 36, poursuivi p.64 pour 37 à 72). Il s'agit très probablement d'un
  titre erroné : la rubrique attendue est « 4. Nomenclature ». Transcrit tel qu'imprimé, écart signalé.
- p.61 et p.62 : les dessins d'ensemble sont imprimés en rotation de 90° et très denses ; les listes
  de repères données ci-dessus ont été relevées après redressement et agrandissement de l'image.
  Elles sont fiables pour les repères cités, mais **ne prétendent pas à l'exhaustivité** : quelques
  repères de petites vues de détail peuvent manquer.
- p.63 : la matière du repère 2 et du repère 48 se lit « **A-S5U3** » (désignation d'alliage
  d'aluminium de moulage, ancienne norme AFNOR) — lecture confirmée sur les deux lignes.
- Sommaire vs pages : les intitulés « Lecture d'un dessin d'ensemble », « Graphe de montage et de
  démontage », « Cotation fonctionnelle », « Dessin de définition » annoncés au sommaire (p.4) pour
  les sous-activités 1.1–1.4 et 2.1–2.4 **ne sont pas imprimés sur les pages** : celles-ci ne
  portent que « Activité 1.1 », « Activité 1.2 », etc. Seule exception : « Graphe de montage et de
  démontage » figure bien en titre sur p.47 et p.55.
- Découpage annoncé vs pages réelles : le découpage donné au sommaire est confirmé, avec ces
  précisions — l'activité 1.1 court sur **p.45–46** (et non la seule p.45), l'activité 1.3 sur
  **p.48–49**, l'activité 2.1 sur **p.53–54**, l'activité 2.3 sur **p.56–57**, l'activité 2.4 sur
  **p.58–59**. La présentation du support de l'activité 1 occupe **p.42–44**, celle de l'activité 2
  **p.51–52**, celle de l'activité 3 **p.60–64** (et au-delà).

**p.65–86**

- p.65–86 : bandeau courant imprimé « DÉFINITION DES ELEMENTS D'UN PRODUIT » — **« ELEMENTS » sans
  accent** sur toutes les pages de la tranche. Transcrit tel quel `[sic]`.
- p.65, 69, 78, 82 : les pages ne portent **que** « Activité 3.1 / 3.2 / 4.1 / 4.2 » ; les
  sous-titres « Lecture d'un dessin d'ensemble » et « Cotation fonctionnelle » annoncés au sommaire
  p.4 **ne sont pas imprimés sur les pages**. Écart sommaire ↔ page signalé, la page fait foi.
- p.67 : la pièce (7) est appelée « **biellette** » en C.4 ligne 2 et p.73, mais « **levier (7)** »
  en C.4 ligne 4. Incohérence interne de la source, transcrite telle quelle.
- p.68 : « Consulter les **sequences** de montage » — sans accent `[sic]`.
- p.69 : séparateurs décimaux mélangés dans le même énoncé — `0≤Ja≤0,2` (virgule) et
  `a₂ = 54±0.02` (point). Transcrit tel quel.
- p.70 : l'énoncé nomme le sous-ensemble « **(5 ; B1 ; B1' ; 24 ; 27 ; 28)** » alors que les deux
  dessins de la page ne portent aucun repère **27** ni **28** (ils portent 24, 25, 26). Lecture des
  deux repères de l'énoncé confirmée à l'agrandissement — incohérence de la source, non corrigée.
- p.70 : questions 2 et 4 (« La condition Jc est-elle maximale ou minimale ? ») et 3 et 5
  (« Tracer la chaîne de cotes relative à la condition Jc... ») sont quasi identiques ; elles se
  rapportent aux deux dessins, qui représentent deux positions du coulissement. La différence
  n'est pas explicitée par le texte.
- p.73 : « Compléter la vue de droite en coupe D-D sans **details** cachés » — sans accent `[sic]`.
- p.75 : « manomètre gradué en **KN** » — le symbole SI normalisé est kN. Transcrit tel qu'imprimé
  `[sic]`.
- p.77 : nomenclature typographiquement irrégulière — « **Ecrou** » sans accent (rep. 6 et 12) ;
  « **S 185** » (rep. 1, 13, 14, 19, 20) contre « **S185** » (rep. 7 et 8) ; « **Cu sn 8** » avec un
  s minuscule (rep. 18). Transcrit tel quel.
- p.77 : la désignation du rep. 11, « Vis à tête cylindrique à six pans creux **M4-6** », est
  ambiguë (longueur ? classe ?) mais parfaitement lisible — transcrite littéralement.
- p.81 : le graphe de montage de la **machine de traction** contient une boîte « **69** », repère
  qui n'existe pas dans sa nomenclature (1→21) et qui appartient à la pince de soudage (bague de
  guidage). Lecture confirmée à l'agrandissement — erreur de report de la source, non corrigée.
- p.84 : « Démonter l'arbre (15) support du **mors mobile (14)** » — le mors mobile porte le repère
  **(16)** à la nomenclature p.77 ; (14) est la traverse mobile supérieure. `[sic]`.
- p.66, p.69, p.71–73, p.79, p.82–84 : les valeurs de cotes des dessins à compléter sont
  **volontairement absentes** (pointillés `Ø…`, cadres de tolérance vides). Ce n'est pas une
  illisibilité : rien n'est noté `[?]` à ce titre.
- Aucune valeur numérique de la tranche n'est restée illisible : toutes les cotes de la p.74 et de
  la p.82 ont été vérifiées par agrandissement. **Aucun `[?]` dans cette tranche.**

**p.87–112**

- p.87 : dans le tableau « Savoirs et savoir-faire », la ligne « - Conception assistée par ordinateur (CAO): Modélisation en 3D d'un assemblage. » est imprimée **à cheval** sur la frontière des lignes CD 2.2 / CD 3.8 (elle déborde de la cellule bleue de CD 2.2 sans être clairement dans celle de CD 3.8) — rattachement à CD 3.8 = **choix de transcription**.
- p.90 / p.91 : désignations des repères **12**, **40** et **45** imprimées « Roulement…………… » (pointillés) — **valeur absente dans la source**, volontairement, pas illisible.
- p.95 : la question 1 parle des « **quatre** écrous (53) » alors que la nomenclature partielle de la même page donne **Nbr. = 8** pour le repère 53 — contradiction interne de la source, transcrite telle quelle.
- p.97 : observations des repères **59** (« Rondelle plate M8 » → **ISO 4032**) et **60** (« Écrou hexagonal M8 » → **DIN 126**) — apparemment **interverties** : p.91, la même source associe ISO 4032 à l'écrou hexagonal (rep. 31) et DIN 126 à la rondelle plate (rep. 32). Transcrit tel qu'imprimé, marqué `[sic]`.
- p.98 : « **Quelle** est le rôle des rondelles (57) ? » — accord fautif dans la source, noté `[sic]`.
- p.98 : « **peu-t-on** monter l'arbre porte fraise horizontal ? » — coquille de la source, notée `[sic]`.
- p.100 : contradiction interne sur le repère — la situation problème vise « le pignon arbré **(14)** », la question 1 demande l'assemblage « entre l'arbre **(9)** et la roue conique », et le bloc encadré du F.A.S.T. écrit « entre l'arbre **(14)** et la roue conique ». Or la nomenclature p.90 donne (9) = « Roue dentée : Z9=50 dents » et (14) = « Pignon arbré conique Z14=23 dents ». Les trois formulations sont transcrites telles quelles.
- p.101 : le repère **65** porté sur la vue en coupe à compléter n'existe dans **aucune** nomenclature de la tranche (la nomenclature de la tête s'arrête à 64) — transcrit tel quel.
- p.111 : « Démonter le **couvercle (4)** » alors que le repère (4) désigne le « Carter inférieur » dans la nomenclature p.106 (les couvercles y sont les repères 3, 13, 18 et 23) — contradiction interne, transcrite telle quelle.
- p.92 / p.107 : le graphe de caractérisation n'imprime que les abréviations **c, r, dé, a, di** et leurs formes barrées ; **la source ne donne nulle part dans cette tranche la signification de ces abréviations** — elles sont donc transcrites sans être développées.
- p.93 vs p.107 : les indices des degrés de liberté sont imprimés de façon inconstante (**TX TY TZ RX RY RZ** en p.93, **Tx TY Tz Rx Ry Rz** en p.107) — reproduits page par page tels qu'imprimés.
- p.4-5 (sommaire) vs pages : le sommaire annonce des sous-titres (« 1.1 Les liaisons mécaniques », « 1.2 Les assemblages », « 1.3 Les assemblages », « 1.4 Les assemblages », « 1.5 Guidage en rotation », « 2.1 Les liaisons mécaniques », « 2.2 Les assemblages », « 2.3 Guidage en rotation ») qui **ne sont imprimés sur aucune des pages 92 à 112** : celles-ci ne portent que « Activité 1.1 » … « Activité 2.3 » sous le bandeau « TYPOLOGIE DES ASSEMBLAGES - ASSEMBLAGE ». Les titres de la fiche suivent donc la **page**, pas le sommaire.

**p.113–128**

- p.120 vs p.121 : la nomenclature donne `Nbr. = 1` pour la **roue avant (56)**, mais l'encadré de la p.121 parle des « **deux** roues avant (56) » — contradiction interne de la source, transcrite telle quelle.

- p.113 : « batterie 48v » — unité écrite en minuscule (au lieu de 48 V) — noté `[sic]`.
- p.114 / p.120 : cartouches « Echelle: 1:2 » et p.126 « Echelle:2:5 » — « Echelle » sans accent
  dans la source — transcrits tels quels.
- p.115 → p.116 : **la ligne du repère 27 est imprimée deux fois** (dernière ligne de la p.115 et
  première ligne de la p.116, à l'identique : « Arbre d'entrée N27 = 3000 tr/min »). Ce n'est pas
  une erreur de lecture : les deux pages la portent. Il y a donc **54 repères pour 55 lignes**.
- p.116 : la case **Nbr. du repère 51** (« Arbre moteur Nm = 3000 tr/min ») est **vide** dans la
  source — noté `[?]` dans le tableau ; toutes les autres lignes portent une quantité.
- p.115 / p.116 / p.120 : la colonne **Observation est vide sur la totalité des trois
  nomenclatures** ; de nombreuses cases **Matière** le sont aussi (notamment tous les roulements,
  clavettes standard exclues, joints, écrous et anneaux). Choix de transcription : `—` = case
  vide dans la source (aucune valeur n'a été devinée).
- p.116 : incohérence d'accentuation interne à la nomenclature — rep. 30 « **Écrou** hexagonal
  ISO 4032 – M12 - 08 » contre rep. 34 « **Ecrou** hexagonal ISO 4032 – M16 - 08 » (et p.120
  rep. 59 « Ecrou hexagonal M12 ») — noté `[sic]`, transcrit tel quel.
- p.116 : rep. 29 imprimé « Pignon conique **:Z29** = 16 dents » (espace manquant avant le Z,
  contrairement à toutes les autres lignes de denture) — noté `[sic]`.
- p.119 : le tableau h. désigne le repère 37 par « **Pignon** conique (37) », alors que la
  nomenclature p.116 **et** la vue 3D p.113 le désignent « **Roue** conique (37) ».
  **Contradiction interne du manuel** — transcrite telle quelle avec `[sic]`.
- p.118 : « Les vis (39) éliminent les 6 degrés de **libertés** » (pluriel dans la source, et
  « La vis (39) » au singulier à la ligne précédente alors que le repère 39 compte 6 vis) — noté
  `[sic]`.
- p.119 : le schéma cinématique porte « **Courronne** de direction du chariot » (deux « r ») —
  noté `[sic]`.
- p.121 : question d. « … des bagues intérieures et **extérieurs** » (accord masculin dans la
  source) — noté `[sic]`.
- p.123 : dans le graphe FAST, « **Epaulement** » est imprimé sans accent dans les deux branches
  S1 et S2 — noté `[sic]`.
- p.123 → p.124 : **la numérotation des questions repart à 1** en haut de la p.124 alors que la
  p.123 s'arrête à la question 2 de la même activité 3.3. La p.124 n'est pas une nouvelle
  activité (aucune pastille « Activité » n'y est imprimée) : ses questions 1 à 4 prolongent bien
  celles de la p.123. Constat de source, pas une erreur de lecture.
- p.123 : dans le graphe de liaison `40 — 44`, les cinq symboles du bas (`c`, `r`, `dé`, `a`,
  `di`) sont surmontés d'une barre de complément ; la barre est nettement lisible mais le manuel
  n'explicite nulle part la signification des lettres dans cette tranche (aucune légende
  imprimée p.113–128) — transcrit à l'identique, sans interprétation.
- p.117 : l'actigramme A-0 imprime « **Energie** électrique et hydraulique » (E sans accent) —
  noté `[sic]`.
- p.126 : sur le dessin de la nouvelle conception, le repère **1** apparaît **deux fois** (une
  amorce en haut à droite et une en bas à gauche), les deux pointant vers le bâti partie
  supérieure ; les deux roulements neufs sont repérés **R₁** et **R₂** (repères propres au
  dessin, absents de la nomenclature p.115–116).
- p.117 / p.120 : les titres « Les assemblages » (3.1) et « Guidage en rotation » (3.2) donnés au
  sommaire p.5 **ne sont pas imprimés sur les pages elles-mêmes** (bandeau « TYPOLOGIE DES
  ASSEMBLAGES » seul) ; en revanche 3.3 porte bien « LES ASSEMBLAGES » (p.123) et 3.4 « GUIDAGE
  EN ROTATION » (p.125–126) sous le bandeau. Écart sommaire ↔ page signalé ; les titres retenus
  dans cette fiche sont ceux du sommaire, avec mention du bandeau réel.
- p.113–116 : ces quatre pages **ne portent aucun badge de compétence** (CD 2.x / CD 3.x), alors
  que toutes les pages 117 à 128 portent « CD 2.2 / CD 3.8 ». Constat, pas une illisibilité.
- p.122 : les libellés fins de la copie d'écran du logiciel PyVot0.6 (graduations du cadre
  « Cahier des Charges Fonctionnel ») sont à la limite de lisibilité à 150 dpi ; seuls les
  libellés sûrs ont été transcrits (« Efforts sur l'arbre », « Intensité et répartition »,
  « Coût admissible », « Lubrification - Etanchéité », « Mobilité bagues/charge radiale »,
  « très faible », « Intérieure », « Extérieure »). Aucun autre n'a été deviné.

**p.129–162**

- p.129 : « Machines **thérmiques** » (accent aigu parasite) dans le bandeau SÉQUENCE, alors que la
  même expression est correctement orthographiée « thermiques » dans CD 1.9 juste en dessous —
  noté `[sic]`.
- p.129 : la cellule « Savoirs et savoir-faire » est **fusionnée** entre les lignes CD 1.3 et
  CD 2.3 dans l'imprimé ; ma restitution en tableau Markdown duplique la référence — choix de
  transcription signalé.
- p.131 et p.139 : **aucune cote chiffrée** n'est portée sur les dessins d'ensemble, alors que les
  énoncés p.135 (« D = … ; d = … ») et p.141 (« Relever les valeurs de "R" et "r" ») en demandent
  le relevé. Le relevé se fait donc à la règle, converti par l'échelle du cartouche (3:10 p.131,
  1:2 p.139). Les valeurs de D, d, R, r ne sont **pas** dans le manuel — noté, pas deviné.
- p.137 : la pastille « **Activité 2.1** » n'est suivie d'**aucun sous-titre imprimé** (contrairement
  à 2.2, 2.3, 2.4, 2.5 qui en portent un). Le sommaire p.5 la nomme « Transmission de mouvement ».
  J'ai conservé le titre imprimé (vide) et signalé l'écart plutôt que d'importer le titre du
  sommaire.
- p.139 : « Vue suivant F (3 et 13) — **Echelle reduit** » (accord et accent manquants pour
  « Échelle réduite ») — noté `[sic]`.
- p.141, question e : « Progressif ☐   **Instantanée** ☐ » — accord au féminin alors que la
  question porte sur « le type de cet embrayage » — noté `[sic]`.
- p.145, question b : « Tracer et repérer la trajectoire **TC(12/18)** du point **C(16/18)** » —
  les indices de la trajectoire et du point ne concordent pas (la même question a, juste au-dessus,
  est cohérente : TD(17/18) du point D(17/18)) — noté `[sic]`.
- p.149 : le schéma cinématique porte les roues **Z₁₃** et **Z₁₈**, mais le tableau des nombres de
  dents ne donne que **Z₁ à Z₁₂**. Les dentures de Z₁₃ et Z₁₈ ne sont donc pas fournies dans la
  tranche — constat, pas une lecture douteuse.
- p.150 / p.148 : le tableau des positions de la boîte de vitesses du tour compte **9 positions**
  (p.150) alors que la question f (p.148) demande d'« identifier le nombre de vitesses possibles de
  l'arbre broche » ; le manuel ne préremplit rien — pas de contradiction, mais le nombre 9 est un
  indice imprimé.
- p.150 : les deux rendements sont notés avec la **même lettre η** (« Rendement du système
  poulies-courroies : η = 0,8. Rendement de la boite de vitesse est η = 0,9. ») sans indice
  distinctif — transcrit tel quel. La couche-texte du PDF rend ce caractère par « Ș », l'image
  montre bien un êta grec.
- p.155–160 : la maquette de boîte de vitesses annonce **5 vitesses + marche arrière** (tableaux
  p.160), mais la question B.2 (p.159) demande d'en « déduire le nombre de vitesses possibles » —
  cohérent, simplement non pré-rempli.
- p.160 : la graduation de l'axe des abscisses saute de **6** à **6,6** puis **7** (au lieu de 6,5)
  — noté `[sic]`.
- p.160, question a : « A partir du graphique (**voir page précédente**) » alors que le graphique
  est imprimé **immédiatement au-dessus, sur la même page** (p.160) ; il n'y a pas de graphique sur
  la p.159 — incohérence de renvoi de la source, signalée.
- p.160 : dans la ligne « M. Arrière », les repères sont notés **Z5, Z6, Z32, Z33, Z34, Z31** ; ce
  sont les **numéros de nomenclature** de la p.157 (et non des variables Z indépendantes comme dans
  le tableau p.149). Transcription littérale conservée.
- p.161, Fig.3 : « **Machoires** » (sans cédille) — noté `[sic]`.
- p.162, question 8 : « Compléter, au crayon et **au instruments** » (au lieu de « aux
  instruments ») — noté `[sic]`.
- p.130, 133, 140, 148, 155, 158 : le manuel écrit alternativement « **boite** » / « **boîte** » et
  « boîte des vitesses » / « boîte de vitesses » ; j'ai conservé chaque graphie telle qu'imprimée
  sans uniformiser.
- p.132, nomenclature rep. 14 : « Bague de la butée » (Nbr. 2), alors que le § Fonctionnement p.130
  appelle « butée d'embrayage (14) » ; désignations transcrites toutes deux telles quelles, sans
  arbitrage.
- Aucune page manquante ni saut de numérotation dans la tranche : les pages 129 à 162 se suivent et
  chacune porte son folio imprimé.

**p.163–200**

- p.167 : la question 7.a désigne « la **bobine (21)** », alors que la nomenclature p.165 donne
  **21 = Arbre moteur** et **22 = Bobine** (la classe A de la question 5 p.166 contient d'ailleurs
  bien le repère 22). **Contradiction interne de la source** — transcrite telle quelle `[sic]`,
  non corrigée.
- p.166 : la 4<sup>e</sup> ligne du tableau des mouvements est libellée « **Bride moteur (10)** »,
  alors que la nomenclature p.165 donne **10 = Flasque**. **Contradiction interne de la source** —
  transcrite telle quelle `[sic]`.
- p.177 / p.178 : le dessin d'ensemble de la table longitudinale porte les repères **47** et
  **48** (vérifiés à l'agrandissement), mais la nomenclature p.178 **s'arrête au repère 46** —
  aucune ligne 47/48 sur la page, et aucune page de continuation. **Nomenclature incomplète dans
  la source.**
- p.172 : « **Faiseuse** Milko » — coquille pour « Fraiseuse » — noté `[sic]`.
- p.169 : « Les commandes des baladeurs sont **ramennées** dans le même plan » — coquille pour
  « ramenées » — noté `[sic]`.
- p.174 : le symbole du rendement est imprimé « **Ŋ** » (glyphe de substitution) au lieu de
  « η » ; la valeur **0,8** est nette. Transcrit `Ŋ = 0,8` avec la mention `[sic]`.
- p.172 : « \* Combinaison des **levier** » (singulier au lieu de « leviers ») — noté `[sic]`.
- p.173 : « compléter le tableau **si dessous** » (pour « ci-dessous ») — noté `[sic]`.
- p.169, p.177, p.184, p.185, p.193 : cartouches imprimés « **Echelle** » sans accent (contre
  « Échelle » p.164) — transcrits tels quels `[sic]`.
- p.176 : encart « Zone d'**etude** » sans accent (contre « Zone d'étude » p.163 et p.168) —
  noté `[sic]`.
- p.189 : « Que peut-**t**-on dire » — trait d'union surnuméraire — noté `[sic]`.
- p.198 : « le rapport de vitesse de cet **engrainement** » (pour « engrènement ») — noté `[sic]`.
- p.171 : la ligne **51** de la nomenclature est imprimée avec « … » en colonne Nbr. et
  « ……………………………. » en Désignation : **case volontairement vide**, à remplir par l'élève avec la
  vis de pression introduite à la question 5.b p.175 (où le repère 51 apparaît sur le dessin).
  Ce n'est pas une illisibilité.
- p.186 : les nombres de dents des repères **7** (« Z = …. ») et **8** (« Z = ….dents ») sont
  imprimés en pointillés — **volontairement laissés à compléter** par l'élève (ils sont
  précisément l'objet de la question B.2 p.197). Ce n'est pas une illisibilité.
- p.172 : les six lignes de la plaque des vitesses sont lues sur la **photographie** de la machine
  (agrandissement ×2,5) : 50 | 128, 240 | 92, 68 | 180, 910 | 352, 653 | 1700, 1280 | 490. La
  photo est nette, mais il s'agit d'un relevé sur photo et non d'un tableau typographié :
  à revérifier si une valeur devait être utilisée telle quelle dans un exercice.
- p.163 et p.187, p.200 : les QR-codes étiquetés **Vid** / **PDF** ne sont pas décodés (contenu
  externe non transcrit).
- p.166 : le schéma cinématique partiel du frein (en bas à droite) est une **ébauche à compléter**
  sans légende imprimée ; seules la classe **A** et trois amorces en pointillés sont visibles —
  décrit, non recopié.
- **Écart au sommaire (p.5)** : le découpage annoncé attribue « 4.1 Étude de frein p.166 »,
  « 4.2 Boite de vitesses p.168 », « 4.3 Transformation de mouvement p.176 », « 5.1 Machine
  thermique p.187 », « 5.2 Étude d'embrayage p.192 », « 5.3 Boite de vitesses p.196 »,
  « 5.4 Synchroniseur p.199 » — **toutes ces pages d'ouverture sont confirmées sur les pages
  elles-mêmes**. Deux nuances : (a) pour l'activité 4, le bloc **présentation du frein**
  (p.163–165) précède le titre « Activité 4.1 » qui n'apparaît qu'en p.166 ; (b) pour l'activité
  5.2, le titre « Activité 5.2 » ouvre bien la p.192 mais sur une **« Présentation de
  l'embrayage »** (fonctionnement + nomenclature + dessin p.193) : la « Situation déclenchante /
  Travail demandé » ne commence qu'en **p.194**.

**p.201–215**

- p.205 : repère 22, observation imprimée « **6005 2RSL** » — vraisemblablement une coquille pour
  « 6005 2RS1 » (comparer aux repères 4 et 6) ; transcrit tel quel, noté `[sic]`.
- p.205 : repères 13 et 20 portent littéralement « **Z13= ?** » et « **Z20 = ?** » — ce ne sont pas
  des valeurs illisibles mais les **inconnues volontaires** de l'activité 6.2 (question 2, p.209).
- p.205 : le rendu de la couche-texte donne « autolubri¿ante » et « ¿xation » (repères 12, 18, 23,
  33) ; **l'image imprime bien** « autolubrifiante », « Vis de fixation », « Disque fixe de
  friction » — il s'agit d'un artefact de ligature « fi », pas d'une coquille de la source.
- p.208 : la colonne du diagramme FAST est titrée « **Proceusseurs/Composants** » — coquille pour
  « Processeurs » ; transcrit tel quel, noté `[sic]`.
- p.208–210 : le bandeau de page imprime « **Train épicycloidal** » (sans tréma) alors que le corps
  du manuel écrit « épicycloïdal » (p.201, 202, 213) ; transcrit tel quel, noté `[sic]`.
- p.209 : l'étiquette de liaison imprimée est « **Adhèrence** » (accent grave) au lieu de
  « Adhérence » ; transcrit tel quel, noté `[sic]`.
- p.210 et p.211 : le symbole du rendement est rendu par le glyphe « **ŋ** » (eng) au lieu de la
  lettre grecque **η** (eta) — substitution de police, visible à la fois dans « Le rendement du
  palan ŋ = 0.75 » (p.210) et dans le titre « b. Rendement ŋ » (p.211), alors que les formules de
  la p.211 utilisent bien η ; noté `[sic]`, transcrit η dans les formules.
- p.211 : le titre de l'encadré est « **2. Synthèse assemblage** » alors que la synthèse porte
  intégralement sur la transmission de puissance — vraisemblablement un reliquat du thème
  précédent ; transcrit tel quel, noté `[sic]`.
- p.211 : l'organigramme imprime « Sans/Avec **modification de vitesses angulaire** » (accord
  fautif : « vitesses angulaire ») ; transcrit tel quel, noté `[sic]`.
- p.211 : « **Boite de vitesses** » est imprimé sans accent circonflexe ; transcrit tel quel.
- p.212 : la formule du couple transmissible par embrayage à friction plane imprime
  « Ct = (2/3) . n . f . **N** . (R³−r³)/(R²−r²) » alors que la légende qui suit définit
  « **F** : Effort presseur des surfaces de friction en N » — **incohérence de la source** entre la
  formule et sa légende (le « N » y tient la place de l'effort presseur F). Les trois autres
  formules de la même page (embrayage conique, limiteur, frein) utilisent bien F. Transcrit tel
  quel, noté `[sic]`.
- p.214 : « Le déplacement linéaire "x" de la crémaillère pour une rotation θ **en degrés** :
  x = R .θ » — la relation imprimée n'est homogène qu'avec θ en radians ; transcrite telle quelle,
  sans correction.
- p.215 : la formule portée **sur la figure** est « Cylindrée = **π.D⁴**/4 · course » (exposant 4)
  alors que le texte de la même page donne correctement « V = π.D²/4 . L » ; transcrit tel quel,
  noté `[sic]`.
- p.201 / p.203 / p.204 : le manuel écrit « chaine » sans accent circonflexe dans le corps du texte
  et dans le titre du support (p.201–202), mais « **chaîne** » dans les cartouches des dessins
  d'ensemble (p.203, p.204) et à la p.210 ; les deux graphies sont conservées telles qu'imprimées.
- p.202 : « Le palan électrique à chaine est composé **d' :** » — apostrophe suivie du deux-points ;
  transcrit tel quel.
- p.206 : « **Quelle est** le type de commande de frein ? » (accord fautif au féminin) ; transcrit
  tel quel, noté `[sic]`.
- p.209 : « La couronne planétaire (37) **bloqué** » (accord fautif) ; transcrit tel quel.
- p.202 : sur le schéma cinématique, les repères sont regroupés (37+38+39, 9+10, 16+17, 20+26) ;
  aucune cote ni valeur numérique n'y est portée — rien d'illisible, mais rien d'exploitable
  numériquement non plus.
- p.203–204 : les dessins d'ensemble ne portent **aucune cote chiffrée** (seulement les échelles
  1:2 et 5:4 et l'annotation « Jeu ») ; les rayons R et r demandés en 6.1-A.7 doivent donc être
  **relevés graphiquement** par l'élève sur le dessin — le manuel ne les imprime nulle part.

**p.216–251**

- p.216 : « Détermination correcte des différentes types de sollicitations » — accord fautif dans le tableau de la carte du manuel — noté `[sic]`.
- p.216 : « Moments fléchissant » (sans -s) et « Maitrise » (sans accent circonflexe) — noté `[sic]`.
- p.216 vs p.227-251 : **incohérence de titre du thème dans la source** — la page d'ouverture imprime « COMPORTEMENT DES SOLIDES DÉFORMABLES » (pluriel, accentué), les en-têtes courants des p.227 à 251 impriment « COMPORTEMENT DU SOLIDE DEFORMABLE » (singulier, sans accent), et la synthèse p.251 reparle des « solides déformables ». Le découpage fourni à la session annonçait « Comportement du solide déformable » : c'est la variante des en-têtes, pas celle de la page d'ouverture.
- p.217, p.218 : « Eprouvette » sans accent sur les annotations de figure (« Éprouvette » avec accent dans le texte courant) — noté `[sic]`.
- p.219 : « … de trois éprouvettes (acier, laiton et  aluminium),. » — double espace et ponctuation « ,. » — noté `[sic]`.
- p.219 : « Fixer l'autre bout dans la machoire. » (sans accent circonflexe ; « mâchoire » accentué p.220) — noté `[sic]`.
- p.220-221 : séparateur décimal **point** (« 12.5N », « 2.5 + 10 », « 7.5 », « 22.5 ») là où la p.219 emploie la **virgule** (« 2,5 », « 7,5 ») — incohérence de la source, transcrite telle quelle.
- p.221 : « Varier l'intensité de la charge et completer le tableau suivant. » (sans accent) — noté `[sic]`.
- p.221 : « Limite élastique au cisaillement   Reg = 48 N/mm² » — le manuel écrit « Reg » sans indice typographique ici, alors que la synthèse p.250 écrit « R_eg » ; transcription conservée telle qu'imprimée.
- p.222 : titre « Banc d'essais de flexion » (pluriel) contre « Banc d'essai de torsion » (singulier) p.217 — incohérence de la source.
- p.225 : « On déduire le moment de flexion maximal M_fMaxi » — noté `[sic]` (lire « On déduit » / « En déduire »).
- p.226 : « Comparer les valeurs de la flèches trouvées » — noté `[sic]`.
- p.226 : « avec celles de l'étude théoriques » — noté `[sic]`.
- **p.229 : contradiction interne du manuel** — « Puissance du moteur électrique **(13)** : P_m = 0.55 KW », alors que la nomenclature p.227 donne (13) = **Poulie réceptrice** et (21) = **Moteur électrique** ; la ligne suivante réutilise d'ailleurs (13) pour la poulie réceptrice (« D₁₃ = 48 mm »). Le repère correct est vraisemblablement (21) — noté `[sic]`, non corrigé.
- p.229 **et p.242** : le symbole du rendement est imprimé de manière ambiguë (glyphe proche de « ŋ ») ; transcrit **η** partout — noté `[?]` sur le glyphe exact.
- p.232, p.238, p.244 : « Déduire à quelle type de sollicitation est soumise/soumis … » — noté `[sic]` (lire « à quel type »).
- p.238 : « Le coéficient de sécurité est s=2. » — noté `[sic]`.
- p.238 : « En utilisons la condition de résistance à la flexion trouver le diamètre minimal » — noté `[sic]` (lire « En utilisant »).
- p.238 : l'acier est écrit **S275** (sans espace) alors que la nomenclature p.234 écrit **S 275** (avec espace) — incohérence de la source.
- p.239 : « efféctué », « éffectué », « reglage », « Trainard » (annotation de figure) contre « traînard » (texte) — noté `[sic]`.
- p.240 : le dessin d'ensemble porte un repère isolé « **S** » au centre-droit, qui n'apparaît pas dans la nomenclature p.241 (probable repère de section ou d'organe de commande) — noté `[?]`.
- **p.242 : contradiction interne du manuel** — la question A.1 énonce « L'action de la roue **(33)** sur le pignon arbré (39) », mais le sous-item a. demande « Relever le rayon de la roue **(39)** sur le dessin d'ensemble ». Le repère (39) désigne le *pignon arbré*, pas une roue. Transcrit verbatim, non corrigé.
- p.242 : « et en modélise le pignon arbré (39) par la figure ci-contre » — noté `[sic]` (lire « on modélise »).
- p.242 : sur la figure de l'engrènement, le point coté **D** est en périphérie et **C** au-dessous ; sur le modèle de poutre de la même page, **D** désigne l'extrémité droite de la poutre (x = 125 mm) et **C** le point d'application de T (x = 40 mm). Le manuel réutilise donc les lettres C et D avec deux sens différents dans une même page — signalé, non corrigé.
- p.245 : « sa langueur maximale x_max = 1165mm » — noté `[sic]` (lire « longueur »).
- p.246 : la nomenclature de la grue est imprimée **sans** ligne d'en-tête colorée mais avec la ligne « Rep. | Nb. | Désignation | Matière | Observation » **en bas** du tableau (convention du dessin technique) ; ordre des repères de 6 vers 1, restitué tel quel.
- p.247 : « le repère lié à la flèche extensible est pivoté dans angle de θ = 38° par rapport à sa position réelle » — noté `[sic]` (lire « d'un angle »).
- p.249 : « un tube de section carrée supposé constante » — accord fautif — noté `[sic]`.
- p.250 : « Un arbre de section circulaire sollicité à la torsion peut résister en toute sécurité **si**  à cette sollicitation **si** : τ_maxi ≤ R_pg » — répétition de « si » dans la phrase imprimée — noté `[sic]`.
- p.250 : « α : angle relatif de torsion en **rd** ; θ : est exprimé en **rd/mm** » — l'abréviation « rd » est employée ici, alors que trois lignes plus bas le même paragraphe (§ d) écrit « rad/mm ou rad/m » — incohérence de la source, transcrite telle quelle.
- **p.251 : défaut d'impression avéré** — dans la formule du moment idéal de flexion, les signes « − » et « + » sont **absents** (deux blancs subsistent), donnant « Mf_i = (1 ␣ 1/(2λ)) Mf ␣ (1/(2λ)) √(Mf² + Mt²) ». Vérifié par agrandissement de l'image. La forme complète est celle imprimée trois fois dans les activités (p.232, 238, 244). Noté `[sic]`, non corrigé dans la transcription du § 4.b.
- p.251 : « La quantité I_GZ/v est appelée **module de rigidité à la flexion** » — appellation de la source (usuellement « module de flexion ») ; transcrite verbatim.
- p.251 : la phrase « Un arbre est soumis à une sollicitation de flexion-torsion si le moment résultant en G est : » est suivie d'un saut de ligne et de deux phrases, la formule M_G = M_t.x⃗ + M_f.z⃗ étant imprimée **après** la phrase suivante, en petit corps ; l'ordre de lecture imprimé est restitué tel quel.
- p.237 : la question 3 annonce « les figures ci-dessous », mais les deux repères de tracé sont imprimés **en haut de la page suivante (p.238)** ; ce n'est pas une figure manquante, seulement un enjambement de page.
- p.218, p.234, p.246 : plusieurs cellules « Matière » et « Observation » sont **vides à l'impression** (travail d'élève ou information non fournie) ; restituées par *(vide)*, jamais devinées. La nomenclature de la p.227 est en revanche annoncée « **partielle** » et ne porte que trois colonnes (Rep. / Nbr. / Désignation) : elle n'a ni « Matière » ni « Observation ».
- p.234 : le dessin d'ensemble ne porte **aucune cote chiffrée** ; la question 8 de la p.238 (« Relever le diamètre du dessin d'ensemble ») suppose donc une mesure à l'échelle indiquée (2:9) — noté `[?]` sur la valeur attendue, qui n'est pas imprimée.
- p.246 : idem, le dessin d'ensemble de la grue ne porte que **H_maxi = 2519**, **H_mini = 540**, **θ = 38°** et **θ = 35°** comme valeurs chiffrées.

**p.252–288**

- **p.286 : coquille de la source.** Légende de croquis « Montage **de** d'usinage » (« de » surnuméraire) — noté `[sic]`.
- **p.286–288 : écart entre le sommaire et les pages.** Le découpage annoncé (« Synthèse p.285 ;
  p.286-288 = fin de manuel : bibliographie, annexes, tables, quatrième de couverture… ») ne
  correspond pas au manuel. Ce que portent réellement ces pages : **p.286 = suite de la Synthèse
  obtention des pièces** (cotes machines/outils/appareillage, transfert de cotes, métrologie,
  contrôles géométriques) ; **p.287–288 = une seconde synthèse, « 3. Synthèse plasturgie »**
  (classification des plastiques + les six procédés de mise en œuvre). La toute dernière ligne
  imprimée est « Grille d'évaluation des savoirs et savoir-faire de l'apprenant » suivie d'un
  QR-code PDF. **Aucune page de fin d'ouvrage n'existe dans le PDF fourni.**
- **p.257 : en-tête erroné.** La première page du Projet 1 (« Maquette d'un train épicycloïdal »)
  porte encore l'en-tête courant « **PLASTURGIE** » ; l'en-tête passe à « **PROJET** » à partir de
  p.258 et le reste jusqu'à p.288 — y compris sur les deux pages de la synthèse plasturgie
  p.287–288, qui ne sont pas un projet.
- **p.253–288 : en-tête courant « OBTENTION DES PIECES »** — imprimé sans accent sur toutes les
  pages de la tranche, alors que le bandeau d'ouverture p.252 écrit « OBTENTION DES PIÈCES ».
  Noté `[sic]` une seule fois.
- **p.275 : contradiction interne sur le numéro de phase.** Le contrat de phase est intitulé
  « **Phase N° 30** · Désignation : Tournage · Machine-outil : Tour parallèle », mais ses
  opérations (Cm10 = 78, 2Cm11 = Ø8g6, Cm12, gorge Cm13, chanfreins 14 et 15) sont **exactement
  celles de la phase 40** de la feuille d'avant-projet p.274 ; la phase 30 de la FAPF (p.273) est
  un **TARAUDAGE MANUEL**. Transcrit tel quel.
- **p.274 vs p.275 : repères et tolérances divergents pour la même opération.**
  p.274 § g imprime « 2Cm10=Ø8g6 et Cm12= ? » là où p.275 imprime « 2Cm11=Ø8g6 et
  Cm12=57<sup>±0,05</sup> » ; p.274 § h imprime « 2Cm13=6.5<sup>±0,1</sup> et
  Cm13=69<sup>±0,05</sup> » là où p.275 imprime « Cm13=69<sup>±0,1</sup> et
  2Cm13=Ø6,5<sup>±0,1</sup> ». Les deux versions sont transcrites à leur page respective.
- **p.278 : coquille sur un numéro de phase.** La ligne « N° phase **50** » (taraudage manuel de
  la douille) porte comme opération « **Exécution de la phase 40** » — repris de la ligne
  précédente. Noté `[sic]`.
- **p.255 : coquille de la source.** « **Qu'elles** techniques peut-on adopter… » (pour
  *Quelles*) — noté `[sic]`.
- **p.255 : désignation divergente.** La ligne du tableau c. nomme le repère 6 « **Moulure
  (coque) (6)** » alors que la nomenclature p.254 le désigne « Coque ». Transcrit tel quel.
- **p.256 : coquilles de la source.** « La coque du pédalo est **obtenu** par rotomoulage » ;
  « une grande résistance aux pièces **fabriquée** » ; légende de figure « la matière fond et
  **adhére** au moule ». Notées `[sic]`.
- **p.257 et p.281 : coquille de la source.** « **Faite** une étude complète et structurée »
  (pour *Faites*) — sur les deux projets. Noté `[sic]`.
- **p.279 : coquille de la source.** « **On tenant** compte des paramètres… » (pour *En tenant*)
  — noté `[sic]`.
- **p.281 : coquille de la source.** « des transmissions irrégulières, qui sont **utilisés** » —
  noté `[sic]`.
- **p.268 : coquille de la source.** Repère 30 désigné « Douille **taraudé** » (accord manquant)
  — noté `[sic]`.
- **p.286 : coquille de la source.** Légende de figure « Référentiel des **côtes** diamétrales »
  (pour *cotes*) — noté `[sic]`.
- **p.267 / p.269 / p.270 / p.271 / p.272 : cartouches sans accent.** Le titre des dessins est
  imprimé « Maquette train **epicycloïdal** » dans les cartouches, alors que les feuilles
  d'avant-projet p.273–274 écrivent « Maquette train **épicycloïdal** ». Transcrit tel quel.
- **p.258 : lecture du tri croisé.** Les cellules des lignes FC5 et FC6 nomment la fonction de la
  **colonne** et non celle de la ligne (« FC6/1 », « FC5/1 », « FC7/2 »). Ce n'est pas une erreur :
  les points attribués (FC5 = 1, FC6 = 1, FC7 = 2, total 50) sont cohérents avec cette lecture.
  Transcrit verbatim.
- **p.285 : redondance apparente de la source.** Les paragraphes **b. (pièce cylindrique courte)**
  et **c. (pièce cylindrique longue)** énoncent le même triplet de règles (« Centrage long
  (1,2,3,4) élimine Ry, Rz, Ty et Tz / Appui ponctuel (5) élimine Tx / Serrage contre le centrage
  long ») ; le b. se termine en outre par un **tiret vide**. Transcrit tel quel.
- **p.252 : décalage de tableau.** Dans le tableau « Obtention des pièces », les blocs de la
  colonne « Savoirs et savoir-faire » ne sont pas alignés sur les étiquettes CD (le bloc
  « enlèvement de matière » déborde sur la ligne CD 2.6, « Plasturgie: » se lit sur la ligne
  CD 2.8 alors que ses procédés sont sur la ligne CD 2.7). Transcription à la position imprimée.
- **p.259 : notation ambiguë.** La colonne « Niveaux » de FP1 imprime « **r** *(indice i)* de 0,25
  à 4 » alors que le critère d'appréciation en regard est « Rapports de vitesses **r** » (sans
  indice). Transcrit `r_i`.
- **p.263 : valeur non explicitée.** Dans « C₂₈ = F₂₈/₂₇ . R₂₈ = 1080 N.mm ; F₂₈/₂₇ = 30 N », la
  valeur de **R₂₈ n'est pas imprimée** (elle vaut 36 mm par cohérence, mais le manuel ne
  l'affiche pas) — non complété.
- **p.263 : expression de section peu lisible.** L'hypothèse RDM imprime la section de la dent
  sous la forme « S = (k.m) . (π.m/2) » ; la partie « (k.m) » est composée en petit corps —
  lecture retenue `(k.m)`, marquée `[?]` sur ce seul facteur.
- **p.269 : cotes de la semelle.** Les cotes **15±0,2** et **20,5±0,1** sont portées près de la
  coupe C-C et leur rattachement géométrique exact n'est pas déterminable sans le dessin
  d'origine ; les valeurs elles-mêmes sont sûres. Aucune valeur devinée.
- **p.275 : colonnes vides.** Les colonnes **f (mm/dent)** et **Vf (mm/min)** du contrat de phase
  sont laissées **entièrement vides** dans la source (elles ne sont pas illisibles) ; de même les
  valeurs de Vc pour toutes les opérations sauf la première (24 m/mn).
- **p.266 / p.282 : dessins non cotés.** Les perspectives éclatées ne portent que des repères de
  nomenclature, aucune cote — rien n'a été déduit.
- **p.284 : matières manquantes.** Vingt-deux repères sur 29 dans la nomenclature du mécanisme à
  came (1, 3, 4, 6, 7, 10, 12, 14, 15, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29) ont
  leur case **Matière** vide dans la source ; ce n'est pas une illisibilité. Seuls 2, 5, 8, 9, 11,
  13 et 16 portent une matière.
