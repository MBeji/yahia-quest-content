---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2014
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2014-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2014-principale.pdf"
consulte_le: 2026-12-23
sha256: c6f89ab8a1770f1afec8a05baba1a404b9c64f09b24aa431cfc99e13eb62844e
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · SESSION PRINCIPALE · EXAMEN DU BACCALAUREAT, SESSION DE JUIN 2014 · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : aucune documentation n'est autorisée. La calculatrice non programmable est permise. »
>
> Système : **INSTALLATION DE STOCKAGE DE BLE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I- Présentation

L'installation permet de stocker du blé tout en préservant les qualités originales des grains. Elle est principalement constituée des unités suivantes :
- unité de chargement/déchargement ;
- unité de dépoussiérage/séparation ;
- unité de stockage.

[Figure 1 : camions Ca1 (à charger) et Ca2 (déchargeant dans la trémie) ; EV1 sous la trémie ; vis transporteuse V_T inclinée (moteur Mo) montant vers le tamis, avec aspirateur ; EV2 ; élévateur à godets vertical E1 ; EV3 en haut, vers les convoyeurs C1 et C2 (EV4, EV5, EV6 vers les silos S1 à S4) ou « vers le chargement » ; sous les silos EV7 à EV10, convoyeurs C3 et C4 ramenant à l'élévateur.]

### II- Fonctionnement

**1- Description.** Le blé transporté par le camion (Ca2) à l'unité de chargement/déchargement est déchargé dans la trémie, puis acheminé vers le tamis de l'unité de dépoussiérage/séparation à travers l'électrovanne (EV1) par la vis transporteuse (V_T).
L'ouverture de l'électrovanne (EV2) permet d'amener les grains dépoussiérés et séparés des impuretés par l'élévateur à godets (E1) vers l'électrovanne (EV3). Cette électrovanne permet de diriger les grains :
- soit vers les silos (S1, S2, S3, et S4) de l'unité de stockage à l'aide des convoyeurs (C1 et C2) et les électrovannes (EV4, EV5 et EV6) ;
- soit vers l'unité de chargement/déchargement pour charger le camion (Ca1).

Le chargement du camion (Ca1) peut se faire aussi à partir des silos à travers les électrovannes (EV7, EV8, EV9 et EV10), les convoyeurs (C3 et C4), l'électrovanne (EV2), l'élévateur à godets (E1) et l'électrovanne (EV3).

**2- Gestion de remplissage des silos**

| Remplissage | Fonctionnement |
|---|---|
| Silo S1 | Fonctionnement simultané des électrovannes EV3 et EV4 |
| Silo S2 | Fonctionnement simultané des électrovannes EV3, EV5 et du convoyeur C1 |
| Silo S3 | Fonctionnement simultané des électrovannes EV3, EV6 et du convoyeur C1 |
| Silo S4 | Fonctionnement simultané de l'électrovanne EV3 et des convoyeurs C1, C2 |

La priorité de remplissage des silos est donnée au silo S1 puis S2 puis S3 et enfin S4. Le remplissage de chaque silo ne peut être autorisé que si le ou les silos qui le précèdent sont remplis.

**3- Tableau d'identification des entrées et des sorties**

| Entrées | | Sorties |
|---|---|---|
| S1p : silo S1 plein | S3p : silo S3 plein | Electrovanne EV3 : KA32 |
| S1v : silo S1 non plein | S3v : silo S3 non plein | Electrovanne EV4 : KA4 |
| S2p : silo S2 plein | S4p : silo S4 plein | Electrovanne EV5 : KA5 |
| S2v : silo S2 non plein | S4v : silo S4 non plein | Electrovanne EV6 : KA6 |
| DB = 1 : il y a un débit d'arrivée de blé | | Convoyeur C1 : KM1 |
| DB = 0 : pas de débit d'arrivée de blé | | Convoyeur C2 : KM2 |
| Cc = 1 : remplissage des silos | | |

**4- Gestion des entrées/sorties des camions.** Le système de gestion permet d'autoriser ou d'interdire l'entrée des camions de façon que le nombre de camions admis ne dépasse pas le nombre fixé à l'avance par l'opérateur.

[Figure 2 : voie contrôlée avec deux barrières émetteur/récepteur « a » puis « b » (dans le sens d'entrée) et deux voyants. Signaux : camion entrant, a monte avant b ; camion sortant, b monte avant a. Récepteurs → circuit de mise en forme → compteur/décompteur binaire modulo 16 (chargé par le « Mot N » du clavier) → Mot A → comparateur avec Mot B (clavier) : A < B « Voyant vert », A = B « Voyant rouge ».]
N.B : la voie contrôlée permet le passage d'un seul camion dans un sens ou dans l'autre. Sachant qu'en entrant ou en sortant du lieu, le camion passera forcément devant les deux capteurs "a" et "b" à la fois à un moment donné.
A partir d'un clavier, l'opérateur charge le compteur par le nombre "Mot N" de camions déjà existants à l'intérieur de la cour. Puis, il fixe le nombre maximum de camions admis dans la cour "Mot B". Le "mot A", sortie du compteur/décompteur, est comparé au "mot B".

**b- Solution à base de microcontrôleur** (PIC16F84A).
[Figure 3 : RA0 → T1 (relais, voyant vert) et, à travers un inverseur, → T2 (voyant rouge) ; RA1–RA4 ← interrupteurs B0–B3 (résistances R2–R5 à la masse), affichés sur B(16) ; RB0–RB3 → afficheur A(16) ; RB4 ← bouton PE (R6) ; RB5 ← signal a ; RB6 ← signal b ; RB7 ← Q d'une bascule D 4013 (D = a, H = b) ; capteurs a et b mis en forme par 40106 puis inverseurs. PE : bouton de chargement du "mot N".]

**5- Contrôle de la température du blé dans les silos.** La conservation du blé nécessite une température à l'intérieur des silos comprise entre 8°C et 24°C. On utilise un capteur "LM35DZ" alimentant une carte de contrôle permettant de signaler l'atteinte de la limite maximale 24°C et de la limite minimale 8°C.

[Figure 4 : caractéristique U_T(mV) = f(T en °C), droite passant par l'origine et par le point (25 ; 50) [sic : valeur lue telle quelle, peu cohérente avec les tensions de référence du montage]. LM35DZ (+5 V) → U_T → A.L.I.1 non inverseur (R à la masse, résistance variable 9R en contre-réaction, courant i), sortie U_T1 ; A.L.I.2 (+ : U_T1 ; − : Uréf1 issue du diviseur R2 (haut, variable) / R1 (bas) sous +12 V) → Us1 → R3, LED1 ; A.L.I.3 (− : U_T1 ; + : Uréf2) → Us2 → R4, LED2. A.L.I.1 alimenté en ±12 V, A.L.I.2 et 3 en +12 V / 0. R1 = 1 KΩ ; Uréf2 = 0,8 V.]

### 6- Remplissage des silos (élévateur)

Le remplissage des silos est assuré par un élévateur à godets. Les godets remplis de grains sont élevés par la sangle puis déversés à l'entrée de l'électrovanne EV3. La motorisation de l'élévateur (voir schéma ci-contre et dessin d'ensemble page 6/6) comprend :
- un moteur électrique M2 ;
- un réducteur ;
- un renvoi d'angle ;
- un accouplement élastique ;
- un tambour supérieur (moteur).

[Figure : élévateur — tambour supérieur moteur, tambour inférieur, sangle portant les godets, racleur, rouleaux de stabilisation, goulotte de chargement (remplissage par piochage), déchargement par force centrifuge ; schéma : M2 → réducteur et renvoi d'angle → accouplement → palier → tambour supérieur, sangle, tambour inférieur.]

### 7- Nomenclature

(Aucune matière indiquée.)

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 1 | Pignon moteur |
| 3 | 1 | Roue dentée |
| 4 | 1 | Roulement à deux rangées de billes BE |
| 5 | 1 | Pignon arbré |
| 6 | 1 | Anneau élastique pour alésage |
| 7 | 1 | Couronne à denture intérieure |
| 8 | 1 | Jante |
| 9 | 8 | Vis à tête hexagonale |
| 10 | 1 | Clavette parallèle, forme A |
| 11 | 5 | Vis à tête hexagonale |
| 12 | 2 | Coussinet à collerette |
| 13 | 1 | Arbre intermédiaire |
| 14 | 1 | Cales de réglage |
| 15 | 1 | Roue conique |
| 16 | 1 | Vis à tête hexagonale |
| 17 | 1 | Anneau élastique pour arbre |
| 18 | 1 | Roue conique |
| 19 | 1 | Coussinet à collerette |
| 20 | 1 | Coussinet à collerette |
| 21 | 1 | Arbre de sortie |
| 22 | 1 | Plateau |
| 23 | 1 | Vis à tête hexagonale |
| 24 | 1 | Rondelle plate |
| 25 | 1 | Clavette parallèle, forme A |
| 26 | 2 | Bouchon |
| 27 | 1 | Carter du renvoi |
| 28 | 5 | Pied de positionnement |
| 29 | 1 | Carter intermédiaire |
| 30 | 1 | Carter primaire |
| 31 | 1 | Vis à tête hexagonale |
| 32 | 1 | Semelle |

**Composants normalisés : écrou à encoches et rondelle frein**
[Figure : rondelle frein (cotes d1, E, S, G, languettes à 25°) et écrou à encoches (d, D, B, S, t = S/2, chanfrein 30°).]

| d | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| M20 | 32 | 6 | 4 | 18.5 | 4 | 1 |
| M25 | 38 | 7 | 5 | 23 | 5 | 1.25 |
| M30 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |
| M35 | 52 | 8 | 5 | 32.5 | 6 | 1.25 |

### 8- Documents constructeurs

**a- Compteur/décompteur binaire synchrone 4 bits « 40193 »** : CTRDIV 16 — CLR (14), UP (5), DOWN (4), LOAD barré (11), CO barré (12), BO barré (13), A (15), B (1), C (10), D (9), QA (3), QB (2), QC (6), QD (7) ; DIL 16, Vcc 16, GND 8.

| UP | DOWN | LOAD barré | CLR | Fonction du circuit |
|---|---|---|---|---|
| front montant | 1 | 1 | 0 | Comptage |
| front descendant | 1 | 1 | 0 | Bloqué |
| 1 | front montant | 1 | 0 | Décomptage |
| 1 | front descendant | 1 | 0 | Bloqué |
| X | X | 0 | 0 | Chargement des entrées A, B, C et D |
| X | X | X | 1 | Remise à zéro |

**b- Comparateur 4 bits « 4585 »** : entrées A0–A3, B0–B3, cascade I(A<B), I(A=B), I(A>B) ; sorties QA>B, QA=B, QA<B ; Vcc 16, GND 8.

| A3.B3 | A2.B2 | A1.B1 | A0.B0 | I A>B | I A<B | I A=B | Q A>B | Q A<B | Q A=B |
|---|---|---|---|---|---|---|---|---|---|
| A3>B3 | X | X | X | 1 | X | X | 1 | 0 | 0 |
| A3<B3 | X | X | X | X | X | X | 0 | 1 | 0 |
| A3=B3 | A2>B2 | X | X | 1 | X | X | 1 | 0 | 0 |
| A3=B3 | A2<B2 | X | X | X | X | X | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1>B1 | X | 1 | X | X | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1<B1 | X | X | X | X | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0>B0 | 1 | X | X | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0<B0 | X | X | X | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | X | 0 | 1 | 0 | 0 | 1 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | X | 1 | 0 | 0 | 1 | 0 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | X | 1 | 1 | 0 | 1 | 1 |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | 0 | 0 | 0 | 0 | 0 | 0 |

**c- Moteurs asynchrones triphasés**

| Type | Puissance nominale Pu (KW) | Vitesse nominale n' (tr.min⁻¹) | Couple nominal Tu (N.m) | Courant nominal I (A) |
|---|---|---|---|---|
| FLS 100 LK | 1,1 | 720 | 14,6 | 3,8 |
| FLS 112 M | 1,5 | 725 | 19,8 | 4,8 |
| FLS 132 S | 2,2 | 715 | 29,4 | 7,2 |
| FLS 132 M | 3 | 705 | 40,6 | 9,1 |
| FLS160MA | 4 | 710 | 53,8 | 11,3 |

### Dessin d'ensemble (page 6/6)

[Figure — « Motorisation de l'élévateur », une coupe et une perspective. Moteur M2 en bas, arbre à axe vertical ; renvoi d'angle en haut, sortie horizontale vers la droite.
Arbre moteur 01 avec pignon moteur 02 (vis en bout) qui engrène extérieurement avec la roue 03, située à gauche. La roue 03 (clavetée, écrou à encoches et rondelle frein) est sur le pignon arbré 05, guidé par le roulement à deux rangées de billes 04 (anneau élastique 06) dans le carter primaire 30. Le pignon de 05 engrène intérieurement avec la couronne 07, fixée à la jante 08 par les vis 9 ; 08 est clavetée (10) sur l'arbre intermédiaire 13 (rondelle et vis 31 en bout). 13 est guidé par deux coussinets à collerette 12 dans le carter intermédiaire 29. En haut de 13 : roue conique 15 (cales 14, clavette, rondelle, vis 16) engrenant avec la roue conique 18 montée sur l'arbre de sortie 21 (clavette, anneau élastique 17). 21 est guidé par les coussinets 19 et 20 dans le carter du renvoi 27 ; joint d'étanchéité côté sortie. En bout de 21 : plateau 22 (clavette 25, rondelle plate 24, vis 23) portant des goujons d'accouplement.
Autres : bouchons 26, pieds de positionnement 28, vis 11 (27 sur 29), semelle 32 (côté moteur).]

## Partie A — Génie mécanique

### 1. Etude fonctionnelle

L'étude se rapporte au dispositif d'entraînement de l'élévateur à godets (E1). En se référant aux pages (4/6 et 6/6) du dossier technique :

**1-1** Compléter le diagramme **F.A.S.T** descriptif relatif à la fonction FT1 en indiquant les fonctions techniques et les composants manquants.

| Repère | Fonction technique | Composants |
|---|---|---|
| FT1 | Entraîner en rotation le tambour supérieur | |
| FT11 | Convertir l'énergie électrique en énergie mécanique | Moteur électrique M2 |
| FT12 | Transmettre le mouvement de l'arbre moteur (1) à l'arbre de sortie (21) | (FT121 à FT126) |
| FT121 | Transmettre le mouvement de l'arbre moteur (01) au pignon arbré (05) | ………… |
| FT122 | Guider le pignon arbré (05) en rotation. | Roulement à deux rangées (04) |
| FT123 | Transmettre le mouvement du pignon arbré (05) à l'arbre (13) | ………… |
| FT124 | ………… | Deux coussinets à collerette (12) |
| FT125 | Transmettre le mouvement de l'arbre (13) à l'arbre (21) | ………… |
| FT126 | Guider l'arbre de sortie (21) en rotation. | ………… |
| FT13 | Accoupler l'arbre (21) au tambour moteur. | |

- composants de FT121 [faisable]
- composants de FT123 [faisable]
- fonction FT124 [faisable]
- composants de FT125 [faisable]
- composants de FT126 [faisable]

**1-2** Indiquer les éléments assurant la mise et le maintien en position des assemblages (22)-(21) et (27)-(29).

| | Mise en position | Maintien en position |
|---|---|---|
| Assemblage du plateau (22) avec l'arbre (21) | ………… | ………… |
| Assemblage du carter du renvoi (27) avec le carter intermédiaire (29) | ………… | ………… |

[dessin indispensable]

**1-3** Compléter le schéma cinématique ci-contre en indiquant les symboles des liaisons ainsi que les repères des composants. [dessin indispensable]

[Figure : schéma cinématique. En bas, moteur M, arbre vertical guidé par un pivot, portant un pignon (repère ……) engrenant extérieurement avec une roue à gauche (repère ……) ; liaison à compléter (ellipse) sur l'arbre de cette roue ; au-dessus, pivot, puis un pignon (repère ……) engrenant intérieurement avec une couronne (repère ……) ; liaison à compléter entre la couronne et la roue conique ; engrenage conique (deux repères ……) ; liaison à compléter sur l'arbre de sortie 21, puis accouplement, pivot et tambour. Bâti repéré 32-30-29-27.]

### 2. Calcul de vérification

#### 2-1 Choix du moteur

Le cahier des charges fonctionnel impose une vitesse maximale de déplacement des godets **V_max = 1.5 m/s**. L'objectif est de vérifier si le moteur M2 choisi par le constructeur répond à cette condition.

On donne :
- diamètre du tambour moteur **D = 800 mm** ;
- pignon (02) et roue (03) de rapport : **r1 = 0.2** ;
- pignon arbré (05) et roue intérieure (07) de : module de denture **m = 2 mm** ; entraxe **a5-7 = 82 mm** ; nombre de dents **Z5 = 24 dents** ;
- engrenage conique (15-18) de rapport : **r3 = 1** ;
- vitesse de rotation du moteur M2 : **Nm = 750 tr/min**.

- a- Calculer la vitesse de rotation de l'arbre (21) qui correspond au déplacement des godets à la vitesse maximale. N21 = …… [faisable]
- b- Calculer le nombre de dents Z7 et déduire le rapport de réduction r2 de l'engrenage (Z7 - Z5). Z7 = …… ; r2 = …… [faisable]
- c- Calculer le rapport global de réduction rg du réducteur. rg = …… [faisable]
- d- Calculer la vitesse de rotation de l'arbre moteur (1). N1 = …… [faisable]
- e- Vérifier si la vitesse du moteur choisi répond à la condition du cahier des charges fonctionnel. [faisable]
- f- Calculer alors la vitesse réelle du déplacement des godets. Vr = …… [faisable]

#### 2-2 Vérification de la résistance de l'arbre de sortie (21)

Le moteur M2 développe une puissance **Pm = 2.2 KW**. Le rendement du réducteur est **η = 0.7**.

- a- Calculer le couple appliqué sur l'arbre de sortie (21). On prendra pour cette question **N21 = 33 tr/min**. C21 = …… [faisable]
- b- L'arbre (21) est assimilé à une poutre cylindrique de section pleine, de diamètre **d = 30 mm** dont le matériau est de résistance pratique au glissement **Rpg = 90 N/mm²**, sollicitée à la torsion simple.
  - b-1 Calculer la contrainte tangentielle maximale ‖τmax‖. [faisable]
  - b-2 Vérifier si l'arbre de sortie (21) résiste en toute sécurité au couple qui lui est appliqué. [faisable]

### 3. Cotation fonctionnelle

Tracer les chaînes de cotes installant les conditions **A_min** et **B**. [dessin indispensable]

[Figure : coupe partielle (03, 30, 04, 05, 06, 07, 08, 09, 29, 10, 11, 12, 13, 14, 15, 33, 16) [sic : le repère 33 ne figure pas dans la nomenclature]. Arbre 13 horizontal sur cette vue. Condition **A_min** (flèche vers la droite) : de la face d'extrémité droite de la denture de 05 (surface de gauche) à la face en regard de la jante 08 (surface de droite). Condition **B** (flèche vers la droite) : en bout de 13, à l'intérieur du trou taraudé : d'une surface de 13 (fond du taraudage) à l'extrémité de la vis 16.]

### 4. Etude du guidage de l'arbre de sortie (21)

Pour améliorer la qualité du guidage en rotation de l'arbre (21), le constructeur propose de remplacer les deux coussinets à collerettes (20) et (19) par deux roulements à une rangée de billes à contact oblique **R1** et **R2**. En se référant à l'image et à l'échelle du dessin :
- a- Compléter le montage des roulements R1 et R2. [dessin indispensable]
- b- Placer les tolérances nécessaires au bon fonctionnement du mécanisme. [dessin indispensable]

[Figure : coupe à compléter : roue conique 18 à gauche sur l'arbre 21, boîtier dans le carter repéré « 26 » [sic : 26 désigne les bouchons dans la nomenclature], R2 à gauche (côté roue), R1 à droite (côté plateau), filetage et joint à lèvres à droite ; perspective avec 21, 18, boîtier, 26, 22.]

## Partie B — Génie électrique

### 1- Gestion de remplissage des silos

En se référant aux pages 1/6 et 2/6, compléter le GRAFCET d'un point de vue de la partie commande relatif au cycle de remplissage des silos.

[Figure : 10 (initiale) → Cc.DB → 11 → divergence en OU : S1v → 12 « KA32, KA4 » → …… ; …… → 13 « ……, ……, …… » → S2p + DBbarre ; S1p.S2p.S3v → 14 « ……, ……, …… » → …… ; …… → 15 « ……, ……, …… » → …… ; convergence → 16 → Cc.DB (retour vers 11) ou …… (retour vers 10).]

### 2- Gestion des entrées/sorties des camions

Le circuit « 40193 » compte les camions entrants ou décompte les camions sortants selon les signaux émis par les capteurs "a" et "b" (figure 2, page 2/6). Le circuit « 4585 » compare le nombre (A(16)) des camions entrants/sortants au nombre (B(16)) des camions autorisés à entrer fixé par l'opérateur : voyant vert lorsque A<B, voyant rouge lorsque A=B.

**a-** En se référant aux documents constructeurs du circuit 40193 (page 5/6), compléter le chronogramme et indiquer le mode de fonctionnement. [Figure : chronogramme CLR, LOAD, A, B, C, D, UP, DOWN, QA (tracé en partie), QB, QC, QD ; CLEAR (0), LOAD (…), deux phases à nommer.]

**b-** Compléter le schéma de câblage du module de gestion des entrées/sorties des camions (circuits 40193 et 4585). [Figure : capteurs a et b mis en forme, bouton PE (entrée de chargement), clavier B0–B3, 40193, 4585, deux voyants par relais (T1 voyant rouge, T2 voyant vert).]

**c- Solution à base de PIC 16F84A** (figure 3, page 3/6) : compléter le programme en Mikropascal.

```
program gestion des camions;                              // Commentaires
var A, B, fronta:integer;                                 //déclaration des variables
begin                                                     //programmation des directions des bits des ports A et B,
trisa:=……; trisb:=……;                                     //initialisation des ports A et B
portb:=0; porta.0……;
while true do                                             //boucle infinie
  begin
if …… then A:=B;                                          //charger le compteur (PE=1)
if (portb.5=0) and (portb.6=0) then fronta:=1;            //activer un front montant
if (portb.5=1) and (portb.6=1) and (portb.7=1) and (fronta=1) then   //programmation de l'incrémentation du compteur
  begin
  A:=A+1; fronta:=0;
  end;
if (portb.5=1) and (portb.6=1) and (portb.7=0) and (fronta=1) then   //programmation de la décrémentation du compteur
  begin
  A :=……; fronta:=……;
  end;
if A>15 then A……; if A<0 then A:=15;                      //modulo compteur (16)
B:=porta.1+2*porta.2+4*porta.3+8*porta.4;                 //affectation de B
portb:=A;                                                 //affichage de A
if A<B then …… else ……;                                   //affectation d'un voyant vert
  end;                                                    //fin boucle
end.                                                      //fin programme
```

### 3- Etude du module de contrôle de la température du blé

En se référant à la figure 4 (page 3/6) et à la caractéristique U_T = f(T) :
- a- exprimer la tension U_T en fonction de la température T ;
- b- exprimer U_T1 en fonction de U_T ;
- c- déterminer la valeur de la tension de sortie U_T du capteur quand T = 8°C ;
- d- exprimer la tension de référence Uréf1 en fonction de R1, R2 ;
- e- déduire la valeur de R2 pour avoir Uréf1 = 2,4 V ;
- f- compléter le tableau (lignes T > 24, 8 < T < 24, T < 8 ; colonnes U_T1, Us1, Us2, état LED1, état LED2).

### 4- Etude du moteur d'entraînement de l'élévateur à godets

**4-1** Pour entraîner les godets à une vitesse linéaire de 1,5 m/s, le moteur M2 doit tourner à une vitesse d'environ 710 tr/mn et développer un couple utile proche de 28 Nm.
- a- Choisir le type du moteur parmi ceux du tableau de la page 5/6.
- b- Relever la puissance utile du moteur choisi et l'intensité du courant nominal.
- c- Ce moteur est branché au réseau triphasé 230 / 400V ; 50Hz. Déterminer le nombre de pôles du stator.
- d- Sur la plaque signalétique est écrit 400 / 690V. Quel est le couplage des enroulements du stator ?
- e- Ce moteur tourne dans un seul sens de rotation, compléter son circuit de puissance et le tableau (Q : sectionneur porte fusibles, fonction …… ; F : relais thermique, fonction …… ; KM1 : nom ……, fonction ……). [Figure : L1, L2, L3, Q à compléter, KM1, F à compléter, moteur M 3~ (U, V, W).]

**4-2** En régime de fonctionnement à 3/4 de la charge nominale sous la tension U = 400V, la méthode des deux wattmètres a donné : P1 = 2145 W ; P2 = 140 W. On rappelle que la puissance réactive est Q = 1,732(P1 − P2).
- a- Déterminer la puissance active absorbée.
- b- Déterminer la puissance réactive absorbée.
- c- Déterminer le facteur de puissance et le courant absorbé.
- d- Déterminer le rendement du moteur si n' = 720 tr/min et Tu = 22 N.m.
