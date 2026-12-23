---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2019
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2019-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2019-principale.pdf"
consulte_le: 2026-12-23
sha256: 549c050540d233823a8e884e6a2816de3285bd91978c47eeb5f54e3101f5e250
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2019 · Session principale · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **UNITÉ DE FABRICATION DE FÛTS**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I. Présentation
Après peinture et séchage, les éléments de fûts (fond et flanc) seront assemblés et sertis dans l'unité de fabrication de fûts (figure 1). Selon les besoins, les fûts sont fabriqués en gamme standard ou en séries spéciales.

[Figure 1 : photo d'un fût, avec Couvercle, Flanc, Fond.]

### II. Poste d'assemblage et de sertissage

**1. Fonctionnement.** Ce poste (figure 2) permet l'assemblage et le sertissage entre le flanc et le fond (figure 3) selon les étapes suivantes :
- Mise du fond et du flanc sur le plateau d'entrainement ;
- Maintien de l'ensemble (fond, flanc et plateau d'entrainement) par le plateau presseur ;
- Rotation de cet ensemble dans le sens trigonométrique à l'aide d'un moteur plateau MP non représenté ;
- Préformage assuré par la molette de préformage ;
- Injection de la colle pour l'étanchéité du fût assurée par la buse d'injection ;
- Sertissage assuré par la molette de finition ;
- Recul des deux molettes ;
- Arrêt du moteur électrique ;
- Montée du plateau presseur ;
- Evacuation du fût.

[Figure 2 : vue 3D du poste : vérin presseur C1 et plateau presseur en haut, plateau d'entrainement sur le bâti, vérin de sertissage C3 avec molette de finition (à gauche), vérin de préformage C2 avec molette de préformage (à droite), buse d'injection.]

**2. Opérations de sertissage.** [Figure 3 : fond et flanc non sertis ; préformage du flanc et injection de la colle ; fond et flanc sertis. Aucune cote.]

### III. Extrait du document technique du CI 74192 (figure 4)
74192 : compteur-décompteur BCD (CTRDIV10). Broches : CLR 14, UP 5, DOWN 4, LOAD (barré) 11, A 15, B 1, C 10, D 9, QA 3, QB 2, QC 6, QD 7, CO (barré) 12, BO (barré) 13. Boîtier DIL 16, VCC 16, GND 8. [Chronogramme : clear, preset (7), comptage 8, 9, 0, 1, 2 ; décomptage 1, 0, 9, 8, 7.]

### IV. Contrôle de la température
La température de séchage des éléments de fûts fabriqués doit être comprise entre 50°C et 70°C. Le capteur de température utilisé est une sonde PT100 constituée principalement d'une résistance en platine « RT » variable avec la température « T » en °C selon la loi : RT = 100 + 0,39×T. Le schéma du circuit (figure 5), à base d'A.L.I supposés parfaits, permet de commander le fonctionnement de la résistance chauffante du four de séchage « RCH » de façon que l'on maintienne la température « T » dans la marge [50°C, 70°C].

[Figure 5 : A.L.I (±12 V) non inverseur : U1 = 9 V sur l'entrée +, R1 = 1 KΩ à la masse, RT en contre-réaction, sortie U2. Deux comparateurs alimentés +12 V / 0 V : le premier (VS2 = 10 V sur +, U2 sur −) donne U3 → S ; le second (U2 sur +, VS1 = 10,2 V sur −) donne U4 → R. Bascule RS, sortie Q → RB → transistor Tr → relais KA (diode D, +12 V) ; contact 1KA sur 220 V ~ alimentant RCH (tension URCH).]

### V. Extrait du catalogue des moteurs asynchrones triphasés série LSES

| Type | PN (KW) | NN (tr/min) | MN (N.m) | IN (400 V) (A) |
|---|---|---|---|---|
| LSES 80 LG | 0,9 | 1437 | 5,98 | 2,1 |
| LSES 90 LU | 1,8 | 1442 | 12,4 | 3,8 |
| LSES 132 MU | 9 | 1462 | 58,9 | 17,4 |
| LSES 160 LU | 18,5 | 1458 | 121 | 35,1 |
| LSES 180 LUR | 30 | 1463 | 196 | 56,5 |
| LSES 225 MG | 70 | 1482 | 451 | 127 |
| LSES 280 SU | 145 | 1487 | 937 | 261 |

### VI. Gestion du nombre de fûts : solution par carte programmable
Le comptage de fûts fabriqués est géré par un microcontrôleur du type PIC 16F876A (figure 6). Ce circuit comprend :
- Un capteur S2 qui génère une information logique à chaque fût fabriqué et évacué ; [sic : au § XI, S2 désigne la « présence flanc »]
- Deux « switchs » SW1 et SW2 qui permettent à l'opérateur d'introduire manuellement les valeurs décimales (unités et dizaines) du nombre de fûts déjà fabriqués (FDF) ;
- Un LCD qui affiche les nombres de : fûts déjà fabriqués (FDF) ; fûts nouvellement fabriqués (FNF) ; fûts total fabriqués (FTF) soit : (FTF = FDF + FNF).
- Un bouton « Init » pour l'initialisation manuelle du microcontrôleur.

[Figure 6 : quartz 4 MHz (C1, C2 = 15 nF) sur OSC1/OSC2 ; S2 avec R1 = 10 k sur RA4/T0CKI ; Init avec R2 = 10 k sur MCLR ; SW1 (unités, affiche 7) sur RB0–RB3 ; SW2 (dizaines, affiche 4) sur RB4–RB7 ; LCD : RS sur RC0, E sur RC1, D4–D7 sur RC2–RC5 ; affichage exemple « FNF= 39  FDF= 47  FTF= 86 ».]

### VII. Mise en rotation de fûts
Le schéma (figure 7) représente le poste de sertissage. L'objet d'étude dans la partie génie mécanique s'intéresse à la transmission de puissance du moteur MP au plateau d'entrainement de fût, celle-ci est assurée par une boite de vitesses. La transmission du mouvement de rotation du plateau d'entrainement au fond de fût s'effectue par adhérence. L'effort assurant cette adhérence est fourni par un vérin presseur. Afin d'avoir une qualité optimale de sertissage, la vitesse linéaire en un point du diametre exterieur du fût est conservée constante à une valeur **Vs = 2,75 m/s**.

[Figure 7 : de bas en haut : moteur MP → boite de vitesses → arbre vertical guidé (liaison pivot avec le bâti) → plateau d'entrainement → fût → plateau presseur (pivot) → coulisseau (glissière avec le bâti) recevant l'effort presseur. Vs = 2,75 m/s à la périphérie du fût.]

### VIII. Description de fonctionnement de la boite de vitesses (voir dessin d'ensemble)
La fabrication de trois séries de fûts de diamètres différents exige l'usage d'une boite à trois vitesses de rotation N1, N2 et N3 du plateau d'entrainement. Le mouvement de rotation de la vis sans fin (1) est transmis au plateau lié à l'arbre de sortie (57) à travers un train d'engrenage et un baladeur. La manœuvre du baladeur par le levier (48+47) sélectionne une vitesse parmi trois (N1 ou N2 ou N3) selon le diamètre de fût à sertir. Pour des raisons de précision et de sécurité, la boîte est équipée d'un **frein à manque de courant** monté au boût de l'arbre (20).

### IX. Nomenclature (le sujet ne donne ni colonne matière ni colonne observations)

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Vis sans fin ; Z = 1filet |
| 2 | 1 | Joint à lèvres |
| 3 | 1 | Couvercle |
| 4 | 8 | Vis à tête cylindrique à six pans creux ISO 4762-M10 x 26 |
| 5 | 2 | Roulement type BT |
| 6 | 2 | Joint d'étanchéité plat |
| 7 | 1 | Couvercle |
| 8 | 1 | Carter |
| 9 | 7 | Vis à tête cylindrique à six pans creux ISO 4762-M10 x 22 |
| 10 | 1 | Couvercle |
| 11 | 1 | Arbre |
| 12 | 2 | Clavette parallèle forme A |
| 13 | 1 | Coussinet à collerette |
| 14 | 1 | Bague entretoise |
| 15 | 1 | Noix |
| 16 | 8 | Vis sans tête à six pans creux à bout plat ISO 4026-M8 x 20 |
| 17 | 1 | Couronne ; Z = 40 dents |
| 18 | 1 | Coussinet à collerette |
| 19 | 1 | Anneau élastique pour arbre |
| 20 | 1 | Pignon arbré ; Z = 30 dents |
| 21 | 2 | Bouchon |
| 22 | 1 | Roue dentée ; Z = 60 dents |
| 23 | 1 | Bague entretoise |
| 24 | 1 | Coussinet à collerette |
| 25 | 1 | Clavette parallèle forme A |
| 26 | 1 | Plateau fixe |
| 27 | 3 | Bague |
| 28 | 1 | Plateau mobile |
| 29 | 1 | Support bobine |
| 30 | 1 | Capot |
| 31 | 3 | Vis à tête cylindrique à six pans creux ISO 4762-M8 x 46 |
| 32 | 1 | Disque |
| 33 | 1 | Vis à tête hexagonale ISO 4014-M6 x 12 |
| 36 | 2 | Garniture |
| 37 | … | Ressort |
| 38 | 1 | Joint torique |
| 39 | 1 | Coussinet à collerette |
| 40 | 1 | Arbre cannelé |
| 41 | 1 | Anneau élastique pour arbre |
| 42 | 2 | Roulement type BC |
| 43 | 1 | Bague entretoise |
| 44 | 2 | Anneau élastique pour arbre |
| 45 | 1 | Baladeur ; Z45a = 35 ; Z45b = 30 dents |
| 46 | 1 | Roue dentée ; Z = 40 dents |
| 47 | 1 | Axe de la fourchette |
| 48 | 1 | Support fourchette |
| 49 | 1 | Roue dentée ; Z = 40 dents |
| 50 | 1 | Roue dentée ; Z = 30 dents |
| 51 | 1 | Roue dentée ; Z = 35 dents |
| 52 | 4 | Vis à tête cylindrique à six pans creux ISO 4026-M6x30 [sic : ISO 4026 désigne au rep. 16 une vis sans tête] |
| 53 | 1 | Couvercle |
| 54 | 5 | Goujon M6 x 20 - bm 16 |
| 55 | 1 | Anneau élastique pour alésage |
| 56 | 1 | Coussinet à collerette |
| 57 | 1 | Arbre de sortie |
| 58 | 1 | Carter de renvoie [sic] |
| 59 | … | Cale de réglage |
| 60 | 2 | Clavette parallèle forme A |
| 61 | 1 | Roue dentée conique ; Z = 35 dents |
| 62 | 2 | Vis à tête cylindrique à six pans creux ISO 4762-M10x20 |
| 63 | 2 | Rondelle spéciale |
| 64 | 1 | Roue dentée conique ; Z = 35 dents |
| 65 | 1 | Plaque |
| 66 | … | Cale de réglage |
| 67 | 1 | Bague de positionnement |

[sic : les repères 34 et 35 manquent dans la nomenclature (elle passe de 33 à 36), alors qu'ils figurent au dessin d'ensemble ; la question 2.3 appelle (35) « la bobine ».]

### X. Éléments standard : rondelles frein – écrous à encoches

| d x pas | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| 12 x 1 | 22 | 4 | 3 | 10.5 | 3 | 1 |
| 15x1 | 25 | 5 | 4 | 13.5 | 4 | 1 |
| 17 x 1 | 28 | 5 | 4 | 15.5 | 4 | 1 |
| 20 x 1 | 32 | 6 | 4 | 18.5 | 4 | 1 |
| 25 x 1.5 | 38 | 7 | 5 | 23 | 5 | 1.25 |
| 30 x 1.5 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |

### XI. Choix technologique

| Actionneur | Action | Préactionneur | Capteur |
|---|---|---|---|
| Vérin C1 simple effet | Descendre presseur | 14M1 | l11 |
| | Monter presseur | - | l10 |
| Vérin C2 simple effet | Sortir vérin préformage | 14M2 | l21 |
| | Rentrer vérin préformage | - | l20 |
| Vérin C3 simple effet | Sortir vérin sertissage | 14M3 | l31 |
| | Rentrer vérin sertissage | - | l30 |
| Moteur Plateau MP | Entrainer plateau | KMP | - |
| Electrovanne | Injecter colle | EV | - |
| Electrofrein à manque de courant | Arrêt freiné | - | cf |

DCY : Départ du cycle ; S1 : Présence fond ; S2 : Présence flanc.

### XII. Description du GRAFCET synchronisé du poste d'assemblage et de sertissage
Au début, ce poste est en position initiale (Init = l10·l20·l30·cf·S1·S2) :
- a) L'action sur le bouton (DCY) active l'étape n°1 du GRAFCET de conduite. Celle-ci enclenche la tâche n°1 « Entraîner fond et flanc » : descendre le vérin presseur C1 jusqu'à l'action du capteur l11 (le flanc étant serré tant que l11 = 1) ; après une temporisation (T1) de durée t1 = 5s, le moteur MP entraîne le plateau ; cette opération se déroule pendant une temporisation (T2) de durée t2 = 20s afin de s'assurer du bon emplacement du flanc ; la tige de C1 reste en position sortie ; activer l'étape n°14 dès que t2 est écoulée ; cette étape garde MP en rotation, C1 en position sortie et active l'étape n°2 du grafcet de conduite.
- b) L'activation de l'étape n°2 enclenche la tâche n°2 « Préformer flanc » : sortir la tige de C2 jusqu'à l21 ; le flanc étant prêt au préformage tant que (l21 = 1) ; après une temporisation (T3) de durée t3 = 5s, l'électrovanne d'injection de la colle s'ouvre (EV = 1) ; cette opération se déroule pendant une temporisation (T4) de durée t4 = 20s ; C2 reste sorti ; activer l'étape n°24 dès que t4 est écoulée ; cette étape garde C2 sorti et active l'étape n°3 du grafcet de conduite.
- c) L'activation de l'étape n°3 enclenche la tâche n°3 « Sertir fond et flanc » : sortir la tige de C3 jusqu'à l31 ; après une temporisation (T5) de durée t5 = 30s, l'étape n°4 du grafcet de conduite est activée ; la tige de C3 reste sortie.
- d) L'activation de l'étape n°4 autorise la suite de l'évolution simultanée des trois tâches jusqu'à l'initialisation du GRAFCET de conduite et ceux des tâches.

### XIII. Gestion du nombre de fûts : solution par carte électronique
La carte est composée de (d') : un compteur FNF (CLK reliée au capteur S2) ; deux switchs SW1 et SW2 pour le nombre FDF ; un additionneur FNF + FDF = FTF.

[Figure 8 : compteurs unités (Q1–Q4) et dizaines (Q5–Q8), décodeurs BCD/7Seg (FNF affiche 39) ; SW1 = 7 (P4P3P2P1), SW2 = 4 (P8P7P6P5) ; additionneurs BCD n°1 et n°2 (C0 à la masse, retenues C4u et C4d), FTF affiche 086.]

### XIV. CI 74283 (additionneur binaire 4 bits)
[Figure 9 : brochage (entrées A1–A4, B1–B4, C0 broche 7, sorties Σ1 broche 4, Σ2 1, Σ3 13, Σ4 10, C4 9) ; table de vérité de l'additionneur 1 bit (Bn, An, Cn-1 → Σn, Cn) ; principe de l'addition sur 4 bits.]

### XV. Additionneur BCD de fûts
Deux additionneurs BCD identiques. Q4Q3Q2Q1 : sorties du compteur des unités ; P4P3P2P1 : sortie du switch des unités (SW1). N.B : Q1 : LSB ; P1 : LSB.

[Figure 10 : additionneur BCD n°1. Premier 74283 : A = P (SW1), B = Q, C0 à la masse, sorties S11–S14, retenue C14u. Porte OU (entrées prises sur S12 et S13), suivie d'une porte ET (avec S14), puis porte OU avec C14u → CR1out. Second 74283 : A = S11–S14 ; B1 (Cr11) et B4 (Cr14) à la masse, B2 (Cr12) et B3 (Cr13) reliés à CR1out ; C0 à la masse ; sorties S21u–S24u, retenue C24u.]

### Dessin d'ensemble (page 7/7) — Boite de vitesses de la sertisseuse, échelle 1:2
Coupes A-A et B-B, vue suivant F, vues 3D (train d'engrenages ; dispositif de commande du baladeur 47, 48 ; noix 15). NB imprimé : « Les pièces (47) et (48) sont ramenées dans le plan de coupe. La roue (46) est montée avec serrage sur le baladeur (45). »

[Figure, coupe A-A, positions relatives telles que dessinées :
- **Étagement des arbres**, de bas en haut : vis (1) (vue en bout, sous la couronne) ; arbre (11) ; arbre (20) ; arbre cannelé (40) ; à gauche en haut, l'arbre de sortie (57), vertical, dans le carter de renvoi (58).
- **Arbre (11)**, horizontal, de gauche à droite : coussinet (13) dans le couvercle (10), entretoise (14), couronne (17) rapportée sur la noix (15) par les vis (16) et clavetée (12), portée de l'arbre, roue (22) clavetée (12), entretoise (23), coussinet (24). La couronne (17) est au-dessus de la vis (1) ; la roue (22) engrène avec le pignon de (20), situé au-dessus d'elle.
- **Arbre (20)**, de gauche à droite : coussinet (18), anneau (19), roues (51), (50), (49) côte à côte sur la clavette (25), pignon taillé dans l'arbre, coussinet (39) avec joint torique (38), puis le frein en bout d'arbre.
- **Arbre (40)**, de gauche à droite : vis et rondelle (63) en bout, roue conique (64) clavetée (60), cales (66), bague (67), anneau (55), roulement (42), épaulement, partie cannelée avec les deux anneaux (44) et le baladeur (45) (45a à gauche, roue 46 au milieu, 45b à droite), entretoise (43), roulement (42), anneau (41).
- La fourchette du dispositif (47, 48), manœuvrée par le levier sur le couvercle (53), est au-dessus du baladeur. Dans la position dessinée, (45b) est en prise avec (49).
- **Arbre (57)** : coussinet à collerette (56) en haut, coussinet inférieur, cales (59), roue conique (61) clavetée (60) en bas, tenue par la vis (62) et la rondelle (63). (61) engrène avec (64), axes à 90°.
- **Frein** (bout droit de l'arbre 20), de gauche à droite : carter (8), plateau fixe (26), garniture (36), disque (32) monté sur la portée (34) en bout d'arbre (vis 33 et rondelle), garniture (36), plateau mobile (28), support bobine (29) contenant la bobine (35) et le ressort (37) en appui sur (28) ; capot (30) ; vis (31) à travers (29) et les bagues (27) jusqu'au carter. Un petit intervalle est visible entre (28) et (29) (observé sur le tracé, non coté).]

[Figure, coupe B-B : vis sans fin (1) horizontale, guidée par deux roulements (5), couvercles (3) et (7), vis (4), joint à lèvres (2) à gauche (sortie vers le moteur), joints plats (6) ; couronne (17) au-dessus, engrenant avec la vis.]

[Figure, vue suivant F : quatre positions du levier repérées N1 (en haut à gauche), N3 (en haut à droite), PM (en bas à gauche), N2 (en bas à droite).]

## Partie A — Génie mécanique

### 1. Étude fonctionnelle de la boite de vitesses

**1.1.** En se référant au dossier technique et au dessin d'ensemble (page 7/7), compléter le diagramme FAST descriptif simplifié de la fonction technique **FT : Animer le plateau d'entrainement d'un mouvement de rotation** (énoncé de la case : « Animer le plateau d'entrainement en rotation. »).

| Fonction | Composants/Processeurs (noms et repères) | Étiquette de la case à remplir |
|---|---|---|
| FT1 : …… | Moteur MP | [faisable] |
| FT2 : Transmettre le mouvement de rotation de (1) à (11) | …… | [faisable] |
| FT3 : …… | Engrenage (22,20) | [faisable] |
| FT4 : Transmettre et adapter le mouvement de (20) à (40) | …… ; …… ; Engrenage (49,45b) | [faisable : les couples de dentures se déduisent des Z et de l'entraxe commun] |
| FT41 (sous FT4) : Guider l'arbre (40) en rotation | …… | [dessin indispensable] |
| FT42 (sous FT4) : …… | Cannelures sur (40) | [faisable] |
| FT43 (sous FT4) : …… | Cannelures sur (40) | [faisable] |
| FT5 : Transmettre le mouvement de rotation de (40) à (57) | …… | [faisable] |

(FT42 et FT43 sont reliées toutes deux à la seule case « Cannelures sur (40) ».)

**1.2.** Afin d'assurer les trois vitesses de rotation du plateau d'entrainement, le baladeur (45) doit occuper quatre positions (voir dessin d'ensemble, vue suivant F). Le constructeur propose une solution constructive permettant de verrouiller le support fourchette (48) en quatre positions par l'usage d'une bille et d'un ressort. Compléter la solution proposée sur le dessin (Détail C). [dessin indispensable]

[Figure : support fourchette (48) sur le couvercle (53), détail C agrandi ; un ressort et une bille dessinés à part.]

**1.3.** La fonction FT2 est assurée par une vis sans fin et une roue creuse à denture rapportée. Le constructeur a choisi l'acier comme matériau de la vis (1) et le bronze pour la couronne (17). Justifier ce choix. [faisable]

### 2. Étude du frein
En se référant au dessin d'ensemble de la boite de vitesses (page 7/7).

[Figure : schéma cinématique du frein à compléter. Carter (8) formant un cadre (côtés gauche, haut, droit, bas) ; les deux bobines (35) fixées au côté droit ; le ressort (37) entre le côté droit et le plateau mobile (28) (barre verticale) ; deux surfaces de friction fixes liées au côté gauche du carter, face aux disques (32+36) ; arbre (20) horizontal venant de la gauche. Trois liaisons à compléter (cercles pointillés) : entre (20) et le carter (8) ; entre (20) et (32+36) ; entre (28) et le carter (8) (en bas).]

**2.1.** Compléter par les symboles normalisés des liaisons le schéma cinématique ci-contre du frein. [dessin indispensable]

**2.2.** Quelle est le type de commande du frein ? [faisable]

**2.3.** Suite à l'état du dessin d'ensemble :
- **a.** Indiquer si la bobine (35) est excitée ou non, justifier votre réponse. [dessin indispensable]
- **b.** Déduire dans ce cas si la boite est freinée ou libre. [dessin indispensable]

**2.4.** On donne l'expression du couple de freinage **Cf = (2/3)·Fp·f·n·(R³ − r³)/(R² − r²)** et le coefficient de frottement f = 0,4.
- **a.** Déduire du dessin d'ensemble le nombre de surfaces de frottement « n » et relever les rayons correspondants « r » et « R ». n = …… , r = …… mm , R = …… mm [dessin indispensable]
- **b.** Calculer l'effort presseur Fp fourni par les ressorts (37), permettant un couple de freinage Cf = 70 Nm. [dessin indispensable : r et R ne sont imprimés nulle part]
- **c.** D'après le tableau suivant, choisir le type et le nombre de ressorts convenant pour ce frein et justifier ce choix. Choix : Type de ressort …… ; Nombre …… Justification …… [dessin indispensable : dépend de b]

| Type de ressort | Type I | Type II | Type III |
|---|---|---|---|
| Charge maxi (N) | 526 | 662,5 | 937,5 |

### 3. Cotation fonctionnelle

**3.1.** Tracer la chaîne de cotes relative à la condition « A ». [dessin indispensable]

**3.2.** Déterminer le nombre de cales (66) à intercaler entre (64) et (67), afin de régler l'engrènement des deux roues coniques (61) et (64) sachant que : **A = 1 ±0,5** ; a64 = 36 ±0,1 ; a67 = 20 ±0,1 ; a40 = 76 ±0,18 ; a42 = 18 (0 ; −0,12) et l'épaisseur d'une cale est e66 = 0,5 (+0,02 ; 0). n cales : …… [faisable : empilement simple à redessiner d'après la figure ci-dessous]

[Figure : coupe partielle autour de l'arbre (40), horizontal. De gauche à droite : vis (62) et rondelle (63) en bout d'arbre ; roue conique (64) appuyée à gauche sur (63), montée sur (40) avec la clavette (60) ; cales (66) contre la face droite de (64) ; bague (67) contre les cales ; bague intérieure du roulement (42) contre (67) ; épaulement de (40) contre la face droite de (42). La face gauche (extrémité) de l'arbre (40) est en retrait, à droite de la face de (63). La condition A, flèche orientée vers la droite, va de la face de contact de (63) avec (64) à l'extrémité de (40). Au-dessus : roue (61) sur (57), cales (59), carters (58), (8), couvercle (10), anneau (55). Aucune cote de longueur imprimée sur la figure.]

### 4. Calcul de vérification
L'entreprise se propose de fabriquer trois séries de fûts de diamètres différents. Sachant que la vitesse linéaire de sertissage est constante V = 2,75 m/s ce qui exige trois vitesses de rotation différentes du plateau relatives à chaque diamètre.

**4.1.** On donne la vitesse de rotation du moteur (MP), Nm = 1400 tr/min, r1-17 = 1/40, r22-20 = 2, r61-64 = 1. Calculer les trois vitesses de sortie de la boite N1, N2 et N3 relatives aux trois séries de fûts. Nb : N1 est la vitesse la plus faible et N3 est la plus élevée. N1 = …… ; N2 = …… ; N3 = …… [faisable]

[Données pour un schéma : (51) Z=35, (50) Z=30, (49) Z=40 sur l'arbre (20), dans cet ordre de gauche à droite ; baladeur sur (40) : (45a) Z=35, (46) Z=40, (45b) Z=30, dans le même ordre. Couples à même entraxe : (51,45a), (50,46), (49,45b).]

**4.2.** Déterminer pour chaque vitesse de rotation le diamètre de fût que l'entreprise peut fabriquer. d1 = …… ; d2 = …… ; d3 = …… [faisable]

### 5. Étude de torsion de l'arbre (11)
L'arbre (11) est assimilé à une poutre cylindrique pleine sollicitée à la torsion simple. La figure ci-contre représente la répartition des contraintes tangentielles τ sur une section de cet arbre.

[Figure : section circulaire, axes Y (vertical) et Z (horizontal) ; répartition linéaire de τ le long du diamètre porté par Y, nulle au centre, maximale au bord, vers +Z en haut et vers −Z en bas. « Échelle : 1 mm → 1 N/mm² ». La valeur de τmax n'est PAS imprimée : flèche extrême MESURÉE sur le tracé ≈ 29 mm (soit environ 29 à 30 N/mm²).]

**5.1.** Sachant que le couple appliqué à cet arbre est de 24 Nm, se référer à cette figure et calculer dans ce cas le diamètre de l'arbre (11). d = …… [faisable : τmax est à lire sur la figure, à fixer explicitement dans le schéma refait]

**5.2.** Vérifier sur le dessin d'ensemble si le choix du constructeur est convenable pour cet arbre ? justifier. [dessin indispensable]

### 6. Étude de guidage en rotation de l'arbre de sortie (57)
Pour remédier à l'usure, on désire modifier les deux coussinets qui assurent le guidage en rotation de l'arbre de sortie (57) par deux roulements de type BT.

[Figure : arbre (57) représenté horizontal. À gauche, en porte-à-faux, la roue conique (61) (vis 62, rondelle 63) ; au milieu, les deux roulements BT dessinés dans le carter, arbre et épaulements à compléter ; à droite, le joint d'étanchéité à lèvre dans le couvercle. Flèches de cotes aux portées des roulements et du joint.]

**6.1.** Indiquer par une croix le type de montage proposé sur le dessin ci-dessous : Montage en « O » / Montage en « X ». [dessin indispensable]

**6.2.** Justifier le choix de ce montage. [faisable : à condition de nommer le montage dans l'énoncé et de dire que la roue conique est en porte-à-faux]

**6.3.** Compléter par les éléments standard et à l'échelle du dessin le montage des deux roulements et du joint d'étanchéité et inscrire les cotes tolérancées. [dessin indispensable]

## Partie B — Génie électrique

### 1. Analyse temporelle
En se référant à la page 5/7, compléter le grafcet synchronisé d'un point de vue de la partie commande.

- Conduite : 0 —Init . DCY— 1 —……— 2 —……— 3 —……— 4 —X17.X26.X35— 5 —/S1./S2— 0.
- Tâche 1 « Entraîner fond et flanc » : 10 —……— 11 (……) —l11— 12 (……, T1) —t1/12/5s— 13 (……, ……, ……) —……— 14 (……, ……) —X4— 15 (14M1) —cf— 16 —l10— 17 —X0— 10.
- Tâche 2 « Préformer flanc » : 20 —……— 21 (14M2) —……— 22 (……, ……) —……— 23 (……, ……, T4) —……— 24 (14M2) —X4— 25 —l20— 26 —X0— 20.
- Tâche 3 « Sertir fond et flanc » : 30 —……— 31 (14M3) —……— 32 (……, ……) —t5/32/30s— 33 (……) —X4— 34 —l30— 35 —X0— 30.

(/S : S barré.)

### 2. Carte électronique de comptage de fûts d'une même série

**2.1.** Comptage : à chaque fût fabriqué, S2 incrémente le compteur FNF. Relier en cascade asynchrone les deux 74192 et relier aux niveaux logiques les entrées de commande pour le mode comptage. [Schéma : deux 74192, entrées A–D à la masse, CLR commun au bouton RAZ (+5 V) et R ; S2 avec R sur UP des unités ; deux décodeurs 7448 et afficheurs.]

**2.2.** Addition : FDF = 47 introduit par SW1 et SW2 ; FNF = 39.
- a. Donner les mots binaires : Q4Q3Q2Q1 = …… ; P4P3P2P1 = ……
- b. Déterminer l'équation logique de CR1out en fonction de S12, S13, S14 et C14u.
- c. Déduire les niveaux logiques : S14S13S12S11 ; C14u ; CR1out ; Cr14Cr13Cr12Cr11 ; S24uS23uS22uS21u ; C24u.

### 3. Étude du circuit de contrôle de la température
**3.1.** Montrer que U2 = 9 + 9×10⁻³×RT.
**3.2.** Calculer RT et en déduire U2 pour : a. T = 50°C ; b. T = 70°C.
**3.3.** VS1 = 10,2 V et VS2 = 10 V. Compléter :

| | | U3 (V) | U4 (V) | S (0 ou 1) | R (0 ou 1) | Q (0 ou 1) | Tr (B ou S) | KA (0 ou 1) | URCH (0 ou 220V) |
|---|---|---|---|---|---|---|---|---|---|
| U2 < VS2 | T<50°C | | | | | | | | |
| VS2 < U2 < VS1 | 50°C<T<70°C | | | | | 1 | | | |
| U2 > VS1 | T>70°C | | | | | | | | |

**3.4.** Compléter les oscillogrammes U3, U4 (0/12 V) et URCH (0/220 V) à partir de 3.3 [courbe T(t) donnée, seuils 50 et 70].

### 4. Étude du moteur d'entraînement du fût
Le fût est entraîné par un moteur asynchrone triphasé à cage (MP). Le mécanisme demande une puissance disponible sur l'arbre de 875 W à 1400 tr/min.
**4.1.** Choisir le moteur (page 2/7) : Type ; PN = Pu (KW) ; NN (tr/min) ; MN = Cu (N.m) ; IN (A) à U = 400 V.
**4.2.** U = 400 V, f = 50 Hz, cos φ = 0,76. Donner expressions et valeurs : nombre de pôles 2p ; glissement g (%) ; puissance absorbée Pa (W) ; somme des pertes (W) ; rendement η (%).

### 5. Comptage des fûts (page 3/7)
**5.1.** Pourquoi a-t-on relié le capteur S2 à l'entrée RA4 du PIC 16F876A ?
**5.2.** Compléter les instructions et commentaires (Mikropascal Pro), pour compter un lot de 100 fûts, sachant que « 0<FDF<100 ».

```
program compt_lcd_16F876A;                          //titre du programme
var UFDF,DFDF, NFDF, NFTF: ………;                     // variables de type octet : UFDF unités de FDF ; DFDF dizaines de FDF ; NFDF nombre de FDF ; NFTF nombre de FTF
LCD_RS : sbit at portc.0;  LCD_E : sbit at portc.1;  //………
LCD_D4 : sbit at portc.2; LCD_D5 : sbit at portc.3;
LCD_D6 : sbit at portc.4; LCD_D7 : sbit at portc.5;
LCD_RS_Direction : sbit at TRISC.0;                  //configuration des registres TRIS
LCD_E_Direction : ………;
LCD_D4_Direction : ………;  LCD_D5_Direction : ………;
LCD_D6_Direction : ………;  LCD_D7_Direction : ………;
txt1,txt2,txt3 : string[3];                          // textes sur chaines de 3 caractères
begin                                                //début
OPTION_REG:=$E8;                                     //compteur à front montant sur RA4
trisb:= $………;                                        // tout le portB est configuré en entrée
lcd_init();                                          //………
lcd_cmd(_LCD_CURSOR_OFF);                            //………
UFDF:= portb.0+2*portb.1+4*portb.2+8*portb.3 ;       //calculer les unités de FDF
DFDF:= ………;                                          //calculer les dizaines de FDF
NFDF:=UFDF+10*DFDF ;                                 //calculer le nombre NFDF
tmr0:=0;                                             //initialiser le compteur
………                                                  //tant que faire
begin                                                //début
if tmr0 < 100 then                                   //condition sur tmr0
NFTF:= ………;                                          //calculer le nombre NFTF
byteToStr(tmr0,txt1);                                //afficher NFNF sur 3 caractères   [sic : NFNF]
lcd_out(……,……,……);                                   // afficher NFNF sur la ligne 1 colonne 5
lcd_out(……,……,……);                                   //afficher "FNF=" sur la ligne 1 colonne 1
byteToStr(……,……);                                    //afficher NFDF sur 3 caractères
lcd_out(……,……,……);                                   // afficher NFDF sur ligne 1 colonne 17
lcd_out(……,……,……);                                   //afficher "FDF=" sur ligne 1 colonne 12
byteToStr(……,txt3);                                  //afficher NFTF sur 3 caractères
lcd_out(……,……,……);                                   // afficher NFTF sur ligne 2 colonne 12
lcd_out(……,……,……);                                   //afficher "FTF=" ; //sur ligne 2 colonne 7
………;  ………;                                           //fin si ; //fin tant que
……… .                                                //fin programme
```
