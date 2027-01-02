---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2025
type_session: controle
page: "https://examens.tn/fr/bac-sciences-tech-2025-rattrapage-epreuve-technique-698/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMjY0MTIucGRm"
consulte_le: 2027-01-02
sha256: e9bb821966c7c35d195184fd9603aa0a289ec32811b5ba11c391157e995e7afa
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT · Session de contrôle 2025 · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **PISCINE A VOLETS TELESCOPIQUES**.

## Dossier technique

### I. Présentation
« Le système à étudier est destiné pour la baignade des personnes. La qualité de l'eau change en fonction de la température, le temps, la pollution, le nombre d'usagers, le vent, la pluie, …etc. Il est donc nécessaire de contrôler et protéger le milieu pour une bonne qualité de baignade. »

[Figure d'ensemble : bassin couvert par les « volets télescopiques », qui roulent sur les rails gauches et droits ; motoréducteur Mv1 à droite, Mv2 à gauche ; repère x (vers la droite), y (vers le haut), z (direction de coulissement des volets). Circuit d'eau : skimmer et bonde de fond → pompe à eau (moteur Mp) → filtre à sable → pompe à chaleur (par vannes) → capteur de pH → injecteur de la lessive de soude, étiqueté « (pH-) » → injecteur de l'acide chlorhydrique, étiqueté « (pH+) » → cellule d'électrolyse → bouche de refoulement. Deux mini-pompes : ML (bidon « pH- ») et MA (bidon « pH+ »).]

(lecture : étiquettes imprimées ainsi, mais inversées pour la chimie : la soude élève le pH, l'acide chlorhydrique l'abaisse. Le schéma de la carte suit ces étiquettes, voir partie B.2.)

### II. Description
La piscine comporte deux unités distinctes :

**1. Une unité de traitement de l'eau.** Elle est composée de (d') :
- une pompe entrainée par un moteur (Mp) pour faire circuler l'eau en circuit fermé ;
- un filtre à sable pour débarrasser l'eau des impuretés ;
- une pompe à chaleur pour chauffer l'eau à une température comprise entre 25°C et 28°C ;
- une cellule d'électrolyse pour produire le chlore nécessaire à la désinfection de l'eau ;
- deux mini-pompes ML et MA commandées respectivement par deux contacteurs KML et KMA pour injecter la lessive de soude et l'acide chlorhydrique afin de réguler la valeur de pH de l'eau ;
- un capteur de pH, de référence W013048 à fiche BNC qui délivre une tension : VpH = 0,015 + 0,05.pH

**2. Une unité de protection (abri de piscine).** Elle est composée de :
- trois volets télescopiques coulissants pour couvrir la piscine ;
- deux motoréducteurs Mv1 et Mv2 pour déplacer les volets suivant l'axe Z ;
- des rails pour guider les roues en translation.

### III. Contrôle de la valeur de pH de l'eau
Le contrôle de la valeur de pH est assuré par une carte électronique dont le schéma structurel est représenté ci-dessous.

[Schéma structurel, toutes les tensions référencées à la masse :
- Pont diviseur : 12V → 400Ω → 20Ω → 180Ω → masse. Va = tension du nœud entre 400Ω et 20Ω ; Vb = tension du nœud entre 20Ω et 180Ω.
- Capteur de pH W013048, dessiné comme un potentiomètre entre 5V et masse : son curseur (VpH) est relié à l'entrée + de A1.
- A1 (alimenté 12V / −12V) : R entre la masse et l'entrée − ; K.R entre la sortie et l'entrée −. Sortie Vs.
- A2 (alimenté 5V / masse) : entrée − reliée à Va, entrée + reliée à Vs ; Vd2 fléchée de l'entrée − vers l'entrée + (Vd2 = Vs − Va). Sortie Vs1 → R1 → base de T1 ; collecteur de T1 → bobine KML (24V) avec D1 en parallèle ; émetteur à la masse.
- A3 (alimenté 5V / masse) : entrée − reliée à Vs, entrée + reliée à Vb ; Vd3 fléchée de l'entrée − vers l'entrée + (Vd3 = Vb − Vs). Sortie Vs2 → R2 → base de T2 ; collecteur de T2 → bobine KMA (24V) avec D2 en parallèle ; émetteur à la masse.]

### IV. Description de la motorisation des volets télescopiques
La fermeture des volets télescopiques de l'abri de piscine est assurée par une motorisation synchrone à l'aide de deux moto-réducteurs identiques.

Le réducteur associé au moteur électrique adapte l'énergie mécanique de rotation et entraîne la roue motrice (42) guidée en translation sur un rail. Cette rotation est transmise par :
- un engrenage conique (5,6) ;
- un engrenage cylindrique droite [sic] (11, 33) ;
- un train d'engrenage épicycloïdal (53,38,39 ,47).

Les volets télescopiques sont arrêtés à la position souhaitée grâce à un frein à manque de courant lié à l'arbre intermédiaire (23) du moto-réducteur.

### V. Nomenclature (colonnes imprimées : Rep, Nbr, Désignation, Matériau)

| Rep | Nbr | Désignation | Matériau |
|---|---|---|---|
| 1 | 1 | Arbre moteur | 30CrMo12-8 |
| 2 | 1 | Corps | EN-GJL 200 |
| 3 | 1 | Flasque | EN-GJL 200 |
| 4 | 2 | Pied de centrage | |
| 5 | 1 | Pignon conique | |
| 6 | 1 | Roue conique | |
| 7 | 1 | Joint plat | |
| 8 | 1 | Couvercle | E 150 |
| 9 | 1 | Rondelle frein | |
| 10 | 1 | Ecrou à encoche | |
| 11 | 1 | Pignon arbré | 30CrMo12-8 |
| 12 | 1 | Clavette parallèle | |
| 13 | 1 | Plateau fixe | |
| 14 | 1 | Capot de frein | |
| 15 | 3 | Bague de guidage | S 235 |
| 16 | 3 | Vis CHC | |
| 17 | 1 | Bobine | |
| 18 | 1 | Plateau mobile | |
| 19 | 2 | Garniture | |
| 20 | 1 | Disque frein | |
| 21 | 1 | Porte disque | |
| 22 | 2 | Clavette parallèle | |
| 23 | 1 | Arbre intermédiaire | |
| 24 | 1 | Rondelle spéciale | E 150 |
| 25 | 3 | Ressort | |
| 26 | 1 | Joint à deux lèvres | |
| 27 | 1 | Anneau élastique | |
| 28 | 2 | Roulement type BC | |
| 29 | 1 | Bague entretoise | |
| 30 | 5 | Vis H | |
| 31 | 5 | Rondelle Grower | |
| 32 | 1 | Clavette parallèle | |
| 33 | 1 | Roue dentée | |
| 34 | 1 | Bague entretoise | |
| 35 | 1 | Anneau élastique | E 150 |
| 36 | 3 | Coussinet | CuSn10Cr2 |
| 37 | 4 | Vis H | |
| 38 | 3 | Satellite | |
| 39 | 1 | Couronne | |
| 40 | 4 | Rondelle Grower | |
| 41 | 2 | Roulement type KB | |
| 42 | 1 | Roue motrice | Polyamide |
| 43 | 1 | Jante de roue | C 35 |
| 44 | 1 | Boitier | EN-GJL 200 |
| 45 | 1 | Joint à deux lèvres | |
| 46 | 1 | Ecrou à encoches | |
| 47 | 1 | Porte satellite | |
| 48 | 1 | Rondelle frein | |
| 49 | 1 | Moyeu cannelé | |
| 50 | 4 | Vis CHC | |
| 51 | 4 | Rondelle Grower | |
| 52 | 1 | Anneau élastique | |
| 53 | 1 | Planétaire | |
| 54 | 1 | Anneau élastique | |
| 55 | 2 | Roulement type BC | |
| 56 | 2 | Bouchon | |
| 57 | … | Cales de réglage | |
| 58 | 1 | Vis H | |
| 59 | 1 | Rondelle plate | |
| 60 | 1 | Clavette parallèle | |
| 61 | … | Cales de réglage | |
| 62 | 6 | Rondelle Grower | |
| 63 | 6 | Vis H | |

### VI. Problématique
Après une certaine durée de fonctionnement, on observe que les volets se déplacent lentement et de manière irrégulière avant d'atteindre leurs positions souhaitées. On souhaite identifier les causes de ce problème afin de pouvoir le résoudre.

### VII. Gestion de déplacement des volets
Pour assurer l'ouverture et la fermeture des volets, deux moteurs identiques Mv1 et Mv2, sont utilisés. Ils sont commandés dans deux sens par les deux contacteurs KM1 et KM2. Pour des raisons de sécurité, deux butées de fin de course (non représentées) S3 et S4 ont été installées aux extrémités des rails, permettant de détecter les limites d'ouverture et de fermeture des volets. Trois types de commande sont possibles :

[Perspective de l'abri : bassin, rails, « volet moteur » (le plus à gauche sur la vue) et deux autres volets, moto-réducteur Mv1 et sa roue motrice, repère x, y, z.]

**1. Commande semi-automatique.** La commande des contacteurs est assurée par trois boutons poussoirs : S0 pour l'arrêt, S1 pour la fermeture des volets (Mv1 et Mv2 sens 1) et S2 pour l'ouverture des volets (Mv1 et Mv2 sens 2).

**2. Commande automatique (solution cablée).** Un capteur optique "Cv" solidaire de l'arbre du moteur "Mv1" délivre un signal d'horloge dont le nombre d'impulsions représente la position "Np" des volets. Après mise en forme, ce signal est appliqué à l'entrée du bloc 1 pour le traiter et donner les ordres de commande des deux moteurs Mv1 et Mv2 en fonction de la position des volets "Np" et la position sélectionnée par l'opérateur "No". Un interrupteur MA permet la validation du bloc1 afin de bloquer ou débloquer le signal d'horloge H appliqué à l'entrée du bloc 2.

[Figure : disque percé de 4 trous passant devant un capteur optique en fourche. Synoptique : Bloc 1 « Gestion signal d'horloge et de Commande » (entrées MA, signal du capteur après « Mise en Forme », QA>B et QA<B ; sorties KM1, KM2, Horloge) ; Bloc 2 « Comptage Décomptage Compraison [sic] » (entrées Horloge et No ; sorties QA>B, QA<B).]

[Schéma structurel du bloc 1 :
- Multiplexeur 74151 : X0, X1, X2, X3, X4 et X7 à la masse ; X5 et X6 au +. Sélection : A (broche 11) = QA<B, B (broche 10) = QA>B, C (broche 9) = Cv. Validation E̅ (broche 7) = complément de MA (porte NOT). Y (broche 5) → Horloge ; Y̅ (broche 6) non reliée.
- MA : interrupteur entre le + et le nœud MA, avec R1 de ce nœud à la masse.
- Porte ET (QA>B ; MA) → R3 → base de T3 → bobine KM1 (24V, diode D3). Porte ET (QA<B ; MA) → R4 → base de T4 → bobine KM2 (24V, diode D4). Émetteurs de T3 et T4 à la masse.]

**3. Commande automatique (solution programmée).** Pour réduire le nombre de circuits intégrés utilisés dans la solution précédente et afficher la position des volets, on envisage d'utiliser une carte à base d'un microcontrôleur du type 16F877A. Cette solution satisfait le cahier des charges suivant :
- choisir la position des volets (No) à l'aide des deux switcheurs SW1 et SW2 ;
- appuyer sur le bouton "START" pour mettre en service la carte et allumer un voyant vert Dv, un deuxième appuie [sic] sur "START" met la carte hors service et l'extinction du voyant vert Dv ;
- exciter le relais KM1 ou le relais KM2 pour commander, respectivement, la fermeture ou l'ouverture des volets selon la position des volets (Np) et la position (No) ;
- allumer un voyant rouge Dr pendant l'ouverture ou la fermeture des volets.

[Schéma PIC16F877A : quartz X1 (C1, C2) ; MCLR : R1 au + et bouton CLR à la masse ; RB0/INT ← « Horloge (H) » ; RB1 ← bouton START (du + vers RB1, avec R à la masse) ; RB2 → R2 → voyant Dr ; RB3 → R3 → voyant Dv ; RB4 → R4 → base de T1 (KM1, 24V, diode D1) ; RB5 → R5 → base de T2 (KM2, 24V, diode D2) ; RB6, RB7, RA0–RA5, RE0–RE2 non connectées. RC0–RC3 ← SW1 (unités, affiche 4) ; RC4–RC7 ← SW2 (dizaines, affiche 1). RD0–RD3 → A, B, C, D d'un décodeur 7447 et son afficheur (en haut) ; RD4–RD7 → A, B, C, D du second 7447 et son afficheur (en bas) ; BI/RBO, RBI, LT au +.]

### VIII. Extraits des documents constructeur

**1. Caractéristiques du moteur Mv1 (ou Mv2)** — Réseau Δ230 / λ400V

| Type | Puissance nominale Pun (kW) | Moment nominal Mn (N.m) | Md/Mn | Vitesse nominale Nn (tr.min⁻¹) | Iλ (A) | IΔ (A) | η % | Cos φ |
|---|---|---|---|---|---|---|---|---|
| LS 80 L | 0,55 | 5,5 | 2,55 | 956 | 2,15 | 3.72 | 61,00 | 0,60 |
| LS 90 SL | 0,75 | 7,5 | 1,9 | 952 | 2,25 | 3.90 | 70,00 | 0,68 |
| LS 90 L | 1,1 | 11,2 | 1,85 | 940 | 3,05 | 5.28 | 73,30 | 0,71 |
| LS 100 L | 1,5 | 15,2 | 1,98 | 940 | 4,00 | 6.93 | 75,20 | 0,72 |
| LS 112 MG | 2,2 | 21,9 | 2,05 | 960 | 5,60 | 9.70 | 77,70 | 0,73 |

**2. Tables de fonctionnement du C.I 74LS85 et du C.I 74LS151**

74LS85 :

| Entrées de données A, B | cascade A>B | cascade A<B | cascade A=B | QA>B | QA<B | QA=B |
|---|---|---|---|---|---|---|
| A > B | X | X | X | H | L | L |
| A < B | X | X | X | L | H | L |
| A = B | H | L | L | H | L | L |
| A = B | L | H | L | L | H | L |
| A = B | L | L | H | L | L | H |
| A = B | X | X | H | L | L | H |
| A = B | H | H | L | L | L | L |
| A = B | L | L | L | H | H | L |

74LS151 :

| E̅ | C | B | A | Y | Y̅ |
|---|---|---|---|---|---|
| H | X | X | X | L | H |
| L | L | L | L | X0 | X̄0 |
| L | L | L | H | X1 | X̄1 |
| L | L | H | L | X2 | X̄2 |
| L | L | H | H | X3 | X̄3 |
| L | H | L | L | X4 | X̄4 |
| L | H | L | H | X5 | X̄5 |
| L | H | H | L | X6 | X̄6 |
| L | H | H | H | X7 | X̄7 |

L : Low (0) ; H : High (1).

**3. Chronogramme du C.I 74LS168**

[Symbole CTRDIV10 « 74S168 » : LOAD barré (9) M1(LOAD)/M2(COUNT) ; U/D̄ (1) M3(UP)/M4(DOWN) ; ENT barré (10) G5 ; ENP barré (7) G6 ; CLK (2) front montant ; entrées A (3), B (4), C (5), D (6) ; sorties QA (14), QB (13), QC (12), QD (11) ; RCO barré (15) : « 3,5CT=9 », « 4,5CT=0 ».
Chronogramme : LOAD̄ à 0 puis à 1, avec A = B = C = 1, D = 0 (chargement de 7 au front montant de CLK qui tombe pendant LOAD̄ = 0 ; état antérieur inconnu, en pointillés). Ensuite, A à D sont indifférents. « Compte » (U/D̄ = 1, ENP̄ et ENT̄ = 0), un pas à chaque front montant : 8, 9, 0, 1, 2, 3. « Bloqué » (ENP̄ et ENT̄ = 1) : 3 ; U/D̄ passe à 0 au milieu de cette phase, sans effet. « Décompte » (U/D̄ = 0, ENP̄ et ENT̄ = 0) : encore 3 jusqu'au premier front montant, puis 2, 1, 0, 9, 8, 7. RCO̅ passe à 0 pendant l'état 9 en comptage et pendant l'état 0 en décomptage. QA est le bit de poids faible.]

### IX. Codes ISO pour programmation sur machine CNC

| Fonction G | | Fonction M | |
|---|---|---|---|
| G00 | Interpolation linéaire à vitesse rapide | M02 | Fin du programme |
| G01 | Interpolation linéaire à vitesse d'avance programmée | M03 | Rotation broche sens horaire |
| G94 | vitesse d'avance en mm/min | M04 | Rotation broche sens trigonométrique |
| G95 | vitesse d'avance en mm/tr | M05 | Arrêt broche |
| G97 | Vitesse de rotation de la broche en tr/min | M06 | Changement d'outil |

### Dessin d'ensemble (page 7/7) — « Réducteur de vitesse », Piscine à volets télescopiques, échelle 1:1
[Une coupe et une perspective « 3D de la transmission (1 ; 5 ; 6 ; 11 ; 23 ; 33 ; 38 ; 39 ; 42 ; 43 ; 47 ; 53) ». Aucune cote ni ajustement imprimé.

- **Entrée** (en haut, axe vertical) : la bride du moteur Mv2 s'appuie à plat sur la face supérieure du corps (2), avec un centrage cylindrique court dans l'alésage de (2) ; elle est serrée par les six vis H (63) et rondelles Grower (62), qui la traversent avec jeu et se vissent dans (2). Sur l'arbre moteur (1) : pignon conique (5), clavette (60), cales de réglage (61) entre l'épaulement de (1) et le moyeu de (5), rondelle plate (59) et vis H (58) en bout.
- La flasque (3) ferme le corps à droite (pieds de centrage (4)) ; couvercle (8) et joint plat (7) sur la flasque ; bouchons (56) en haut et en bas du corps.
- **Pignon arbré (11)** (axe horizontal du haut), guidé par les deux roulements BC (55), à gauche dans le corps (2), à droite dans la flasque (3). De gauche à droite : anneau élastique (54), roulement (55), épaulement, denture de (11), épaulement, cales de réglage (57), roue conique (6) (clavette (12)), roulement (55), rondelle frein (9), écrou à encoches (10). Bague intérieure de gauche entre (54) et un épaulement ; bague intérieure de droite entre le moyeu de (6) et (9)-(10). Bague extérieure de gauche arrêtée à gauche par un épaulement de (2) ; bague extérieure de droite arrêtée à droite par le centrage du couvercle (8) ; rien n'arrête les bagues extérieures vers l'intérieur (lecture du dessin). Mesuré à l'échelle 1:1 : portées des roulements lu ≈ Ø20, logements lu ≈ Ø42, arbre entre roulements et denture lu ≈ Ø24.
- **Arbre intermédiaire (23)** (axe horizontal du bas), guidé par les deux roulements BC (28). De gauche à droite : anneau élastique (52), planétaire (53) monté sur cannelures, bague entretoise (34), roulement (28) de gauche (dans une paroi du corps), collet de (23), roue dentée (33) (clavette (32)), bague entretoise (29), roulement (28) de droite (dans la flasque (3)), anneau élastique (27), joint à deux lèvres (26), porte disque (21) (deux clavettes (22)), rondelle spéciale (24) et une vis avec rondelle Grower non repérées en bout. (11) engrène avec (33). Bague extérieure du roulement de gauche arrêtée à gauche par le corps, celle du roulement de droite arrêtée à droite par la flasque (lecture du dessin).
- **Frein** (à droite, sous le capot (14)) : plateau fixe (13) contre la flasque ; trois vis CHC (16) traversant le support de la bobine (17), les trois bagues de guidage (15) et le plateau fixe (13), vissées dans la flasque (3) ; les bagues (15) tiennent l'écart entre (13) et le support de la bobine ; plateau mobile (18), guidé sur (15) et repoussé vers (13) par les trois ressorts (25) logés dans le support de la bobine ; disque frein (20) avec une garniture (19) sur chaque face, riveté au porte disque (21). Rayons des garnitures relevés à l'échelle 1:1 : extérieur lu ≈ 27 mm, intérieur lu ≈ 19 mm (vérifié au pixel des deux côtés de l'axe : 27,0 et 19,2 mm). État dessiné : freiné, bobine non alimentée — (18), (19), (20), (13) au contact, entrefer lu ≈ 1,5 mm entre (18) et le support de la bobine.
- **Train épicycloïdal** : planétaire (53) sur (23) ; trois satellites (38) montés sur les axes du porte satellite (47) avec coussinets (36), retenus par anneau élastique (35) ; couronne (39) fixe, serrée entre le boîtier (44) et le corps (2) par les vis H (37) et rondelles Grower (40).
- **Sortie** (à gauche) : le porte satellite (47) se prolonge par un arbre cannelé engagé dans le moyeu cannelé (49), maintenu en bout par l'écrou à encoches (46) et la rondelle frein (48). (49) est guidé dans le boîtier (44) par les deux roulements KB (41) (rouleaux coniques) ; les deux bagues extérieures sont de part et d'autre d'un collet intérieur de (44), la bague intérieure de gauche s'appuie sur un épaulement de (49), celle de droite sur un épaulement de (47) ; le serrage de (46) rapproche (49) et (47) (disposition en O) ; joint à deux lèvres (45) entre (44) et (49). La jante (43), qui porte la roue motrice (42), est fixée sur (49) par les vis CHC (50) et rondelles Grower (51). La roue (42) roule dans le rail, encastré dans le sol.]

## Partie A — Génie mécanique

(Dossier réponses pages 1/8 à 4/8 — 10 points.)

### A.1. Analyse fonctionnelle
En se référant au dossier technique page (2/7) et au dessin d'ensemble du réducteur de vitesse page (7/7), compléter le diagramme F.A.S.T partiel ci-dessous de la fonction technique «Transmettre la puissance nécessaire à la roue (42)».

| Fonction | Énoncé | Processeur (Nom et repère) |
|---|---|---|
| FT | Transmettre la puissance nécessaire à la roue (42) | |
| FT1 | Fournir l'énergie mécanique de rotation | …… |
| FT2 | Transmettre le mouvement de rotation de l'arbre moteur (1) à la roue (42) | |
| FT21 (sous FT2) | …… | Engrenage (5-6) |
| FT22 (sous FT2) | Guider le pignon arbré (11) en rotation | …… |
| FT23 (sous FT2) | Transmettre le mouvement de rotation du pignon arbré (11) à l'arbre (23) | …… |
| FT24 (sous FT2) | …… | Train épicycloïdale [sic] (53,38,39 ,47) |
| FT25 (sous FT2) | …… | 2 Roulements (41) |
| FT26 (sous FT2) | Lier le porte satellite (47) au support (49) | …… |
| FT27 (sous FT2) | …… | Coussinets (36) |
| FT3 | Arrêter le mouvement de rotation de la roue (42) | Frein (13,15,16,17,18,19,20,21,25) |
| FT31 (sous FT3) | Créer l'effort presseur nécessaire au freinage | …… |
| FT32 (sous FT3) | Commander le frein | …… |

### A.2. Analyse structurelle et conception

**2.1.** Compléter le schéma cinématique ci-contre par les symboles normalisés des liaisons et les repères des pièces.

[Schéma : moteur Mv2 en haut à droite (sa liaison pivot avec le bâti est dessinée), engrenage conique, arbre supérieur, engrenage droit, arbre intermédiaire avec sa liaison pivot à droite et le frein (symbole déjà dessiné), train épicycloïdal à gauche (couronne dessinée en haut et en bas, reliée au bâti), roue « 42+43 » tout à gauche. Repères déjà portés : « 42+43 » et « 53 ». Six repères en pointillés à compléter : la couronne fixe (en haut, reliée au bâti), la roue de l'engrenage droit portée par l'arbre supérieur, le pignon conique sous le moteur, la roue conique, le bras du porte-satellite (en bas à gauche), la grande roue droite de l'arbre intermédiaire (en bas). Quatre cercles pointillés à compléter : (a) entre l'arbre supérieur et le bâti ; (b) sur l'arbre intermédiaire, au droit de la grande roue droite ; (c) sur l'axe de sortie, entre 42+43, le bâti et le porte-satellite ; (d) entre le satellite et le porte-satellite.]

**2.2.** En se référant au dessin d'ensemble page 7/7 du dossier technique, compléter le graphe des éléments qui caractérisent la liaison entre le moteur Mv2 et le corps (2).

[Graphe imprimé entre les cases « Mv2 » et « 2 » : colonnes c | r | dé | a | di au-dessus du trait et c̄ | r̄ | d̄é | ā | d̄i au-dessous, à renseigner.]

**2.3.** Compléter le tableau suivant en indiquant les éléments et les surfaces participant à l'assemblage.

| Assemblage | Mise en position (MIP) | Maintien en position (MAP) |
|---|---|---|
| Mv2/2 | …… | …… |

**2.4.** Les caractéristiques de la transmission de mouvement imposées par le cahier des charges sont représentées dans la chaine cinématique simplifiée ci-dessous.

| Moteur Mv2 | Engrenages (5-6) et (11-33) | Train épicycloïdal | Roue motrice (42) |
|---|---|---|---|
| Nm = ? ; Pm = ? | r(5,6) = 0,434 ; r(11,33) = 0,268 | Z38 = 17 ; Z39 = 50 dents ; Z53 = 16 dents | N47 = N42 = 26tr/mn ; C42mini = 328 N.m |

- **a.** On donne la formule de Willis : (Ns − NPS)/(Ne − NPS) = (−1)ᵏ . Produit (Zmenantes)/Produit (Zmenées). Exprimer et calculer le rapport de transmission du train épicycloïdal : rt. (rt = ……)
- **b.** Calculer la vitesse de rotation de l'arbre moteur Nm. (Nm = ……)
- **c.** Calculer la puissance Pm du moteur sachant que le rendement global du mécanisme η=0,82. (Pm = ……)
- **d.** En tenant compte des résultats précédents, mettre une croix pour choisir le moteur convenable au mécanisme à partir du tableau ci-dessous.

| | Moteur 1 (LS 100 L) | Moteur 2 (LS 90 L) | Moteur 3 (LS 112 M) |
|---|---|---|---|
| Puissance (W) | 1500 | 1100 | 2200 |
| Vitesse de rotation (tr/min) | 940 | 940 | 960 |
| Choix | | | |

(lecture : le moteur 3 est noté « LS 112 M » ici et « LS 112 MG » dans l'extrait constructeur.)

**2.5. Etude du frein.** En se référant au dessin d'ensemble page (7/7).
- **a.** Préciser le type du frein et sa commande.
- **b.** Déterminer le nombre de surfaces de frictions « n » et relever les rayons correspondant aux « r » et « R ». (R = …… ; r = …… ; n = ……)
- **c.** Calculer le couple de freinage « Cf » sachant que l'effort presseur des 3 ressorts F=1200N et le coefficient de frottement f = 0,4. On donne : Cf = (2/3) . F . n . f . (R³ − r³)/(R² − r²). (Cf = ……)

**2.6. Etude du guidage en rotation du pignon arbré (11).** Suite à une analyse rigoureuse, on a constaté des usures sur les roulements (55) ce qui engendre un mauvais fonctionnement du mécanisme. Pour remédier à ce problème on propose de remplacer ces deux roulements type BC par deux autres du type BT.
- **a.** Quel type de montage faut-il adopter ? (cocher la bonne réponse) : Montage en « X » ☐ ; Montage en « O » ☐.
- **b.** Justifier le choix du montage choisi.
- **c.** Compléter à l'échelle du dessin ci-dessous : la représentation de la nouvelle solution ; les tolérances des portées des roulements.

[Dessin à compléter (page 4/8), axe horizontal, de gauche à droite : paroi (2) avec le roulement R2, bout gauche de (11) (sans anneau élastique), denture de (11), cales, roue conique (6) clavetée, roulement R1 dans la flasque (3), couvercle (8). Les roulements sont déjà dessinés à contact oblique : R2, épaulement haut de la bague extérieure à gauche et de la bague intérieure à droite ; R1, l'inverse (extérieure à droite, intérieure à gauche) ; c'est l'orientation d'un montage en X. Laissé ouvert, à compléter : l'arbre entre R2 et la denture (pas d'épaulement contre la bague intérieure de R2), le bout droit de (11) au-delà de R1 (deux traits interrompus ; ni rondelle frein ni écrou), la butée de (2) à gauche de la bague extérieure de R2, l'alésage de (3) à gauche de R1, le centrage du couvercle (8) vers R1 et le joint. Déjà en place : bague intérieure de R1 contre le moyeu de (6). Deux cotes « Ø …… » à remplir : l'une au droit de R2 (à gauche), dont les flèches vont jusqu'à la bague extérieure (alésage du logement), l'autre au droit de R1 (à droite), dont les flèches portent sur la bague intérieure (portée de l'arbre).]

### A.3. Réalisation et production
Suite à la modification apportée sur le montage des roulements (55), on se propose de fabriquer le pignon arbré (11). Pour une partie de la phase 20, on demande de (d') :
- **3.1.** Identifier les coordonnées des points du profil du pignon arbré (11).
- **3.2.** Compléter le programme d'usinage correspondant.

[Figure : axe Z horizontal vers la droite, axe X vertical, origine programme à gauche. Profil d'un demi-bout d'arbre, de droite à gauche : B sur l'axe (extrémité droite), face montant de B à D, chanfrein D–E, cylindre de E à F (vers la gauche), épaulement montant de F à G, puis cylindre vers la gauche (interrompu). C sur l'axe, à droite de B ; A au-dessus de la zone de D, plus haut que E ; H à la verticale de G, 2 au-dessus (cote « 2 ») ; O en haut à droite, position de l'outil. Trajets dessinés, en trait mixte : O → A et H → O. Les ordonnées du croquis ne sont pas à l'échelle (A y est à la hauteur de G).]

(lecture : X se lit au rayon. Le chanfrein D–E est dessiné à 45° et le programme y avance de 1 en X (9 → 10) comme en Z (50 → 49) ; la portée X 10 correspond au Ø20 mesuré sur le dessin d'ensemble. La cote 2 entre G et H s'ajoute donc telle quelle à X.)

| Point | X | Z |
|---|---|---|
| O | 30 | 60 |
| A | 20 | 50 |
| B | 0 | … |
| C | … | 55 |
| D | … | … |
| E | 10 | … |
| F | … | … |
| G | … | 34 |
| H | … | … |

```
%Tournage (phase 20)
N10   G40 G80
N20   T1 D1 M6
N30   G97 S1500 M3
N40   G95 F0.1
N50   G00  X 20  Z50        (pt A)
N60   G01  X 0   Z ....     (pt B)
N70   G....  X ....  Z 55   (pt C)
N80   G00  X 9   Z 50       (pt D)
N90   G01  X ....  Z 49     (pt E)
N100  G....  X 10  Z 34     (pt F)
N110  G01  X 12  Z 34       (pt G)
N120  G....  X ....  Z ..... (pt H)
N130  G00  X ....  Z .....  (pt O)
N140  M5 M02
```

## Partie B — Génie électrique

(Dossier réponses pages 5/8 à 8/8 — 10 points.)

### 1. Etude de la gestion de déplacement des volets

#### 1.1. Etude du moteur Mv1
Le moteur Mv1 est du type asynchrone triphasé de référence LS90L. Il est couplé en étoile et alimenté par le réseau triphasé 230/400V.

- **1.1.1.** Exprimer puis calculer la puissance active absorbée par le moteur en régime nominal.
- **1.1.2.** On mesure la puissance absorbée nominale par la méthode de deux wattmètres comme l'indique le schéma ci-contre. Compléter alors le tableau ci-dessous.

[Schéma : appareil 1 en série sur L1 ; appareil 2 sur L1 après 1, avec un circuit de tension relié à L3 ; appareil 3 branché entre L2 et L3 ; appareil 4 en série sur L2, avec un circuit de tension relié à L3 ; moteur M 3~.]

| N° de l'appareil | Nom de l'appareil | Valeur et unité |
|---|---|---|
| 1 | …… | …… |
| 2 | …… | 1180W |
| 3 | …… | …… |
| 4 | …… | …… |

- **1.1.3.** Les wattmètres possèdent les calibres suivants : 1A ; 5A ; 10A pour le courant ; 480V ; 240V ; 120V et 60V pour la tension. Quels calibres d'intensité et de tension doit-on utiliser pour mesurer les puissances ? (Calibre d'intensité = …… ; Calibre de tension = ……)

#### 1.2. Etude de la commande automatique (solution câblée)
Se référer, dans cette partie, aux pages 4/7 et 6/7 du dossier technique.

**1.2.1.** Compléter le circuit ci-contre par les liaisons assurant : la désactivation des entrées de préchargement des deux circuits intégrés 74LS168 ; la mise en cascade synchrone des deux circuits intégrés compteurs 74LS168 ; la mise en cascade des deux circuits intégrés comparateurs 74LS85.

[Circuit : deux 74168 « Unités » et « Dizaines » (CTRDIV10) ; bloc « Horloge » à gauche, sortie Y, non relié.
Déjà câblé : entrées de données (broches 3 à 6) des deux compteurs à la masse ; QA, QB, QC, QD (14, 13, 12, 11) de chaque compteur vers A0 à A3 de son 7485 (Np unités, Np dizaines) ; SW1 (affiche 7, No unités) vers B0–B3 du premier 7485 ; SW2 (affiche 2, No dizaines) vers B0–B3 du second ; comparateur des unités : entrées de cascade A<B et A>B à la masse, A=B au + ; QA<B du comparateur des dizaines vers l'entrée U/D̄ (1) des deux compteurs ; QA=B du comparateur des dizaines vers ENT̄ et ENP̄ (10 et 7) du compteur des unités.
Non relié : LOAD̄ (9), CLK (2) et RCO̅ (15) des deux compteurs ; ENT̄ et ENP̄ du compteur des dizaines ; sorties du comparateur des unités ; entrées de cascade du comparateur des dizaines ; sortie QA>B (5) du comparateur des dizaines (étiquetée, sans fil). Un symbole d'alimentation « + » isolé attend en haut à gauche du compteur des unités.]

**1.2.2.** En se référant au schéma structurel du bloc1 page 4/7 du dossier technique, déterminer les équations de KM1 et KM2 en fonction de MA, QA>B et QA<B.

(lecture : incohérence du sujet. A = Np et B = No. Dans le bloc 1 (p. 4/7), la porte ET de KM1 reçoit QA>B, donc Np > No, et celle de KM2 reçoit QA<B ; dans le programme (1.4), la ligne imprimée « if (Np<No){KM1=1; KM2=0; Dr=1;} » fait l'inverse. Chaque question se traite avec son propre document.)

**1.2.3.** En se référant à la page 6/7 du dossier technique, analyser le fonctionnement du circuit 74LS151 et compléter le tableau ci-dessous.

| MA | Cv | QA>B | QA<B | Y=Horloge | KM1 | KM2 |
|---|---|---|---|---|---|---|
| 0 | X | X | X | …… | …… | …… |
| 1 | 0 | 0 | 0 | …… | …… | …… |
| 1 | 0 | 0 | 1 | …… | …… | …… |
| 1 | 0 | 1 | 0 | …… | …… | …… |
| 1 | 0 | 1 | 1 | …… | - | - |
| 1 | 1 | 0 | 0 | …… | …… | …… |
| 1 | 1 | 0 | 1 | …… | …… | …… |
| 1 | 1 | 1 | 0 | …… | …… | …… |
| 1 | 1 | 1 | 1 | …… | - | - |

**1.2.4.** Déterminer l'équation logique de Y en fonction de MA, Cv, QA>B et QA<B.

**1.2.5.** En se référant au schéma structurel à la page 5/8 du dossier réponses et au chronogramme du circuit intégré 74LS168 page 6/7 du dossier technique, compléter le tableau ci-dessous.

| | QA<B | QA=B | QA>B | U/D̄ | ENT.ENP (C.I Unités) | Fonctionnement du C.I 74 LS168 (compte / décompte / bloqué) |
|---|---|---|---|---|---|---|
| Np<No | …… | …… | …… | …… | …… | …… |
| Np=No | …… | …… | …… | …… | …… | …… |
| Np>No | …… | …… | …… | …… | …… | …… |

#### 1.3. Etude de la commande semi-automatique
On donne ci-dessous le circuit de puissance incomplet et le circuit de commande complet des deux moteurs "Mv1" et "Mv2".

**1.3.1.** Compléter, ci-contre, le schéma du circuit de puissance des deux moteurs Mv1 et Mv2.

[Circuit de commande (complet) : transformateur 400 V / 24V pris sur L1 et L2 ; en série F̄1 (95-96), F̄2 (95-96), S̄0 ; puis deux branches en parallèle : (S1 // KM11 (13-14)) — contact K̄M̄22 — S̄3 — bobine KM1 (A1-A2) ; (S2 // KM21 (13-14)) — contact K̄M̄12 — S̄4 — bobine KM2.
Circuit de puissance : L1, L2, L3 → sectionneur à fusibles Q. Déjà câblé : L1, L2, L3 vers les bornes 1, 3, 5 de KM1 et vers les bornes 1, 3, 5 de KM2 ; la borne 2 de KM2 vers la borne 1 du relais F2 ; F2 (2, 4, 6) vers Mv2 (terre FT2) ; F1 (2, 4, 6) vers Mv1 (terre FT1). Verrouillage mécanique entre KM2 et KM1 dessiné. Non relié : bornes 4 et 6 de KM2, bornes 2, 4, 6 de KM1, bornes 3 et 5 de F2, bornes 1, 3, 5 de F1.]

**1.3.2.** En se référant au circuit de puissance et au circuit de commande à la page 6/8 du dossier réponses, donner la fonction de chacun des éléments suivants :

| Elément | Circuit de commande : KM11 | Circuit de commande : K̄M̄22 | Circuit de puissance : Q | Circuit de puissance : F1 |
|---|---|---|---|---|
| Fonction | …… | …… | …… | …… |

#### 1.4. Etude de la commande automatique (solution programmée)
En se référant au dossier technique page 5/7, compléter en langage mikroC, le programme ci-dessous. N.B : Les broches non connectées sont considérées comme des sorties.

Programme (avec commentaires), colonne de gauche puis colonne de droite (« …… » = à compléter) :

```c
//déclaration des variables
unsigned char Np , No , st ;
sbit Dr at RB2_bit ;
sbit Dv ...... ;
sbit KM1 ...... ;
sbit KM2 ...... ;
//Procédure interruption
void interrupt()
{
if ((Np<No) & (Dv)) {Np=Np+1 ;}
if ((Np>No) & (Dv) ) {...... ;}
intcon=0x90;
}
// début programme principal
void main() {
//configuration des registres
trisB=0x......;  trisC=0x......; trisD=0x......;
portB=......; portD=......;
intcon=0x90;
Np=0 ;
//Boucle infinie
......
//lecture position choisie No
No=BCD2DEC(portC);
//Mise en service par appuie sur le bouton START
if (Button(&PORTB, 1, 1, 1)) { st = 1; }
   if (st & Button(&PORTB, 1, 1, 0)) {
    Dv = ~Dv;            st = 0;  }
//Commande afficheurs, LEDs et contacteurs
portD=DEC2BCD(Np);
   if (Dv==0)   { Dr=0; KM1=0; KM2=0; } else
   {
   if (Np<No){KM1=1; KM2=0; Dr=1;}
   if (......){KM1=......; KM2=0;Dr=......;}
   if (......){KM1=......; KM2=1;Dr=......;}
//fin boucle
}
// fin programme
}
```

(lecture : trois blocs sont ouverts — main, la boucle infinie, « else » — et seules deux accolades fermantes sont imprimées à la fin, « //fin boucle » et « // fin programme » ; celle du bloc « else » manque.)

### 2. Étude du contrôle de la valeur de pH
Se référer dans cette partie à la page 2/7 du dossier technique.

Le degré d'acidité pH de l'eau doit être régulé et conservé dans une plage de 6,9 à 7,7. Le concepteur propose une carte de régulation à base d'A.L.I supposés parfaits. Elle reçoit la tension VpH du capteur de pH et fournit deux tensions Vs1 et Vs2.
- Va : tension de référence image d'un niveau de pH = 6,9
- Vb : tension de référence image d'un niveau de pH = 7,7
- KML : Contacteur de commande de la mini-pompe ML d'injection de la lessive de soude
- KMA : Contacteur de commande de la mini-pompe MA d'injection de l'acide chlorhydrique

(lecture : incohérence du sujet. La question 2.4 donne Va = 4V et Vb = 3,6V, valeurs que le pont diviseur de la p. 2/7 confirme ; or, avec Vs = 10.VpH, 3,6V correspond à pH = 6,9 et 4V à pH = 7,7 : les deux définitions ci-dessus sont interverties. De plus, la ligne pré-remplie du tableau 2.4.1, conforme au schéma, fait conduire T2 (KMA, acide) quand Vs < 3,6V, donc quand le pH est trop bas : c'est l'inverse de la chimie, comme les étiquettes « pH+ » et « pH- » de la p. 1/7.)

**2.1.** Calculer les tensions VpH pour les deux valeurs de pH. pH = 6,9 ⇒ VpH = …… ; pH = 7,7 ⇒ VpH = ……

**2.2.** Donner l'expression de Vs en fonction de VpH, R et K puis en fonction de K et VpH.

**2.3.** Donner les valeurs possibles de Vs1 et Vs2.
- si Vd2 > 0V alors Vs1 = …… ; si Vd2 < 0V alors Vs1 = ……
- si Vd3 > 0V alors Vs2 = …… ; si Vd3 < 0V alors Vs2 = ……

**2.4.** Pour K = 9, Vb = 3,6V et Va = 4V, l'équation de Vs devient Vs = 10.VpH

**2.4.1.** Compléter le tableau ci-dessous.

| | Vs1 | Vs2 | T1 | T2 | KML | KMA | Produit injecté |
|---|---|---|---|---|---|---|---|
| Vs < 3,6V | …… | …… | bloqué | saturé | …… | …… | …… |
| 3,6V < Vs < 4V | …… | …… | …… | …… | …… | …… | Aucun produit |
| Vs > 4V | …… | …… | …… | …… | …… | …… | …… |

**2.4.2.** Tracer l'allure de Vs1(t) et Vs2(t) selon la variation de Vs(t).

[Trois graphes superposés quadrillés, 22 colonnes, même axe t sans graduation.
- Vs(V) (tracé) : huit carreaux de hauteur, 0,1 V par carreau (quatre carreaux entre les deux pointillés horizontaux, à 3,6 et à 4) ; l'axe t est à 3,4 V, pas à 0. En comptant les colonnes depuis l'origine : départ lu ≈ 3,8 ; maximum lu ≈ 3,9 vers 2 ; minimum lu ≈ 3,8 vers 5 ; franchit 4 en montant à 7 ; maximum lu ≈ 4,1 vers 9 ; repasse sous 4 à 11 ; minimum lu ≈ 3,85 vers 13, léger maximum lu ≈ 3,87 vers 14,5 ; franchit 3,6 en descendant à 16 ; minimum lu ≈ 3,5 vers 17 ; repasse au-dessus de 3,6 à 19 ; fin lu ≈ 3,85 à 21.
- Vs1(V) et Vs2(V) : vierges, repère 5 en pointillé en haut de chaque grille (cinq carreaux de hauteur, soit 1 V par carreau ; axe t à 0).]

## Rattachement
- A.1 Analyse fonctionnelle : F.A.S.T. de la transmission et du frein → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non. Impossible sans le dessin.
- A.2.1 Schéma cinématique avec train épicycloïdal : liaisons et repères → technologie-bac-techniques/14-transmission-fraiseuse-universelle (24-projet-maquette-train-epicycloidal, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Impossible sans le dessin.
- A.2.2–2.3 Graphe de liaison, mise et maintien en position → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Impossible sans le dessin.
- A.2.4 Formule de Willis, vitesse et puissance du moteur, choix → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (13-transmission-boite-de-vitesses-engrenages-frein). Hors programme : non. Faisable sans le dessin.
- A.2.5 Frein à manque de courant : type, surfaces, couple de freinage → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 11-transmission-embrayage-a-disque). Hors programme : non. b exige le dessin (R et r non imprimés ; valeurs relevées dans la description).
- A.2.6 Roulements BT : type de montage, représentation, tolérances → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon). Hors programme : non. c est un tracé.
- A.3 Tournage sur machine à commande numérique : coordonnées, programme ISO → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (25-projet-maquette-mecanisme-a-came). Hors programme : non. Impossible sans le profil décrit.
- B.1.1 Moteur asynchrone : puissance absorbée, méthode des deux wattmètres, calibres → technologie-bac-techniques/38-moteur-asynchrone-puissances (36-reseau-triphase). Hors programme : non.
- B.1.2 Comptage et comparaison : 74LS168, 74LS85, multiplexeur 74LS151 → technologie-bac-techniques/31-compteurs-integres-synchrones (30-multiplexeur-demultiplexeur-ual, 29-additionneur-soustracteur-comparateur). Hors programme : non ; le 74168 n'est pas relevé dans la fiche, mais son chronogramme est fourni.
- B.1.3 Commande à deux sens : circuit de puissance, auto-maintien, verrouillage, protection → technologie-bac-techniques/39-moteur-asynchrone-demarrage-protection. Hors programme : non.
- B.1.4 Programme mikroC : registres, interruption externe RB0, entrées-sorties → technologie-bac-techniques/26-interruptions-microcontroleur (32-compteurs-programmes-timer0). Hors programme : non ; la fonction Button() n'est pas relevée dans la fiche.
- B.2 A.L.I. non inverseur et comparateurs, transistors en commutation → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
