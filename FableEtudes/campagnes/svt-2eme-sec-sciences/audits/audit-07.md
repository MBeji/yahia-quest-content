# Audit à l'aveugle : 07-notion-ecosysteme (SVT 2ème sec. Sciences)

**Verdict : NE PART PAS** (0 BLOCKER, 5 MAJOR, 16 MINOR). 29 questions re-résolues avant lecture des clés, calculs refaits : 0 clé fausse, 0 question à deux réponses défendables. 9 figures rendues et regardées (7 du cours, 2 des questions).

Figures corrigées, rendues et regardées : `/tmp/claude-0/s/213134801821/scratchpad/svt/audit-07/fix/` (`boss-q1.svg`, `defi-q2.svg`, `cours2.svg`, `cours7.svg`).
Contrôle automatique : check, qa, figures et patron à 0 ; clé strictement la plus longue 0/22, la plus courte 2/22. Longueurs des options proposées ci-dessous mesurées : aucune clé strictement la plus longue ni la plus courte. Deux exceptions sans effet : défi q6 (options en nombres) et quiz q3, où la clé reste la plus courte de 2 caractères.

## Contrôles demandés
- **Biotope** : conforme. Le cours donne « lieu où vivent les êtres vivants (sols, eau) », formule de la p.89, de même sens que la p.90 (« lieu où vit la biocénose correspondante »). La définition contradictoire de la p.168 (« ensemble des facteurs abiotiques ») n'est ni reprise ni testée. Il manque seulement le lien entre biotope et facteurs abiotiques (m1).
- **Strates** : glose juste et nécessaire, puisque la fiche emploie le mot sans le définir. Aucun nom de strate (⛔ respecté), aucune question dessus. Mais le mot a déjà un autre sens au ch.02 (m2).
- **Tests du sol** : justes. L'argile mouillée est plastique ; les grains de quartz rayent le verre ; l'effervescence signale le calcaire. Exigibles : la fiche donne les trois tests (p.83) et demande d'en « déduire la nature du sol » (p.85). Seule la lecture du résultat est ajoutée, et le cours l'enseigne. La rayure du verre et l'acide sont déjà vus en 1ère sec (`07-site-geologique`). Révision q6 est un cas neuf (un test négatif), à garder ; deux retouches (m3).
- **Pratique q1** : récite le tableau du cours, à reformuler (m4). **Pratique q4** : application simple de la consigne, acceptable en d1 ; un distracteur faible (m5). **Révision q1** : rejoue le cours, à remplacer (M1).
- **Coupe de rive, défi q2** : fidèle au texte de la p.92 et juste (plan d'eau horizontal, roseaux enracinés sous l'eau, salicorne entre roseaux et terre ferme). Un défaut : son `<title>` donne la réponse (M5).
- **Figures et documents** : seuil de trois atteint. 2 figures (boss q1, défi q2) et 4 tableaux (pratique q6, boss q2 et q3, défi q1). Mais la figure de boss q1 ne sert à rien en l'état (m6).
- **1ère sec** : aucun chapitre d'écologie dans `content/svt-1ere-sec`, donc aucun doublon.
- **Collège** : recoupements avec `sciences-vie-terre-7eme/01` (biotope, biocénose) et `8eme/06` (écosystème = milieu + êtres vivants ; quiz q3 et q5 d'ici proches de pratique q1 et révision q4 de 8ème). C'est le préacquis, en arabe, repris avec population, peuplement et facteurs : acceptable, rien à changer.

## MAJOR

**M1. `03-revision.json` q1 : rejoue le cours.** L'oasis « méso » est dans la définition et dans la réponse du `::: verifie` ; l'argument de l'élève (« énormément d'êtres vivants ») est celui du piège. L'option b répète l'erreur à corriger au lieu de la corriger.
Correction (d2, clé c) : « Relevés d'un élève (exemple d'illustration).

| Milieu | Surface | Animaux comptés |
|---|---|---|
| Dessous d'une souche | 0,2 m² | 900 |
| Forêt | 1 200 ha | 300 |

Comment classer ces deux écosystèmes ? »
a « La souche est un méso écosystème, la forêt un micro » (`echelle-confondue`) · b « La souche et la forêt sont deux méso écosystèmes » (sans étiquette) · c « La souche est un micro écosystème, la forêt un méso » · d « La souche est un micro écosystème, la forêt un macro » (sans étiquette).
Explication : « On compare les surfaces, pas les nombres d'animaux : le dessous d'une souche, comme celui d'une pierre, est un micro écosystème ; une forêt est un méso écosystème ; le macro désigne une mer ou un océan. Le piège courant est de se laisser guider par les 900 animaux. »

**M2. `03-revision.json` q2 : doublon de `02-boss.json` q1.** Même mare, mêmes grenouilles et roseaux, même fait (l'eau est dans le biotope). La règle « la biocénose est caractéristique de son biotope » (p.90, enseignée) n'est testée nulle part.
Correction (d2, clé a) : « Exemple d'illustration : on creuse deux bassins voisins, l'un rempli d'eau douce, l'autre d'eau salée. Quelle prévision fais-tu pour la vie qui s'y installera ? »
a « Des biocénoses différentes, car les biotopes diffèrent » · b « Des biocénoses identiques, car le climat est le même » · c « Des biocénoses différentes, car les climats diffèrent » · d « Des biocénoses identiques, car les bassins sont voisins » (b, c, d : `facteur-mal-relie`).
Explication : « La biocénose est caractéristique de son biotope. Les bassins sont voisins, donc leur climat est le même, mais la salinité de l'eau diffère : les êtres vivants qui s'y installent ne seront pas les mêmes. »

**M3. `04-defi.json` q5 : refait `02-boss.json` q5**, même oasis, même suite de trois faits, même question (« que montre cette suite ? »). De plus, c (« le biotope restant tel qu'avant ») et d (« sans aucun lien ») sont contredits par l'énoncé.
Correction (d3, clé b) : « Deux parcelles voisines (exemple d'illustration). En B, les arbres ont été abattus il y a dix ans.

| Sol de surface | A, boisée | B, sans arbres |
|---|---|---|
| Humidité (%) | 22 | 9 |
| Matière organique (%) | 5 | 1 |
| Température à midi (°C) | 23 | 34 |

Quelle conclusion ces relevés appuient-ils ? »
a « Sans arbres à nourrir, le sol de B garde plus d'eau » (`facteur-mal-relie`) · b « Les êtres vivants modifient le biotope où ils sont » · c « Les trois relevés décrivent des facteurs biotiques » (`biotique-abiotique-confondus`) · d « Le biotope agit sur les arbres, jamais l'inverse ici » (`interaction-sens-unique`).
Explication : « Avec les arbres, le sol est plus humide, plus riche en matière organique et moins chaud : la biocénose agit sur le biotope. Ces trois relevés sont des facteurs abiotiques. Le piège courant est de croire que le sol économise l'eau sans les arbres : ici, il passe de 22 % à 9 %. »

**M4. `04-defi.json` q6 : simple rappel marqué d3.** L'exemple résolu du cours (« quatre espèces, quatre populations ») donne la méthode et presque les mots ; pratique q6 teste déjà le même comptage.
Correction (d3, clé b), qui croise espèce, milieu précis et peuplement : « Exemple d'illustration. Forêt A : 25 lentisques et 3 sangliers. Forêt B, à 200 km : 40 lentisques et 12 romarins. Combien de populations végétales compte-t-on en tout ? »
a « 2 » · b « 3 » · c « 4 » · d « 77 » (a, c, d : `population-peuplement-confondus`).
Explication : « Une population est une espèce dans un milieu précis : les lentisques de A, ceux de B et les romarins de B, soit 3 populations végétales. Répondre 2, c'est oublier que les deux forêts sont séparées ; répondre 4, c'est compter les sangliers ; 77 est un nombre d'individus. »

**M5. `04-defi.json` q2 : le `<title>` de la figure donne la clé.** « 2 berge aux racines dans l'eau, 3 sol entre roseaux et terre ferme, 4 terre ferme » reprend les mots des notes : le survol ou le lecteur d'écran suffit à associer sans lire la coupe.
Correction : `defi-q2.svg` (seul le titre change : « Coupe d'une rive de lac en quatre zones numérotées de 1 à 4 »). Énoncé, clé et explication inchangés.

## MINOR

- **m1. `cours.md`, facteurs** : le lien entre facteurs abiotiques et biotope n'est jamais dit, alors que les explications de boss q5 et du défi l'emploient. Ajouter après la phrase « Le tableau se lit avec une seule question… » : « Les facteurs abiotiques sont ceux du biotope, la partie non vivante de l'écosystème. »
- **m2. `cours.md`, strates** : le ch.02 a défini « strate » comme une couche de roche, et « étages » annonce les étages bioclimatiques du ch.09. → « on repère les **strates** : des niveaux de végétation de hauteurs différentes (le mot désignait une couche de roche en géologie). »
- **m3. Tests du sol** : `cours.md`, étape 1 → « de l'acide chlorhydrique dilué ». `03-revision.json` q6 → « frotté, ses grains rayent le verre » (un sol ne raye pas) ; dans l'explication, « font penser à du sable », comme au cours.
- **m4. `01-pratique.json` q1** : appariement identique à la ligne « mesurer » du tableau. → « Associe chaque question à l'instrument qui permet d'y répondre. » l1 à l4 inchangés ; r1 « L'air appuie-t-il moins fort au sommet ? », r2 « Fait-il plus frais à l'ombre ? », r3 « L'air est-il plus humide près de l'oued ? », r4 « Le sous-bois est-il plus sombre ? ». Paires inchangées.
- **m5. `01-pratique.json` q4, b** : « 8 en tout » ne vient d'aucune erreur. → a « 1 en tout » (sans étiquette), b « 4 en tout », c « 30 en tout », d « 120 en tout » ; la clé passe à b.
- **m6. `02-boss.json` q1** : l'énoncé nomme les cinq repères, donc la figure n'est pas lue ; la surface de l'eau est penchée et la vase sort du fond. → `boss-q1.svg` (eau horizontale, vase au fond, titre neutre) et « Voici la coupe d'une mare (exemple d'illustration). Le repère 2 est la vase du fond, le repère 5 un rocher. Coche les repères qui font partie du biotope. » Clé inchangée.
- **m7. `02-boss.json` q5** : b (« pas le sol ») et c (« sans les vers ») sont contredits par l'énoncé. → a « Un facteur abiotique agit, le sol change, puis la flore aussi » · b « Un facteur biotique agit, la flore change, puis le sol aussi » · c « Un facteur abiotique agit, la flore change, puis le sol aussi ». Clé d inchangée. Étiquettes : a et c `biotique-abiotique-confondus`, b sans étiquette.
- **m8. `02-boss.json` q2, d** : « Le baromètre seul a pu fournir ces trois colonnes » est absurde. → « Des facteurs mécaniques varient dans un même milieu » (`familles-facteurs-confondues`). Fin de l'explication → « Le tableau ne dit rien des êtres vivants présents, et aucun relevé ne porte sur le vent, l'érosion ou le feu, qui sont les facteurs mécaniques. »
- **m9. `02-boss.json` q6, c** : « les scirpes des marais » situe la plante dans un lieu humide et peut se discuter. → « Les oies cendrées du lac se nourrissent surtout de scirpes ».
- **m10. `01-pratique.json` q3** : a et b sont synonymes, et la clé est la seule « indirecte ». → b « Une observation indirecte, car je n'ai pas de jumelles » · c (clé) « Une observation indirecte, car je ne vois qu'un indice ». Explication, ajouter : « Avoir des jumelles ou non n'y change rien. »
- **m11. `01-pratique.json` q6** : la salicorne n'est présentée nulle part avant le défi ; l'élève ne peut pas savoir que c'est une plante. → « Romarin », dans le tableau et l'explication. Réponse inchangée (3).
- **m12. `quiz.json` q2, b** : « peuplement animal » s'élimine d'office pour trois plantes. → « La biocénose entière du maquis » (`population-peuplement-confondus`). Explication, ajouter : « La biocénose compterait aussi les animaux. »
- **m13. `quiz.json` q3, d** : le piétinement par des sangliers est une ligne du tableau du cours. → « La construction d'un nid de guêpes » ; explication : « La ponte, le broutage et la construction d'un nid ».
- **m14. `cours.md`, exemple du petit animal, étape 2** : une pince ne sert pas à « ne pas le blesser avec les doigts ». → « parce qu'il peut piquer ou mordre ; on le serre à peine pour ne pas le blesser. »
- **m15. `cours.md`, taille des écosystèmes** : sous un rocher il fait noir, on n'y trouve guère de « petites plantes ». → « Sous un rocher retourné vivent des fourmis et des cloportes ; … ». La figure écrit « un rocher » sous « micro » → `cours7.svg` (« sous un rocher »).
- **m16. `cours.md`, retouches** : `::: retenir` de la population : « plusieurs populations » → « ensemble des populations, végétales ou animales, d'une biocénose ». Figure des indices : l'empreinte à trois doigts ne correspond à aucun mammifère cité → `cours2.svg` (quatre doigts, comme le renard).

Si M1 à M5 et m5 sont appliqués, les positions de clé deviennent a 3 · b 8 · c 5 · d 6 sur 22 : sans effet pour l'élève, les options étant mélangées à l'affichage.
