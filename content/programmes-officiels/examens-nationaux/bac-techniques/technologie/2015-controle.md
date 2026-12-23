---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2015
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2015-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2015-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 102b7f7cabb53ca9021931bc305b072396631e4965f9a4c4935f525bfc213f9b
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · SESSION DE CONTROLE · EXAMEN DU BACCALAUREAT, SESSION 2015 · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/7 à 7/7 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A – Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B – Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observations : Aucune documentation n'est autorisée - L'utilisation de la calculatrice est permise. Les dessins devront être faits aux instruments et au crayon. »
>
> Système : **CHAINE DE LAVAGE DE BACS**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

La chaine de lavage de bacs est installée dans une usine de conditionnement de fruits confits tels que les cerises, les fraises et les raisins, utilisés dans la préparation des gâteaux. Ces fruits sont conservés pendant plusieurs mois dans des cuves. Ils sont ensuite revidés dans des bacs pour recevoir un sirop de sucre et de glucose qui, au bout d'une dizaine de jours, deviennent des fruits confits.

### 2- Principe de l'opération de lavage

Les bacs arrivent, au poste de lavage, enduits de sirop et de débris de fruits (déchets). La chaine de lavage permet de nettoyer les bacs par un jet d'eau chaude pour les préparer à une nouvelle utilisation.

[Figure 1 : arrivée du bac → lavage + rotation (bac retourné au-dessus de deux jets d'eau chaude) → évacuation du bac lavé.]

La chaine de lavage des bacs est représentée schématiquement (Fig.4), elle est principalement constituée d'une rampe d'alimentation en bacs à laver, d'un tapis de transfert, d'une cabine de lavage et d'une rampe d'évacuation des bacs lavés.

### 3- Fonctionnement

Le fonctionnement est décrit par cinq grafcets synchronisés : coordination des tâches, amenage, fixation, lavage, évacuation. N.B : on se limitera uniquement à l'étude des tâches Amenage et Lavage.

**a- Grafcet de coordination** (Fig. 2) : 0 « Attendre » → Départ cycle → 1 « Amener un bac » → fin d'amenage → 2 « Maintenir le bac » → bac maintenu → 3 « Laver le bac » → fin de lavage → 4 « Evacuer le bac » → « bac évacué et cycle continu » (retour à 1) ou « bac évacué et cycle/cycle » (retour à 0).

**b- Tâche d'amenage.** L'arrivée d'un bac à laver sur la rampe d'alimentation, détectée par le capteur "z", déclenche simultanément : la rentrée puis la sortie de la tige du vérin **C2** pour permettre le passage d'un seul bac ; le fonctionnement du tapis de transfert pour amener le bac devant le poussoir. L'action du bac sur le capteur "s" provoque l'arrêt du tapis, la sortie puis la rentrée de la tige du vérin **C1**.

**c- Tâche de lavage.** La fin de l'opération de maintien (assurée par un système mécanique non représenté) est détectée par un capteur "f". Ceci entraîne le lavage par jets d'eau chauffée à **60°C** et la rotation du bac de **5** tours dans un sens et **5** tours dans l'autre. La rotation d'un tour complet du bac est détectée par l'action d'une came à disque solidaire de l'arbre de sortie du motoréducteur **Mt2** sur un capteur "p".

[Figure 3 : came à disque à un bossage, capteur p, deux sens de rotation. Figure 4 : vue d'ensemble — rampe d'alimentation (vérin C2, capteur z), tapis de transfert (tambour moteur Mt1), capteur s, poussoir et vérin C1, cabine de lavage avec rideau et moteur Mt2 au-dessus, rampe d'évacuation.]

### 4- Description du tambour moteur

Le dessin d'ensemble (page 7/7) représente le tambour moteur qui entraine le tapis de transfert. Le mouvement à la sortie du moteur (l'arbre moteur (33)) est transmis au tambour (9) selon la chaîne de mouvement :

**(33) — Engrenage à denture externe → (14 + 19) — Engrenage à denture interne → (32 + 20 + 9)**

[Figure : 3D du tambour moteur en 1/4 de coupe (vue avant et vue arrière).]

### 5- Composants normalisés

**Anneau élastique pour arbre** (f en H13, e en h11)

| d | e | c | f | g | k |
|---|---|---|---|---|---|
| 6 | 0,7 | 12,2 | 0,8 | 5,7 | 0,45 |
| 7 | 0,8 | 13,2 | 0,9 | 6,7 | 0,45 |
| 8 | 0,8 | 15,2 | 0,9 | 7,6 | 0,6 |
| 9 | 1 | 15,4 | 1,1 | 8,6 | 0,6 |
| 10 | 1 | 17,6 | 1,1 | 9,6 | 0,6 |

**Clavette parallèle, forme A**

| d | a | b | j | k |
|---|---|---|---|---|
| de 6 à 8 inclus | 2 | 2 | d-1,2 | d+1 |
| 8 à 10 | 3 | 3 | d-1,8 | d+1,4 |
| 10 à 12 | 4 | 4 | d-2,5 | d+1,8 |
| 12 à 17 | 5 | 5 | d-3 | d+2,3 |

### 6- Nomenclature — TAMBOUR MOTEUR

(Colonnes imprimées : Rp, Nb, Désignation. Aucune matière.)

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Support fixe de gauche |
| 2 | 6 | Vis CHC |
| 3 | 1 | Flasque de gauche |
| 4 | 10 | Vis F90 |
| 5 | 1 | Câble d'alimentation |
| 6 | 1 | Boîtier de gauche |
| 7 | 1 | Raclette d'huile |
| 8 | 1 | Stator |
| 9 | 1 | Tambour |
| 10 | 1 | Ecrou à encoches |
| 11 | 1 | Rondelle frein |
| 12 | 1 | Roulement BC |
| 13 | 1 | Bague entretoise |
| 14 | 1 | Roue dentée |
| 15 | 1 | Clavette parallèle |
| 16 | 1 | Bague entretoise |
| 17 | 1 | Roulement BE |
| 18 | 1 | Anneau élastique pour alésage |
| 19 | 1 | Pignon arbré |
| 20 | 1 | Flasque de droite |
| 21 | 2 | Roulement BC |
| 22 | 1 | Anneau élastique pour arbre |
| 23 | 2 | Joint plat |
| 24 | 2 | Couvercle |
| 25 | 2 | Joint à lèvre |
| 26 | 1 | Arrêtoir |
| 27 | 1 | Vis H |
| 28 | 1 | Plaquette |
| 29 | 1 | Support fixe de droite |
| 30 | 2 | Vis H |
| 31 | 5 | Vis CHC |
| 32 | 1 | Couronne à denture intérieure |
| 33 | 1 | Arbre moteur |
| 34 | 1 | Anneau élastique pour arbre |
| 35 | 1 | Roulement BE |
| 36 | 6 | Ecrou H |
| 37 | 6 | Rondelle Grower |
| 38 | 3 | Tirant |
| 39 | 1 | Boîtier de droite |
| 40 | 1 | Anneau élastique pour alésage |
| 41 | 1 | Joint à lèvre |
| 42 | 1 | Rotor |
| 43 | 1 | Roulement BC |
| 44 | 1 | Rondelle frein |
| 45 | 1 | Ecrou à encoches |
| 46 | 2 | Joint torique |
| 47 | 1 | Joint plat |
| 48 | 1 | Bouchon à aimant |
| 49 | 1 | Anneau élastique pour arbre |
| 50 | 1 | Stop câble |

### 7- Identification des actionneurs et des capteurs

| Actions | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Détecter la présence d'un bac sur la rampe d'alimentation | - | - | z |
| Laisser passer un seul bac | Vérin double effet C2 : RC2 ; SC2 | 12M2 ; 14M2 | ℓ20 ; ℓ21 |
| Transférer le bac | Moteur 3~ Mt1 | KM1 | |
| Détecter la présence d'un bac devant le poussoir | - | - | s |
| Pousser le bac dans la cabine de lavage | Vérin double effet C1 : SC1 ; RC1 | 14M1 ; 12M1 | ℓ11 ; ℓ10 |
| Détecter la fin du maintien du bac | - | - | f |
| Permettre un jet d'eau | Electrovanne EV | KA | |
| Pivoter le bac dans les deux sens | Moteur 3~ Mt2 | KM21 ; KM22 | N=5 ; N=0 |
| Détecter la rotation d'un tour du bac | - | - | p |

### 8- Contrôle de la température de l'eau

La température de l'eau devrait être maintenue constante toute [sic] autour d'une valeur "Tc" fixée par l'opérateur. Deux solutions :

[Figure 1re solution, à base d'A.L.I : diviseur R – potentiomètre R (KR) – R sous +12V donnant Vc ; soustracteur à résistances R (entrées Vc et V3, sortie V1) ; comparateur à hystérésis (R3, R4, sortie V2) → R5 → transistor Q1 → relais RL1 (diode D) → résistance chauffante 230 V 50 Hz ; capteur C (tension Vt) → amplificateur non inverseur (R1, R2, sortie V3). Alimentation ±12V.]

[Figure 2e solution, PIC16F876A : RV1 (consigne) sur RA1, capteur C sur RA0 ; RB0–RB7 → deux décodeurs 7448 (U3, U2) et afficheurs 7 segments ; RC0 → LED D2 (R3), RC1 → LED D1 (R2), RC2 ← interrupteur Aff (R4), RC3 → Commande_RCH (R1, Q1 2N2222, relais RL1 5V, diode D3).]

RV1 : potentiomètre permettant de fixer la valeur de la température de consigne. Aff = 0 : autorise l'affichage de la température de l'eau. Aff = 1 : autorise l'affichage de la température de consigne. D1 : signale que la valeur affichée est celle de la consigne. D2 : signale que la valeur affichée est celle de la température de l'eau.

### 9- Extrait de catalogue des moteurs asynchrones marque "ABB" (régime nominal sous U = 400V)

| Pôles | Pu (KW) | Type | tr/min | η (%) | Cosφ | I (A) | Tu (Nm) |
|---|---|---|---|---|---|---|---|
| 4 | 0.25 | M3BP 71 MA | 1365 | 68.3 | 0.81 | 0.7 | 1.74 |
| 4 | 0.37 | M3BP 71 MB | 1380 | 72.4 | 0.83 | 0.9 | 2.5 |
| 4 | 0.55 | M3BP 80 MA | 1415 | 74.5 | 0.73 | 1.5 | 3.7 |
| 4 | 0.75 | M3BP 80 MD | 1430 | 81.0 | 0.73 | 1.8 | 5.0 |
| 4 | 1.1 | M3BP 90 SLB | 1435 | 83.6 | 0.80 | 2.3 | 7.3 |
| 4 | 1.5 | M3BP 90 SLD | 1430 | 84.3 | 0.83 | 3 | 10 |
| 4 | 2.2 | M3BP 100 LC | 1450 | 85.9 | 0.78 | 4.7 | 14.4 |
| 4 | 3 | M3BP 100 LD | 1450 | 86.8 | 0.79 | 6.3 | 19.7 |
| 6 | 0.25 | M3BP 71 MB | 895 | 67.2 | 0.69 | 0.77 | 2.6 |
| 6 | 0.37 | M3BP 80 MA | 915 | 71.0 | 0.69 | 1.09 | 3.8 |
| 6 | 0.55 | M3BP 80 MB | 920 | 73.9 | 0.71 | 1.51 | 5.7 |
| 6 | 0.75 | M3BP 90 SLC | 960 | 78.7 | 0.58 | 2.3 | 7.4 |
| 6 | 1.1 | M3BP 90 SLE | 930 | 78.2 | 0.66 | 3.0 | 11.2 |
| 6 | 1.5 | M3BP 100L | 950 | 82.2 | 0.69 | 3.8 | 15 |
| 6 | 2.2 | M3BP 112 MB | 950 | 82.5 | 0.69 | 5.5 | 22.1 |
| 6 | 3 | M3BP 132 SMB | 975 | 85.8 | 0.60 | 8 5 [sic : point décimal absent] | 29.3 |

### 10- Documents constructeurs

PIC16F876A (brochage) ; décodeur BCD / 7 segments 7448 (A 7, B 1, C 2, D 6, BI/RBO 4, RBI 5, LT 3 ; QA 13, QB 12, QC 11, QD 10, QE 9, QF 15, QG 14).

### Dessin d'ensemble (page 7/7, « TAMBOUR MOTEUR »)

[Figure : coupe à axe horizontal, vue F, et perspectives des boîtiers 6 (gauche) et 39 (droite). Le tambour 9 (cylindre extérieur) est fermé à gauche par le flasque 3 et à droite par le flasque 20 (vis 4, joints toriques 46) ; la couronne 32 est fixée au flasque 20 par les vis 31. Au centre, un ensemble fixe : boîtier de gauche 6, stator 8, boîtier de droite 39, assemblés par les tirants 38 (rondelles 37, écrous 36) ; 6 traverse le support fixe 1 à gauche (anneau 49, stop câble 50, câble 5 passant à l'intérieur) ; le bout droit de 39 s'engage dans le support fixe 29 (plaquette 28, vis 27, arrêtoir 26, vis 30). Les flasques tournent sur ces bouts par les roulements 21 (couvercles 24, joints 23 et 25). Arbre moteur 33 (rotor 42) en bas de l'axe central, guidé par le roulement 43 (à gauche, écrou 45 et rondelle 44) et le roulement 35 (à droite, anneaux 34 et 40, joint 41) ; son extrémité droite est un pignon taillé qui engrène AU-DESSUS avec la roue 14. Le pignon arbré 19 est AU-DESSUS de l'arbre moteur : de gauche à droite écrou 10, rondelle 11, roulement 12, bague 13, roue 14 (clavette 15), bague 16, roulement 17 (anneau 18), denture de 19 engrenant avec la couronne intérieure 32. Raclette d'huile 7 en haut ; bouchon à aimant 48 (joint 47) sur le flasque 3.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle et technologique

Se référer au dessin d'ensemble du tambour moteur et à sa nomenclature.

**1-1** Compléter le tableau des assemblages suivants : [dessin indispensable]

| Assemblages | Mise en position | Maintien en position |
|---|---|---|
| 14 / 19 | …… | …… |
| 6 / 8 / 39 | …… | …… |
| 24 / 20 | …… | …… |

**1-2** Justifier la présence du méplat sur le bout du boitier de droite (39). [faisable]

**1-3** Placer les repères des pièces (6, 9, 14, 19, 20, 32, 33, 39, 42) dans les classes d'équivalence correspondantes suivantes et terminer le graphe de liaisons du tambour moteur. [faisable]

A = { …… } ; B = { …… } ; C = { …… } ; D = { …… }

[Figure : chaque classe est accompagnée d'une vue 3D : A = rotor avec son arbre et ses roulements ; B = ensemble central fixe (boîtiers, supports) ; C = arbre intermédiaire avec roue et pignon ; D = tambour avec ses flasques. Graphe imprimé : A — B « Pivot » ; A — C « Linéaire rectiligne » ; D sans liaison tracée.]

**1-4** Compléter le schéma cinématique ci-dessous. [dessin indispensable]

[Figure : schéma cinématique. D = tambour (les deux traits horizontaux haut et bas) portant la couronne ; A = arbre moteur sortant du moteur (moteur lié au bâti), avec un pignon ; B = axe fixe lié au bâti à droite ; C = arbre intermédiaire. Trois liaisons à compléter (bulles) : entre A et C (sur l'axe A), entre C et B (support de C), entre B et D. Au-dessus, C porte la roue en prise avec le pignon de A et le pignon en prise avec la couronne de D.]

### 2. Etude de transmission de mouvement

On donne : vitesse de rotation du moteur **NM = 950 tr/min** ; engrenage (33,14) : **m1 = 1,5 mm**, **Z33 = 10 dents** ; engrenage (19,32) : **m2 = 2 mm** ; entraxe **a33-14 = a19-32 = 33 mm** ; rapport de l'engrenage (19,32) : **r19-32 = 4/15** ; rapport de réduction entre l'arbre (33) du moteur et le tambour (9) : **rg = 4/51**.

**2-1** Calculer les nombres de dents Z14, Z19 et Z32. Z14 = …… ; Z19 = …… ; Z32 = …… [faisable]

**2-2** Calculer la vitesse de rotation du tambour (9). N9 = …… [faisable]

**2-3** Calculer la vitesse linéaire de la bande du convoyeur sachant que le diamètre du tambour **D = 140 mm**. V9 = …… m/s [faisable]

### 3. Résistance des matériaux

On suppose que l'arbre (33) du moteur, de section circulaire pleine, est sollicité à la torsion simple ; on se propose de vérifier son diamètre. On donne : puissance du moteur **PM = 750 W** à **NM = 950 tr/min** ; limite élastique au glissement **Reg = 270 N/mm²** ; coefficient de sécurité **s = 3**.

**3-1** Calculer le couple sur l'arbre (33). Cm = …… [faisable]

**3-2** Vérifier si l'arbre moteur (33), ayant un diamètre minimal **d = 12 mm**, respecte la condition de résistance à la torsion. [faisable]

### 4. Cotation fonctionnelle

[Figure : coupe de l'arbre intermédiaire (axe horizontal) : de gauche à droite 39 (boîtier), écrou 10, rondelle 11, roulement 12, bague 13, roue 14 clavetée, bague 16, roulement 17 à deux rangées dans le logement de 39, anneau 18, denture de 19. Condition **A** (flèche vers la droite) : de la face du fond du logement de 39 (à gauche) à l'extrémité gauche de l'arbre 19 (à droite). Condition **B** (flèche vers la droite) : de la face droite de la bague extérieure du roulement 17 à la face gauche de l'anneau 18. Trois cotes « Ø …… » : la première sur la portée de l'arbre 19 sous la roue 14, la deuxième au contact bague extérieure de 17 / logement de 39, la troisième au contact bague intérieure de 17 / arbre 19.]

**4-1** Indiquer si la condition **A** représentée est à sa position mini ou maxi ; justifier votre réponse. [dessin indispensable]

**4-2** Tracer les chaînes de cotes installant les conditions A…… et B. [dessin indispensable]

**4-3** Compléter l'ajustement de montage de la roue dentée (14). [faisable]

**4-4** Compléter les tolérances de montage du roulement (17). [faisable]

### 5. Assemblage du pignon moteur avec l'arbre (33)

Pour des raisons technico-économiques, on envisage de modifier la forme de l'arbre moteur (33) et d'utiliser un pignon rapporté.

**5-1** Compléter la liaison encastrement du pignon avec l'arbre moteur (33) en utilisant les composants normalisés fournis au dossier technique. [dessin indispensable]

**5-2** Compléter la vue de gauche en coupe C-C sans détails cachés. [dessin indispensable]

[Figure : pignon rapporté en demi-coupe sur le bout de l'arbre, plan de coupe C-C au milieu de la denture ; échelle 2:1.]

### 6. Dessin de définition du pignon arbré (19)

En se référant au dessin d'ensemble, compléter, à l'échelle du dessin donné, le dessin de définition du pignon arbré (19) par : [dessin indispensable]
- la vue de face ;
- la section sortie B-B ;
- les spécifications géométriques relatives aux portées des roulements (12 et 17) et de la roue dentée (14) ;
- la rugosité de la portée du roulement (17).

[Figure : pignon arbré avec rainure de clavette, référence A sur l'épaulement central, trois cadres de tolérance (symbole à compléter, référence A), B-B au bout gauche.]

## Partie B — Génie électrique

### 1- Etude du GRAFCET

En se référant aux pages 2/7 et 4/7, compléter le GRAFCET d'amenage et le GRAFCET de lavage d'un point de vue de la partie commande.

[Figure — Amenage : 10 → X1.z → divergence en ET : 11 (……) → z̄.ℓ20 → 12 (……) → …… → 13 ; et 14 (KM1) → …… → 15 (……) → …… → 16 (……) → …… → 17 ; convergence → =1 → 18 → X2 → retour à 10.]

[Figure — Lavage : 30 → X3.F.p → 31 (KM21, KA) → p̄ → 32 (……, KA) → …… → 33 (……, KA) ; reprise « N<5 » vers 31 ou « …… » → 34 (KM22, KA) → …… → 35 (……, KA) → p → 36 (N=N-1, KA) ; reprise « …… » vers 34 ou « N=0 » → 37 → X4 → retour à 30.]

### 2- Gestion de la température de l'eau

#### 2-1 Par A.L.I (schéma page 5/7)

- **a-** Exprimer Vc en fonction de Vcc et k. [Figure : Vcc = 12V, R, potentiomètre R (partie k.R), R.]
- **b-** Déduire les valeurs limites Vcmin et Vcmax pour (0 ≤ k ≤ 1).
- **c-** Donner l'expression de V1 en fonction de Vc et V3. [Figure : soustracteur à quatre résistances R.]
- **d-** Exprimer V3 en fonction de R1, R2 et Vt. [Figure : amplificateur non inverseur.]
- **e-** Déduire la relation V3 = f(Vt) lorsque R1 = 9.R2.
- **f-** Les tensions seuils Vh = 0,5V et Vb = -0,5V. Tracer l'évolution de V2 en fonction de V1 sachant que ±Vsat = ±12V. [Figure : comparateur à hystérésis (R3, R4) et quadrillage V2 (±12V) / V1 (graduations -0,2 et 0,2).]
- **g-** Sachant que Vc = 6V et Vt = 0,01.θs, montrer que θs s'écrit sous la forme θs = 10.(6 – V1).
- **h-** Déduire de la question "g" les valeurs seuils de la température θs pour les deux cas V1 = Vh et V1 = Vb.

#### 2-2 Par microcontrôleur

- **a-** Compléter les instructions ❶ et ❷ du programme sachant que les broches non connectées sont considérées comme des entrées.
- **b-** Les résultats de la conversion analogique/numérique (N) du 16F876A sont obtenus sur 10 bits, N varie entre 0 et 1023 pour une tension de consigne variable de 0 à 5V. La tension (Uc) image de la consigne est appliquée sur RA1 et celle de la température de l'eau (Ue) sur RA0. Compléter les instructions ❸ et ❹.
- **c-** La température de la consigne est réglable entre 20 et 80°C. Pour N=0 on a Tc = 20°C et pour N=1023 on aura Tc = 80°C. La relation s'écrit Tc = a.N + b. Déterminer a et b et compléter l'instruction ❺.
- **d-** La résistance chauffante est mise sous tension pour Te < Tc - 5 et mise hors tension pour Te > Tc + 5. Compléter les instructions ❻ et ❼.

```
program C_temp;
var
 Aff:sbit at RC2_bit; // Commutateur
 Capteur:sbit at RA0_bit;
 LED1:sbit at RC1_bit;
 LED2:sbit at RC0_bit;
 Commande_RCH: sbit at RC3_bit;
 Uc , Ue : real;
 Tc,Tcd,Tcu,Te,Teu,Ted : byte ;
begin
  ADCON1:=$80; // Configuration du registre
      trisa:=$ff;
❶ trisb:=$........;
❷ trisc:=$........;
 while true do
  begin
   // Consigne température
❸  Uc := adc_read(......);
   // Température de l'eau
❹  Ue := adc_read(....);
     Te := (Ue * 99)/1023 ;
     Teu:=(Te mod 10); // Unités
     Ted:=(Te div 10); // Dizaines
❺   Tc:= ..............................;
     Tcu:=(Tc mod 10); // Unités
     Tcd:=(Tc div 10); // Dizaines
   // Affichage
   if Aff=1 then
    begin
     portb:= Tcd + Tcu*16;
     LED1:=1;
     LED2:=0;
    end
   else
    begin
     portb:= Ted + Teu*16;
     LED1:=0;
     LED2:=1;
    end;
   // Commande de la résistance chauffante
❻   if ................ then Commande_RCH:=1;
❼   if ................ then Commande_RCH:=0;
  end;
end.
```

### 3- Etude du moteur asynchrone triphasé

Réseau disponible 230 / 400 V ; 50 Hz. On désire avoir un couple utile **Tu = 7,4 Nm** pour une vitesse de rotation **n = 960 tr/min**.
- **3-1** Choisir dans l'extrait de catalogue "ABB" (page 6/7) le type du moteur qui convient.
- **3-2** Ecrire l'expression du rendement en pourcent η(%).
- **3-3** Calculer la puissance active qu'absorbe le moteur en régime nominal.
- **3-4** Pour mesurer cette puissance on a utilisé la méthode des deux wattmètres. Compléter le tableau (nom, grandeur, valeur, unité pour A, W1, W2, V ; W1 : valeur imprimée 790 W ; « les indications sont celles du constructeur »). [Figure : W1 et ampèremètre sur Ph1, W2 sur Ph2, voltmètre entre Ph2 et Ph3, moteur M 3~.]
- **3-5** Le moteur couplé directement sur le réseau, un seul sens de rotation : compléter le circuit de commande par les désignations des appareils (S1 : bouton arrêt ; S2 : bouton marche ; KM : bobine ; F : contact du relais thermique ; Q1 : sectionneur à fusible ; 1KM : contact auxiliaire de KM). [Figure : Ph1 – contact 13-14 à fusible – 95-96 – bouton à ouverture – bouton à fermeture en parallèle avec 13-14 – bobine A1-A2 – Ph2.]
