---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2012
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2012-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2012-principale.pdf"
consulte_le: 2026-12-23
sha256: 0e6d6e3f0a67a4315a6b9da26f82b34cc50a8a8d4064b9f63ad5be1ab706d296
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · SESSION PRINCIPALE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2012 · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/5 à 5/5 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **PANNEAU SOLAIRE MOBILE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### A- Mise en situation

Les énergies fossiles (charbon, gaz, pétrole) seront épuisées d'ici quelques dizaines d'années et deviennent de plus en plus chères, tandis que l'énergie solaire a l'avantage d'être inépuisable. Les panneaux solaires (figure 1) permettent d'exploiter cette source d'énergie en absorbant les rayons du soleil. Ces panneaux ne sont pas nuisibles à l'environnement.

Pour un meilleur rendement de la conversion de l'énergie lumineuse en énergie électrique, le panneau est muni d'un suiveur lui permettant de s'orienter perpendiculairement aux rayons solaires comme le montre la figure 2.

[Figure 1 : photo d'un champ de panneaux. Figure 2 : orientation du panneau Matin, Midi, Soir. Figure 3 : panneau avec mécanisme de pivotement, vérin d'élévation et moteur M1, capteur de pivotement (au-dessus), capteur d'élévation (côté), normale au panneau ; « Augmenter le pivotement (Pivotement OUEST) / Diminuer le pivotement (Pivotement EST) » ; « Augmenter l'angle d'élévation / Diminuer l'angle d'élévation ».]

### B- Principe de fonctionnement

Pour que le panneau solaire suive régulièrement le soleil dans son mouvement, il est muni de deux mouvements de rotation comme le montre la figure 3 :
- L'augmentation ou la diminution de l'angle d'élévation est assurée par un vérin électrique entraîné par le moteur M1 ; la position relative est détectée par un capteur fixé sur le coté latéral du panneau.
- L'augmentation ou la diminution du pivotement est assurée par un mécanisme de pivotement ; la position relative est détectée par un capteur fixé au dessus du panneau.

### C- Capteur solaire

**C-1 Constitution.** Le capteur solaire a la forme d'un tétraèdre (pyramide à base triangulaire) capable de détecter la présence et la position relative d'une source lumineuse. Chaque capteur est constitué principalement de 3 cellules sensibles à l'éclairage solaire (figure 4).

**C-2 Principe physique.** Pendant la phase de suivi du soleil, les cellules n°1 et n°2 sont régulièrement exposées aux rayons du soleil, mais de manière différente. La cellule n°3 orientée vers l'arrière du panneau reste dans l'ombre sans être directement exposée aux rayons solaires.

**C-3 Comportement expérimental.** Les tensions de référence (VC1, VC2 et VC3) délivrées respectivement par les trois cellules 1, 2 et 3 ainsi que la tension (VA) aux bornes d'un résistor de résistance (RA) sont traitées par une carte électronique à base d'A.L.I et d'un microcontrôleur afin de commander les mouvements du panneau solaire comme le montre le schéma suivant (figure 5).

[Figure 5 : RA entre les cellules (VC1 d'un côté, VC2 + VC3 en série de l'autre) ; A.L.I.1 monté en soustracteur avec R1 = 10 kΩ (entrée −, tension V2), R2 = 200 kΩ (contre-réaction), R3 = 10 kΩ (entrée +, tension V1), R4 = 200 kΩ (vers la masse), sortie Vs ; A.L.I.2 : R5 = 10 kΩ, Vs sur l'entrée +, 0,5 V sur l'entrée −, sortie Vs1 vers RB0 ; A.L.I.3 : R6 = 10 kΩ, Vs sur l'entrée −, −0,5 V sur l'entrée +, sortie Vs2 vers RB1. Formule écrite : Vs = [R4·(R1+R2) / (R1·(R3+R4))]·V1 − (R2/R1)·V2.]

L'amplificateur A.L.I.1 est polarisé entre ± 15 V. Les amplificateurs A.L.I.2 et A.L.I.3 sont polarisés entre 0 V et 5 V.

### D- Détermination de la position verticale du panneau

Pour détecter la position verticale du panneau, le vérin d'élévation est muni d'un codeur absolu associé à une carte électronique permettant de donner, sous forme décimale, l'image de l'angle que forme le panneau avec l'horizontale. Le schéma structurel de traitement des signaux A et B issus du codeur est le suivant.

[Figure 6 : capteurs A et B (disque codeur) → amplification + mise en forme (Va, Vb) → bascule D U1 (D, Clk, sortie QD) → compteurs U2 et U4 (A, B, C, D ; Q0 à Q3 ; CE, CP, PL, Bin/Déc̄, UP/DN̄, TC) → U3 et U5 → deux afficheurs 7 segments.]

**Référence de quelques circuits intégrés famille C MOS**

| Réf | Fonction |
|---|---|
| CD4011 | 4 portes NAND à 2 entrées |
| CD4013 | Double bascule type D |
| CD4015 | Registre à décalage 2x4 bits |
| CD4016 | 4 interrupteurs analogiques |
| CD4023 | Triple porte NAND à 3 entrées |
| CD4024 | Compteur binaire 7 bits |
| CD4025 | Triple porte NOR à 3 entrées |
| CD4029 | Compteur/décompteur binaire/décimal |
| CD4510 | Compteur décompteur BCD |
| CD4511 | Décodeur driver BCD/7 segments |
| CD40175 | Quadruple bascule type D |
| CD4030 | 4 portes OR-EXCL à 2 entrées |
| CD4042 | Quadruple bascule type D |
| CD40193 | Compteur décompteur binaire prog. |

### E- Commande de pivotement du panneau

[sic : le texte sous ce titre porte sur l'élévation.]

Pendant le jour, si le ciel est clair, le panneau suit régulièrement le chemin du soleil du bas vers le haut (sens+) ou inversement (sens-) selon les informations issues du capteur d'élévation.
Le matin et au coucher du soleil, la normale au panneau fait un angle de 0° par rapport à l'horizontale (horizon). Dans ce cas, la tige du vérin est totalement sortie et un capteur de fin de course est actionné.
Pour des raisons de sécurité (vent violent, pluie,…) ou pendant la nuit, la normale au panneau doit faire un angle de 75° par rapport à l'horizontale (figure 7), alors la tige du vérin est totalement rentrée. Dans cette position, le panneau est protégé des effets du vent tout en permettant l'écoulement de l'eau de pluie.

[Figure 7 : quart de cercle gradué de l'élévation, 0° (horizon) à 90°, position de sécurité à 75°.]

### F- Choix technologique

| Elément | Evénement | E/S pic | Valeur |
|---|---|---|---|
| Capteur d'élévation | capteur d'élévation au-dessus du soleil | RB0 | 1 |
| | capteur d'élévation en face du soleil | RB0 | 0 |
| | capteur d'élévation au-dessous du soleil | RB1 | 1 |
| | capteur d'élévation en face du soleil | RB1 | 0 |
| Anémomètre | Vent très violent | RB2 | 1 |
| | Pas de vent | RB2 | 0 |
| Capteur d'obscurité | Nuit ou ciel nuageux | RB3 | 1 |
| | Jour ou Ciel clair | RB3 | 0 |
| Capteur de fin de course de la tige | fin de course de la position haute actionné / non actionné | RB4 | 1 / 0 |
| | fin de course de la position basse actionné / non actionné | RB5 | 1 / 0 |
| Moteur du vérin | Rotation du moteur pour augmenter l'élévation / Moteur à l'arrêt | RA0 | 1 / 0 |
| | Rotation du moteur pour diminuer l'élévation / Moteur à l'arrêt | RA1 | 1 / 0 |

### G- Description de la partie opérative

Le dessin d'ensemble page (5/5) représente la motorisation du panneau solaire suivant l'axe de pivotement.
Le moteur électrique (25), à deux sens de rotation, commande un réducteur à engrenages formé par les roues dentées (01-03-04-05).
Le montage de la vis sans fin (11) dans le support (10) permet un engrènement sans jeu avec la roue (12) encastrée sur l'axe de pivotement du panneau.

[Figure : vue 3D écorchée : roue 12 sur l'axe de pivotement, vis sans fin 11 dans le support 10, poussé par les ressorts, roue 5 en bout de vis, carter 9, corps 17.]

La détection des positions de fin de course (Est-Ouest) est assurée par les deux cames (23) qui actionnent les microcontacts (21), la rotation de ces cames est réalisée par l'ensemble des roues dentées (15-18-22-24).

### H- Eléments standards

**Anneaux élastiques pour arbres** [Figure : d, e (h11), c, f min, g]

| d | e | c | f | g |
|---|---|---|---|---|
| 15 | 1 | 23,2 | 1,1 | 14,3 |
| 20 | 1,2 | 29 | 1,3 | 19 |
| 25 | 1,2 | 34,8 | 1,3 | 23,9 |

**Anneaux élastiques pour alésages** [Figure : D, E (h11), C, F min, G]

| D | E | C | F | G |
|---|---|---|---|---|
| 42 | 1,75 | 29,6 | 1,85 | 44,5 |
| 47 | 1,75 | 33,2 | 1,85 | 49,5 |
| 62 | 2 | 46,4 | 2,15 | 65 |

**Vis à tête fraisée plate fendue** [Figure : angle 90°, d, c, n, l]

| d | c | n |
|---|---|---|
| M3 | 6,3 | 0,8 |
| M4 | 9,4 | 1 |
| M5 | 10,4 | 1,2 |
| M6 | 12,6 | 1,6 |

### Nomenclature — Mécanisme de pivotement, panneau solaire mobile (page 5/5)

La nomenclature ne donne ni matière ni observations.

| Rep | Nb | Désignation |
|---|---|---|
| 01 | 01 | Pignon moteur (z=22) |
| 02 | 08 | Roulements à aiguilles |
| 03 | 01 | Roue dentée double |
| 04 | 01 | Roue dentée double (z=80; z'=20) |
| 05 | 01 | Roue dentée (z=110) |
| 06 | 01 | Boitier |
| 07 | 02 | Coussinet à collerette |
| 08 | 03 | Vis à tête fraisée fendue M5 |
| 09 | 01 | Carter |
| 10 | 01 | Support de vis snas fin [sic] |
| 11 | 01 | Vis sans fin (z=1filet) |
| 12 | 01 | Roue dentée (z=60) |
| 13 | 02 | Ressort |
| 14 | 02 | Vis de reglage |
| 15 | 01 | Pignon (z=12) |
| 16 | 01 | Axe de guidage |
| 17 | 01 | Corps |
| 18 | 01 | Roue dentée double (z=54; z'=12) |
| 19 | 01 | Disque roue codeuse |
| 20 | 01 | Capteur |
| 21 | 02 | Microcontact |
| 22 | 01 | Roue dentée double (z=54; z'=18) |
| 23 | 02 | Came |
| 24 | 01 | Roue dentée (z=40) |
| 25 | 01 | Moteur |
| 26 | 01 | Arbre moteur |
| 27 | 01 | Plaque support |
| 28 | 01 | Couvercle |
| 29 | 01 | Axe |
| 30 | (vide) [sic] | Anneau élastique |
| 31 | 01 | Support |

[Figure — Dessin d'ensemble, échelle 1:2, format A3 : coupe A-A, vue B-B partielle, vue 3D des pièces 09 et 10. Moteur 25 portant le pignon 01 ; train 01 → 03 → 04 → 05, les roues doubles tournant sur roulements à aiguilles entre des plaques support ; 05 clavetée en bout de la vis sans fin 11 (écrou) ; 11 guidée par les coussinets à collerette 07 dans le support 10 (boîtier 06, vis 08), lui-même dans le carter 09 ; deux ressorts 13 réglés par les vis 14 poussent le support 10 vers la roue 12 (cannelée sur l'axe de pivotement) ; à l'autre bout de 11, pignon 15 → roues doubles 18 et 22 → roue 24 portant les cames 23, microcontacts 21.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle

En se référant au dossier technique du système :

**1-1** Compléter le diagramme F.A.S.T descriptif et partiel ci-dessous relatif à la fonction principale : **récupérer l'énergie solaire**, en inscrivant les noms des processeurs :

| Repère | Fonction | Processeurs |
|---|---|---|
| FP | Récupérer l'énergie solaire | |
| FT1 | Convertir l'énergie lumineuse en énergie électrique | ………… |
| FT2 | Suivre la trajectoire du soleil | (se décompose en FT21 et FT22) |
| FT21 | Suivre la position Haut/bas | (FT211, FT212) |
| FT211 | Détecter l'élévation | ………… |
| FT212 | Varier l'élévation | ………… |
| FT22 | Suivre la position Est/Ouest | (FT221, FT222) |
| FT221 | Détecter la position Est/Ouest | ………… |
| FT222 | Pivoter le panneau solaire | ………… |

- processeur de FT1 [faisable]
- processeur de FT211 [faisable]
- processeur de FT212 [faisable]
- processeur de FT221 [faisable]
- processeur de FT222 [faisable]

**1-2** Compléter le schéma cinématique du mécanisme. [faisable]

[Figure : schéma cinématique. Panneau solaire lié à l'axe de la roue Z12 ; angle α = 216° indiqué autour de cet axe. Bâti relié à l'axe de Z12. Moteur (bâti) → pignon Z01 engrène avec Z03' ; Z03 (même axe, pivot déjà tracé) engrène avec Z04 ; Z04' (même axe, pivot déjà tracé) engrène avec Z05 ; Z05 solidaire de l'arbre de la vis Z11, qui engrène avec Z12 ; pignon Z15 à l'autre bout de la vis ; Z15 engrène avec Z18 ; Z18' (même axe, pivot déjà tracé) engrène avec Z22 ; Z22' (même axe) engrène avec Z24 ; Z24 sur l'axe (pivot déjà tracé) des cames 23 ; microcontacts 21, superposés (même position angulaire, voir la vue 3D page 4/5) ; angle β entre les bossages des deux cames, coté par le grand arc. Trois liaisons à compléter (ellipses pointillées) : entre l'arbre Z05-vis et le bâti ; entre la vis et Z15 ; sur l'axe de la roue Z22-Z22' (avec le bâti).]

**1-3** Etude technologique

**1-3-1** Compléter par les noms et repères des pièces qui assurent la transmission du mouvement de rotation de l'arbre du moteur (25) au panneau solaire : Moteur 25 → Pignon moteur 1 → ………… → Panneau solaire. [faisable]

**1-3-2** Indiquer le rôle des deux ressorts (13). [faisable] (le dossier dit « engrènement sans jeu »)

**1-3-3** Quel est le rôle des cames (23) ? [faisable]

### 2. Etude cinématique

L'objectif de l'étude est de déterminer la valeur de l'angle préréglé **β** (angle entre les deux cames (23) qui agissent sur les microcontacts (21) pour régler les positions limites est-ouest).

On donne : **Nm = 3000 tr/min** ; z1 = 22 ; z3 = 18 ; z'3 = 60 ; z4 = 80 ; z'4 = 20 ; z5 = 110 ; z11 = 1 ; z12 = 60 ; z15 = 12 ; z18 = 54 ; z'18 = 12 ; z22 = 54 ; z'22 = 18 ; z24 = 40. On demande de :

**2-1** Calculer la vitesse de rotation de la vis sans fin (11) N11. N11 = ………… tr/min [faisable]

**2-2** Calculer la vitesse de rotation de la roue (12) N12. N12 = ………… tr/min [faisable]

**2-3** Déterminer le nombre de tours effectués par la vis sans fin (11) correspondant à un angle de pivotement de la roue (12), α = 216° (α est l'angle maximal de pivotement du panneau solaire). n11 = ………… tours [faisable]

**2-4** Déterminer l'angle de préréglage des positions de fin de course β (en degrés). β = ………… [faisable]

### 3. Cotation fonctionnelle

[Figure (page 3/8) : coupe de la vis sans fin 11 (axe horizontal, demi-vue inférieure de la roue 12 au-dessus). De gauche à droite : écrou en bout ; roue 05 (moyeu long traversant le carter 09) ; carter 09 ; support 10 avec boîtier 06 fixé par vis 08 et coussinet à collerette 07 ; vis 11 ; coussinet à collerette 07' dans 10 ; carter 09 ; pignon 15 arrêté par un anneau (repère c). **Condition A** (repérée « A………. ») : flèche vers la droite entre la face droite de la toile de la roue 05 (surface de gauche, « 05 ») et la face gauche du carter 09 (surface de droite, « 09 »). **Condition B** : flèche vers la droite entre la face droite du pignon 15 (surface de gauche, « 15 ») et la face gauche de l'anneau c (surface de droite). Aucune valeur numérique.]

**3-1** Tracer, sur la page suivante [sic : même page de dessin, 3/8], la chaîne des côtes qui installe la condition B. [dessin indispensable]

**3-2** La condition **A** est-t-elle minimale ou maximale ? Justifier votre réponse. [dessin indispensable]

**3-3** Tracer la chaîne des cotes qui installe la condition **A**. [dessin indispensable]

### 4. Résistance des matériaux

Dans cette étude, on ne tiendra compte que des actions mécaniques induisant la flexion de la vis sans fin (11).
L'effort au niveau de la roue (15), (entraînement des cames) est négligeable.
La vis sans fin (11) est assimilée à une poutre cylindrique à section pleine de diamètre **d = 15 mm** modélisée comme suit :

[Figure : poutre horizontale, points dans l'ordre A, B, C, D, E ; AB = BC = CD = DE = 40 (mm). Appuis (triangles) en B et en D. F_A en A vers le haut ; F_B en B vers le haut ; F_C en C vers le bas ; F_D en D vers le haut ; rien en E. Repère x vers la droite, y vers le haut.]

On donne : ‖F_A‖ = 200 N, ‖F_B‖ = 300 N, ‖F_C‖ = 1200 N et ‖F_D‖ = 700 N ; le diagramme des moments fléchissant le long de la poutre.

[Figure : diagramme Mf (N·m) : 0 en A, monte linéairement à 8 en B, puis à 28 en C (maximum), redescend linéairement à 0 en D, nul de D à E. Échelle de Mf : 1 mm → 1 N·m.]

**4-1** Déduire, du diagramme des moments fléchissant, la section la plus sollicitée. [faisable]

**4-2** Déterminer la valeur de la contrainte normale maximale. σmax = ………… [faisable]

### 5. Modification d'une solution

Le constructeur propose d'améliorer la solution constructive assurant le guidage en rotation de la vis sans fin (11) en remplaçant les deux coussinets à collerettes (7) par deux roulements à billes à contact oblique (type BT) étanches des deux côtés (R1 et R2).

**5-1** Compléter le dessin ci-dessous en réalisant les modifications nécessaires. [dessin indispensable]

**5-2** Inscrire les tolérances relatives aux portées des roulements R1 et R2. [faisable] (arbre tournant ; la feuille porte les cotes à compléter Ø15…… sur l'arbre et Ø42…… dans l'alésage)

[Figure : dessin à compléter, échelle 1:1 : vis 11 et roue 12, carter 09, support 10, roulements R1 (à gauche) et R2 (à droite) déjà placés, ressorts sous le support.]

**Nota** : Consulter, au dossier technique, l'extrait de norme pour le choix des éléments standards.

## Partie B — Génie électrique

### 1. Etude de la carte de commande (voir figure 5 de la page 2/5 du dossier technique)

Les cellules n°1 et n°2 délivrent des tensions proportionnelles selon leurs expositions au soleil.

**1-1** Pour les différentes dispositions ci-dessous du soleil, comparer les tensions délivrées par les deux cellules 1 et 2.

[Figure : trois dispositions du soleil par rapport au capteur : (1) soleil éclairant surtout la cellule n°1 : VC1 ….. VC2 ; (2) soleil éclairant également les deux : VC1 = VC2 (donné) ; (3) soleil éclairant surtout la cellule n°2 : VC1 ….. VC2.]

**1-2** Exprimer VA en fonction de V1 et V2. [Figure : RA entre V2 (= VC1) et V1 (= VC2 et VC3 en série), VA fléchée vers la gauche, masse commune.]

**1-3** En se référant à la figure 5, aux valeurs des résistances R1, R2, R3, R4 et à la formule de Vs donnée, montrer que Vs = A.(V1 − V2) puis déduire la valeur numérique de A.

**1-4** Quelle est la fonction assurée par l'amplificateur A.L.I.1 ?

**1-5** En quel régime fonctionnent les deux amplificateurs A.L.I.2 et A.L.I.3 ?

**1-6** Sachant que Les deux amplificateurs (A.L.I.2 et A.L.I.3) sont polarisés entre 0V et +5V, compléter alors le tableau suivant en indiquant à chaque fois les valeurs des deux tensions Vs1 et Vs2. (Colonnes Vs < −0,5 ; −0,5 < Vs < 0,5 ; Vs > 0,5 ; lignes Vs1, Vs2.)

### 2. Détermination de l'angle d'élévation

Le fonctionnement des circuits intégrés U2 et U4 du schéma structurel donné à la page 3/5 du dossier technique (figure 6) est résumé par le tableau suivant :

| PL | BIN / DÉC̄ | UP / DN̄ | CE | CP | MODE |
|---|---|---|---|---|---|
| 0 | X | X | X | X | Chargement parallèle |
| 1 | X | X | 0 | X | Sans changement |
| 1 | 0 | 0 | 1 | ↑ | décomptage décimal |
| 1 | 0 | 1 | 1 | ↑ | Comptage décimal |
| 1 | 1 | 0 | 1 | ↑ | Décomptage binaire |
| 1 | 1 | 1 | 1 | ↑ | Comptage binaire |

**2-1** Les circuits U2 et U4 fonctionnent-ils en compteur /décompteur binaire ou en compteur/ décompteur décimal ?

**2-2** Justifier votre réponse.

**2-3** Lorsque le panneau bascule vers le haut, le signal Va est en quadrature avant par rapport au signal Vb, par contre durant la phase de basculement vers le bas Va est en quadrature arrière par rapport au signal Vb.

**2-3-1** Tracer pour les deux cas (haut et bas) les chronogrammes de la sortie QD de la bascule D (C.I. U1) puis en déduire le mode de fonctionnement des deux circuits de comptage (compteur ou décompteur). « Le circuit U2 et U4 fonctionnent en mode ………… » (deux cas).

[Figure : deux jeux de chronogrammes Va, Vb (carrés décalés d'un quart de période ; à gauche Va en avance sur Vb, à droite Vb en avance sur Va), ligne QD vierge.]

**2-3-2** En se référant au schéma structurel et au tableau de quelques circuits intégrés à la page 3/5 du dossier technique, compléter le tableau suivant (N° Circuit / Référence / Fonction ; lignes U1 ; U2 et U4 ; U3 et U5).

**2-3-3** Les circuits U2 et U4 sont utilisés uniquement en mode décimal (BCD), par quel autre circuit peut-on les remplacer ?

### 3. Etude du moteur à courant continu M1

**Caractéristiques du moteur** : Les courbes suivantes représentent respectivement les caractéristiques électromagnétique et mécanique du moteur ainsi que la variation du couple résistant Tr.

[Figure : (1) Tem, Tr (N·m) en fonction de I (A), abscisses 0,4 à 2,4, ordonnées 0,16 à 0,22 : Tem = f(I) droite d'environ (0,2 ; 0,157) à (2,15 ; 0,21) ; Tr = f(I) courbe partant d'environ (0,4 ; 0,155), coupant Tem au point environ (1,8 ; 0,20). (2) Tu, Tr (N·m) en fonction de n (tr/min), abscisses 500 à 3000, ordonnées 0,17 à 0,23 : Tu = f(n) quasi verticale près de 3000 ; Tr = f(n) la coupe au point environ (3000 ; 0,19).]

Le moteur utilisé est à aimant permanent dont les caractéristiques sont : **U = 36 V**, **Ra = 0.5 Ω**.

Pour le point de fonctionnement en charge nominale donné par les caractéristiques électromagnétique et mécanique ci-dessus :
- **3-1** Déterminer le courant absorbé par l'induit et calculer la f.c.e.m E'.
- **3-2** Calculer la puissance absorbée par la machine.
- **3-3** Déterminer graphiquement le couple utile Tu (Nm) et la vitesse de rotation n en (tr/min).
- **3-4** Calculer la puissance utile fournie par le moteur.
- **3-5** Déterminer graphiquement le couple Tem puis déduire la valeur du couple des pertes Tp.
- **3-6** Calculer les pertes dites constantes.

### 4. Commande du moteur du vérin

Le schéma à contact de la figure ci-dessous traduit la commande du moteur de vérin :

[Figure : ligne 1 : contact RB4 à ouverture en série avec (RB0 ∥ RB2 ∥ RB3, contacts à fermeture) → bobine RA0. Ligne 2 : RB5 (à ouverture), RB1 (à fermeture), RB2 (à ouverture), RB3 (à ouverture) en série → bobine RA1.]

**4-1** Déduire les équations logiques de RA0 et RA1.

**4-2** Traduire ces deux équations par un programme Mikropascal :

```
program moteur1;
begin
trisa:=$...........;
trisb:=$...........;
porta:=0;
while true do
begin
 if((( ..................) or (..................) or (..................)) and ( portb.4=0)) then
porta.0:=1 else porta.0:=0;
 if ((portb.1=1) and ( .................. ) and ((portb.3=0) and (portb.2=0))) then
..................else..................;
end;
end.
```
