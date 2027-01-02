---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2024
type_session: controle
page: "https://www.orientini.com/AR/Annonces_Orientation_Formation_Emploi/13744/"
reheberge_par: orientini.com (portail du Ministère injoignable depuis le cloud)
fichier:
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve1_technologie_nr_SC_bac_Tech_2024.pdf"
  - "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve2_technologie_nr_SC_bac_Tech_2024.pdf"
consulte_le: 2027-01-02
sha256:
  - 86ce8c295965c0029586e633dd4c244f1873c83aa84b31063d5759bc2b8921f2
  - 3d0edb9dceaad92a9d2a2a85d3f676ae38bc92ef51fe4dd90a7470789779ebe8
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT 2024 · Session de contrôle · Section : Sciences Techniques · Épreuve : Technologie (NOUVEAU RÉGIME) · Durée : 4h · Coefficient de l'épreuve : 3
>
> CONSTITUTION DU SUJET : un dossier technique (pages 1/7 à 7/7) ; un dossier réponses (pages 1/8 à 8/8). TRAVAIL DEMANDE [sic] : A. Partie génie mécanique : pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique : pages 5/8 à 8/8 (10 points).
>
> Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise.
>
> **Système automatique de stockage de batteries**

## Dossier technique

### 1. Mise en situation

Le système présenté par la figure 1 est utilisé pour la manutention automatique de batteries. Ce qui permet à l'entreprise de remplacer les chariots manuels et d'améliorer la gestion du stock.

**Figure 1 : Vue d'ensemble du système**
[Figure : vue 3D. Casiers de rangement numérotés 1 à 16, quatre par niveau, sur quatre niveaux (1 à 4 en bas, 13 à 16 en haut), certains contenant une batterie. Repère X (vers la droite), Y, Z (vers le haut). Devant les casiers, un rail portant les capteurs S0, S1, S2, S3, S4 et une crémaillère ; plus près, deux rails sur lesquels roule la platine (galets). Sur la platine : le moteur Mt1 et le réducteur de vitesse pour la translation suivant X, avec le système pignon-crémaillère ; un mât vertical portant la benne porte préhenseur, la fourche (sur laquelle est représentée une batterie, devant le casier 11), le vérin double effets pour la translation suivant Y, le moteur Mt2 et le réducteur de vitesse pour la translation suivant Z. Capteurs Z1, Z2, Z4 repérés le long du mât. À gauche : un bac avec le capteur PB, et une armoire de commande à boutons (dont ST et DST).]

### 2. Fonctionnement

Le système étant à sa position initiale (S0, Z1 et ℓ0 [imprimé « ℓc », sic] sont actionnés), l'opérateur appui [sic] sur le bouton poussoir ST ou DST pour réaliser un cycle de stockage ou de déstockage comme le montre le grafcet suivant :

[Figure : grafcet de coordination de tâches. Étape initiale 0, puis divergence en OU.
Branche de gauche : transition « choix stockage » → étape 1 « // Prendre batterie » → « fin préhension » → étape 2 « // Déplacer préhenseur vers destination » → « fin déplacement » → étape 3 « // Poser batterie » → « batterie posée » → étape 4 « // Rendre préhenseur en position initiale » → « préhenseur en position initiale ».
Branche de droite : « choix déstockage » → étape 5 « // Déplacer préhenseur vers destination » → « fin déplacement » → étape 6 « // Prendre batterie » → « fin préhension » → étape 7 « // Rendre préhenseur en position initiale » → « préhenseur en position initiale » → étape 8 « // Poser batterie » → « batterie posée ».
Convergence en OU et retour à l'étape 0.]

On donne, ci-dessous, les actions effectuées par le système correspondantes à chaque tâche.

| Tâche | Actions |
|---|---|
| Tâche 1 : Prendre batterie | Avancer fourche ; Monter préhenseur durant 2 secondes ; Reculer fourche ; Descendre préhenseur |
| Tâche 2 : Déplacer préhenseur vers destination | Déplacer préhenseur vers la droite ; Monter préhenseur jusqu'au niveau de la case de destination |
| Tâche 3 : poser batterie | Monter préhenseur durant 2 secondes ; Avancer fourche ; Descendre préhenseur ; Reculer fourche |
| Tâche 4 : Rendre préhenseur en position initiale | Descendre préhenseur ; Déplacer préhenseur vers la gauche |

### 3. Choix technologique

| Entrée (désignation) | Fonction |
|---|---|
| S0 | Système de stockage à gauche |
| S1, S2, S3, S4 | Capteurs déplacement selon l'axe X |
| Z1, Z2, Z3, Z4 | Capteurs déplacement selon l'axe Z |
| ℓ0 | fourche reculée |
| ℓ1 | fourche avancée |
| Cv11 | Capteur case n°11 : Cv11 = 0 : case n°11 vide ; Cv11 = 1 : case n°11 chargée |
| PB | Présence batterie à stocker |
| ST | Demande de stockage |
| DST | Demande de déstockage |

| Actionneur | Préactionneur | Fonction |
|---|---|---|
| Moteur Mt1 | KM11 | Déplacer à droite |
| Moteur Mt1 | KM12 | Déplacer à gauche |
| Moteur Mt2 | KM21 | Monter préhenseur |
| Moteur Mt2 | KM22 | Descendre préhenseur |
| Vérin à double effet C | 14M | Avancer fourche |
| Vérin à double effet C | 12M | Reculer fourche |

[Figure : la case n°11 et son capteur « Capteur case Cv11 », avec la batterie et un vérin.]

### 4. Cycle de stockage ou de déstockage d'une batterie vers ou depuis la case n°11

**Figure 2**
[Figure : grille des casiers, de haut en bas : 13 14 15 16 (capteur Z4) ; 9 10 11 12 (Z3), la case 11 grisée ; 5 6 7 8 (Z2) ; 1 2 3 4 (Z1). Sous les colonnes : capteurs S1, S2, S3, S4 ; S0 sous le bac à batterie, à gauche de la colonne 1.]

X+ et X- : Déplacement Droite et Gauche ; Z+ et Z- : Déplacement Haut et Bas ; Y+ et Y- : Déplacement Avant et Arrière. [Repère X, Y, Z.]

### 5. Étude du mécanisme de déplacement suivant l'axe « X »

#### 5.1. Présentation du mécanisme

L'étude de la partie génie mécanique se rapporte au mécanisme de déplacement du chariot suivant l'axe horizontal « X ». Ce mécanisme est monté au-dessus d'une platine guidée sur deux rails par quatre galets. Il est composé essentiellement par un réducteur, un palier, un accouplement et un système de transformation de mouvement.

**Figure 3**
[Figure : vue 3D du mécanisme avec étiquettes : « Palier » ; « Déplacement de l'ensemble suivant X / Système Pignon-crémaillère / Vmax = 0.7 m/s » ; « Moteur Mt1 / Pm = ? Nm = ? » ; « Réducteur / ηg = 0.812, Z21 = … dents, Z10 = … dents, Z3 = 66 dents, Z4 = 28 dents ».]

#### 5.2. Description fonctionnelle du mécanisme

Le mouvement de rotation du moteur Mt1 (voir dessin d'ensemble page 7/7 et vues en 3D) est réduit grâce à un train à deux couples d'engrenages (21,10) et (4,3). Un accouplement (28+45) assure la transmission de mouvement entre l'arbre de sortie du réducteur (42) et l'arbre porte-pignon (38).
Le pignon (39) engrène avec une crémaillère fixe afin de transformer le mouvement de rotation en un mouvement de translation de tout l'ensemble de préhension.

#### 5.3. Nomenclature

| Rep | NB | Désignation |
|---|---|---|
| 1 | 1 | Carter |
| 2 | 4 | Vis à tête cylindrique à six pans creux |
| 3 | 1 | Roue dentée conique Z3 = 66 dents ; m = 2 mm |
| 4 | 1 | Pignon conique Z4 = 28 dents ; m = 2 mm |
| 5 | 1 | Cale de réglage |
| 6 | 1 | Clavette parallèle |
| 7 | 1 | Arbre intermédiaire |
| 8 | 1 | Couvercle |
| 9 | 1 | Boitier |
| 10 | 1 | Roue dentée : Z10 = … dents ; m = 2 mm |
| 11 | … | Cale clinquant |
| 12 | 1 | Cale de réglage |
| 13 | 1 | Clavette parallèle |
| 14 | 1 | Couvercle |
| 15 | 2 | Roulement à rouleaux coniques |
| 16 | 16 | Vis à tête cylindrique à six pans creux |
| 17 | 1 | Clavette parallèle |
| 18 | 1 | Arbre moteur |
| 19 | 1 | Support moteur |
| 20 | 4 | Vis à tête cylindrique à six pans creux |
| 21 | 1 | Pignon : Z21 = … dents ; m = 2 mm |
| 22 | 24 | Vis à tête cylindrique à six pans creux |
| 23 | 1 | Boitier |
| 24 | 1 | Bague entretoise |
| 25 | 1 | Couvercle |
| 26 | 1 | Joint à lèvre |
| 27 | 3 | Clavette parallèle |
| 28 | 1 | Manchon |
| 29 | 1 | Écrou à encoches |
| 30 | 1 | Rondelle frein |
| 31 | 1 | Couvercle |
| 32 | 1 | Bague entretoise |
| 33 | 2 | Roulement à une rangée de billes à contact radial |
| 34 | 1 | Palier |
| 35 | 1 | Couvercle |
| 36 | 16 | Vis à tête cylindrique à six pans creux |
| 37 | 1 | Joint à lèvre |
| 38 | 1 | Arbre porte pignon |
| 39 | 1 | Pignon : Z39 = 36 dents ; m = 2 mm |
| 40 | 1 | Écrou à encoches |
| 41 | 1 | Bouchon |
| 42 | 1 | Arbre de sortie du réducteur |
| 43 | 1 | Écrou à encoches |
| 44 | 2 | Roulement à une rangé [sic] de billes à contact radial |
| 45 | 4 | Vis à tête cylindrique à six pans creux |

#### 5.4. Problème posé

Après un certain temps de fonctionnement, on remarque l'apparition de vibrations et un échauffement du mécanisme, notamment au niveau du moteur électrique. Cela est accompagné d'une dégradation du rendement de l'ensemble. En plus la présence accidentelle de déchets sur la crémaillère peut engendrer des difficultés de fonctionnement.
On propose de procéder à une analyse du mécanisme et particulièrement des différents guidages et moyens de transmission pour identifier les causes et trouver des solutions.

#### 5.5. Ressources

**a. Moteurs électriques**

| Référence moteur | LS 56P | LS71P | LS80L | LS90L | LS100L |
|---|---|---|---|---|---|
| Puissance moteur Pm (kw) | 0.12 | 0.75 | 1.1 | 1.8 | 3 |
| Vitesse de rotation Nm (tr/min) | 1500 | 3000 | 3000 | 1500 | 3000 |

**b. Accouplement élastique / limiteur de couple à friction conique**

**Figure 4**
[Figure : deux vues 3D. « Vue 3D en coupe » avec les étiquettes : Tampon caoutchouc, Ecrou + contre-écrou, Rondelles Belleville, Goujon, Doigt. « Vue éclatée » avec les étiquettes : Disque conique, Plateau, Plateau conique ; on y voit, de gauche à droite : un plateau à six alésages sur son arbre, six doigts munis de tampons, le plateau, le disque conique, le plateau conique à goujons sur le second arbre, les empilages de rondelles.]

**c. Ecrou à encoches**

| d x pas | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| M30x1.5 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |
| M40x1.5 | 58 | 9 | 6 | 37.5 | 6 | 1.25 |
| M50x1.5 | 70 | 11 | 6 | 47.5 | 6 | 1.25 |

[Figure : rondelle frein (d1, E, S ; coupe A-A à 25°, épaisseur G) et écrou à encoches (S, t = S/2 ; coupe C-C : chanfrein 30°, d, D, B).]

### 6. Caractéristiques du moteur Mt1

Le moteur Mt1 est du type asychrone [sic] triphasé dont les caractéristiques nominales sont inscrites sur sa plaque signalétique représentée ci-contre.

[Figure : plaque LEROY - SOMER, « MOTEUR ASYNCHRONE — Rotor c! c!. C51 111 » (petits caractères, lu ≈) : TYPE LS 90 L ; N° 564069 ; IP 55-S1 ; kW 1.8 ; cos φ (case vide) ; ch 2.5 ; rd % (case vide) ; Δ V 230, A 6.9 ; Y V 400, A 4 ; tr/min 1438 ; isol. classe (case vide, comme cos φ et rd %) ; amb. °C 40 ; Hz 50 ; ph 3 ; service S3 40.]

### 7. Gestion de déplacement du préhenseur

Dans le but d'augmenter la capacité de stockage et de minimiser le nombre de capteurs de position, on se propose d'utiliser une roue codeuse solidaire du mécanisme d'entrainement du chariot. La roue codeuse délivre "n" impulsions à chaque passage du chariot d'une colonne à l'autre.
De même, une deuxième roue codeuse solidaire de l'arbre du motoréducteur Mt2 délivre "m" impulsions à chaque passage du préhenseur d'un niveau à l'autre.
L'opérateur choisit la case de destination par action sur les switcheurs SWX (selon l'axe X) et SWZ (selon l'axe Z).

#### 7.1. Solution câblée

La mise en œuvre de la tâche 2 est assurée par une carte électronique dont le schéma structurel est présenté ci-dessous.

**Figure 5**
[Figure : logigramme à quatre compteurs 4029 (U1 à U4, « CTR DIV 10/16 »), deux comparateurs 4585 (U5, U6) et des portes ET à deux entrées. Sur les quatre compteurs : B/D̄ à la masse, U/D̄ à +Vcc, P0 à P3 à la masse, TC̅ non connectée.
- U1 : CE̅ à la masse ; CP ← ET(Cx, sortie A>B de U5) ; une porte ET sur Q0 et Q2 de U1 attaque à la fois PL de U1 et CP de U3.
- U3 : CE̅ à la masse ; PL ← X15 ; Q0 à Q3 → B0 à B3 de U5.
- U2 : CE̅ ← sortie A>B de U5 ; CP ← ET(Cz, sortie A>B de U6) ; une porte ET sur Q0 et Q1 de U2 attaque à la fois PL de U2 et CP de U4.
- U4 : CE̅ à la masse ; PL ← X15 ; Q0 à Q3 → B0 à B3 de U6.
- U5 : A0 à A3 ← SWX (affiche 2) ; entrées de cascade A>B et A<B à la masse, A=B à +Vcc ; sortie A<B non connectée.
- U6 : A0 à A3 ← SWZ (affiche 3) ; cascade câblée comme U5 ; sorties A<B et A=B non connectées.
- KM11 = sortie d'une porte ET(sortie A>B de U5, X2).
- KM21 = sortie d'une porte ET(sortie A=B de U5, sortie A>B de U6).]

X2, X15 : variables binaires associées aux étapes du grafcet tâche 2. (lecture : dans les grafcets de la page 5/8 du dossier réponses, X2 est l'étape 2 du grafcet de coordination, « Déplacer préhenseur vers destination », et X15 la dernière étape du grafcet de la tâche 1 ; les étapes du grafcet de la tâche 2 sont 20 à 23. Les valeurs affichées sur les switcheurs sont des exemples : SWX = 2 et SWZ = 3 sur la figure 5, SWX = 4 et SWZ = 5 sur la figure 6 ; aucune ne désigne la case n°11, colonne 3, niveau 3.)

#### 7.2. Solution programmée

La mise en œuvre de la tâche 2 selon le GRAFCET ci-dessous est assurée par une carte électronique à base de microcontrôleur type PIC 16F877A dont le schéma structurel de simulation est le suivant :

**Figure 6**
[Figure, à gauche : grafcet. Étape initiale 20 → transition X2 + X5 → étape 21 : actions KM11 et « X = X+1 » sur front de Cx (flèche descendante portant Cx au-dessus de l'action) → transition Xn → étape 22 : actions KM21 et « Z = Z+1 » sur Cz (même notation) → transition Zn → étape 23 → transition X3 + X6 → retour à 20.
À droite : PIC16F877A (U1) avec quartz et condensateurs C1, C2 sur OSC1/OSC2 ; MCLR̅ relié à +Vcc par une résistance et à la masse par un bouton poussoir. RB0 ← X2 ; RB1 ← X3 ; RB2 ← X5 ; RB3 ← X6 ; RB4 ← contact S0 ; RB5 ← contact Z1 (chaque contact entre +Vcc et l'entrée, avec résistance à la masse R1 pour S0, R2 pour Z1) ; RB6 ← Cx ; RB7 ← Cz. RA0 → KM11 ; RA1 → KM12 ; RA2 → KM21 ; RA3 → KM22 ; RA4, RA5, RE0 à RE2, RC0 à RC7 non utilisées. RD0 à RD3 ← SWX (affiche 4) ; RD4 à RD7 ← SWZ (affiche 5).]

### 8. Circuit de mise en forme

Le conditionnement du signal délivré par la roue codeuse "Cx" est réalisé selon le schéma structurel ci-contre.

**Figure 7**
[Figure : « Capteur Cx » délivre V1 sur l'entrée + de ALI1 (alimenté entre 12V et la masse). L'entrée − de ALI1 est au point commun de R1 (vers la masse) et R2 (vers la sortie de ALI1). La sortie de ALI1 (tension V2) attaque l'entrée + de ALI2 (alimenté entre 12V et la masse). L'entrée − de ALI2 reçoit Vréf, point milieu du pont R3 (vers Vcc = 12V) et R4 (vers la masse). Sortie Vx de ALI2 : « Vers horloge du circuit U1 ».]

### 9. Documents constructeurs

#### 9.1. Compteur / Décompteur synchrone décimal / binaire « 4029 »

[Figure : symbole « CTR DIV 10/16 » : B/D̄ (M1), U/D̄ (M2), CE̅ (G3, active à l'état bas), PL (C4), CP (G 2,3+ / 2̄,3-), entrées P0 à P3 (4D, poids [1][2][4][8]), sorties Q0 à Q3 et TC̅.]

| Désignation | Description |
|---|---|
| PL | Entrée de chargement parallèle asynchrone activée au niveau haut |
| CE̅ | Entrée de validation activée au niveau bas |
| CP | Entrée d'horloge activée au front montant |
| P3, P2, P1, P0 | Entrées des données parallèles |
| Q3, Q2, Q1, Q0 | Sorties |
| TC̅ | Sorties de report ou de retenue |
| U/D̄ | 1 logique : Compteur ; 0 logique : Décompteur |
| B/D̄ | 1 logique : Compteur - décompteur binaire ; 0 logique : Compteur - décompteur décimal |

#### 9.2. Comparateur binaire "4585"

[Figure : brochage : A0 (10), A1 (7), A2 (2), A3 (15), B0 (11), B1 (9), B2 (1), B3 (14), entrées de cascade A>B (4), A=B (6), A<B (5) ; sorties A<B (12), A=B (3), A>B (13).]

| A3, B3 | A2, B2 | A1, B1 | A0, B0 | Cascade A>B | Cascade A<B | Cascade A=B | Sortie A>B | Sortie A<B | Sortie A=B |
|---|---|---|---|---|---|---|---|---|---|
| A3 > B3 | × | × | × | × | × | × | 1 | 0 | 0 |
| A3 < B3 | × | × | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 > B2 | × | × | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 < B2 | × | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1 > B1 | × | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 < B1 | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 > B0 | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 < B0 | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 0 | 1 | 0 | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 0 | 0 | 1 | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | × | × | 1 | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 1 | 1 | 0 | 0 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 0 | 0 | 0 | 1 | 1 | 0 |

### Dessin d'ensemble

Page 7/7 (imprimée en largeur) : « SYSTEME AUTOMATIQUE DE STOCKAGE DE BATTERIES — Mécanisme de déplacement suivant l'axe "X" », Echelle 1:2.

[Figure : coupe A-A développée, section B-B et vue 3D éclatée de l'accouplement. Dans la coupe A-A, l'ensemble de sortie (arbres 38 et 42) est horizontal, à gauche et au centre ; le réducteur est à droite, avec l'arbre intermédiaire (7) vertical et l'arbre moteur (18) vertical, en haut.

Arbre porte pignon (38), de gauche à droite : le bouchon (41), vissé en bout, ferme un canal axial percé dans (38), qui débouche par un trou radial sous l'entretoise (32) ; l'écrou à encoches (40) et sa rondelle frein serrent le pignon (39), claveté (clavette non repérée à cet endroit ; lecture : la nomenclature compte trois clavettes (27), or deux seulement sont dans le manchon), contre un épaulement de (38) ; le pignon (39) engrène avec la crémaillère ; joint à lèvre (37) dans le couvercle (35), fixé par vis (36) sur le palier (34) ; les deux roulements à billes (33), dans le palier (34), ont leurs bagues intérieures séparées par la bague entretoise (32) : la gauche s'appuie sur un épaulement de (38), la droite est serrée par l'écrou à encoches (29) et la rondelle frein (30) ; l'alésage du palier n'a pas d'épaulement ; le couvercle (35) touche la bague extérieure de gauche, un petit jeu reste entre le couvercle (31) et celle de droite ; le couvercle (31) porte un joint à lèvre (non repéré). Le palier (34) est fixé par des vis à tête hexagonale (non repérées).

Accouplement : le manchon (28) coiffe le bout de (38) et le bout de (42), chacun lié au manchon par une clavette (27) ; les deux bouts d'arbre sont séparés par un jeu axial.

Arbre de sortie (42), de gauche à droite : joint à lèvre (26) dans le couvercle (25), fixé sur le boitier (23) ; écrou à encoches (43) et rondelle frein serrant la bague intérieure du roulement (44) de gauche ; bague entretoise (24) entre les bagues intérieures des deux roulements (44), à billes ; la bague intérieure de droite s'appuie sur un épaulement de (42) ; les bagues extérieures s'appuient, côté intérieur, sur deux épaulements de l'alésage du boitier (23) ; (42) se termine par une collerette sur laquelle la roue conique (3) est fixée par les vis (2).

Arbre intermédiaire (7), de haut en bas : couvercle (14) avec vis (16) et cales clinquant (11) ; roulement à rouleaux coniques (15), bague extérieure contre le couvercle (14) ; cale de réglage (12), entre la bague intérieure et la roue ; roue dentée (10), liée par la clavette (13), en appui en bas sur un épaulement de l'arbre ; partie centrale de l'arbre, de plus grand diamètre ; pignon conique (4), lié par la clavette (6), en appui en haut sur le second épaulement, en prise avec la roue (3) ; cale de réglage (5), entre le pignon et la bague intérieure ; second roulement (15), bague extérieure contre le couvercle (8), fixé sur le boitier (9).

Arbre moteur (18) : moteur électrique Mt1 fixé sur le support (19) par les vis (20) ; pignon (21), lié par la clavette (17), retenu en bout d'arbre par une rondelle et un anneau élastique (non repérés), en prise avec la roue (10). Le carter (1) reçoit le boitier (23) (vis (22)), le boitier (9) et le support moteur.

Section B-B (« Seules les pièces (27), (28), (38) et (45) sont représentées ») : le manchon (28), fendu, est serré sur l'arbre (38) par la vis (45) qui traverse la fente ; la clavette (27) est entre (38) et (28).

Vue 3D éclatée : le manchon (28) en deux coquilles (fente longitudinale), quatre vis (45), la clavette (27), les arbres (38) et (42).]

## Partie A — Génie mécanique

10 points (dossier réponses, pages 1/8 à 4/8).

### A.1. Analyse fonctionnelle

En se référant au dessin d'ensemble (page 7/7 du dossier technique)

1.1. Compléter le diagramme F.A.S.T partiel relatif à la fonction FP : « Déplacer horizontalement l'ensemble suivant l'axe X », en indiquant les fonctions techniques ou les composants manquants.

FP : Déplacer horizontalement l'ensemble suivant l'axe X

| | Fonctions techniques | Composants + repères |
|---|---|---|
| FT1 | …………… | Moteur électrique Mt1 |
| FT2 | Transmettre et adapter le mouvement de rotation de l'arbre moteur (18) à l'arbre de sortie du réducteur (42). | …………… |
| FT3 | Transmettre le mouvement de rotation de l'arbre (42) à l'arbre porte pignon (38). | …………… |
| FT4 | Transformer le mouvement de rotation de l'arbre porte pignon (38) en translation du mécanisme. | …………… |

1.2. En se référant au dossier technique, Compléter la chaine de transmission de mouvement du mécanisme de déplacement horizontal suivant X (repères).

Moteur Mt1 → (18,17) → [……] → [……] → (13,7,6) → [……] → [……] → (2,27,42) → (28,45) → [……] → [……] → Crémaillère

[Figure : la chaîne est imprimée sur deux lignes ; la première va de gauche à droite jusqu'à la première case vide qui suit (13,7,6), puis la chaîne redescend et la seconde ligne se lit de droite à gauche.]

1.3. La liaison entre l'arbre (42) et l'arbre porte pignon (38) est assurée par un organe de transmission. (Voir figure ci-contre).

[Figure : vue 3D de l'organe monté en bout des deux arbres : repères 28, 27, 38, 45 (quatre vis), 42.]

a. Indiquer le type de cet organe. (Cocher la bonne réponse).
- ☐ Accouplement rigide
- ☐ Accouplement élastique
- ☐ Joint de cardan

b. Donner le rôle des vis (45).
……………

c. Compléter le tableau ci-dessous par « vrai » ou « faux ».

| Affirmation | vrai / faux |
|---|---|
| Ce type d'organe demande un alignement parfait des deux arbres à accoupler | …… |
| Ce type d'organe assure une transmission sécurisée | …… |
| Ce type d'organe absorbe les vibrations | …… |

### A.2. Analyse structurelle et conception

#### 2.1. Vérification du choix du moteur

a. Déterminer le nombre de dents des roues dentées Z21 et Z10. On donne le rapport de réduction global r18-42 = 0.10878 et l'entraxe a7-18 = 98 mm.
Z21 = ……  Z10 = ……

b. Citer deux conditions d'engrènement des roues coniques (3,4)
……………

c. Calculer la vitesse de rotation N18 de l'arbre moteur sachant que N38 = N42 = 159 tr/min.
N18 = ……

d. Sachant que la course « C » du mécanisme pour atteindre la dernière position du casier est C=1500mm. On donne : m39-cr = 2 mm, Z39 = 36 dents et N39 = 159 tr/min.
Calculer le nombre de tours n39 nécessaire effectués par le pignon (39) pour avoir la course «C».
n39 = ……

e. En déduire le nombre de dents nécessaire Zcr de la crémaillère.
Zcr = ……

[Figure : vue 3D du pignon (39) sur l'arbre (38), engrenant avec la « Crémaillère (Zcr) ».]

f. Calculer la vitesse de déplacement de l'ensemble suivant X « V39 ».
V39 = ……

g. On donne le rendement global ηg = 0.812 ; le couple exercé sur l'arbre (42) : C42 = 85 N.m, calculer la puissance du moteur Pm.
Pm = ……

h. Le constructeur a utilisé un moteur de référence « LS90L ». En se référant au dossier technique page 4/7, vérifier si son choix est conforme ? Justifier. Sachant que Vmax = 0.7 m/s.
……………

#### 2.2. Cotation fonctionnelle

a. JA est-elle maximale ou minimale ? Justifier
……………

b. Tracer la chaîne de cotes relative à la condition JA…

[Figure : demi-coupe (moitié supérieure, au-dessus de l'axe) du palier et de l'accouplement, repères 38, 37, 36, 35, 34, 33, 32, 31, 30, 29, 28, 27, 42. La condition, notée « JA…… » (la suite de l'indice est à compléter), est une flèche horizontale orientée vers la droite, placée sous le dessin : son origine est sur la face d'extrémité droite du couvercle (31), son extrémité sur la ligne de rappel de la face gauche du manchon (28), qui est aussi celle de l'épaulement de (38). Dans le palier, la bague intérieure gauche (33) est contre un épaulement de (38), sa bague extérieure touche le couvercle (35), (35) et (31) sont en appui sur les deux faces du palier (34) ; un jeu sépare (31) de la bague extérieure droite. Sous l'extrémité de la flèche, une case « 38 » (premier repère de la chaîne) est déjà portée.]

#### 2.3. Vérification du dimensionnement de l'arbre porte pignon (38)

L'arbre porte pignon (38) est assimilé à une poutre cylindrique pleine de diamètre d. cette [sic] poutre est soumise à une sollicitation composée de flexion et de torsion.

Mf idéal = (1 − 1/(2λ))·(MfzMax) + (1/(2λ))·√(MfzMax² + Mt²) ; pour l'acier : λ = Rpg / Rpe = 0.5

On donne l'effort tangentiel maximal de la crémaillère sur le pignon (39) : ‖F⃗t‖ = 2500 N.

a. Calculer le moment de torsion Mt sur l'arbre porte pignon (38).
Mt = ……

b. On donne le moment de flexion maxi MfzMax = 154 N.m, calculer le moment idéal de flexion Mf idéal
Mf idéal = ……

[Figure : vue en bout : pignon (39) (cercle primitif en trait mixte) sur l'arbre (38), au-dessus de la crémaillère ; l'effort F⃗t est représenté au point de contact, horizontal, dirigé vers la gauche.]

c. Calculer le diamètre minimal dmin pour que la poutre résiste en toute sécurité à la flexion-torsion. Rpe = 280 MPa.
dmin = ……

d. En se référant au dessin d'ensemble (page 7/7 du dossier technique), relever le plus petit diamètre de l'arbre (38) et vérifier si le concepteur a respecté la condition de résistance ou non.
dmesuré = ……

(lecture : le diamètre est à mesurer sur le dessin, il n'est pas coté. La plus petite portée de (38) est son bout engagé dans le manchon, lu ≈ 24 mm réels, soit ≈ 12 mm sur le dessin d'origine au format A3 à l'échelle 1:2 ; le fichier numérisé est réduit au format A4. Étalons concordants : portées Ø40 et Ø32 de (42), cotées page 4/8, et entraxe de 98 mm entre (7) et (18). Le pignon (39) ne peut pas servir d'étalon : il est dessiné avec un diamètre primitif ≈ 85 mm au lieu de 2 × 36 = 72 mm.)

#### 2.4. Etude de conception de la nouvelle solution

Suite à l'analyse et vérification des différents guidages, des moyens de transmission et du moteur électrique et pour résoudre le problème posé, le constructeur a remplacé l'accouplement rigide par un accouplement élastique et il a inséré un limiteur de couple à friction conique pour assurer la sécurité. Il propose aussi de remplacer les roulements rigides à billes (44) par des roulements à rouleaux coniques.

a. A l'échelle du dessin, compléter le montage des roulements R1 et R2 et placer les tolérances demandées. (Voir page 5/7 du dossier technique)

[Figure : dessin « Ech: 2:3 » à compléter, axe horizontal, repères 56, 54, 53, 52, 51, 26, 25, 23, R1, R2 (en haut), 50, 49, 48, 47, 46, 42 (en bas).
Déjà dessinés : à gauche, l'accouplement élastique (plateau (50) claveté sur l'arbre de gauche, non repéré ; tampons (49) montés sur les doigts (48), eux-mêmes vissés dans le disque conique (47)) et le limiteur de couple (disque conique (47) dans le plateau conique (46) claveté en bout de (42), plateau (56) où sont vissés les goujons (54), empilages de rondelles (53) entre (46) et les écrous (52), contre-écrous (51)) ; au centre, le couvercle (25) avec le joint à lèvre (26), fixé par vis sur le boitier (23) ; à droite, l'arbre (42) avec ses portées, les deux roulements à rouleaux coniques R1 (à gauche) et R2 (à droite), les axes de leurs rouleaux concourant vers l'intérieur, entre les deux roulements, et la collerette de (42), percée. L'arbre (42) a un épaulement contre la bague intérieure de R2, à droite ; à gauche de R1, une portée d'environ Ø40 est laissée avec des contours interrompus, à la place de l'écrou à encoches (43) et de sa rondelle frein. L'alésage du boitier (23) n'est pas tracé autour des bagues extérieures (hachures interrompues). Aucun arrêt axial des bagues n'est dessiné hormis ce qui appartient à l'arbre et au boitier tels que tracés.
Cotes à compléter (pointillés pour la tolérance) : Ø50 …… (logement du joint dans (25)), Ø32 …… (portée du joint sur (42)), Ø90 …… et Ø40 …… (R1), Ø90 …… et Ø40 …… (R2).]

b. En se référant à la page 4/7 du dossier technique et au dessin ci-dessus compléter le graphe pour le réglage du couple d'adhérence du limiteur (repères).

Desserrer (51) → Desserrer ou serrer …… → Serrer ……

c. Justifier l'utilisation du matériau du tampon (49).
……………

### A.3. Réalisation et production

On se propose d'usiner une série du plateau (56). D'après le croquis de phase, on demande d'identifier les opérations et choisir les outils nécessaires à la réalisation des surfaces : ① et ②. (Cocher les cases correspondantes).

[Figure : croquis de phase : le plateau en coupe, vu de profil (disque mince dont l'axe est horizontal). Mise en position numérotée 1 (à gauche, en haut), 2 et 3 (à gauche, en bas, sur la même flèche), 4 (dans l'alésage, flèche vers le haut), 5 (point sur l'axe) ; symbole de serrage ($ avec triangle) dans l'alésage, en bas. Surface ① : la face droite, cotée Cf1 (épaisseur, depuis la face gauche). Surface ② : le diamètre extérieur, coté 2Cf2.]

| Surface à usiner | Chariotage | Dressage | Perçage | Outil : plaquette carrée (en losange sur le porte-outil) | Outil : foret hélicoïdal | Outil : plaquette triangulaire |
|---|---|---|---|---|---|---|
| ① | | | | | | |
| ② | | | | | | |

[Figure : les trois outils sont dessinés en tête de colonne.]

## Partie B — Génie électrique

10 points (dossier réponses, pages 5/8 à 8/8).

### B.1. Etude du GRAFCET

En se référant aux pages 1/7, 2/7 et 3/7 du dossier technique, compléter les grafcets ci-dessous relatifs au stockage/déstockage d'une batterie vers ou depuis **la case n°11**.

**Grafcet de coordination** (entièrement pré-rempli)

[Figure : étape initiale 0, divergence en OU.
Gauche : transition ST.S0.Z1.ℓ0.PB.C̄v11 → étape 1 « //Prendre batterie » → X15 → étape 2 « //Déplacer préhenseur vers destination » → X23 → étape 3 « //Poser batterie » → X35 → étape 4 « //Rendre préhenseur en position initiale » → X43.
Droite : DST.S0.Z1.ℓ0.P̄B.Cv11 → étape 5 « //Déplacer préhenseur vers destination » → X23 → étape 6 « //Prendre batterie » → X15 → étape 7 « //Rendre préhenseur en position initiale » → X43 → étape 8 « //Poser batterie » → X35.
Convergence et retour à 0.]

**Grafcet tâche 1 — Prendre batterie** (à compléter)

10 (initiale) → [……] → 11 : [……] → ℓ1 → 12 : [……] [T] → t/12/2s → 13 : [……] → ℓ0 → 14 : [……] → Z1+Z3 → 15 → [……] → retour à 10.

**Grafcet tâche 2 — Déplacer préhenseur vers destination** (à compléter)

20 (initiale) → X2 + X5 → 21 : KM11 → [……] → 22 : KM21 → [……] → 23 → X3 + X6 → retour à 20.

**Grafcet tâche 3 — Poser batterie** (à compléter)

30 (initiale) → [……] → 31 : [……] [……] → t/31/2s → 32 : [……] → [……] → 33 : [……] → Z3+Z1 → 34 : [……] → ℓ0 → 35 → [……] → retour à 30.

**Grafcet tâche 4 — Rendre préhenseur en position initiale** (à compléter)

40 (initiale) → [……] → 41 : [……] → Z1 → 42 : [……] → S0 → 43 → [……] → retour à 40.

### B.2. Etude du circuit de mise en forme

Se référer, dans cette partie, à la page 6/7 du dossier technique

1. Quel est le régime de fonctionnement de chacun des amplificateurs A.L.I1 et A.L.I2 ?
A.L.I1 : ……………
A.L.I2 : ……………
2. Donner l'expression de V2 en fonction de V1, R1 et R2.
3. En déduire le nom du montage à base d'A.L.I1.
4. Exprimer Vréf puis calculer sa valeur pour R3 = 10KΩ et R4 = 2KΩ.
5. Compléter l'oscillogramme de Vx ci-dessous.

[Figure : deux graphes alignés, même quadrillage de 14 carreaux en abscisse (t).
Haut : V2(V), graduations 0, 1, 2, 3, 4 (1 carreau = 1 V). Courbe pré-tracée : elle commence à ≈ 1,1 V à l'abscisse ≈ 0,9 carreau, monte en passant par 2 V à l'abscisse 2 carreaux, atteint 3 V vers 3,7, forme un palier à ≈ 3,2 V, repasse à 3 V vers 9,5, par 2 V à l'abscisse 11, et finit à ≈ 1 V vers 13,5 (lu ≈).
Bas : Vx(V), graduations 0, 4, 8, 12, 16 (1 carreau = 4 V), vierge.]

### B.3. Etude du moteur Mt1

Le moteur Mt1 est branché au réseau triphasé 230/400V ; 50Hz. En se référant à sa plaque signalétique page 5/7 du dossier technique :

1. Indiquer le couplage des enroulements du stator sur le réseau disponible, justifier.
2. Donner la vitesse de synchronisme.
3. Exprimer le glissement nominal puis calculer sa valeur.
4. En régime nominal, la mesure de la puissance par la méthode de deux wattmètres a donné : P1 = 1588 W ; P2 = 628 W. Exprimer puis calculer la valeur de la puissance active « Pa » absorbée par le moteur.
5. Exprimer le rendement « η » puis calculer sa valeur.
6. Exprimer le facteur de puissance « cosφ » puis calculer sa valeur.
7. Exprimer puis calculer de deux méthodes différentes la valeur de la puissance réactive « Qa » absorbée par le moteur.
Méthode 1 : ……………
Méthode 2 : ……………

### B.4. Gestion de déplacement du préhenseur

#### B.4.1 : Etude de la solution câblée

1. En se référant aux documents constructeurs du circuit 4029 page 6/7 du dossier technique, compléter les chronogrammes des sorties Q0, Q1, Q2 et Q3 de ce circuit en fonction des états des entrées sachant que P0 = P1 = P2 = P3 = 0 et B/D̄ = 0.

[Figure : chronogramme ; neuf fronts montants de CP (marqués d'une flèche), repérés ici 1 à 9, chacun sur une ligne verticale en pointillés ; chaque impulsion de CP dure environ une demi-période.
- U/D̄ : à 1 depuis le début, passe à 0 entre les fronts 5 et 6, y reste.
- PL : à 0, sauf une impulsion brève à 1 (≈ un quart de période) qui débute sur le front 7.
- CE̅ : à 0 ; à 1 d'un instant juste avant le front 2 à un instant entre les fronts 3 et 4 (les fronts 2 et 3 tombent pendant qu'elle est à 1) ; puis à 0.
- Sorties : seul l'état initial, avant le front 1, est dessiné : Q0 = 1, Q1 = 0, Q2 = 1, Q3 = 0. Le reste est à compléter.]

2. Indiquer le mode de fonctionnement des 4 circuits U1, U2, U3 et U4 (page 5/7 du dossier technique) en cochant la réponse correcte.
- ☐ Compteurs binaires
- ☐ Compteurs décimaux
- ☐ Décompteurs binaires
- ☐ Décompteurs décimaux

3. Déterminer le modulo de chacun des circuits U1 et U2.

| | Modulo |
|---|---|
| Circuit U1 | …… |
| Circuit U2 | …… |

4. En se référant au schéma de simulation donné la page 5/7 [sic] du dossier technique, compléter le tableau suivant.

| U3 : Q3 | U3 : Q2 | U3 : Q1 | U3 : Q0 | SWX(10) | X2 | U5 : A<B | U5 : A = B | U5 : A>B | KM11 |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 2 | 0 | …. | …. | …. | …. |
| 0 | 0 | 0 | 1 | 2 | 1 | …. | …. | …. | …. |
| 0 | 0 | 1 | 0 | 2 | 1 | …. | …. | …. | …. |
| 0 | 1 | 0 | 0 | 2 | 1 | …. | …. | …. | …. |

#### B-4-2 : Etude de la solution programmée

En se référant au schéma de simulation page 6/7 du dossier technique, compléter les lignes d'instructions du programme en MikroC, permettant le déplacement du préhenseur vers la destination choisie comme il est décrit par le grafcet de la même page.

Colonne de gauche :

```c
//Déclaration des variables
bit X20, X21, X22, X23 ;
sbit X2 at RB0_bit ;
.......................................... ;
sbit X5 at RB2_bit ;
sbit X6 at RB3_bit ;
sbit S0 at RB4_bit ;
sbit Z1 at RB5_bit ;
sbit Cx at RB6_bit ;
sbit Cz at RB7_bit ;
sbit KM11 at RA0_bit ;
.......................................... ;
.......................................... ;
sbit KM22 at RA3_bit ;
int Nx,Nz,Chx,Chz,Xn,Zn;
//Déclaration d'une fonction interruption
Void interrupt ()
{
//incrémentations compteurs
if ((Cx) && (X21))    {Nx = ............. ; }
if ((Cz) && (X22))    {Nz = ............. ; }
INTCON = 0x88 ;
}
```

Colonne de droite :

```c
void main () {
INTCON = 0x88 ;
// Configuration des registres
TrisA = ................ ;
TrisB = ................ ;
TrisD = ................ ;
ADCON1 = 0xF6 ;
X20 = 1 ;   X21 = 0 ;  X22 = ............... ;  X23 = 0 ;
While(1)        {
        Chz= PortD/16 ;
        Chx= PortD - 16*Chz;
        if (Chx == (Nx/5)) Xn=1 ; else Xn=0 ;
        if (Chz == (Nz/3)) Zn =1 ; else Zn = 0 ;
X20= (X23 && (X3||X6)) || (! X21 && X20) ;
X21= ......................................................... ;
X22= ......................................................... ;
X23= ......................................................... ;
   //remise à zéro des compteurs
if(X23) {   ............... ;   ............... ;   }
   //traitement des sorties
        KM11= ............ ;
        KM21= ............ ;
   }
}
```

## Rattachement

- A.1 Analyse fonctionnelle : F.A.S.T, chaîne de transmission, accouplement → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 03-analyse-fonctionnelle-micro-tour). Hors programme : non.
- A.2.1 Vérification du choix du moteur : engrenages, pignon-crémaillère, vitesses, puissance → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 12-transmission-tour-parallele). Hors programme : non.
- A.2.2 Cotation fonctionnelle : condition JA, chaîne de cotes → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (07-communication-technique-machine-essai-traction, 05-communication-technique-poupee-mobile). Hors programme : non (2.2.b impossible sans le dessin).
- A.2.3 Flexion-torsion de l'arbre porte pignon : moment idéal, diamètre minimal → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (20-sollicitations-composees-touret-a-meuler, 19-sollicitations-composees-micro-tour). Hors programme : non (d : donner le diamètre mesuré, ≈ 24 mm).
- A.2.4 Nouvelle solution : roulements à rouleaux coniques, tolérances, limiteur de couple, accouplement élastique → technologie-bac-techniques/16-transmission-palan-electrique (10-assemblages-chariot-elevateur, 09-assemblages-extrudeuse-pate-a-savon). Hors programme : non (2.4.a impossible sans le dessin).
- A.3 Réalisation : croquis de phase, opérations de tournage et outils → technologie-bac-techniques/25-projet-maquette-mecanisme-a-came (24-projet-maquette-train-epicycloidal). Hors programme : non.
- B.1 GRAFCET de coordination des tâches et grafcets de tâches → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Mise en forme : A.L.I en linéaire et en comparateur → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.3 Moteur asynchrone triphasé : couplage, glissement, méthode des deux wattmètres, puissances → technologie-bac-techniques/38-moteur-asynchrone-puissances (37-moteur-asynchrone-constitution-couplage, 36-reseau-triphase). Hors programme : non.
- B.4.1 Solution câblée : compteur 4029, modulo, comparateur 4585 → technologie-bac-techniques/31-compteurs-integres-synchrones (29-additionneur-soustracteur-comparateur). Hors programme : non ; le 4029 et le 4585 ne sont pas dans la fiche, mais leur document constructeur est fourni.
- B.4.2 Solution programmée : MikroC, interruption, mise en équation du GRAFCET → technologie-bac-techniques/33-grafcet-synchronise (26-interruptions-microcontroleur). Hors programme : non.
