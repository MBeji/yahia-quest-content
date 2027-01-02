---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2026
type_session: controle
page: "https://examens.tn/fr/bac-2026-technologie-sciences-techniques-session-controle/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMTYzNzA2LnBkZg=="
consulte_le: 2027-01-02
sha256: eed1b35b0abccce1fc55a632c3265f5407184969b3bea2e57622c95a56f20c16
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, Session de contrôle 2026 · Épreuve : Technologie · Section : Sciences techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8, 2/8, 3/8 et 4/8 (10 points) ; B. Partie génie électrique pages 5/8, 6/8, 7/8 et 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **UNITE DE TRANSFERT ET DE DECOUPAGE DE TUBES EN PVC**.

## Dossier technique

### I. Présentation
[Figure 1 : photo. « Tube PVC » avancé entre des « Galets » (deux visibles sur les trois ; l'un est porté par le « Moteur M1 + réducteur ») ; « Pupitre » ; « Scie » circulaire et « Moteur M2 » sur une tête suspendue au « Vérin C1 » vertical ; « Vérin C2 » (serrage) ; « Moteur M3 » sous le convoyeur qui porte le « Tronçon » découpé.]

Cette unité (Figure 1) est destinée à transférer et découper des tubes PVC en tronçons de longueurs prédéfinies.
Elle comporte essentiellement :
- Un moteur M1, accouplé à un réducteur, permet d'avancer le tube d'une longueur prédéfinie ;
- Trois galets d'avance et de guidage du tube ;
- Un moteur M2 pour l'entrainement de la scie circulaire ;
- Un vérin pneumatique C1 pour la montée et la descente de la scie circulaire ;
- Un vérin pneumatique C2 pour le serrage du tube par un étau de maintien lors de découpage ;
- Un moteur M3, accouplé à un réducteur, entraine un convoyeur d'évacuation des tronçons ;
- Un codeur optique incrémental Ci (non représenté) solidaire de l'arbre du moteur M1, mesure la longueur du tronçon à découper ;
- Un pupitre permet à l'opérateur de saisir et de valider le nombre et la longueur des tronçons.

### II. Fonctionnement
Initialement, la scie circulaire est en position haute (ℓ10=1) et l'étau de serrage est ouvert (tube desserré : ℓ20=1).
L'arrivée du tube est détectée par le capteur Cp (non représenté). Ce tube passe entre les trois galets.
L'opérateur fixe le nombre Nc de tronçons à découper et la longueur Lc de chacun à l'aide de trois roues codeuses décimales.
Une fois les conditions initiales sont vérifiées, l'action sur le bouton Dcy provoque le fonctionnement du Grafcet de conduite enclenchant les tâches suivantes :
- **Tâche 1** : Avancer le tube. L'avance du tube d'une longueur LT est assurée par les trois galets dont l'un est entraîné par le moteur M1. Un compteur Q1 s'incrémente à chaque impulsion générée par un codeur optique jusqu'à atteindre la longueur demandée Lc (N1 = 1 lorsque LT = Lc).
- **Tâche 2** : Serrer et désserrer [sic] le tube. Le serrage du tube est effectué par la sortie de la tige du vérin C2 liée au mors mobile de l'étau de maintien jusqu'à l'action du capteur ℓ21. Une fois le tube est découpé, la tige du vérin C2 recule jusqu'à l'action du capteur ℓ20 pour désserrer [sic] le tube.
- **Tâche 3** : Découper le tube. Une fois le tube est serré, le moteur M2 fonctionne et le vérin C1 assure la descente de la scie de découpage jusqu'à l'action du capteur ℓ11. L'action du capteur ℓ11 provoque la montée de la scie par le vérin C1 jusqu'à l'action du capteur ℓ10, le moteur M2 reste en fonctionnement.

Le comptage des tronçons découpés est réalisé par un compteur Q2. Le cycle recommence si le nombre de tronçons découpés NT est inférieur au nombre fixé Nc (NT < Nc). En cas d'égalité (NT=Nc), le cycle s'arrête et le compteur sera mis à zéro (N2 = 1 lorsque NT = Nc).
NB : Le moteur M3 qui entraine le convoyeur tourne en permanence et il ne fera pas l'objet de notre étude.

### III. Choix technologique

| Actions | Effecteurs | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|---|
| Avancer le tube à une longueur donnée | Galet | Moteur à courant continu M1 | KM1 | - |
| Serrer / desserrer le tube | Etau de serrage | Vérin C2 — SC2 | 14M2 | ℓ21 |
| Serrer / desserrer le tube | Etau de serrage | Vérin C2 — RC2 | 12M2 | ℓ20 |
| Découper le tube | Scie | Vérin C1 — SC1 | 14M1 | ℓ11 |
| Découper le tube | Scie | Vérin C1 — RC1 | 12M1 | ℓ10 |
| Découper le tube | Scie | Moteur asynchrone triphasé M2 | KM2 | - |

- Bouton poussoir de départ du cycle (non représenté) Dcy
- Capteur présence du tube à découper (non représenté) Cp
- Longueur d'un tronçon découpé : Q1=Q1+1 ; LT=LC → N1=1
- Nombre de tronçons à compter : Q2=Q2+1 ; NT<NC → N2=0 ; NT=NC → N2=1

### IV. Mécanisme d'entrainement du tube à découper
**4.1. Description du fonctionnement** (voir dessin d'ensemble page 7/7 du dossier technique)
**a. Motorisation.** Le moteur M1 transmet son mouvement de rotation au galet (40) par :
- Un accouplement {2, 3, 4, 5} ;
- Un engrenage à vis sans fin et roue creuse (16-20) ;
- Un réducteur à train épicycloïdal {22, 27, 31, 41, 45}.

**b. Freinage.** Le moteur M1 est accouplé à un frein à disque à manque de courant qui fonctionne comme suit :
A la mise sous tension du moteur M1, l'électro-aimant (8) attire le disque mobile (7) qui comprime les ressorts (11) et libère le plateau (48).
A la mise hors tension, l'électro-aimant (8) n'est plus alimenté et, sous la pression des ressorts (11), le disque mobile (7) s'appuie sur le plateau (48) pour arrêter le galet (40).

**c. Chaine cinématique**

| Moteur M1 | Roue et vis sans fin | Train épicycloïdal | Galet d'entrainement |
|---|---|---|---|
| PM = 336 W ; NM1 = ? | Z16 = 3 filets ; Z20 = 85 dents | Z22 = 38 dents ; Z27 = 25 dents ; Z31 = 101 dents ; m = 2 mm | D39+40 = 270 mm ; N40 = 10 tr/min ; vitesse de déplacement du tube imposée par le C.d.C.F : 0,12 m/s ≤ Vt ≤ 0,16 m/s |

**4.2. Nomenclature**

| Rep | Nb. | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 2 | Moyeu expansible |
| 3 | 1 | Elément élastique |
| 4 | 2 | Vis sans tête à six pans creux |
| 5 | 2 | Clavette parallèle forme A |
| 6 | 1 | Cache de protection |
| 7 | 1 | Disque mobile |
| 8 | 1 | Électro-aimant |
| 9 | 1 | Corps porte électro-aimant |
| 10 | 4 | Vis à tête cylindrique à six pans creux |
| 11 | 4 | Ressort |
| 12 | 1 | Bague |
| 13 | 1 | Roulement à deux rangées de billes |
| 14 | 2 | Bouchon |
| 15 | 2 | Joint plat |
| 16 | 1 | Vis sans fin Z16 = 3 filets |
| 17 | 1 | Joint plat |
| 18 | 4 | Vis à tête cylindrique à six pans creux |
| 19 | 1 | Couvercle |
| 20 | 1 | Roue dentée creuse Z20 = 85 dents |
| 21 | 1 | Jante |
| 22 | 3 | Pignon Z22 = 38 dents |
| 23 | 1 | Roulement a [sic] une rangée de billes |
| 24 | 1 | Bague spéciale |
| 25 | 3 | Roulement à aiguilles |
| 26 | 1 | Clavette parallèle forme A |
| 27 | 1 | Pignon arbré Z27 = 25 dents |
| 28 | 1 | Ecrou à encoches |
| 29 | 1 | Rondelle frein |
| 30 | 1 | Demi carter de droite |
| 31 | 1 | Couronne Z31 = 101 dents |
| 32 | 4 | Vis à tête cylindrique à six pans creux |
| 33 | | Cales de réglage |
| 34 | 1 | Anneau élastique pour alésage |
| 35 | 1 | Roulement à aiguilles |
| 36 | 1 | Roulement à deux rangées de billes |
| 37 | 1 | Demi carter de gauche |
| 38 | 4 | Vis à tête cylindrique à six pans creux |
| 39 | 1 | Gaine en caoutchouc |
| 40 | 1 | Galet |
| 41 | 1 | Porte satellite |
| 42 | 1 | Joint à lèvre |
| 43 | 1 | Couvercle |
| 44 | | Cales de réglage |
| 45 | 3 | Axe porte satellite |
| 46 | 4 | Axe de guidage |
| 47 | 1 | Garniture |
| 48 | 1 | Plateau |
| 49 | 1 | Rondelle spéciale |
| 50 | 1 | Rondelle frein |
| 51 | 1 | Ecrou à encoches |

**4.3. Problème posé.** L'équipe de contrôle qualité a remarqué une imprécision des longueurs des tronçons coupés.
La précision de la coupe des tronçons et le respect de la qualité exigée, impose une synchronisation parfaite entre les différentes phases de production.
On propose une analyse du mécanisme d'entrainement du tube à découper et particulièrement la liaison encastrement (galet (40) / porte satellite (41)) et les moyens de transmission pour identifier les causes des problèmes et trouver des solutions.

**4.4. Ressources**

**a. Dessin de définition du pignon arbré (27).**
[Figure : axe horizontal. À gauche bout fileté (entaillé pour la rondelle frein), gorge, puis corps lisse avec rainure de clavette fermée (coupe locale) ; denture vers le milieu-droit ; puis une portée Ø24 (le corps à gauche de la denture est dessiné au même diamètre) et, à droite, le bout Ø20 avec chanfrein 1x45°. Cotes depuis le bout gauche : 80 jusqu'à la face droite de la denture ; 102 jusqu'à l'épaulement entre Ø24 et Ø20 ; longueur totale 135. Vues 3D : « Pièce brute » (cylindre), « Pièce usinée après la phase 20 », « Pièce finie ».]

**b. Eléments standards.** [Dessins de la rondelle frein (d1, S, E, G, angle 25°) et de l'écrou à encoches (d, D, B, S, t=S/2, 30°).]

| d x pas | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| 15 x 1 | 25 | 5 | 4 | 13,5 | 4 | 1 |
| 17 x 1 | 28 | 5 | 4 | 15,5 | 4 | 1 |
| 20 x 1 | 32 | 6 | 4 | 18,5 | 4 | 1 |
| 25 x 1,5 | 38 | 7 | 5 | 23 | 5 | 1,25 |

[Dessin d'une clavette dans l'arbre et le moyeu : a, b, j, k, Ø d.]

| d | a | b | j | k |
|---|---|---|---|---|
| 12 à 17 | 5 | 5 | d - 3 | d + 2,3 |
| 17 à 22 | 6 | 6 | d – 3,5 | d + 2,8 |
| 22 à 30 | 8 | 7 | d – 4 | d + 3,3 |

### V. Contrôle du nombre de tronçons à découper
Les tronçons de mêmes dimensions sont regroupés en lots dont le nombre de tronçons est fixé par l'opérateur. Le contrôle de ce nombre est assuré par une carte électronique conformément au schéma synoptique suivant :

[Figure 2 : bloc 1 « Consigne SW1 » → entrée A du bloc 3 « Unité Arithmétique et Logique U.A.L » ; X5 → CLK du bloc 2 « Compteur » → entrée B de l'U.A.L ; bloc 4 « Select. Aff. Sc » → entrée S ; sortie F → « Afficheur 7 segments » ; sortie P̄ → entrée LOAD du compteur.]

- **Bloc 1** : Une roue codeuse décimale (SW1) permettant à l'opérateur de fixer le nombre (Nc) de tronçons à découper.
- **Bloc 2** : Circuit séquentiel à base du circuit intégré 74HC190 permettant de compter le nombre de tronçons découpés à chaque activation de l'étape 5 du GRAFCET (X5=1).
- **Bloc 3** : Un circuit combinatoire à base d'U.A.L 74HC181 permettant de calculer la différence entre le nombre de tronçons à découper (Nc) et celui de tronçons découpés (NT). En cas d'égalité des deux nombres (Nc=NT), le compteur sera mis à zéro par désactivation de la sortie P̄ de l'U.A.L (P̄=0).
- **Bloc 4** : Un circuit combinatoire permettant de choisir l'affichage, soit du nombre Nc soit de la différence (Nc-NT), par action sur le bouton Sc.

**Schéma de simulation de la carte**
[Figure 3 :
- U1 = 74HC190 : entrées A, B, C, D à la masse ; CLK ← X5 ; CTEN (active à 0) et D/Ū à la masse ; RCO et TC non reliés ; QA, QB, QC, QD → B0, B1, B2, B3 de U2 ; LOAD (active à 0) ← sortie P̄ de U2.
- U2 = 74HC181 : A0 à A3 ← roue codeuse SW1 (affiche 4) ; entrées A et B et sorties F, G, P dessinées avec un rond d'inversion ; CN et M à la masse ; S1 et S2 à l'alimentation (+) ; S0 et S3 reliées ensemble, au nœud du bouton Sc (Sc vers l'alimentation +) avec la résistance R2 vers la masse ; F0 à F3 → afficheur 7 segments ; A=B, CN+4 et G non reliés.]

**Table de fonctionnement du circuit intégré 74HC190**

| CLK | D/Ū | LOAD̄ | CTEN̄ | Fonction |
|---|---|---|---|---|
| X | X | 0 | X | Chargement |
| X | X | 1 | 1 | Blocage |
| ↑ | 0 | 1 | 0 | Comptage |
| ↑ | 1 | 1 | 0 | Décomptage |

[Brochage 74HC190 : A 15, B 1, C 10, D 9, D/Ū 5, CLK 14, LOAD 11, CTEN 4 ; QA 3, QB 2, QC 6, QD 7, RCO 13, TC 12.]

**Extrait de la table de fonctionnement du circuit intégré 74HC181**

| S3S2S1S0 | M=1 | M=0, CN=0 | M=0, CN=1 |
|---|---|---|---|
| 0000 | F = Ā | F = A plus 1 | F = A |
| 0001 | F = (A+B)‾ (tout complémenté) | F = (A + B) plus 1 | F = A + B |
| 0010 | F = Ā.B | F = (A + B̄) plus 1 | F = A + B̄ |
| 0011 | F = 0 | F = 0 | F = −1 |
| 0110 | F = A⊕B | F = A − B | F = A − B − 1 |
| 0111 | F = A.B̄ | F = A.B̄ | F = A.B̄ − 1 |
| 1000 | F = Ā + B | F = A plus A.B plus 1 | F = A plus A.B |
| 1001 | F = (A⊕B)‾ (tout complémenté) | F = A plus B plus 1 | F = A plus B |
| 1011 | F = A.B | F = A.B | F = A.B − 1 |
| 1111 | F = A | F = A | F = A − 1 |

[Brochage 74HC181 : A0 2, A1 23, A2 21, A3 19 ; B0 1, B1 22, B2 20, B3 18 ; CN 7 ; S0 6, S1 5, S2 4, S3 3 ; M 8 ; F0 9, F1 10, F2 11, F3 13 ; A=B 14 ; CN+4 16 ; P 17 ; G 15.]

**N.B** : Pour S = 0110, la sortie P̄ vaut 1 dès qu'au moins un bit Ai est égal à 1 et le bit correspondant Bi est égal à 0. Ainsi, P̄ = 0 lorsque A = B.

### VI. Etude du circuit de mise en forme du signal délivré par le capteur optique
La mise en forme du signal délivré par le capteur optique incrémental Ci est réalisé par une carte électronique conformément au schéma de principe (Fig. 4).
On donne ci-dessous (Fig. 5) les caractéristiques de transfert des amplificateurs A.L.I.1 et A.L.I. 2.

[Figure 4 : alimentation 12 V. Une résistance puis une LED vers la masse (émetteur optique) ; « Roue coudeuse » [sic] entre la LED et un phototransistor ; collecteur du phototransistor au 12 V, émetteur → R1 → masse, V1 = tension aux bornes de R1 ; V1 → bloc A.L.I.1 → V2 ; pont R3 (du 12 V) – R2 (à la masse) dont le point milieu donne Vréf ; V2 et Vréf → bloc A.L.I.2 → V3 (le fil de V2 croise la branche R3–R2 sans point de jonction : il n'y est pas relié).]
[Figure 5 : V2 = f(V1) (« A.L.I.1 ») : V1 de 0 à 5 V, V2 de 0 à 12 V ; droite de (0 ; 0) à (4 V ; 8 V), tirets aux coordonnées du dernier point. V3 = f(V2) (« A.L.I.2 ») : V2 de 0 à 10 V ; V3 = 0 jusqu'à V2 = 4 V, puis échelon vertical à 12 V, palier à 12 V jusqu'à V2 = 8 V.]

### VII. Contrôle de l'avance du tube
Le contrôle de l'avance du tube à une longueur donnée (Lc) est assuré par une carte électronique à base d'un microcontrôleur type PIC 16F876A dont le schéma structurel de simulation est donné ci-dessous.

[Figure 6 — PIC16F876A :
- RA0 ← X1 ; RA1 ← X2 ; RA2 → base d'un transistor NPN ; bobine KM1 (diode en parallèle) entre Vcc et le collecteur, émetteur à la masse ; RA3 à RA5, OSC1, OSC2 non reliés ; MCLR au +.
- RB0/INT ← Ci ; RB1 non reliée ; RB2 → RS, RB3 → E, RB4 → D4, RB5 → D5, RB6 → D6, RB7 → D7 de l'afficheur LCD. LCD : VSS et RW à la masse, VDD et VEE au +, D0 à D3 non reliées. Écran : « Fin Avance » / « LT=400cm ».
- RC0 à RC3 ← roue codeuse SW2 : Unités (affiche 0) ; RC4 à RC7 ← roue codeuse SW3 : Dizaines (affiche 4).]

Le programme gérant le fonctionnement du grafcet de la tâche 1 respecte le cahier des charges ci-dessous :
L'opérateur fixe la longueur du tronçon à découper (Lc) avec les deux roues codeuses décimales (SW2 pour les unités et SW3 pour les dizaines). Le capteur optique incrémental Ci génère une impulsion à chaque avance de 10 cm du tube. Ces impulsions sont appliquées à l'entrée RB0 et comptées quand l'étape X11 est active. L'afficheur LCD affiche instantanément la longueur (LT) du tronçon en cm et le moteur M1 fonctionne. Lorsque Lc= LT (N1 = 1), le compteur se bloque, le moteur M1 s'arrête et l'afficheur LCD affiche sur la première ligne " Fin Avance" et sur la deuxième ligne la valeur de LT.
L'activation de l'étape X10 remet le compteur à zéro (LT= 0 cm).

### VIII. Caractéristiques du moteur d'entraînement du galet
Le moteur M1 utilisé est du type à courant continu à aimant permanent alimenté sous la tension U=36V. La résistance de l'induit, mesurée à chaud, est R = 0,5 Ω.

[Figure 7.
- Caractéristiques mécaniques T=f(n) : Tr, Tu (N.m) de 0 à 3 (carreau 0,1) ; n (tr/min), axe interrompu après 0, gradué 1000 à 1500 (carreau 20). Tr, croissante : ≈ 1,15 au bord gauche (≈ 900 tr/min), ≈ 1,6 à 1200, ≈ 2,05 à 1400, se redresse jusqu'à ≈ 2,7 vers 1530. Tu : droite décroissante de (≈ 1420 ; 3) à (≈ 1560 ; 0). Intersection lue (1460 tr/min ; 2,2 N.m), sur un nœud du quadrillage ; elle redonne I = 12 A sur l'autre courbe et la puissance PM = 336 W de la page 3/7.
- Caractéristique électromécanique n=f(I) : I (A), axe interrompu après 0, gradué 11, 12, 13 (carreau 0,2 A) ; n de 1300 à 1500 et au-delà, axe interrompu (carreau 10 tr/min). Droite de (≈ 10,5 A ; 1485) à (≈ 13,5 A ; 1437), passant par ≈ (12 A ; 1460) et (12,6 A ; 1450).]

### Dessin d'ensemble (page 7/7) — Mécanisme d'entraînement du tube à découper, échelle 1:2 ; détail E échelle 1:1

[Deux coupes (A-A et B-B), un détail E, des vues 3D (galet 39-40 et porte-satellites 41 ; train et vis ; accouplement 2-3). « Ajustement serré » est écrit entre le galet (40) et le porte-satellites (41). (lecture : page A3 réduite à l'A4 dans le scan, vérifié sur le galet Ø270, qui mesure ≈ 95 mm de papier, et sur les roulements ; 1 mm de papier du scan vaut 2,83 mm en coupe A-A ou B-B et 1,41 mm au détail E. Deux dessins ne respectent pas les cotes annoncées : les dentures sont tracées pour m ≈ 1,5 au lieu de 2, et (27) mesure ≈ 28,5 et ≈ 24 mm là où la page 4/7 cote Ø24 et Ø20.)
**Coupe A-A, de gauche à droite.**
- Galet (40) avec sa gaine (39), emmanché serré sur le bout gauche du porte-satellites (41).
- Porte-satellites (41), arbre de sortie : collet, portée du joint à lèvre (42) logé dans le couvercle (43), anneau élastique (non repéré) qui arrête à gauche la bague intérieure du roulement à deux rangées (36) ; épaulement de (41) à droite de cette bague. La bague extérieure de (36) est logée dans l'alésage du demi-carter gauche (37) et serrée entre le couvercle (43), à gauche, et la couronne (31) centrée dans (37), à droite. Cales (44) entre (43) et (37). Les vis (38) traversent (43) et (37) et se vissent dans la couronne (31), qui est donc fixe.
- (41) porte les trois axes (45) (bout strié emmanché dans (41)) et, dans son alésage central, le roulement à aiguilles (35), arrêté à droite par l'anneau élastique (34).
- Satellites (22) montés sur les axes (45) par les roulements à aiguilles (25) ; ils engrènent avec la couronne (31) et avec la denture du pignon arbré (27).
- **Pignon arbré (27), de gauche à droite** : bout lisse (Ø20) portant la bague intérieure du roulement à aiguilles (35), en appui à droite contre l'épaulement de (27) ; portée lisse ; denture Z27 (planétaire) ; portée portant le moyeu de la jante (21), arrêtée à gauche contre la denture, liée en rotation par la clavette (26) ; bout fileté avec rondelle frein (29) et écrou à encoches (28), qui serrent, par la bague spéciale (24), la bague intérieure du roulement (23) et la jante (21).
- Jante (21) : porte à sa périphérie la roue creuse (20), fixée par les vis (32) avec les cales (33) ; son moyeu reçoit la bague intérieure du roulement (23), en appui à gauche contre un épaulement de (21) et à droite contre la bague (24) ; la bague extérieure est logée dans le demi-carter droit (30), entre un épaulement de (30) à gauche et un couvercle (non repéré) à droite, vissé avec des cales.
- La vis sans fin (16), vue en section au-dessus, engrène avec (20). Bouchons (14) et joints (15).
**Coupe B-B.**
- Vis sans fin (16), horizontale, de gauche à droite : bout gauche guidé par un roulement à une rangée de billes (non repéré), bague intérieure entre un anneau élastique à gauche et un épaulement de (16) à droite, bague extérieure libre axialement, sous le couvercle (19) (vis (18), joint plat (17)) ; filet ; portée lisse ; roulement à deux rangées de billes (13), bague intérieure entre un épaulement de (16) à gauche et la bague (12) à droite, bague extérieure entre un épaulement du carter à gauche et un couvercle à joint à lèvre à droite (couvercle, joint et vis non repérés ; la lèvre frotte sur (12)) ; bague (12) ; cannelures portant le plateau (48) ; rondelle spéciale (49), rondelle frein (50) et écrou à encoches (51) ; bout claveté recevant un moyeu de l'accouplement.
- Frein : le corps porte-électro-aimant (9), avec l'électro-aimant (8), est fixé au carter par les vis (10) ; le disque mobile (7), guidé en translation par les axes (46), est poussé vers la droite par les ressorts (11) contre la garniture (47), placée entre (7) et le plateau (48). Une seule garniture, une seule face de frottement. **État dessiné : frein serré**, électro-aimant non alimenté, jeu entre (9) et (7). Cache de protection (6).
- Accouplement entre le moteur M1 et la vis : deux moyeux expansibles (2), l'un sur l'arbre moteur (1), l'autre sur le bout de (16), chacun avec une clavette (5) et une vis sans tête (4) ; élément élastique (3) en étoile entre eux.
- Au centre, vus de face : couronne (31), roue creuse (20), trois satellites (22) à 120° et le planétaire (27).
**Détail E** : roulement (13), joint à lèvre, bague (12), ressorts (11), électro-aimant (8), disque (7), garniture (47), plateau (48) cannelé, rondelle frein (50) et écrou (51).]

## Partie A — Génie mécanique

(10 points)

### 1. Analyse fonctionnelle (A.1)

En se référant au dossier technique, compléter le diagramme FAST partiel suivant :

**FP : Animer le galet (40) d'un mouvement de rotation**

| Fonction | Fonction technique | Processeurs et repères |
|---|---|---|
| FT1 | Transformer l'énergie électrique en énergie mécanique de rotation | Moteur M1 |
| FT2 | Transmettre le mouvement de rotation de l'arbre moteur (1) à la vis sans fin (16) | …… |
| FT3 | …… | Vis sans fin (16) + Roue creuse (20) |
| FT4 | Transmettre le mouvement de rotation du pignon arbré (27) au galet (40) | …… |
| FT41 (sous FT4) | Guider en rotation l'ensemble {roue creuse (20), jante (21), pignon arbré (27)} | …… |
| FT42 (sous FT4) | …… | Roulement à aiguilles (25) |
| FT43 (sous FT4) | …… | Roulement à deux rangées de billes (36) |
| FT44 (sous FT4) | Lier le galet (40) à l'arbre de sortie (41) | …… |
| FT5 | …… | Frein {7, 8, 9, 11, 46, 47,48} |

### 2. Analyse structurelle et conception (A.2)

**1. Etude de l'accouplement.** Compléter le tableau ci-dessous :

| Type de l'accouplement | Symbole |
|---|---|
| …… | …… |

**2. Étude du frein.** Dans cette partie on s'intéresse au choix des ressorts (11).

**2.1.** Donner le type de la commande du frein (cocher la bonne réponse) : Electromagnétique ☐ ; Mécanique ☐ ; Pneumatique ☐.

**2.2.** Donner le type de la surface de contact (d'adhérence) (Cocher la bonne réponse) : Conique ☐ ; Plane ☐ ; Cylindrique ☐.

**2.3.** Pour un couple de freinage minimal Cf = 3 N.m, le coefficient de frottement est f = 0,3 et le nombre des ressorts (11) étant 4. On donne l'expression Cf = (2/3) n f N (R³−r³)/(R²−r²).
- A partir du dessin d'ensemble page 7/7, déterminer : r = …… ; R = …… ; n = ……
- Calculer l'effort (FR) d'un seul ressort (11). FR = ……

(lecture : garniture (47) mesurée sur le détail E et la coupe B-B, la page scannée A4 étant réduite d'un A3 (échelle étalonnée, voir le dessin d'ensemble) : R lu ≈ 48 mm, r lu ≈ 30 mm, n = 1 surface. Sur le scan A4 lui-même, coupe B-B : R ≈ 17 mm, r ≈ 10,6 mm de papier.)

**2.4.** On donne : FR = k×ΔL. Calculer la raideur (k) du ressort (11) sachant que son raccourcissement est ΔL = 2 mm. Choisir le(s) ressort(s) convenable(s) en cochant la (les) bonne(s) réponse(s). k = ……

| Ressort | 1 | 2 | 3 | 4 |
|---|---|---|---|---|
| k (N/mm) | 20 | 24 | 32 | 38 |
| Choix | | | | |

**3. Cotation fonctionnelle**

**3.1.** Tracer la chaine de cote relative à la condition A.

**3.2.** Ecrire les équations AMaxi et Amini.

[Figure : demi-coupe inférieure autour du roulement (23) : pignon arbré (27), écrou (28), rondelle frein (29), bague spéciale (24), roulement (23), pièce (52) (cale entre le couvercle et le carter, repère absent de la nomenclature), demi-carter (30), jante (21), vis (32), cales (33), roue creuse (20). La condition A est cotée en haut, entre la face droite du moyeu de (21) et la face intérieure du fond de la bague (24) en vis-à-vis (flèche vers la droite). Contacts dessinés entre ces deux faces : épaulement de (21) sur la face gauche de la bague intérieure de (23), face droite de cette bague sur le bord gauche de (24). Aucune valeur imprimée.]

**4. Étude du train épicycloïdal.** Se référer au dessin d'ensemble page 7/7.

**4.1.** Compléter le tableau ci-contre par les repères des composants du train épicycloïdal.

| Composant | Repère |
|---|---|
| Satellite | …… |
| Planétaire | …… |
| Porte satellites | …… |
| Couronne | …… |

[Figure : vue 3D du train (couronne à denture intérieure, trois satellites, planétaire central, porte-satellites), flèches vers les quatre cases.]

**4.2.** Compléter la chaine cinématique partielle suivante (nom et repère).

[Chaîne : CM, NM → « Vis sans fin (16) » → [……] → « Jante (21) » → « Pignon arbré (27) » → [……] → « Axe (45) » → [……] → « Galet (40) » → C40, N40.]

**4.3.** En appliquant la formule de Willis, ωs/ps / ωe/ps = (ωs/0 − ωps/0) / (ωe/0 − ωps/0) = (−1)^k . (Produits des Zmenantes / Produits des Zmenées). Montrer que le rapport de transmission du train épicycloïdal rt = 25/126

**4.4.** Calculer le rapport de transmission du système roue et vis sans fin (20,16) rrv. rrv = ……

**4.5.** Calculer le rapport global rg du réducteur. rg = ……

**4.6.** En se référant au dossier technique page (3/7),
- **a.** Calculer la vitesse de rotation NM1 du moteur. NM1 = ……
- **b.** Choisir dans le tableau ci-dessous le moteur le plus convenable pour le mécanisme en cochant la case correspondante.

| Moteur M1 | MBT1141S | MBT82S | MBT1141L | MBT1141M |
|---|---|---|---|---|
| NM1 (tr/min) | 1500 | 3000 | 1500 | 3000 |
| Puissance (W) | 150 | 150 | 350 | 370 |
| Choix | | | | |

**4.7.** En se référant au dossier technique page (3/7), calculer la vitesse de déplacement Vtube du tube en m/s et vérifier l'exigence du cahier des charges. Vtube = ……

**5. Etude de la déformation du pignon arbré (27)**
Le pignon arbré (27) est assimilé à une poutre cylindrique de section pleine, en acier de module d'élasticité transversal G = 8.10⁴ MPa et de résistance élastique au glissement Reg = 360 MPa. Cette poutre est sollicitée à la torsion simple sous l'action du couple appliqué par la roue creuse (20) C20 = 80 N.m.

**5.1.** Le cahier des charges impose un coefficient de sécurité s=3. Calculer le diamètre minimal d27mini du pignon arbré (27) pour qu'il résiste en toute sécurité. d27mini = ……

**5.2.** A partir du dessin d'ensemble page 7/7 du dossier technique, relever le diamètre minimal d27mesuré du pignon arbré (27) et vérifier le choix du constructeur. d27mesuré = ……

(lecture : la plus petite portée de (27) est le bout porté par le roulement à aiguilles (35) ; le dessin de définition, page 4/7, cote Ø20 le plus petit diamètre. Sur la coupe A-A cette portée mesure lu ≈ 8,4 mm de papier sur le scan A4, soit ≈ 24 mm à l'échelle annoncée.)

**6. Analyse d'une solution constructive**

**6.1.** Analyser dans le tableau ci-dessous l'assemblage entre la [sic] galet (40) et le porte satellite (41). « * : encercler la bonne réponse »

| Pièces | Graphe de caractères * | Proposer un ajustement |
|---|---|---|
| Assemblage de la [sic] Galet (40) avec le porte satellite (41) | c r dé a di / c̄ r̄ dé̄ ā di̅ | Ø 36 …… |

**6.2.** Pour des raisons de stabilité de la roue (40), le concepteur a proposé de modifier la solution de la liaison encastrement par un écrou à encoches et une clavette parallèle. Compléter à l'échelle du dessin ci-contre la solution proposée.

[Figure à compléter, axe horizontal : moyeu du galet (40) en coupe (hachures en haut et en bas, alésage vide) ; à droite le porte-satellites (41) avec son collet contre le moyeu et le joint à lèvre dans le couvercle ; à gauche, hors du moyeu, un trait en crochet « [ » centré sur l'axe : bout chanfreiné de (41), qui dépasse du moyeu d'un quart de sa longueur environ (≈ 11 mm de papier pour un moyeu de ≈ 44 mm ; diamètre du bout ≈ 20 mm de papier). La portée dans le moyeu, la clavette, l'écrou et sa rondelle restent à dessiner.]

### 3. Réalisation et production (A.3)

Le travail concerne uniquement les opérations d'usinage des surfaces du pignon arbré (27) de la phase 20 (Voir croquis ci-contre)

[Croquis : pièce tenue horizontalement : grand cylindre à gauche, puis un cylindre moyen, puis un petit cylindre à droite. Surfaces : ① face droite en bout ; ② cylindre du petit diamètre (cote 2Cf2) ; ③ cylindre du diamètre moyen (2Cf3) ; ④ chanfrein en bout ; ⑤ face d'épaulement entre le petit et le moyen diamètre ; ⑥ face d'épaulement entre le moyen et le grand. Mise en position : normales 1 et 2 sous le grand cylindre ; 3 et 4 (points ⊗ sur l'axe) ; 5 en bout gauche ; un symbole de serrage au-dessus. Cotes de fabrication depuis la face gauche : Cf1 jusqu'à ①, Cf4 jusqu'à la naissance du chanfrein ④, Cf5 jusqu'à ⑤, Cf6 jusqu'à ⑥.]

**1.** Décrire le référentiel de la mise en position (trois lignes à remplir).

**2.** Compléter le tableau en précisant la (les) opération(s) à réaliser, l'outil à utiliser et la (les) cote(s) de fabrication obtenue(s).

| Surface | Dressage | Chariotage | Cote de fabrication obtenue | Outil à plaquette losange (dessin 1) | Outil à plaquette triangulaire (dessin 2) |
|---|---|---|---|---|---|
| ① | | | …… | | |
| ② + ⑤ | | | 2Cf2, Cf5 | | |
| ③ + ⑥ | X | X | …… | | |
| ④ | (case barrée) | (case barrée) | Cf4 | | |

(les deux outils sont donnés en dessin sous l'en-tête « Outil à utiliser » ; les noms « losange » et « triangulaire » sont du lecteur.)

## Partie B — Génie électrique

(10 points)

### 1. Etude du grafcet synchronisé

En se référant aux pages 1/7 et 2/7 du dossier technique, compléter les grafcets synchronisés ci-dessous.

[Figure — quatre zones.
- **Grafcet de coordination** : 0 (initiale) [Q2=0] —[CI . Dcy]→ 1 (//Avancer le tube à une longueur donnée) —[……]→ 2 (// Serrer le tube) —[……]→ 3 (//Découper le tube) —[……]→ 4 (// Desserrer le tube) —[……]→ 5 [Q2=Q2+1]. Après 5, divergence en OU : transition [……] (à gauche) qui remonte au-dessus de l'étape 0 ; transition [N̄2] (à droite) qui remonte entre la transition CI.Dcy et l'étape 1.
- **Tâche1 : Avancer le tube** : 10 (initiale) [Q1=0] —[X1]→ 11 […… ; Q1=Q1+1] —[N1]→ 12 —[……]→ 10.
- **Tâche2 : Serrer et desserrer le tube** : 20 (initiale) —[……]→ 21 [……] —[ℓ21]→ 22 —[X4]→ 23 [……] —[……]→ 24 —[X5]→ 20.
- **Tâche3 : Découper le tube** : 30 (initiale) —[……]→ 31 […… ; KM2] —[……]→ 32 […… ; KM2] —[ℓ10]→ 33 —[……]→ 30.]

### 2. Etude du circuit de comptage du nombre de tronçons

Se référer, dans cette partie, aux pages 4/7 et 5/7 du dossier technique.

**2.1.** Le circuit 74HC190 fonctionne-t-il en mode compteur ou décompteur ? Justifier votre réponse.

**2.2.** Compléter les chronogrammes des sorties QA, QB, QC et QD ainsi que l'équivalent décimal de chaque combinaison sachant que A=B=C=D= 0 et D/Ū=0.

[Chronogramme : CLK, dix impulsions (front montant actif), départ à 0. Tracés : CTEN̄ à 0 pendant les trois premiers fronts montants, passe à 1 entre le 3e et le 4e, couvre les 4e et 5e, puis retombe à 0 juste après le 5e jusqu'à la fin ; LOAD̄ à 1, sauf une impulsion à 0 qui commence avant le 6e front montant et finit au front descendant de la 6e impulsion. QA, QB, QC, QD : seul le niveau bas initial est tracé. Ligne « équivalent décimal » : « 0 » imprimé au départ, six cases à remplir, « 3 » imprimé (entre la retombée de CTEN̄ et le début de l'impulsion LOAD̄), « 0 » imprimé (du début de cette impulsion au 6e front montant), puis six cases à remplir (les deux premières avant le 7e front, puis une après chacun des fronts 7 à 10).]

**2.3.** En se référant à l'extrait de la table de fonctionnement du C.I 74HC181, page 5/7 du dossier technique, compléter le tableau ci-dessous.

| M | CN | S=S3.S2.S1.S0 | Opération | A | B | F=F3.F2.F1.F0 |
|---|---|---|---|---|---|---|
| 1 | (case barrée) | 0000 | …… | A=1010 | B=1100 | …… |
| 0 | 0 | 0011 | …… | A=1101 | B=0111 | …… |
| 0 | 0 | 0110 | …… | A=0111 | B=0101 | …… |
| 0 | 0 | 1111 | …… | A=1001 | B=0110 | …… |

### 3. Etude du circuit de mise en forme du signal délivré par le capteur optique

Se référer, dans cette partie, à la page 5/7 du dossier technique.

**3.1. Etude de la fonction réalisée par l'A.L.I. 1**
- **3.1.1.** Quel est le régime de fonctionnement de l'amplificateur A.L.I.1?
- **3.1.2.** A partir de la caractéristique de transfert de l'A.L.I.1, déterminer l'amplification en tension Av = V2/V1.
- **3.1.3.** Déduire le nom de ce montage.

**3.2. Etude de la fonction réalisée par l'A.L.I. 2**
- **3.2.1.** Quel est le régime de fonctionnement de l'amplificateur ?
- **3.2.2.** Relever la valeur de la tension d'alimentation Vcc.
- **3.2.3.** Relever la valeur de la tension : Vréf = ……
- **3.2.4.** Exprimer R3 en fonction de R2.
- **3.2.5.** Compléter le tableau suivant en indiquant la valeur de la tension V3.

| Cas | V3(V) |
|---|---|
| V2 > Vréf | …… |
| V2 < Vréf | …… |

- **3.2.6.** Tracer le chronogramme de Vréf et celui de V3 sur le repère ci-dessous.

[Repère « V3, Vréf (V) » en fonction de t, quadrillé ; graduations 0 et 2 (un carreau = 2 V) ; déjà tracé : V2(t), deux cloches identiques, de 0 à un maximum de 8 V puis retour à 0, sur les périodes [0 ; T] (sommet à T/2) et [T ; 2T] (sommet à 3T/2) ; T = 6 carreaux ; V2 passe par 4 V à ≈ T/3 et ≈ 2T/3, puis ≈ 4T/3 et ≈ 5T/3. Le quadrillage monte jusqu'à 12 V. Vréf et V3 sont à tracer.]

### 4. Etude du moteur M1 d'entraînement du Galet

Se référer dans cette partie, aux caractéristiques du moteur d'entrainement du galet données au dossier technique (Fig. 7) à la page 6/7.

**4.1.** Déterminer graphiquement la valeur du couple utile « Tu » et celle de la vitesse de rotation « n » au point de fonctionnement. Tu = …… ; n = ……

**4.2.** Exprimer la puissance utile « Pu » puis calculer sa valeur.

**4.3.** Déterminer graphiquement la valeur du courant « I » absorbé par l'induit et calculer la puissance « Pa » absorbée par le moteur. I = …… ; Pa = ……

**4.4.** Exprimer puis calculer la somme des pertes « Σpertes ».

**4.5.** Exprimer puis calculer les pertes collectives « pc ».

**4.6.** Exprimer puis calculer le rendement «η» du moteur.

### 5. Contrôle de l'avance du tube

En se référant à la page 6/7 du dossier technique et au grafcet tâche 1 page 5/8 du dossier réponses, compléter le programme ci-dessous en langage MikroC.
**N.B :** - La connexion de l'afficheur LCD ne fera pas objet [sic] de l'étude.
- Les broches non connectées sont considérées comme des entrées.

[Programme sur deux colonnes, lu colonne gauche puis droite.]

```
sbit X1 at RA0_bit;
sbit X2 at ……………………………………;
sbit KM1 at …………………………………;
bit X10, X11, X12, N1;
int Q1;
unsigned Lc,Lt;
char Lt_txt[6],Lc_txt[6];
// initialisation des variables
   KM1 = ………;
   X10=……… ; X11=……… ; X12=………;
// Interruption sur RB0 (pour incrémenter le compteur)
void interrupt() {
// Incrémenter si X11 est activé
      if (X11)
  Q1=……………………;
  INTCON =0x90;   }
void affichage_LCD() {
if(Lt<Lc)  Lcd_Out(1, 4, "Avance Tube");
else Lcd_Out(1, 4, "……………………");
   Lcd_Out(2, 4, "LT =");
   wordToStr(Lt ,Lt_txt);
// supprimer les espaces avant le texte
  ltrim(Lt_txt);
   Lcd_Out(2, 9, Lt_txt);
   Lcd_Out(2, 13, "cm");
   }
void main() {
   TRISB.b0 =1;  TRISA =……………;
   ADCON1=0x87;
   TRISC = ……………;
   INTCON =0x90;
// Initialisation LCD de l'écran
   Lcd_Init();
   // Désactiver le curseur
Lcd_Cmd(_LCD_CURSOR_OFF);
while (1) {
// Convertir le contenu du port C en décimal
   Lc= bcd2dec(portc)*10;
   Lt = Q1*10;
   affichage_LCD();
   if(Lt==Lc) ……….. ; else ………..;
// Equations des étapes
   X10= (X12 && X2) || (X10 && !X11);
   X11= ……………………………………………;
   X12= ……………………………………………;
      // remise à zéro du compteur
   if (X10) { …………;
      Lcd_Out(2, 9, "0   cm");
           }
      // traitement de sortie
   KM1=…………;
   }
}
```

## Rattachement

- A.1 Diagramme FAST du mécanisme d'entraînement → technologie-bac-techniques/03-analyse-fonctionnelle-micro-tour (02-analyse-fonctionnelle-imprimante-3d). Hors programme : non. Question impossible sans le dessin.
- A.2.1 Accouplement élastique → technologie-bac-techniques/16-transmission-palan-electrique (11-transmission-embrayage-a-disque). Hors programme : non.
- A.2.2 Frein à manque de courant : couple, effort et raideur des ressorts → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 14-transmission-fraiseuse-universelle). Hors programme : non. Question impossible sans le dessin.
- A.2.3 Cotation fonctionnelle : chaîne de cotes A → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (05-communication-technique-poupee-mobile). Hors programme : non. Question impossible sans le dessin.
- A.2.4 Train épicycloïdal, vis sans fin, vitesses et choix du moteur → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (16-transmission-palan-electrique). Hors programme : non.
- A.2.5 Torsion simple du pignon arbré → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (17-torsion-banc-d-essai). Hors programme : non.
- A.2.6 Assemblage galet / porte-satellites : graphe, ajustement, écrou à encoches et clavette → technologie-bac-techniques/10-assemblages-chariot-elevateur (08-assemblages-tete-universelle-fraiseuse, 09-assemblages-extrudeuse-pate-a-savon). Hors programme : non. Question impossible sans le dessin.
- A.3 Phase de tournage : mise en position, opérations, outils, cotes de fabrication → technologie-bac-techniques/25-projet-maquette-mecanisme-a-came (24-projet-maquette-train-epicycloidal). Hors programme : non. Question impossible sans le croquis.
- B.1 GRAFCET synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Compteur 74HC190 et U.A.L 74HC181 → technologie-bac-techniques/31-compteurs-integres-synchrones (30-multiplexeur-demultiplexeur-ual). Hors programme : non.
- B.3 A.L.I. amplificateur non inverseur et comparateur → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.4 Moteur à courant continu : point de fonctionnement, puissances, rendement → technologie-bac-techniques/40-moteur-courant-continu. Hors programme : non.
- B.5 Programme mikroC : interruption RB0, LCD, équations des étapes → technologie-bac-techniques/33-grafcet-synchronise (32-compteurs-programmes-timer0, 28-convertisseur-analogique-numerique pour l'afficheur LCD, 26-interruptions-microcontroleur). Hors programme : non.
