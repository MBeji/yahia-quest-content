---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2017
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2017-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2017-principale.pdf"
consulte_le: 2026-12-23
sha256: 3e8c6c44c2a9217e1d33f32f3e5baa7864a38e9b363ce773d91602e78bcbfb27
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2017 · Session principale · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A- Partie mécanique pages 1/8 à 4/8 (10 points) ; B- Partie électricité pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **FAUTEUIL ROULANT ELECTRIQUE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1. Présentation

Le fauteuil roulant électrique (figure 1) est conçu pour permettre aux personnes, ayant des difficultés à marcher, de se déplacer en autonomie.

### 2. Description

Le fauteuil est équipé principalement de (d') :
- un boitier de commande ;
- un coffret renfermant la carte de commande du système ;
- un motoréducteur équipé d'un frein à manque de courant pour chacune des deux roues arrière ;
- deux leviers, non indiqués, permettant de libérer respectivement les deux roues arrière afin de pouvoir pousser manuellement le fauteuil par un accompagnateur.

[Figure 1 : vue du fauteuil ; repères : manette Joystick, boitier de commande, coffret carte commande, motoréducteur (roue gauche).]

### 3. Organisation matérielle de la carte de commande

La variation de vitesse des deux moteurs est assurée par une carte à base d'un microcontrôleur du type 16F877A. L'interfaçage entre ce dernier et les deux moteurs est assuré par deux cartes MD03 (figure 2).

[Figure 2 : Bouton M/A → RC3 et compteur ; boutons (+) et (−) « choix vitesse limite » (S1, S2) → compteur → QA…QD → RC4…RC7 ; Joystick → RA0, RA1 ; port D (8) → afficheur vitesse limite choisie ; RB0 → SCL et RC2 → SDA de la carte1 MD03 → MG ; RB1 → SCL et RC1 → SDA de la carte2 MD03 → MD ; chargeur → batterie 24V → afficheur niveau de charge ; régulateur 5V ; 24V vers les cartes.]

### 4. Présentation du boitier de commande (figure 3)

Le boitier de commande comporte :
- un bouton marche/arrêt M/A ;
- deux boutons (+) et (−) permettant de fixer la vitesse limite de déplacement du fauteuil ;
- un JOYSTICK permettant de gérer le déplacement du fauteuil ;
- une série de 5 diodes LED (H1 à H5) pour afficher le niveau de charge de la batterie ;
- une série de 8 diodes LED (D1 à D8) pour afficher la vitesse limite choisie.

### 5. Affichage du niveau de charge de la batterie

Un afficheur à cinq diodes électroluminescentes (LED) permet à l'utilisateur de savoir, en temps réel, le niveau de charge de la batterie. Les LED sont branchées sur un circuit à base d'amplificateurs linéaires intégrés "A.L.I" (figure 4). Lorsque la batterie est complètement chargée (Vbat = 27 V), les cinq diodes LED sont allumées. Au fur et à mesure que la batterie se décharge, le nombre de diodes allumées diminue jusqu'à l'extinction de toutes les diodes. La batterie est considérée déchargée lorsque Vbat = 19,5 V. Les A.L.I utilisés sont supposés parfaits.

[Figure 4 : chaîne de résistances R, R, R, R, Rb sous Vs (courant I), tensions V1 à V5 sur les entrées + des A.L.I. A1 à A5 ; pont Rh (haut), Re (bas) sous Vbat donnant V− aux entrées − ; sorties Vs1 à Vs5 → Rp → LED H1 à H5 reliées à Vcc = 5V.]

### 6. Choix de la vitesse limite

La vitesse maximale de déplacement du fauteuil est de 6Km/h. L'utilisateur a la possibilité de choisir une parmi huit vitesses limites à ne pas dépasser :
- la mise sous tension par action sur le bouton "M/A" (figure 3), allume la diode LED (D1) et fixe la vitesse limite à 0,75 Km/h soit 1/8 de la vitesse maximale ;
- chaque impulsion sur le bouton "S1" augmente la vitesse limite de 0,75 Km/h et allume une diode LED tout en conservant l'allumage des diodes précédentes ;
- chaque impulsion sur le bouton "S2" diminue la vitesse limite de 0,75 Km/h et éteint uniquement une seule diode LED ;
- en conclusion, la vitesse limite est égale au nombre de diodes allumées multiplié par 0,75Km/h.

Les impulsions générées par les deux boutons "S1" et "S2" sont appliquées aux entrées d'horloge d'un compteur 74HC193 dont on donne, ci-dessous, son chronogramme et son schéma de brochage.

[Figure 5 : chronogramme 74HC193 : CLEAR, LOAD barré, DATA A B C D, CPUP, CPDOWN, QA à QD, CARRY, BORROW ; séquence 0 (clear), 13 (preset), comptage 14, 15, 0, 1, 2, décomptage 1, 0, 15, 14, 13. Figure 6 : brochage CTRDIV16 : CLEAR 14, CPUP 5, CPDOWN 4, LOAD barré 11, A 15, B 1, C 10, D 9, QA 3, QB 2, QC 6, QD 7, sorties 12 (1CT=15) et 13 (2CT=0). [sic : la figure 6 porte « 74LS193 », le schéma du dossier réponses « 74193 »]]

### 7. Description de la partie opérative (voir dessin d'ensemble page 7/7)

En mode de fonctionnement normal, la transmission de la puissance motrice à chacune des deux roues est assurée par un réducteur à deux étages à dentures droites (8,24) et (25,27).

Au repos, pour des raisons de sécurité, le fauteuil est automatiquement arrêté par deux freins à manque de courant.

En mode de fonctionnement manuel, l'accompagnateur pousse librement le fauteuil suite au débrayage des roues arrière. Ceci est assuré par l'action sur le levier de commande (45) relatif à chaque roue. Ce levier agit sur le piston (39), permettant le rapprochement des quatre billes (29) d'où le débrayage de l'arbre de sortie (30).

### 8. Nomenclature — MOTO-REDUCTEUR (échelle 1 : 1)

| Rep | Nbre | Désignation | Observations |
|---|---|---|---|
| 1 | 1 | Moteur électrique | |
| 2 | 1 | Arbre moteur | |
| 3 | 1 | Flasque moteur | |
| 4 | 2 | Roulement à une rangée de billes | Type BC |
| 5 | 2 | Anneau élastique pour arbre | |
| 6 | 1 | Carter | |
| 7 | 1 | Clavette parallèle forme A | |
| 8 | 1 | Pignon arbré | Z = 13, m = 1,25 |
| 9 | 1 | Anneau élastique pour alésage | |
| 10 | 1 | Corps du réducteur | |
| 11 | 1 | Roulement à deux rangées de billes | Type BE |
| 12 | 1 | Disque frein | |
| 13 | 2 | Garniture | |
| 14 | 1 | Plateau mobile | |
| 15 | 4 | Pied de positionnement | |
| 16 | 1 | Couvercle | |
| 17 | 3 | Ecrou hexagonal | Hm M4 |
| 18 | 3 | Axe de guidage | |
| 19 | 3 | Rondelle plate | |
| 20 | 1 | Anneau élastique pour arbre | |
| 21 | 1 | Bobine | |
| 22 | 3 | Ressort | |
| 23 | 1 | Corps porte bobine | |
| 24 | 1 | Roue dentée | Z = 80, m = 1,25 |
| 25 | 1 | Pignon arbré intermédiaire | Z = 12, m = 2 |
| 26 | 2 | Roulement à une rangée de billes | Type BC |
| 27 | 1 | Roue dentée | Z = 52, m = 2 |
| 28 | 1 | Roulement à une rangée de billes | Type BC |
| 29 | 4 | Bille | 4 billes à 90° |
| 30 | 1 | Arbre de sortie | |
| 31 | 1 | Rondelle | |
| 32 | 1 | Ressort | |
| 33 | 1 | Joint à deux lèvres | |
| 34 | 7 | Vis à tête cylindrique à six pans creux | CHC M4-15 |
| 35 | 7 | Vis à tête cylindrique à six pans creux | CHC M4-15 |
| 36 | 2 | Anneau élastique pour arbre | |
| 37 | 1 | Anneau élastique pour arbre | |
| 38 | 1 | Anneau élastique pour alésage | |
| 39 | 1 | Piston | |
| 40 | 1 | Joint à deux lèvres | |
| 41 | 1 | Roulement à une rangée de billes | Type BC |
| 42 | 1 | Anneau élastique pour arbre | |
| 43 | 2 | Anneau élastique pour arbre | |
| 44 | 1 | Clavette parallèle forme A | |
| 45 | 1 | Levier de commande | |
| 46 | 1 | Axe | |

### 9. Gestion de déplacement du fauteuil

**9.1. Fonctionnement du JOYSTICK (figure 7).** Le déplacement du fauteuil est assuré par la manœuvre de la manette du Joystick. Celle-ci agit sur deux potentiomètres, supposés parfaitement linéaires, permettant de varier les vitesses de rotation, dans les deux sens, des deux moteurs liés aux deux roues arrière du fauteuil. Les inclinaisons de la manette du joystick selon les deux axes "x" et/ou "y" (figure 8) donnent deux tensions analogiques Vx et Vy appliquées respectivement aux entrées RA0 et RA1 du microcontrôleur (figure 3).

[Figures 7 et 8 : manette et potentiomètres ; directions Avant, Arrière, Sens1 (avant-droite), Sens2 (arrière-droite), Sens3 (avant-gauche), Sens4 (arrière-gauche) ; Rx et Ry de 0V à 5V, repos au centre.]

| Tension Vx | Tension Vy | Etat fauteuil | MG | MD | nMG | nMD |
|---|---|---|---|---|---|---|
| 2V<Vx<3V | 2V<Vy<3V | Repos | arrêt | arrêt | 0 | 0 |
| 2V<Vx<3V | Vy< 2V | Déplacement arrière | arrière | arrière | αy | αy |
| 2V<Vx<3V | Vy>3V | Déplacement avant | avant | avant | αy | αy |
| Vx>3 | Vy>2,5V | Virage sens (1) | avant | arrêt | αx | 0 |
| Vx>3 | Vy< 2,5V | Virage sens (2) | arrière | arrêt | αx | 0 |
| Vx<2 | Vy> 2,5V | Virage sens (3) | arrêt | avant | 0 | αx |
| Vx<2 | Vy<2,5V | Virage sens (4) | arrêt | arrière | 0 | αx |

(MG : moteur gauche ; MD : moteur droite ; colonnes MG/MD = sens de rotation ; nMG/nMD = vitesse proportionnelle à α.)

**9.2. Carte d'interfaçage MD03.** La carte MD03 est un variateur de vitesse 50V-20A. Plusieurs modes de commande de cette carte sont possibles. La commande des deux moteurs du fauteuil conduit à choisir le mode analogique 0-5V. Le sens de rotation de chaque moteur dépend du niveau logique de l'entrée SCL de chaque carte. La vitesse de rotation de chaque moteur dépend de la tension moyenne UM qui varie en fonction de la largeur des impulsions appliquées à l'entrée SDA de chaque carte.

[Figure 9 : câblage d'une carte MD03 (RB0 → SCL, RC2 → SDA, 5V, Vbat, MG sous UM) ; chronogrammes : SCL = 0 → sens avant (UM = impulsions 0/+Vbat), repos (SDA nul), SCL = 1 → sens arrière (UM = impulsions 0/−Vbat).]

### 10. Schéma de simulation de la carte de commande (figure 10)

[Figure 10 : PIC16F877A avec quartz, joystick (Rx → RA0, Ry → RA1), deux MD03 (CI1 : RB0, RC2 ; CI2 : RB1, RC1) → MG, MD ; RC3 ← M/A ; RC4–RC7 ← compteur 74LS193 ; port D → LED D1 à D8 avec R1 à R8 ; « circuit logique à compléter ».]

### 11. Caractéristiques des moteurs

Les deux moteurs MD et MG qui entrainent les roues arrière du fauteuil sont identiques. Ils sont à courant continu à aimant permanant. Extrait du document constructeur LEROY SOMER : Moteur MBT - IP 40 - Classe F - Excitation par aimants permanents · Moteur non ventilé IC 41 · Service S1 - Température ambiante ≤ 40 °C.

| Type | Puissance utile (kW) | Vitesse (min−1) | Couple (N.m) | Rendement (%) | Tension (V) |
|---|---|---|---|---|---|
| MBT 65 M | 0.07 | 2 200 | 0.22 | 70 | 12 |
| MBT 65 L | 0.09 | 2 400 | 0.28 | 73 | 24 |
| MBT 82 S | 0.15 | 2 500 | 0.49 | 76 | 24 |
| MBT 82 M | 0.2 | 2 500 | 0.65 | 81 | 24 |
| MBT 82 L | 0.25 | 3 000 | 0.81 | 83 | 24 |
| MBT 82 IL | 0.3 | 3 000 | 0.98 | 85 | 24 |
| MBT 1141 S | 0.25 | 3 000 | 0.78 | 72 | 12 |
| MBT 1141 M | 0.37 | 3 000 | 1.2 | 84 | 24 |
| MBT 1141 L | 0.55 | 3 000 | 1.76 | 88 | 24 |
| MBT 1141 VL | 0.72 | 3 000 | 2.45 | 84 | 24 |

[sic : dans plusieurs lignes, couple × vitesse angulaire ne redonne pas la puissance utile (ex. MBT 82 M : 0,65 N·m à 2 500 min−1 ≈ 170 W pour 200 W annoncés)]

### Dessin d'ensemble (page 7/7) — FAUTEUIL ROULANT ELECTRIQUE, MOTO-REDUCTEUR, échelle 1:1

[Figure : coupe à trois axes horizontaux parallèles, de haut en bas : axe moteur (2, 8), axe intermédiaire (25), axe de sortie (30). De gauche à droite : couvercle 16, frein, corps 10, carter 6, moteur 1 (à droite) avec flasque 3.
- Axe du haut : arbre moteur 2 (à droite), porté par le roulement 4 dans le flasque 3, entre dans le bout creux du pignon arbré 8 (clavette 7). Le pignon 8 est porté par le roulement à deux rangées de billes 11 logé dans le corps 10 (anneau 9). Son extrémité gauche, fendue, porte le disque 12 (anneaux 20).
- Frein (à gauche) : de gauche à droite, couvercle 16, corps porte bobine 23 (bobine 21, ressorts 22), plateau mobile 14, garniture 13, disque 12, garniture 13, face d'appui du corps 10. Les axes de guidage 18 traversent le couvercle 16 (écrous 17 et rondelles 19 à l'extérieur, à gauche), le corps 23 et le plateau 14.
- Axe intermédiaire : pignon arbré 25 porté par deux roulements 26 (gauche dans le corps 10, droit dans le carter 6) ; la roue 24 est montée sur 25, à droite de la denture de 25, avec la clavette 44 ; 24 engrène avec 8 (au-dessus) ; la denture de 25 engrène avec 27 (au-dessous).
- Axe du bas : arbre de sortie 30, sortant à gauche (cannelé puis fileté, côté roue du fauteuil), porté par les roulements 28 (dans 10) et 41 (dans 6), joints 33 (à gauche) et 40 (à droite). La roue 27 est montée sur 30 par l'intermédiaire des billes 29 logées dans des perçages radiaux de 30. Dans 30 : ressort 32 (à gauche) et piston 39 (à droite) à portées de diamètres différents ; dans la position dessinée les billes sont sur le grand diamètre du piston (engagées dans 27, position embrayée). Le levier 45, articulé sur l'axe 46, pousse le bout droit du piston.
- Assemblages : pieds 15 entre 16 et 10, et entre 10 et 6 ; vis 34 (à gauche) et 35 (à droite).
Vues annexes : perspective du réducteur ouvert, éclaté et écorché du mécanisme de débrayage (30, billes 29a à 29d, 27, ressort 32, piston 39). NB imprimé : « Le dispositif de verrouillage du levier (45) pour les deux positions "Embrayée" et "Débrayée" n'est pas représenté, de même pour celui du graissage. »]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle

**1.1** Le système est en position embrayée, compléter la chaine cinématique ci-dessous par les repères des pièces principales qui assurent la transmission du mouvement de rotation de l'arbre moteur (2) à la roue du fauteuil. [faisable]

Arbre Moteur (2) → … → … → 25 → … → … → Roue du fauteuil.

**1.2** Compléter à main levée, sur la figure ci-contre, la forme intérieure du disque frein (12) au niveau de sa liaison avec l'arbre (8). [dessin indispensable]

[Figure : disque vu de face (grand cercle, cercle intérieur en pointillé), « Forme à compléter ».]

**1.3** Qu'appelle-t-on cette forme ? …… [dessin indispensable]

**1.4 Etude de l'embrayage.** Le dispositif d'embrayage (figure 1) est représenté schématiquement en position embrayé au-dessous de l'axe xx'. Compléter sa représentation au-dessus de l'axe xx' en position débrayé par la mise en place du demi-piston (39), du ressort (32) et des billes. [dessin indispensable]

[Figure 1 : demi-coupe. Arbre 30 creux (pointillé), roue 27 autour, avec un perçage radial de 30 en face de 27. Sous xx' (embrayé) : ressort 32 (à gauche), demi-piston 39 (à droite) dont le grand diamètre est sous la bille ; la bille dépasse dans la roue 27. Au-dessus de xx' : vide, à compléter (débrayé).]

**1.5 Etude des assemblages.** Compléter le tableau suivant par la forme et/ou l'élément, avec son repère, réalisant chaque assemblage. [dessin indispensable]

| | Mise en Position (MIP) | Maintien en Position (MAP) |
|---|---|---|
| Assemblage du couvercle (16) avec le corps du réducteur (10). | …… | …… |
| Assemblage du corps porte bobine (23) avec le couvercle (16). | …… | …… |

### 2. Etude cinématique

#### 2.1 Schéma cinématique

En se référant au dessin d'ensemble :

**a.** Compléter le schéma cinématique ci-contre du motoréducteur en position "embrayé". [dessin indispensable]

**b.** En position "débrayé", quelle sera la liaison L3. …… [faisable]

[Figure : bâti (6+10+15) en rectangle, « Moteur » en haut à droite. Axe du haut (2+8) : frein à son extrémité gauche, pignon engrenant avec la roue 24 située au-dessous. Axe intermédiaire : à droite la liaison L1 (cercle vide) entre cet arbre et le bâti ; à gauche de L1 la liaison L2 (cercle vide) entre l'arbre et la roue 24 ; à l'extrémité gauche de l'arbre, un pignon engrenant avec la roue 27 située au-dessous. Axe du bas : arbre 30 avec la roue du fauteuil à gauche (hors du bâti) ; liaison L4 (cercle vide) entre 30 et le bâti ; à sa droite liaison L3 (cercle vide) entre 30 et la roue 27. [sic : la flèche repérée « 2 » désigne l'arbre intermédiaire (pièce 25 de la nomenclature)]]

#### 2.2 Choix du moteur

La vitesse maximale du fauteuil imposée par le cahier des charges fonctionnel **Vmax = 6km/h**. La puissance nécessaire transmise à la roue pour avancer le fauteuil à la vitesse maximale est **PRoue = 140 W**. Le diamètre de la roue arrière **dR = 350mm**.

[Figure 2 : fauteuil vu de côté, vitesse V vers l'avant, roue arrière Ø dR.]

**a.** Déterminer la vitesse angulaire ωR de la roue arrière. ωR = …… [faisable]

**b.** Déterminer la vitesse de rotation NR de la roue arrière. NR = …… [faisable]

**c.** Déterminer le rapport global rg du réducteur. rg = …… [faisable]

**d.** Déduire dans ce cas la vitesse de rotation maximale Nm du moteur. Nm = …… [faisable]

**e.** Sachant que le rendement du réducteur η = 0,72, quelle puissance minimale Pmin que le moteur produit pour l'avancement du fauteuil. Pmin = …… [faisable]

**f.** En se référant au tableau à la page 6/7 du dossier technique, choisir le type du moteur qui convient le mieux. [faisable]

### 3. Etude du frein

Le système est équipé d'un frein à manque de courant (voir dessin d'ensemble).

**3.1** Mettre une croix dans la case qui convient afin que le graphe ci-dessous décrive la position "freiné" du système. [faisable]

[Graphe : Position "freiné" → Bobine(21) → Alimentée ☐ / Non alimentée ☐ ; → Ressort(22) → Comprimé ☐ / Moins comprimé ☐.]

**3.2** La figure ci-contre schématise la position "non freiné" du système.

**a.** Compléter les liaisons qui manquent par leurs symboles normalisés. [dessin indispensable]

**b.** Quelle sera la liaison (8/10) en position "freiné" ? …… [faisable]

[Figure : arbre 8 horizontal portant deux liaisons à compléter (cercles) : celle de gauche entre 8 et l'ensemble (12+13), disque vertical dont les deux extrémités (au-dessus et au-dessous) sont entre deux surfaces ; celle de droite entre 8 et 10. Le corps 10 forme la surface fixe à droite du disque, le plateau 14 la surface à gauche.]

**3.3** On donne l'expression du couple de freinage Cf = 2/3 · N · f · n · (R³ − r³)/(R² − r²) et la valeur de l'effort presseur d'un ressort (22) F22 = 15 N. Les dimensions sont à relever sur le dessin d'ensemble à la page 7/7 du dossier technique.

**a.** Pour un couple de freinage Cf = 0.8 Nm, calculer le coefficient de frottement f. f = …… [dessin indispensable]

[Valeurs NON imprimées, MESURÉES par le transcripteur sur la garniture 13 (PDF au format A3, échelle 1:1, précision de l'ordre du millimètre) : diamètre extérieur ≈ 57 mm, diamètre intérieur ≈ 32 à 33 mm.]

**b.** Choisir le type d'acier qui convient pour les pièces (10) et (14) afin de produire ce couple de freinage en cochant la case correspondante. [faisable : à condition de fournir la valeur de f issue de 3.3.a]

| Acier | Coefficient "f" Acier/garniture | Choix |
|---|---|---|
| GE335 | 0.4 | ☐ |
| GC25 | 0.35 | ☐ |
| 38Cr2 | 0.3 | ☐ |

### 4. Cotation fonctionnelle

En se référant au dessin d'ensemble et au dessin partiel ci-contre.

**4.1** Tracer la chaine de cotes minimale relative à la condition A. [dessin indispensable]

**4.2** Ecrire les équations de Amaxi et Amini. Amaxi = …… ; Amini = …… [dessin indispensable]

[Figure : dessin partiel du frein (10, 12, 13, 14, 15, 16, 17, 18, 19, 23). Condition A horizontale, au-dessous et à gauche : flèche vers la droite entre la ligne d'attache issue du bout gauche de l'axe de guidage 18 (qui dépasse de l'écrou) et celle issue de la face extérieure (gauche) de l'écrou 17 (position MESURÉE sur le tracé).]

### 5. Dessin de définition de l'arbre (30)

En se référant au dessin d'ensemble.

**5.1** Compléter à l'échelle 3:2 le dessin de définition de l'arbre (30) en demi-coupe locale. [dessin indispensable]

**5.2** Représenter la section sortie E-E. [dessin indispensable]

**5.3** Mettre en place les tolérances géométriques et dimensionnelles demandées. [dessin indispensable]

[Figure : arbre 30 (bout fileté et cannelé à gauche), plan de coupe E-E au droit des perçages des billes ; référence A sur la portée Ø28…… (ajustement à compléter) ; deux cadres de tolérance géométrique renvoyant à A, symbole à compléter, l'un sur la portée Ø24……, l'autre sur l'épaulement central.]

## Partie B — Génie électrique

### 1. Contrôle du niveau de charge de la batterie

Voir figure 4. On donne : Rh = 12KΩ ; Re = 3KΩ ; Rb = 16 KΩ ; R = 1KΩ ; Vs = 5V.

**1.1** Exprimer la tension V− aux entrées inverseuses des A.L.I en fonction de Vbat, Rh et Re.

**1.2** Calculer la valeur de V− : a. Vbat = 27V ; b. Vbat = 19,5 V.

**1.3** Démontrer que l'expression du courant est : I = Vs / (4R + Rb). Calculer sa valeur.

**1.4** Exprimer V5 en fonction de Rb et I. Calculer sa valeur.

**1.5** Les A.L.I (A1, A2, …, A5) sont supposés parfaits, polarisés entre 0 et 5V, en comparateurs. a. Compléter le tableau des valeurs de Vs1 (V− > V1 ; V− < V1). b. Avec V1 = 5V ; V2 = 4.75V ; V3 = 4.5V ; V4 = 4.25V ; V5 = 4V, compléter :

| Vbat(V) | V−(V) | Vs1 | Vs2 | Vs3 | Vs4 | Vs5 | H1 | H2 | H3 | H4 | H5 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 27 | 5,4 | 0 | 0 | 0 | 0 | 0 | | | | | |
| 24 | 4,8 | | | | | | 0 | 1 | 1 | 1 | 1 |
| 19,5 | | 5 | 5 | 5 | 5 | 5 | 0 | 0 | 0 | 0 | 0 |

### 2. Etude du moteur à courant continu MG

Voir page 5/7. Pertes joule dans l'induit supposées nulles (Ra = 0).

**2.1** Montrer que n = K.UM, K constante. **2.2** Calculer K en tr.s⁻¹.V⁻¹ lorsque UM = Vbat = 24V et n = 2460 tr/min.

[Figure : oscillogramme UM(t) (SCL = 0) : créneaux 0 / Vbat = 24V de période T, état haut de durée αT ; graduations T/2, T, 3T/2, 2T, 5T/2, 3T, 7T/2.]

**2.3** Exprimer UM en fonction de α et Vbat. **2.4** Déduire n en fonction de K, α et Vbat. **2.5** Déduire α de l'oscillogramme et calculer UM.

**2.6** α = |(Vx/2,5 − 1)| × (N)10/8 ; Vbat = 24V. Compléter :

| Vx (V) | 1,5 | 2,5 | 5 |
|---|---|---|---|
| N | 2 | 6 | 8 |
| α | | | |
| n (tr/min) | | | |

**2.7** Le moteur utilisé est du type MBT 82M (série MBT-IP40). Déterminer le courant nominal In.

### 3. Etude du compteur

Voir page 3/7.

**3.1** Une fois la sortie du compteur à (8)10 = (1000)2, les actions sur "S1" n'ont aucun effet. Déterminer l'équation de CPUP en fonction de S1 et QD et compléter le logigramme.

**3.2** Pour que les actions sur "S2" n'auront aucun effet lorsque le compteur est à (1)10 = (0001)2 : CPDOWN = S2.(QD + QC + QB + NON QA). Compléter le logigramme. [Figure : S1, S2, deux portes ET, porte OU à 4 entrées, inverseurs, 74193, bouton M/A avec R3, sorties RC4 à RC7 formant N.]

**3.3** Compléter les liaisons de l'entrée LOAD barré et des entrées A, B, C, D.

**3.4** Vitesse limite Vlim (Km/h) lorsque seules D1, D2, D3, D4 et D5 sont allumées.

### 4. Programmation du microcontrôleur

Voir pages 5/7 et 6/7. Quatre procédures et une boucle infinie.

**4.1** Compléter la procédure "Initialisation" (registres TRIS ; broches non connectées considérées comme des entrées). **4.2** Compléter "procedure avant_arriere" par la configuration du port B. **4.3** Compléter "procedure droite_gauche" par les signes (<, >, =).

```
Program fauteuil;
Var  Vx, Vy : real;
Alphax,alphay:real;
N,i,x : byte;
  Marche: sbit at RC3_bit;

Procedure calcul();
  Begin
N:= portc.4 +2*portc.5 +4*portc.6+8*portc.7;
X:= 1;
 For i:=1 to Qn do x:= 2*x;
Portd:=x-1;
Vx:=Adc_read(0)*5/1023;
Vy:=Adc_read(1)*5/1023;
Alphax:= abs(((Vx/2.5)-1)*255);
Alphay:=abs(((Vy/2.5)-1)*255);
End;
Procedure avant_arriere();
Begin
   If ((Vx<3) and (Vx> 2)) then
Begin
   If  ((Vy<3) and (Vy> 2)) then
Begin
     PWM1_Set_Duty(0);
     PWM2_Set_Duty(0)
End
Else if (Vy<2) then
Begin
Portb:=………..;
       PWM1_Set_Duty(alphay);
       PWM2_Set_Duty(alphay)
End
Else
   Begin
Portb:=………..;
    PWM1_Set_Duty(alphay);
    PWM2_Set_Duty(alphay)
   End;
  End;
 End;

Procedure droite_gauche();
Begin
  If (Vx…..3)  then  // Virage sens1 ou sens2
Begin
PWM1_Set_Duty(alphax);
PWM2_Set_Duty(0);
If (Vy…..2.5) then portb:= $03 else portb:= $00;
End;
If (Vx…..2)  then  // Virage sens3 ou sens4
Begin
PWM1_Set_Duty(0);
PWM2_Set_Duty(alphax);
If (Vy…..2.5) then portb:=$00 else portb:=$03 ;
End;
End;
Procedure initialisation;
 Begin
   PWM1_Init(10000); PWM2_Init(10000);
   PWM1_Start();     PWM2_Start();
TRISA:=$………..;
   TRISB:=$………..;
   TRISC:=$………..;
TRISD:=$………..;
PortD:=$00;
   PWM1_Set_Duty(0);
   PWM2_Set_Duty(0);
End;
Begin            // Programme principal
Initialisation;
While true do
Begin
If (marche = true) then
Begin
Calcul;
avant_arriere;
Droite_gauche;
End
   Else initialisation;
   End;
End.
```
