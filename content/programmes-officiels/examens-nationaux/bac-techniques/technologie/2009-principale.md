---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2009
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2009-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2009-principale.pdf"
consulte_le: 2026-12-23
sha256: 699ef091bef515f0a72c526fa4a8e67c0d7cc376534f38bd619236246f5a41b6
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION ET DE LA FORMATION · SESSION PRINCIPALE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2009 · SECTION : SCIENCES TECHNIQUES · ÉPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; des feuilles réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **UNITÉ DE PRODUCTION DU TSP**. L'en-tête du Ministère est bien visible (page 1). Chaque page du PDF porte en plus le bandeau du réseau éducatif www.edunet.tn.

## Dossier technique

### 1- Présentation

Le schéma ci-dessous représente une unité de production du triple super phosphate (TSP : produit fertilisant utilisé dans le domaine agricole) granulé à partir d'un mélange de phosphate et d'acide phosphorique.

[Figure : synoptique dessiné de l'unité. Arrivée du phosphate non broyé, injecté par un ventilateur souffleur VA2 ; broyeur doseur à billes entraîné par le moteur du broyeur Mt1 ; phosphate dosé broyé dans un bac ; ventilateur aspirateur VA4 vers le malaxeur ; réservoir d'acide relié au malaxeur par l'électrovanne Ev1 ; malaxeur entraîné par le moto-réducteur Mt2 ; électrovanne Ev2 puis ventilateur aspirateur VA3 en sortie du malaxeur ; sécheur granulateur (foyer, moteur Mt3) ; conduite tubulaire ; cyclone ; crible ; TSP fini criblé ; ventilateur aspirateur VA1 qui reprend les refus du crible.]

L'unité de production de TSP est constituée par :
- un broyeur doseur entraîné par un moteur Mt1 ;
- un malaxeur entraîné par un moto réducteur Mt2 ;
- un foyer pour le séchage du TSP ;
- un sécheur granulateur entraîné par un moteur Mt3 ;
- un crible entraîné par un système excentrique non représenté ;
- quatre ventilateurs aspirateurs (VA1, VA2, VA3 et VA4). [sic : VA2 est appelé « ventilateur souffleur » sur la figure]

### 2- Schéma synoptique de l'unité

L'obtention du TPS [sic] fini passe par les phases suivantes :

[Figure : arrivée du phosphate → P1 « Dosage et broyage du phosphate » → P3 « Malaxage du produit (Bouillie) » ; arrivée d'acide phosphorique → P2 « Dosage d'acide phosphorique » → P3 ; P3 → P4 « Séchage et granulage » → P5 « Criblage du TSP » ; de P5 : « TSP refus » retourne à P1, « TSP accepté » va vers stockage.]

### 3- Étude de l'unité de dosage d'acide

**a- Principe.** Le dosage d'acide phosphorique est obtenu par un débitmètre dont le principe de fonctionnement est semblable à celui d'un compteur d'eau. Pour déterminer le volume d'acide versé, un compteur compte le nombre des impulsions fournis par un capteur magnétique (à effet Hall) placé dans le débitmètre.

[Figure : photo du débitmètre ; schéma d'une turbine à 8 branches portant 8 éléments métalliques, capteur magnétique sous le corps, écoulement de gauche à droite.]

Le capteur magnétique délivre un signal **Vcap** à chaque passage d'un élément magnétique dans sa zone de détection. On utilise, ici, un disque mobile en rotation composé de huit éléments métalliques.

**b- Traitement des signaux délivrés par le doseur**

[Figure : F1 « Capteur à effet Hall » —Vcap→ F2 « Mettre en forme » —V1→ F3 « Compter » —N→ F4 « Comparer » (entrées Nc et N) → Sd ; Sd revient sur F3 (RAZ).]

Le signal issu du capteur magnétique est mis en forme par un montage à base d'un amplificateur opérationnel puis il est envoyé à un compteur asynchrone décimal modulo 100 à base de circuits intégrés 4029. Ce nombre est comparé à celui de la consigne Nc (fixé par l'opérateur) pour donner l'information Sd = 1 lorsque N est égal à Nc.

**b-1 Étude de la fonction F2 (mise en forme).** La mise en forme du signal Vcap est obtenue en comparant Vcap à Vref. Cette comparaison est réalisée par l'Amplificateur Linéaire Intégré (ALI) U1 fonctionnant en régime saturé.

Caractéristiques de l'ALI U1 :

| Grandeur | Valeur |
|---|---|
| Tension d'alimentation V_DD | 5 V à 15 V |
| Tension de sortie (Vs) en saturation niveau haut | V_DD |
| Tension de sortie (Vs) en saturation niveau bas | 0 V |
| Courant d'entrée I+ et I− | 0 A |

[Figure : chronogrammes. Vcap : impulsions trapézoïdales arrondies entre 0 et 6 V, ligne repère à 3 V. V1 : créneaux entre 0 et 12 V ; V1 passe à 0 quand Vcap dépasse 3 V en montant et revient à 12 V quand Vcap repasse sous 3 V.]

**b-2 Étude de la fonction F2 (fonction comptage)** [sic : il s'agit de la fonction F3]. Les impulsions du signal V1 sont comptées par le CI 4029.

[Figure : structure du 4029 (broches : 1 PL, 15 CP, 5 CE barre, 9 BIN/DEC barre, 10 UP/DN barre, 4-12-13-3 = P0 à P3, 6-11-14-2 = Q0 à Q3, 7 TC barre) et chronogrammes CP, CE, UP/DN, PL, P0…P3, Q0…Q3, TC ; comptage affiché : 0 1 2 3 4 5 6 7 8 9 8 7 6 5 4 3 2 1 0 0 9 6 7.]

Tableau de fonctionnement du compteur HEF 4029 B :

| PL | BIN/DEC barre | UP/DN barre | CE barre | CP | MODE |
|---|---|---|---|---|---|
| H | X | X | X | X | Chargement parallèle |
| L | X | X | H | X | Sans chargement |
| L | L | L | L | ↑ | Décomptage décimal |
| L | L | H | L | ↑ | Comptage décimal |
| L | H | L | L | ↑ | Décomptage binaire |
| L | H | H | L | ↑ | Comptage binaire |

X : état indifférent ; H : 1 logique ; L : 0 logique ; BIN : mode de comptage binaire ; DEC barre : mode de comptage décimal.

**b-3 Étude de la fonction F4 (comparaison).** La comparaison du nombre issu du compteur avec celui de la consigne Nc est confiée à un comparateur de deux nombres à quatre bits (circuit intégré 7485).

[Figure : brochage 7485 : 16 Vcc, 15 A3, 14 B2, 13 A2, 12 A1, 11 B1, 10 A0, 9 B0, 1 B3, 2 « A<b », 3 A=B, 4 A>B (entrées), 5 A>B, 6 A=B, 7 A<B (sorties), 8 GND. Table de vérité constructeur : entrées A3,B3 … A0,B0, entrées cascadables A>B, A<B, A=B, sorties A>B, A<B, A=B ; le premier rang différent (poids fort d'abord) décide la sortie ; à égalité des 4 rangs, les entrées cascadables décident : (1,0,0)→(1,0,0) ; (0,1,0)→(0,1,0) ; (0,0,1)→(0,0,1) ; (X,X,1)→(0,0,1) ; (1,1,0)→(0,0,0) ; (0,0,0)→(1,1,0).]

### 4- Étude de l'unité de malaxage

**a- Caractéristiques techniques du moteur du malaxeur Mt2.** Le moteur de l'unité de malaxage Mt2 est un moteur asynchrone triphasé dont les caractéristiques nominales sont représentées sur sa plaque signalétique :

CODE : T62 · IP 55 · T° = 95 °C · 855 Kg

| V | Hz | tr/min | Kw | Cosφ | A |
|---|---|---|---|---|---|
| 380/660 | 50 | 720 | 132 | 0.86 | 274/158 |

**b- Gestion de l'unité de malaxage.** Le poste de malaxage est géré par un automate programmable ou un microcontrôleur (16F84A).

**b1- Affectation des entrées**

| Événement | Entrées du système | TSX | AEG | µ contrôleur |
|---|---|---|---|---|
| Départ cycle | Bouton S0 | %I1.1 | I1 | RA1 |
| Malaxeur vide | Capteur de poids Sp0 | %I1.2 | I2 | RA2 |
| Malaxeur plein | Capteur de poids Sp1 | %I1.3 | I3 | RA3 |
| Fin dosage d'acide | Information Sd | %I1.4 | I4 | RA4 |
| Fin du malaxage | Contact temporisé T1 | %TM1.Q | T1 | T1 |

**b2- Affectation des sorties**

| Action | Actionneur | Préactionneur | TSX | AEG | µ contrôleur |
|---|---|---|---|---|---|
| Remplir le malaxeur | Moto aspirateur Mt4 | KM4 | %Q2.4 | Q4 | RB4 |
| Doser l'acide | Electro vanne Ev1 | KA1 | %Q2.1 | Q1 | RB1 |
| Malaxer le produit | Moteur Mt2 | KM2 | %Q2.2 | Q2 | RB2 |
| Vider le malaxeur | Electro vanne Ev2 | KA2 | %Q2.5 | Q5 | RB5 |
| Vider le malaxeur | Moto aspirateur Mt 3 | KM3 | %Q2.3 | Q3 | RB3 |
| Temporisateur T1 | | T1 | %TM1 | T1 | T1 |

**b3- Affectation des étapes GRAFCET**

| Étapes | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|---|---|
| API AEG | M10 | M11 | M12 | M13 | M14 | M15 | M16 |
| API TSX | %M0 | %M1 | %M2 | %M3 | %M4 | %M5 | %M6 |
| µ contrôleur | X0 | X1 | X2 | X3 | X4 | X5 | X6 |

### Composants normalisés

Écrou à encoches et rondelle frein [Figure : rondelle frein (d1, E, S, G, pliage 25°, t = S/2) et écrou (d, D, B, chanfrein 30°)] :

| d | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| M30 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |
| M35 | 52 | 8 | 5 | 32.5 | 6 | 1.25 |
| M40 | 58 | 9 | 6 | 37.5 | 6 | 1.25 |
| M45 | 65 | 10 | 6 | 42.5 | 6 | 1.25 |

Clavette parallèle, forme A [Figure : arbre Ø d, clavette a × b, cotes j (fond de rainure de l'arbre) et k (fond de rainure du moyeu)] :

| d | a | b | j | k |
|---|---|---|---|---|
| de 17 à 22 inclus | 6 | 6 | d−3,5 | d+2,8 |
| 22 à 30 | 8 | 7 | d−4 | d+3,3 |
| 30 à 38 | 10 | 8 | d−5 | d+3,3 |
| 38 à 44 | 12 | 8 | d−5 | d+3,3 |

### Nomenclature — Dispositif d'entraînement du malaxeur (Échelle : 1:4) [sic : le dessin porte « Échelle : 1:3 »]

La nomenclature ne donne ni matière ni observations.

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Moto réducteur |
| 2 | 1 | Arbre moteur |
| 3 | 1 | Support |
| 4 | 2 | Plateau |
| 5 | 6 | Broche |
| 6 | 6 | Bague |
| 7 | 1 | Arbre d'entrée du réducteur |
| 8 | 1 | Pignon |
| 9 | 1 | Arbre intermédiaire |
| 10 | 1 | Anneau élastique |
| 11 | 1 | Clavette parallèle, forme A 8x7x40 |
| 12 | 1 | Roue |
| 13 | 1 | Carter |
| 14 | 1 | Rondelle |
| 15 | 1 | Coussinet à collerette fritté |
| 16 | 1 | Carter |
| 17 | 1 | Pignon |
| 18 | 1 | Roue |
| 19 | 1 | Boîtier |
| 20 | 1 | Arbre porte batteur |
| 21 | 4 | Vis à tête cylindrique à six pans creux, M16x40 |
| 22 | 1 | Coussinet à collerette fritté |
| 23 | 1 | Clavette parallèle, forme A 8x7x45 |
| 24 | 1 | Anneau élastique |

[Figure : dessin d'ensemble (page 6/6, Échelle 1:3), vu avec l'axe moteur vertical sur la page. Moto-réducteur 1, arbre moteur 2, support 3 ; deux plateaux 4 clavetés sur 2 et sur 7, reliés par les broches 5 et les bagues 6 ; arbre 7 guidé dans le carter 13 par deux coussinets à collerette (non repérés), portant le pignon 8 (claveté, arrêté par vis et rondelle en bout) ; 8 engrène avec la roue 12 (engrenage cylindrique) ; 12 est montée sur l'arbre 9 (clavette 11, anneau élastique 10, rondelle 14) ; 9 est guidé dans le carter 16 par les coussinets 15 et 22 ; pignon conique 17 en bout de 9 (clavette 23, anneau 24) engrenant avec la roue conique 18 montée sur l'arbre porte-batteur 20, perpendiculaire à 9 ; 20 guidé dans le boîtier 19 par deux coussinets ; boîtier 19 fixé sur 16 par les vis 21.]

## Partie A — Génie mécanique

En se référant au dessin d'ensemble du dispositif d'entraînement du malaxeur (pages 5/6 et 6/6 du dossier technique).

### 1. Étude du dispositif d'entraînement du malaxeur

**1-1** Compléter le diagramme F.A.S.T partiel relatif à la fonction technique FT1 en inscrivant les fonctions techniques et les composants manquants.

FT1 : « Transmettre le mouvement de rotation de l'arbre moteur (2) au malaxeur ».

| FT | Fonction technique | Composants |
|---|---|---|
| FT11 | Transmettre le mouvement de l'arbre moteur (2) à l'arbre (7) | ………… (à compléter) |
| FT12 | Guider en rotation l'arbre (7) | Deux coussinets à collerette |
| FT13 | ………… (à compléter) | Engrenage (8,12) |
| FT14 | Guider en rotation l'arbre (9) | ………… (à compléter) |
| FT15 | Lier la roue (12) à l'arbre (9) | ………… (3 lignes, à compléter) |
| FT16 | Transmettre le mouvement de l'arbre (9) à l'arbre (20) | ………… (à compléter) |

- composants de FT11 [faisable]
- fonction de FT13 [faisable]
- composants de FT14 [faisable]
- composants de FT15 [dessin indispensable]
- composants de FT16 [faisable]

**1-2** Indiquer les éléments assurant la mise et le maintien en position des assemblages (19)-(16) et (17)-(9).

| Assemblage | Surfaces de mise en position | Éléments de maintien en position |
|---|---|---|
| Assemblage du boîtier (19) avec le carter (16) | ………… | ………… |
| Assemblage du pignon conique (17) avec l'arbre d'entrée (9) [sic : 9 est « arbre intermédiaire » à la nomenclature] | ………… | ………… |

[dessin indispensable]

**1-3** Compléter le schéma cinématique. [dessin indispensable]

[Figure : schéma cinématique. Moteur Mt2 + moto-réducteur fixés au bâti ; arbre 2 → organe L1 → arbre 7 ; 7 traverse une liaison à compléter (ellipse pointillée) avec l'ensemble fixe 3,13,16,19, puis porte la roue 8 ; 8 engrène avec 12 ; liaison à compléter (ellipse pointillée) entre 12 et l'arbre 9 ; 9 est déjà guidé par un palier dessiné lié au bâti et porte la roue conique 17 ; 17 engrène avec 18 (axes perpendiculaires) ; liaison à compléter (ellipse pointillée) entre l'arbre 20 (arbre porte batteur) et le bâti. « Réducteur de vitesse R » = 12, 9, 17, 18.]

**1-4** Donner le nom et le type de l'organe de liaison **L₁**. [faisable]

[Figure : symbole de L₁ sur le schéma : rectangle contenant un « N » entre les arbres 2 et 7.]

### 2. Étude cinématique du dispositif d'entraînement du malaxeur

La vitesse de rotation du batteur du malaxeur imposée par le cahier des charges est **N_B = 24 tr/min**. Le batteur est entraîné par un moto réducteur de rapport **r₁ = 1/10** et un réducteur de vitesse R composé par les deux engrenages (8,12) et (17,18).

Sachant que :
- les nombres de dents : Z₁₇ = Z₁₈ ; Z₈ = 30 dents ;
- l'entraxe a₈₋₁₂ = 120 mm ;
- toutes les roues dentées sont de même module m = 2 mm.

**2-1** Calculer le nombre de dents de la roue (12). Z₁₂ = ………… [faisable]

**2-2** Calculer le rapport de réduction r₂ du réducteur de vitesse R. r₂ = ………… [faisable]

**2-3** Calculer la vitesse de rotation du moteur. N_Mt2 = ………… [faisable]

### 3. Étude du guidage de l'arbre intermédiaire (9)

[Figure : coupe axiale de l'arbre 9 (axe horizontal). De gauche à droite : anneau élastique 10 en bout ; roue 12 (clavette 11) ; rondelle 14 à droite du moyeu de 12, en appui contre un épaulement de 9 (changement de diamètre) ; jeu **J_A** entre cet épaulement de 9 (surface repérée par la case « 9 ») et la face gauche de la collerette du coussinet 15 ; coussinets à collerette 15 (gauche) et 22 (droite) emmanchés dans le moyeu du carter 16, collerettes à l'extérieur, contre les faces du moyeu ; la collerette de 22 est au contact de la collerette (épaulement) de 9 ; à droite de celle-ci, pignon conique 17 (clavette 23) dont le moyeu s'appuie contre l'épaulement de 9 ; anneau élastique 24 à droite ; jeu **J_B** entre la face droite du moyeu de 17 et la face gauche de l'anneau 24. Les deux flèches J_A et J_B pointent vers la droite. Aucune valeur numérique.]

**3-1** Par quoi est assuré le guidage en rotation de l'arbre (9) ? [faisable]

**3-2** Tracer les chaînes de cotes installant les conditions J_A et J_B. [dessin indispensable]

**3-3** Écrire les équations relatives à la condition J_A. [dessin indispensable]

**3-4** Reporter les cotes fonctionnelles déduites des conditions J_A et J_B sur le dessin de définition de l'arbre (9) et compléter les spécifications géométriques. [dessin indispensable]

**3-5** Compléter la section sortie S-S. [dessin indispensable]

[Figure : dessin de définition de l'arbre 9 : gorge d'anneau et rainure de clavette à gauche, portée centrale (référence A), collerette, portée droite avec rainure de clavette coupée par le plan S-S, gorge. Trois cadres de tolérance référencés à A (symbole et valeur à compléter) : sur la portée gauche, sur la face gauche de la collerette, sur la portée droite.]

### 4. Étude du guidage de l'arbre intermédiaire (9) — modification

À cause des charges axiales engendrées par l'engrenage conique (17,18), on désire modifier la solution du guidage en rotation de l'arbre (9) en utilisant des roulements à billes à contact oblique R1 et R2. On demande de compléter le dessin, en assurant :

**4-1** le guidage de l'arbre (9) par les roulements (R1) et (R2). [dessin indispensable]

**4-2** l'encastrement de la roue dentée (12) par rapport à l'arbre (9) en utilisant les composants normalisés de la page 5/6 du dossier technique. [dessin indispensable]

**4-3** l'inscription des cotes tolérancées des portées des roulements et l'ajustement relatif au montage de la roue dentée (12). [dessin indispensable]

[Figure : dessin à compléter, Échelle 1:2. De gauche à droite : roue 12 (en attente de l'arbre), roulements R1 et R2 logés dans le carter 16 (arbre tournant, moyeu de 16 fixe), collerette de 9 à droite de R2, pignon conique 17 déjà monté (clavette, anneau élastique).]

## Partie B — Génie électrique

### 1. Étude du moteur d'entraînement du malaxeur Mt2

a- En se référant à la plaque signalétique du moteur Mt2 (dossier technique page 4/6), compléter le tableau :

| Données sur la plaque signalétique | Signification |
|---|---|
| 380 V / 660 V | ………… / ………… |
| ………… | Fréquence du réseau |
| 720 tr/min | ………… |
| 132 Kw | ………… |
| ………… | Facteur de puissance |
| 274 A | ………… |
| 158 A | Courant en ligne absorbé en couplage étoile. |

b- Sachant que le réseau de la STEG est 220/380 V, donner le type de couplage adéquat de ce moteur.

c- Représenter les barrettes de couplage sur la plaque à bornes. [Figure : bornes U, V, W reliées à L1, L2, L3 ; rangée du bas Z, X, Y.]

d- Exprimer puis calculer le glissement **g** de ce moteur (g devrait être inférieur à **5 %**).

e- Exprimer puis calculer le nombre de paires de pôles de ce moteur.

f- Exprimer puis calculer la puissance active absorbée par ce moteur.

g- Exprimer puis calculer le rendement de ce moteur.

### 2. Commande de l'unité de malaxage

En se référant au dossier technique pages (1/6, 4/6 et 5/6) et aux programmes incomplets, compléter :
a- le GRAFCET d'un point de vue de la partie commande du poste de malaxage ;
b- **au choix**, le programme sur API du type AEG A020 ou sur API du type TSX 3721 ;
c- le programme en Mikropascal pour le microcontrôleur (PIC 16F84A).

NB : pour le programme sur TSX 3721 on ne tient pas compte de l'initialisation du GRAFCET et de la configuration du temporisateur.

[Figure : GRAFCET PC. 0 —(………)→ divergence en ET : branche 1 (deux actions à compléter) —Sp1→ 2 ; branche 3 (une action à compléter) —Sd→ 4 ; convergence, transition « =1 » → 5 (KM2, T1) —t1/5/300s→ 6 (trois actions à compléter) —(………)→ 0.]

**Programme sur AEG A020** (les lignes « … » sont à compléter)

- Initialisation : 1: AM128 · 2: SLM10 · 3: AM128 · 4: RLM128
- Étape 1 (M11) : 5: AM10 · 6: AI1 · 7: SLM11 · 8: AM12 · 9: RLM11
- Étape 2 (M12) : 10: … · 11: … · 12: … · 13: … · 14: …
- Étape 3 (M13) : 15: … · 16: AI1 · 17: SLM13 · 18: … · 19: …
- Étape 4 (M14) : 20: AM13 · 21: AI4 · 22: … · 23: … · 24: …
- Étape 5 (M15) : 25: AM12 · 26: … · 27: … · 28: … · 29: RLM15
- Étape 6 (M16) : 30: AM15 · 31: AT1 · 32: SLM16 · 33: AM10 · 34: RLM16
- Étape 0 (M10) : 35: AM16 · 36: AI2 · 37: SLM10 · 38: AM11 · 39: AMI3 · 40: RLM10
- Sortie KM2 [imprimé « Sotie KM2 »] : 41: AM11 · 42: OM15 · 43: OM16 · 44: =Q2
- Sortie KM4 : 45: AM11 · 46: =Q4 — Sortie KA1 : 47: AM13 · 48: =Q1
- Temporisateur (t = 300 s) : 49: AM15 · 50: =T1
- Sortie KM3 : 51: AM16 · 52: =Q3 — Sortie KA2 : 53: AM16 · 54: =Q5 — Fin : 55: PE

**Programme sur TSX 3721**

- Étape 0 (M0) : LD %M6 ; AND %I1.2 ; S %M0 ; LD %M1 ; AND %M3 ; R %M0
- Étape 1 (M1) : LD %M0 ; AND %I1.1 ; S %M1 ; LD %M2 ; R %M1
- Étape 2 (M2) : … (6 lignes à compléter)
- Étape 3 (M3) : LD %M0 ; AND %I1.1 ; S %M3 ; … ; …
- Étape 4 (M4) : LD %M3 ; AND %I1.4 ; … (4 lignes)
- Étape 5 (M5) : LD %M2 ; … ; … ; … ; R %M5
- Temporisateur T1 (t = 300 s) : LD %M5 ; IN TM1
- Étape 6 (M6) : LD %M5 ; AND %TM1Q ; S %M6 ; LD %M0 ; R %M6
- Sortie KM2 : LD %M1 ; OR %M5 ; OR %M6 ; ST %Q2.2
- Sortie KM4 : LD %M1 ; ST %Q2.4 — Sortie KA1 : LD %M3 ; ST %Q2.1 — Sortie KM3 : LD %M6 ; ST %Q2.3 — Sortie KA2 : LD %M6 ; ST %Q2.5

**Programme en Mikropascal pour le PIC 16F84A**

| Instructions | Commentaires |
|---|---|
| program malaxeur; | Nom du programme |
| var x0,x1,x2,x3,x4,x5,x6,T1: byte; | Déclaration des variables internes |
| begin | Début du programme |
| x0:=1; x1:=0…; x2:=0; x3:=0…; x4:=0; x5:=0;x6:=0; | Initialisation des étapes |
| trisa:=$ ff; trisb:=$ 00.; portb:=$0; | Configuration des ports |
| while true do | Boucle fermée |
| if ((x0=1) and (porta.1=1)) then x1:=1; | Activation de l'étape 1 |
| if (x2=1) then x1:=0; | Désactivation de l'étape 1 |
| …………… | Activation de l'étape 2 |
| …………… | Désactivation de l'étape 2 |
| if (………… and (porta.1=1)) then x3:=1; | Activation de l'étape 3 |
| …………… | Désactivation de l'étape 3 |
| if ((x3=1) and ( porta.4=1)) then …………; | Activation de l'étape 4 |
| …………… | Désactivation de l'étape 4 |
| …………… | Activation de l'étape 5 |
| if ((x6=1) then x5:=0; | Désactivation de l'étape 5 |
| if (x5=1) and (T1=1)) then x6:=1; | Activation de l'étape 6 |
| if ((x0=1) then x6:=0; | Désactivation de l'étape 6 |
| if ((x6=1) and (porta.2=1)) then x0:=1; | Activation de l'étape 0 |
| if ((x1=1) and (x3=1)) then x0:=0; | Désactivation de l'étape 0 |
| if ((x1=1) or (…………) or (x6=1)) then portb.2:=1 else portb.2=0; | KM2 |
| if (x1=1) then portb.4:=1 else portb.4:=0; | KM4 |
| if (x3=1) then portb.1:=1 else portb.1:=0; | KA1 |
| if (x6=1) then portb.5:=1; else portb.5:=0; | KA2 |
| if (x6=1) then portb.3:=1 else portb.3:=0; | KM3 |
| If (…………) then vdelay_ms(300000); T1:= 1; else T1:=0; | Temporisation T1 |
| end; | Fin boucle |
| end. | Fin Programme |

### 3. Étude de l'unité de dosage d'acide

**3-1 Mise en forme du signal Vcap.** En se référant aux chronogrammes page 3/6 du dossier technique :
a- Déduire la valeur de la tension d'alimentation V_DD du circuit pour obtenir la tension V1.
b- Déduire la valeur de la tension Vréf.
c- Compléter le tableau donnant la valeur de la tension V1 pour Vcap > Vréf et pour Vcap < Vréf.
d- Préciser sur le schéma structurel de la fonction « mettre en forme » les tensions d'entrées du comparateur Vréf et Vcap. [Figure : ALI alimenté V_DD / 0 V, sortie V1 ; deux tensions « V…… » à nommer, l'une sur l'entrée −, l'autre sur l'entrée +.]

**3-2 Comptage du signal.** En se référant au document constructeur des circuits 4029 et 7485 (dossier technique pages 3/6 et 4/6), compléter le schéma de câblage permettant le contrôle de fin du dosage d'acide dans le réservoir. [Figure : deux CI 4029 en cascade (V1 sur CP du premier, TC barre du premier vers CP du second), deux CI 7485 en cascade, roue codeuse Nc à 8 interrupteurs B0…B7 (ON/OFF), sortie A=B du second vers la sortie.]
