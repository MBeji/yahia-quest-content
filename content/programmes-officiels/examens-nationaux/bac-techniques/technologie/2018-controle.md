---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2018
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2018-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2018-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: b0abd7c42f1cd3126e7d3d15e0e6885e66305ac6d1b393e1a5a8fc7eaba142de
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION 2018 · Session de contrôle · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. La calculatrice non programmable est permise. »
>
> Système : **SYSTEME DE PRODUCTION DE FILMS EN PLASTIQUE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1. Présentation

Le système (figure 1) est une chaîne de production de bobines de film en matière plastique biodégradable (figure 2). Ces bobines sont rangées sur des palettes pour être exploitées dans les domaines de l'agriculture, l'industrie ou la distribution sous forme de sacs poubelle et des sacs sortie de caisse.

[Figure 1 : extrudeuse, plaque chauffante, calibrage, refroidissement, tirage, enrouleur, poste de découpe, poste changeur de mandrin, poste de transfert, unité de palettisation.]

### 2. Unité de palettisation (figure 3)

Cette unité permet de charger, en deux couches, 24 bobines sur une palette. Chaque couche est composée de 12 bobines formant deux rangées de 6. Le chargement s'effectue selon les étapes suivantes : positionner une palette dans la zone de chargement ; placer un carton épais sur la palette ; charger sur la palette une couche de 12 bobines en 2 rangées de 6 ; placer un carton intercalaire sur la première couche ; charger une deuxième couche identique à la première sur le carton intercalaire ; placer deux cartons épais sur la deuxième et la dernière couche.

[Figure 3 : portique ; un chariot, entraîné horizontalement (Droite/Gauche) par une vis et le motoréducteur M1, porte le motoréducteur M2 qui déplace verticalement l'axe porte mandrin par pignon et chaîne ; mandrin auto-serrant alimenté en air comprimé ; capteurs MH (haut), MB (bas), MD0 à MD3 ; capteurs Br1, Br2 ; plateau de la zone de chargement entraîné par M3, capteur p ; basculeur ; arrivée des bobines ; palettes, cartons épais, cartons intercalaires ; outils de préhension à ventouses (cartons) et à crochets (palettes).]

### 3. Gestion de l'approvisionnement

L'approvisionnement s'effectue manuellement. La gestion des nombres de palettes, de cartons intercalaires et de cartons épais est assurée par une carte électronique à base de 3 décompteurs : C1 (palettes), C2 (cartons épais), C3 (cartons intercalaires). Le système s'arrête si l'une des quantités est épuisée. L'opérateur approvisionne alors le système, introduit le nombre d'objets ajoutés au moyen d'un clavier et appuie sur un bouton de préchargement « PE » du décompteur correspondant.

### 4. Extrait du document technique du compteur/décompteur 4029

[Brochage CTRDIV 10/16 : CE barré 5, CLK 15, PE 1, B/D 9, U/D 10, CO 7 ; A 4, B 12, C 13, D 3 ; QA 6, QB 11, QC 14, QD 2.]

| CE barré | CLK | PE | B/D barré | U/D barré | Fonction |
|---|---|---|---|---|---|
| 0 | X | 1 | X | X | Préchargement |
| 0 | ↑ | X | 1 | 1 | Comptage binaire |
| 0 | ↑ | X | 1 | 0 | Décomptage binaire |
| 1 | X | X | X | X | Blocage |
| 0 | ↑ | X | 0 | 1 | Comptage décimal |
| 0 | ↑ | X | 0 | 0 | Comptage décimal |

[sic : la dernière ligne (U/D = 0) est imprimée « Comptage décimal » alors qu'elle devrait désigner un décomptage]

### 5. Fonctionnement de l'unité de palettisation

**5.1 Grafcet de coordination.** 0 —conditions initiales et départ cycle— 1 (// Placer une palette) —palette en place— 2 (// Placer un carton épais) —carton épais en place— 3 (// Charger une bobine rangée 1 couche 1) —bobine chargée— 4 (// Charger une bobine rangée 2 couche 1 // Incrémenter compteur C) ; de 4 : « bobine chargée et nombre non atteint » → 51 (// Reculer la palette d'un pas) —recul effectué— retour à 3 ; « bobine chargée et nombre par couche atteint » → 5 (// Remettre palette en position initiale // Réinitialiser compteur de pas reculés) —palette en position initiale— 6 (// Placer un intercalaire) —intercalaire en place— 7 (// Charger une bobine rangée 1 couche 2) —bobine chargée— 8 (// Charger rangée 2 couche 2 // Incrémenter compteur C) ; « non atteint » → 91 (// Reculer la palette d'un pas) —recul effectué— retour à 7 ; « bobine chargée et nombre de bobine atteint » → 9 (// Remettre la palette en position initiale // Réinitialiser compteur de pas reculés) —palette en place— 10 (// Placer 2 cartons épais) —2 cartons épais en place— 11 (// Evacuer la palette) —palette évacuée— 0.

**5.2 Tâche de chargement d'une bobine.** L'activation de l'étape 3 provoque : descendre le mandrin jusqu'à MB ; prendre la bobine par la sortie du vérin C pendant 2 s ; monter la bobine jusqu'à MH ; déplacer la bobine à gauche jusqu'à Br1 ; descendre la bobine jusqu'à MB ; relâcher la bobine pendant 2 s ; monter le mandrin jusqu'à MH ; déplacer le mandrin à droite jusqu'à MD0.

**5.3 Tâche de recul du plateau.** A l'état initial, le capteur « p » est actionné. A chaque activation de l'étape 51, le plateau recule d'un pas grâce au moteur M3. L'arrêt est obtenu à la 2ème action du capteur « p ».

**5.4 Remise à la position initiale du plateau.** Le capteur « p » est actionné. Dès qu'une couche de bobines est préparée (étape 5 ou 9 active), le plateau avance directement de 5 pas grâce à M3. NB : la détection du nombre de pas est assurée par la variable N (N = 1 après 5 pas d'avance du plateau).

### 6. Choix technologique

| Action | Actionneur | Préactionneur |
|---|---|---|
| Déplacement horizontal du mandrin | Moteur asynchrone triphasé M1 | Droite : KM11 ; Gauche : KM12 |
| Déplacement vertical du mandrin | Moteur à courant continu M2 | Descente : KM21 ; Montée : KM22 |
| Préhension de la bobine | Vérin simple effet C | 14M |
| Déplacement palette | Moteur à courant continu M3 | Recul : KM31 ; Avance : KM32 |

| Capteur | Fonction | Capteur | Fonction |
|---|---|---|---|
| Br1 | Bobine en rangée 1 couche 1 | MD2 | Mandrin au dessus des cartons épais |
| Br2 | Bobine en rangée 2 couche 1 | MD3 | Mandrin au dessus des cartons intercalaires |
| MD0 | Mandrin au dessus du basculeur | MH | Mandrin en position haute |
| MD1 | Mandrin au dessus des palettes | MB | Mandrin en position basse |

[sic : le dossier réponses et les § 11-12 traitent M2 comme un moteur asynchrone triphasé et M1 comme un moteur commandé par hacheur, à l'inverse de ce tableau]

### 7. Description du déplacement vertical de l'axe porte mandrin

Le moteur M2 est accouplé au réducteur composé des engrenages (32,15) et (12,36). Il transmet son mouvement de rotation au pignon (4) par l'intermédiaire d'un limiteur de couple lié à l'arbre de sortie (6) (voir page 7/7). La montée et la descente de l'axe porte mandrin sont assurées par la transformation du mouvement de rotation du pignon (4) en translation de la chaîne liée à cet axe (figure 4). Pour des raisons de sécurité et de précision, le motoréducteur M2 est équipé d'un frein à commande électrique non représenté sur le dessin d'ensemble.

[Figure 4 : chaîne liée à l'axe porte mandrin ; mandrin auto-serrant en bas de l'axe ; bobine ; outils de préhension.]

### 8. Nomenclature

| Rep | Nb | Désignation | Rep | Nb | Désignation |
|---|---|---|---|---|---|
| 1 | 1 | Vis à tête hexagonale | 25 | 2 | Plateau |
| 2 | 1 | Rondelle plate | 26 | 6 | Vis à tête hexagonale |
| 3 | 1 | Clavette parallèle | 27 | 1 | Arbre moteur |
| 4 | 1 | Pignon à chaine | 28 | 2 | Bride |
| 5 | 1 | Couvercle | 29 | 2 | Clavette parallèle |
| 6 | 1 | Arbre de sortie | 30 | 1 | Joint à lèvres |
| 7 | 8 | Vis à tête cylindrique | 31 | 1 | Anneau élastique |
| 8 | 1 | Clavette parallèle | 32 | 1 | Pignon arbré |
| 9 | 1 | Carter | 33 | 1 | Bague entretoise |
| 10 | 1 | Bouchon | 34 | 1 | Ecrou hexagonal |
| 11 | 1 | Anneau élastique | 35 | 1 | Rondelle Grower |
| 12 | 1 | Pignon arbré | 36 | 1 | Couronne |
| 13 | 1 | Roulement | 37 | 1 | Roulement à billes |
| 14 | 1 | Anneau élastique | 38 | 1 | Couvercle |
| 15 | 1 | Roue dentée | 39 | 1 | Bague entretoise |
| 16 | 1 | Clavette parallèle | 40 | 1 | Roulement à billes |
| 17 | 1 | Rondelle Grower | 41 | 1 | Joint à lèvres |
| 18 | 6 | Vis à tête cylindrique | 42 | 2 | Garniture |
| 19 | 1 | Support | 43 | 1 | Plateau à dents |
| 20 | 1 | Ecrou hexagonal | 44 | 2 | Rondelle ressort |
| 21 | 2 | Roulement | 45 | 1 | Ecrou spécial |
| 22 | 1 | Couvercle | 46 | 1 | Coussinet |
| 23 | 1 | Gaine en caoutchouc | 47 | 1 | Douille |
| 24 | 8 | Vis à tête hexagonale | | | |

### 9. Eléments standards

Joints à deux lèvres à frottement radial DIN 3760 :

| d | D | E |
|---|---|---|
| 38 | 52 / 55 / 62 | 7 |
| 40 | 55 / 62 / 72 | 7 |

Rondelles frein — Écrous à encoches :

| d x pas | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| 17 x 1 | 28 | 5 | 4 | 15.5 | 4 | 1 |
| 20 x 1 | 32 | 6 | 4 | 18.5 | 4 | 1 |
| 25 x 1.5 | 38 | 7 | 5 | 23 | 5 | 1.25 |
| 30 x 1.5 | 45 | 7 | 5 | 27.5 | 5 | 1.25 |
| 35 x 1.5 | 52 | 8 | 5 | 32.5 | 6 | 1.25 |
| 40 x 1.5 | 58 | 9 | 6 | 37.5 | 6 | 1.25 |

### 10. Contrôle de la température de la plaque chauffante

**10.1 Circuit triphasé équilibré.** La plaque chauffante est composée de 3 résistors identiques branchés sur un réseau triphasé. [Figure : couplage triangle R1, R2, R3 ; voltmètre U = 400 V entre L1 et L2 ; ampèremètre A1 en ligne L1 ; ampèremètre A2 dans une branche du triangle, J = 4 A ; wattmètres W1 (Pa = 2400 W) et W2 (Pb).]

**10.2 Circuit de commande.** En fonctionnement normal, la température est comprise entre 310 et 330°C, contrôlée par un circuit à amplificateurs linéaires intégrés supposés parfaits. [Figure : bloc 1 : capteur PT100 alimenté en 5 V, sensibilité 2 mV/°C, sortie Uθ ; bloc 2 : amplificateur (R, 9R), U1 = 10·Uθ ; bloc 3 : soustracteur (quatre R), Ur = 6,4 V, sortie U2 ; bloc 4 : comparateur à hystérésis (R1, R2), sortie Us ; bloc 5 : R, transistor T, relais KM (+24 V, diode D), plaque chauffante sur L1, L2, L3.]

### 11. Caractéristiques électromécaniques du moteur M2

Plaque signalétique : couplage triangle (Δ) ; U = 400 V ; I = 3,5 A ; cos φ = 0,58 ; f = 50 Hz.

[Figure : Tu(n) droite descendante s'annulant à n = 750 tr/min ; Tr horizontale ; axes Tu (N·m) repères 10 et 15, n repères 700 et 750 ; « point de fonctionnement nominal » à leur intersection, LU sur la courbe vers n = 720 tr/min et 14 N·m.]

### 12. Variation de la vitesse du moteur M1

Le mouvement de translation du chariot s'effectue à différentes vitesses, assurées par une carte à microcontrôleur PIC 16F876A. [Figure : potentiomètre 10k sur RA3/AN3 ; MCLR avec R1 1k et bouton ; afficheur LCD : RB0 → RS, RB1 → E, RB2 → D4, RB3 → D5, RB4 → D6, RB5 → D7 ; RC2/CCP1 vers commande du hacheur ; écran « Umoy= 34V / Alpha= 70% ».]

| PCFG3..0 (ADFM = 1) | AN4/RA5 | AN3/RA3 | AN2/RA2 | AN1/RA1 | AN0/RA0 | VREF+ | VREF− |
|---|---|---|---|---|---|---|---|
| 0000 | A | A | A | A | A | VDD | VSS |
| 011X | D | D | D | D | D | VDD | VSS |
| 1110 | D | D | D | D | A | VDD | VSS |

VDD = VCC = 5 V ; VSS = GND = 0 V.

### Dessin d'ensemble (page 7/7) — Motoréducteur, échelle 4:5

[Figure, de gauche à droite, axe principal horizontal :
- limiteur de couple en bout gauche de l'arbre de sortie 6 : vis 1 et rondelle 2 en bout d'arbre, clavette 3 entre 6 et la douille 47 ; sur 47, de gauche à droite : écrou spécial 45, rondelles ressort 44, plateau à dents 43, garniture 42, pignon à chaîne 4 (sur coussinet 46), seconde garniture, collerette de la douille 47 ;
- arbre 6 guidé par les roulements 40 (gauche) et 37 (droite), bague 39, couvercle 38 (fixé par vis 7), couvercle 5, joint 41 ; repères A, B, C, D, E sur l'axe (A : vis en bout gauche, C : roulement 40, D : roulement 37, E : couronne) ;
- couronne 36 à denture intérieure, à droite des roulements, liée à 6 par clavette 8, rondelle 35 et écrou 34 ;
- arbre intermédiaire : pignon arbré 12 (au-dessus de l'axe principal) engrenant avec 36, guidé par le roulement 13 (anneaux 11, 14) dans le carter 9 ; roue 15 montée en bout droit de 12 (clavette 16, rondelle 17, écrou 20) ;
- pignon arbré 32 (coaxial à 6) engrenant avec 15, guidé par deux roulements 21 (bague 33, anneau 31) dans le support 19, couvercle 22, joint 30 ;
- accouplement : sur 32 et sur l'arbre moteur 27, plateaux 25 (clavettes 29), gaine en caoutchouc 23 serrée par les brides 28 et les vis 24 ; moteur à droite (vis 26) ;
- carter 9 avec bouchon 10, vis 18 ; vue ombrée du plateau à dents 43 (quatre dents intérieures).]

## Partie A — Génie mécanique

Dans cette partie l'étude se limite à la montée et la descente de l'axe porte mandrin.

### 1. Analyse fonctionnelle

**1.1** En se référant au dessin d'ensemble et aux figures 3 et 4, compléter le diagramme FAST descriptif de la fonction principale **FP1 : Entraîner la chaîne + axe porte mandrin en translation**.

| Fonction | Composants/Processeurs (noms et repères) | Étiquette de la case à remplir |
|---|---|---|
| FT1 : Transformer l'énergie électrique en énergie mécanique | …… | [faisable] |
| FT2 : Transmettre le mouvement de rotation de l'arbre moteur (27) au pignon arbré (32) | …… | [dessin indispensable] |
| FT3 : Transmettre la rotation de (32) avec réduction de vitesse | — | (donné) |
| FT31 : …… | Engrenage extérieur (32-15) | [faisable] |
| FT31 [sic] : Transmettre le mouvement de rotation du pignon arbré (12) à l'arbre de sortie (6) | …… | [faisable] |
| FT4 : …… | Limiteur de couple (42 + 43 + 44 + 45 + 46 + 47) | [faisable] |
| FT5 : …… | Pignon (4) + chaîne | [faisable] |

**1.2 Schéma cinématique**

**1.2.1** En se référant au dessin d'ensemble, compléter le schéma cinématique par les symboles manquants des liaisons. [dessin indispensable]

[Figure : bâti (hachures en bas) ; à gauche chaîne et pignon 4, limiteur de couple ; cercle à compléter entre l'arbre de sortie et le bâti ; couronne 36 portée par cet arbre ; arbre intermédiaire au-dessus : pignon 12 engrenant avec 36, cercle à compléter entre cet arbre et le bâti (côté gauche), cercle à compléter entre l'arbre et la roue 15 ; 15 engrène avec 32, coaxial à l'arbre de sortie ; cercle à compléter entre l'arbre 32 et le bâti ; élément E (symbole d'accouplement) entre 32 et M2.]

**1.2.2** Identifier l'élément (E) du schéma cinématique : **a.** Nom et type : …… [dessin indispensable] **b.** Élasticité(s) possible(s) : …… [dessin indispensable]

### 2. Étude du limiteur de couple

**2.1** Si la chaîne se trouve accidentellement bloquée, décrire l'état des éléments suivants : **a.** l'arbre moteur (27) [faisable] ; **b.** le pignon (4) [faisable].

**2.2** Expliquer comment agir pour varier le couple à transmettre par le pignon (4) : pour augmenter le couple ; pour diminuer le couple. [faisable — écrou spécial 45 et rondelles ressort 44 à la nomenclature]

### 3. Étude cinématique

Le cahier des charges impose une vitesse de translation maximale de l'axe porte mandrin (fig. 4) VMax = 0.7 m/s. L'étude suivante consiste à vérifier cette condition. On donne : vitesse de rotation du moteur Nm = 720 tr/min ; Z15 = 40 dents, Z32 = 20 dents, module m15-32 = 2 mm ; rapport de transmission r12-36 = 1/4, module m12-36 = 2.5 mm.

**3.1** Calculer les nombres de dents Z12 et Z36. [faisable — avec le schéma : entrée 32 et sortie 36 coaxiales, 36 à denture intérieure ; l'entraxe n'est pas imprimé]

**3.2** Calculer le rapport global du réducteur rg et en déduire la vitesse de rotation du pignon (4) : rg = …… ; N4 = …… [faisable]

**3.3** On donne le diamètre du pignon (4) d = 130 mm. Calculer la vitesse de translation de l'axe porte mandrin Vaxe. [faisable]

**3.4** La condition du cahier des charges est-elle respectée ? Justifier. [faisable]

### 4. Dimensionnement de l'arbre (6)

On se propose de vérifier la résistance de l'arbre (6) à la flexion plane simple. On assimile cet arbre à une poutre cylindrique pleine de diamètre d ; il est en acier de résistance à la limite élastique Re = 160 MPa, on adoptera un coefficient de sécurité s = 2. Charges extérieures :

| ||FC|| | ||FD|| | ||FE|| | Charge répartie entre A et B |
|---|---|---|---|
| 7375 N | 6075 N | 500 N | q = 30 N/mm |

[Figure : poutre horizontale, points dans l'ordre A, B, C, D, E ; AB = 60, BC = 25, CD = 20, DE = 25 (unité non imprimée, mm) ; q répartie vers le BAS de A à B ; FC vers le HAUT en C ; FD vers le BAS en D ; FE vers le HAUT en E ; repère A (x vers la droite, y vers le haut) ; sens positif trigonométrique. Aucun appui dessiné.]

**4.1** Calculer les moments fléchissants le long de la poutre puis tracer le diagramme correspondant (axes Mf, x, points A, B, C, D, E ; « Echelle : 2mm → 5 Nm »). [faisable]

**4.2** Déduire la valeur de ||MfMax||. [faisable]

**4.3** Déterminer le diamètre minimal dmini de l'arbre de sortie (6) pour qu'il résiste en toute sécurité. [faisable]

**4.4** Relever du dessin d'ensemble le diamètre réel de l'arbre de sortie (6) et vérifier sa résistance. d6 = …… ; …… [dessin indispensable]

### 5. Cotation fonctionnelle

**5.1** Justifier l'existence de la condition Amini entre la roue (15) et le bâti (19). [faisable]

**5.2** Tracer la chaîne de cotes minimale relative à la condition Amini. [dessin indispensable]

[Figure : dessin partiel (9, 10, 11, 12, 13, 14, 15, 16, 17, 48, 18, 19, 20, 21, 33, 49, 22, 31, 30, 32). Amin (flèche vers la droite) : jeu axial entre la face droite de la roue 15 (à gauche) et la face gauche du bossage de 19 qui loge les roulements 21 (à droite), LU sur le tracé. sic : les repères 48 et 49 ne figurent pas dans la nomenclature (qui s'arrête à 47)]

### 6. Recherche de solutions constructives

L'étude de la flexion de l'arbre (6) montre une sollicitation importante au niveau du roulement (40), ce qui exige son changement fréquent. Le concepteur propose de changer ce roulement par un autre plus résistant. En se référant aux éléments standards (page 4/7 du dossier technique [sic : ils sont page 5/7]), compléter sur le dessin partiel à l'échelle 1:1 :

**6.1** Le montage des deux roulements ; prévoir leurs étanchéités par un joint à lèvres et indiquer les tolérances des portées du roulement (40) et du joint à lèvres. [dessin indispensable]

**6.2** La liaison encastrement entre la couronne (36) et l'arbre (6) par une clavette parallèle, un écrou à encoches et une rondelle frein. [dessin indispensable]

[Figure : dessin partiel : couvercle 38, roulement 40 (plus gros, à gauche), roulement 37 (à droite), couronne 36, arbre 6 avec rainure de clavette.]

## Partie B — Génie électrique

### I. Grafcets synchronisés

Se référer aux pages 1 à 4 du dossier technique. Compléter le grafcet synchronisé des tâches 1, 2 et 3.

- **Tâche 1 — charger la 1ère bobine en rangée 1 de la couche 1 :** 30 —X3— 31 (……) —MB— 32 (…… ; T) —t/32/2s— 33 (…… ; ……) —……— 34 (…… ; ……) —Br1— 35 (…… ; ……) —MB— 36 (T) —t/36/2s— 37 (……) —……— 38 (……) —MD0— 39 —……— 30.
- **Tâche 2 — reculer le plateau d'un pas :** 40 —X51 . p— 41 (……) —p barré— 42 (……) —p— 43 —……— 40.
- **Tâche 3 — remettre le plateau en position initiale :** 60 (C:=0) —X5.p + X9.p— 61 (……) —p barré— 62 (…… ; C:=C+1) ; réceptivité …… (retour vers 61) ; —p . N— 63 —……— 60.

### II. Circuit triphasé de la plaque chauffante (page 5/7)

1. Donner la tension composée et le courant traversant une résistance. 2. En déduire le courant en ligne. 3. Calculer la puissance active P d'une seule résistance. 4. En déduire R = R1 = R2 = R3. 5. Calculer la puissance active totale PT. 6. En déduire la puissance Pb indiquée par W2.

### III. Moteur asynchrone triphasé M2

Couplé en triangle, réseau triphasé U = 400 V ; 50 Hz. Les pertes mécaniques sont égales à 145 W.

1. A partir de Tu = f(n) et Tr = f(n) (page 6/7), déterminer n0 (à vide) et les valeurs nominales n, Tu et g.
2. Donner l'expression et la valeur nominale (avec unité) de : puissance utile, puissance transmise, pertes joule rotor, puissance absorbée, Σ pertes, rendement η.

### IV. Gestion de l'approvisionnement en intercalaires (décompteur C3, page 2/7)

Quand les intercalaires sont épuisés, le système s'arrête ; l'opérateur place 75 intercalaires et réinitialise le décompteur à 75 par impulsion sur le bouton S.

1. Indiquer les valeurs logiques à appliquer aux entrées de chargement des décompteurs unités et dizaines. 2. Relier les entrées de commande à VDD ou VSS pour obtenir le décomptage. 3. Brancher les deux circuits en cascade.

[Figure : deux 4029 (unités, dizaines), CLK des unités = MD3, PE commun relié à S (VDD, résistance vers VSS), sorties vers afficheurs 7 segments.]

### V. Contrôle de la température (page 5/7)

1. Exprimer U1 en fonction de θ avec U0 = 0,002×θ. Calculer U1(310 °C) et U1(330 °C).
2. Exprimer U2 en fonction de U1 et Ur. Calculer U2(310 °C) et U2(330 °C).
3. A partir de la caractéristique Us = f(U2) : **a.** tensions de polarisation +Vcc et −Vcc ; **b.** seuils haut V+ et bas V−.

[Figure : cycle d'hystérésis inverseur ; repères imprimés +5 et −5 sur Us, −0,4 et +0,4 sur U2 ; LU sur le tracé : seuils à mi-distance entre 0 et ±0,4, paliers à environ trois fois la graduation 5.]

### VI. Variation de la vitesse du moteur M1

Compléter le programme MikroPascal Pro (pages 6/7).

```
Program variateur_de_vitesse;                       // titre du programme
VarN : word;
K ,Umoy , Alpha : byte ;calc1 , calc2 , calc3,
calc4 : real;
Aff_Umoy ,Aff_Alpha :string[3];
LCD_RS :……;                                         // Affectation des broches de l'afficheur LCD
LCD_EN :……;
LCD_D4 :……;
LCD_D5 :……;
LCD_D6 :……;
LCD_D7 :……;
LCD_RS_Direction :sbit at TRISB0_bit;               // Configuration des registres TRIS
LCD_EN_Direction :sbit at TRISB1_bit;
LCD_D4_Direction :sbit at TRISB2_bit;
LCD_D5_Direction : sbit at TRISB3_bit;
LCD_D6_Direction :sbit at TRISB4_bit;
LCD_D7_Direction : sbit at TRISB5_bit;
begin
ADCON1 := %……;                                      // AN3 : entrée analogique
Adc_init() ;                                        // initialisation module CAN
lcd_init() ; lcd_cmd(_lcd_cursor_off) ;             //Initialiser le LCD et éteindre le curseur
Pwm1_init(……) ;                                     //initialiser PWM à 500Hz,
Pwm1_start ;                                        //démarrer MLI
lcd_out(……,…… , ……) ;                               //Afficher ' Umoy= ' sur la ligne 1 colonne 1
……;                                                 // Afficher l'unité ' V ' sur la ligne 1 colonne 9
……;                                                 // Afficher texte 'Alpha=' sur ligne 2 colonne 1
lcd_chr(……,…… , %) ;                                // Afficher le caractère '%' sur ligne 2 colonne 10
……                                                  // tant que faire
……                                                  // début
N := Adc_get_sample(3) ;                            // Lecture à partir du canal 3
calc1 := (N*255)/1023 ;  calc2 ……;                  //calc2=calc1/255
calc3 := calc2*100 ;  calc4 ……;                     //calc3=calc2*100 et clac4=48*clac2
K := byte(……) ;                                     // k = la transformation en octet declac1
Pwm1_set_duty(K) ;                                  // Charger le rapport cyclique Alpha
Umoy :=……;                                          // Umoy = la transformation en octet decalc4
bytetostr(Umoy , Aff_Umoy) ;                        // « Umoy » : chaîne de caractères
lcd_out(1 , 6 , Aff_Umoy) ;                         // Afficher la "Aff_Umoy" sur ligne 1 colonne 6
Alpha := byte(calc3) ;                              // Alpha est égale à la partie entière de calc3
Bytetostr(Alpha, Aff_Alpha) ;                       // Transformer "Alpha" en chaîne de caractères
……;                                                 // Afficher "Aff_Alpha" sur 2ème ligne 7ème colonne
……; …… .                                            // Fin tant que // Fin programme
```
