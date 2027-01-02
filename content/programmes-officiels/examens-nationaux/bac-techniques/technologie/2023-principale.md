---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2023
type_session: principale
page: "https://www.orientini.com/AR/Annonces_Orientation_Formation_Emploi/11686/"
reheberge_par: orientini.com (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.orientini.com/view_pdf.php?f=uploads/Epreuve_technologie_SP_bac_Tech_2023.pdf"
consulte_le: 2027-01-02
sha256: 3fea593918ce291e6f25b76ab05185db98b3bb50e17843d02385755b4f85bca1
lecture: vision
entete_ministere: true
corrige: aucun
---

> République tunisienne — Ministère de l'Éducation · Examen du baccalauréat · Session principale 2023 · Section : Sciences Techniques · Épreuve : Technologie · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique (pages 1/7 à 7/7) ; un dossier réponses (pages 1/8 à 8/8), à rendre. Travail demandé : A. Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **PANNEAU PUBLICITAIRE**.

## Dossier technique

### I. Présentation
Le système ci-contre représente un panneau publicitaire installé en ville. Ce système permet d'exposer 5 affiches et de les défiler dans un sens puis dans l'autre.

[Photo : un panneau publicitaire vertical sur pied, en ville, portant une affiche en arabe.]

### II. Constitution du système
Le système (Fig.1) est constitué de (d') :
- deux rouleaux cylindriques : un rouleau haut et un rouleau bas qui assurent l'enroulement et le déroulement des affiches. Ces deux rouleaux sont entrainés respectivement par deux motoréducteurs identiques;
- une dizaine de LED d'éclairage (non représentée) installée à l'intérieur du panneau permettent l'éclairage des affiches. La commande des LED est automatique en fonction de l'intensité de la lumière ambiante (jour ou nuit) détectée par un capteur de lumière ;
- cinq affiches de dimensions 800 x 1200 mm attachées les unes aux autres par un relieur ;
- une bande réfléchissante montée entre deux affiches permettant, par le moyen d'un capteur optique, de détecter la présence d'une affiche exposée.

[Fig.1 : vue 3D en écorché. En haut, le rouleau haut avec le moteur Mt1 et son réducteur à gauche ; en bas, le rouleau bas avec le moteur Mt2 et son réducteur ; entre les deux, l'affiche publicitaire et le relieur des affiches ; bande réfléchissante et capteur optique Ch en haut à droite ; capteur de lumière au sommet ; structure du panneau.]

### III. Fonctionnement du ystème [sic]
L'opérateur positionne le commutateur marche/arrêt S1 sur la position marche, le cycle de défilement des 5 affiches démarre de la façon suivante :
- La 1ère affiche est exposée pendant une durée **T1** = 15 secondes ;
- Une fois T1 est écoulé, le défilement vers le haut se lance pour exposer la 2ème affiche, et ainsi de suite jusqu'à l'exposition de la 5ème affiche ;
- Les affiches défilent ensuite dans le sens contraire (vers le bas) avec une durée d'exposition **T2** =15 secondes: de la 5ème affiche jusqu'à la 1ère, et le cycle recommence comme l'indique le schéma (Fig.2).

Une bande réfléchissante est collée aux extrémités de deux affiches. Lorsqu'une bande passe devant le capteur optique Ch, les deux moteurs s'arrêtent.

[GRAFCET de description (à droite du texte) :
- étape 0 (initiale) — « mise en marche et affiche n°1 exposée » →
- étape 1 « Exposer l'affiche pendant 15s » — « temps d'exposition écoulé » →
- étape 2 « Défiler l'affiche vers le haut » — « nouvelle affiche détectée » →
- étape 3 « Arrêter le défilement et incrémenter le compteur » ; puis divergence en OU : « contenu du compteur <4 » → retour avant l'étape 1 ; « contenu du compteur =4 » →
- étape 4 « Exposer l'affiche pendant 15s » — « temps d'exposition écoulé » →
- étape 5 « Défiler l'affiche vers le bas » — « nouvelle affiche détectée » →
- étape 6 « Arrêter le défilement et decrémenter [sic] le compteur » ; puis divergence en OU : « contenu du compteur >0 » → retour avant l'étape 4 ; « contenu du compteur = 0 » → retour à l'étape 0.]

[Fig.2 : cycle bouclé des affiches et du compteur C :]

| Affiche n°1 | Affiche n°2 | Affiche n°3 | Affiche n°4 | Affiche n°5 | Affiche n°4 | Affiche n°3 | Affiche n°2 |
|---|---|---|---|---|---|---|---|
| C=0 | C=1 | C=2 | C=3 | C=4 | C=3 | C=2 | C=1 |

### IV. Choix technologique

| Action | Actionneur | Préactionneur | Capteur de fin d'action |
|---|---|---|---|
| Défiler l'affiche vers le haut | Moteurs à courant continu **Mt1** et **Mt2** | Transistors : (Fig.3) — **Q1 ;Q4** : Sens1 du moteur Mt1 ; **Q5 ;Q8** : Sens1 du moteur Mt2 | Capteur optique de détection de l'affiche **Ch** |
| Défiler l'affiche vers le bas | (idem) | Transistors : (Fig.3) — **Q2 ;Q3** : Sens2 du moteur Mt1 ; **Q6 ;Q7** : Sens2 du moteur Mt2 | (idem) |

| Élément | Repère / opération | Valeurs |
|---|---|---|
| Temps d'exposition d'une affiche de 15s | T1: temps d'exposition après défilement vers le haut ; T2: temps d'exposition après défilement vers le bas | |
| Commutateur marche/arrêt | S1 | S1=0 : Arrêt ; S1=1 : Marche |
| Incrémenter compteur | C:= C+1 | N=1 si C=4 ; N=0 si C<4 |
| Décrémenter compteur | C:= C-1 | P=1 si C=0 ; P=0 si C>0 |

[Fig.3 : « Schéma de principe de la commande des deux moteurs ». Alimentation 48V entre un rail haut et un rail bas relié à la masse. Deux ponts en H de transistors NPN, chacun avec une commande sur sa base. Pont de Mt1 : Q1 (haut gauche) et Q2 (haut droit) du rail haut aux deux bornes du moteur ; Q3 (bas gauche) et Q4 (bas droit) des bornes du moteur au rail bas ; Mt1 entre le point milieu Q1–Q3 et le point milieu Q2–Q4. Pont de Mt2 identique : Q5 (haut gauche), Q6 (haut droit), Q7 (bas gauche), Q8 (bas droit).]

### V. Gestion du rétroéclairage des affiches
Les LEDs d'éclairage qui assurent le rétroéclairage des affiches ne s'allument qu'une fois l'éclairement ambiant descend au dessous d'un certain niveau (obscurité). Une photo résistance "LDR" est utilisée pour détecter la lumière du jour (Fig.4).

[Fig.4 : Vcc = 12V sur le rail haut ; masse sur le rail bas.
- LDR entre Vcc et un nœud N0 ; R0 entre N0 et la masse ; V0 = tension de N0 par rapport à la masse.
- A.L.I.1 (alimenté +12 V / −12 V) : entrée + reliée à N0 ; entrée − reliée au point commun de R1 (vers la masse) et de R2 (vers la sortie) ; tension différentielle Vd1 entre les entrées ; sortie V1.
- R4 entre Vcc et un nœud N2, R3 entre N2 et la masse ; V2 = tension de N2.
- A.L.I.2 (alimenté +12 V / masse) : entrée + reliée à la sortie V1 ; entrée − reliée à N2 ; tension différentielle Vd2 ; sortie V3.
- R5 entre la sortie V3 et la base du transistor NPN T (émetteur à la masse). Bobine du relais KA entre Vcc et le collecteur de T, diode D en parallèle sur la bobine (cathode vers Vcc).
- Contact KA entre Vcc et les « LEDs d'éclairage (E) », dessinées comme deux lampes en parallèle vers la masse.]

### VI. Description du mécanisme d'entrainement
Le dessin d'ensemble à la page (7/7) du dossier technique représente le mécanisme d'entrainement de l'un des rouleaux des affiches enroulées. Il est constitué essentiellement par :
- un moteur Mt1 équipé d'un frein à manque de courant. Ce frein assure le positionnement correct des affiches ;
- un accouplement assurant la transmission du mouvement de rotation du moteur au réducteur ;
- un réducteur à engrenages (11,12) et (21,23) pour adapter la vitesse de rotation ;
- un limiteur de couple assurant la transmission avec sécurité du mouvement de rotation du réducteur au rouleau.

### VII. Nomenclature (colonnes imprimées : REP, NB, DESIGNATION)

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 1 | Plateau |
| 3 | 2 | Garniture |
| 4 | 1 | Disque frein |
| 5 | 1 | Plateau fixe |
| 6 | 1 | Hélice |
| 7 | 1 | Flasque moteur |
| 8 | 14 | Vis à tête cylindrique à six pans creux |
| 9 | 20 | Rondelle plate |
| 10 | 2 | Pied de positionnement |
| 11 | 1 | Vis sans fin Z11 = 2 filets |
| 12 | 1 | Roue dentée creuse Z12 = 22 dents |
| 13 | 1 | Demi-carter haut |
| 14 | 6 | Vis à tête cylindrique à six pans creux |
| 15 | 2 | Clavette |
| 16 | 1 | Graisseur |
| 17 | 1 | Écrou à encoche |
| 18 | 2 | Roulement à rouleaux coniques |
| 19 | 1 | Arbre intermédiaire |
| 20 | 1 | Cales de réglage |
| 21 | 1 | Pignon conique Z21 = 17 dents |
| 22 | 2 | Rondelle Grower |
| 23 | 1 | Roue conique Z23 = 40 dents |
| 24 | 1 | Plaque |
| 25 | 1 | Anneau élastique pour arbre |
| 26 | 1 | Clavette |
| 27 | 1 | Demi-carter bas |
| 28 | 1 | Arbre de sortie |
| 29 | 2 | Roulement à billes à contact radial |
| 30 | 1 | Bague entretoise |
| 31 | 6 | Vis à tête cylindrique à six pans creux |
| 32 | 1 | Flasque |
| 33 | 1 | Bague entretoise |
| 34 | 1 | Couvercle |
| 35 | 6 | Contre écrou |
| 36 | 6 | Écrou héxagonal [sic] |
| 37 | 6 | Ressort |
| 38 | 1 | Plateau |
| 39 | 6 | Goujon |
| 40 | 1 | Disque |
| 41 | 1 | Vis à tête fraisée à six pans creux |
| 42 | 1 | Plateau |
| 43 | 2 | Clavette parallèle |
| 44 | 1 | Arbre du rouleau |
| 45 | 1 | Rondelle spéciale |
| 46 | 2 | Garniture |
| 47 | 3 | Goujon |
| 48 | 1 | Électro-aimant |
| 49 | 1 | Ressort |
| 50 | 1 | Contre écrou |
| 51 | 1 | Vis spéciale |
| 52 | 1 | Couronne manchon |
| 53 | 1 | Moyeu manchon |
| 54 | 6 | Plot en caoutchouc |
| 55 | 2 | Goupille élastique |

### VIII. Comptage des affiches exposées

**1. Solution câblée.** Pour gérer convenablement le défilement des affiches, on utilise un système de comptage qui fonctionne en compteur lors de défilement vers le haut et en décompteur lors de défilement vers le bas. Ce système de comptage est réalisé à base de circuit intégré 74LS169 selon le schéma suivant :

[Fig.5 :
- Deux portes ET puis une porte OU vers CLK du 74LS169. ET du haut : entrées Q̄ de la bascule RS et X14. ET du bas : entrées X24 et Q de la bascule RS.
- 74LS169 (CTRDIV16) : LOAD barré relié au niveau haut (+) ; U/D̄ relié à Q̄ de la bascule ; ENT barré et ENP barré à la masse ; entrées A, B, C, D à la masse.
- Sorties QA, QB, QC, QD vers les entrées A (broche 7), B (1), C (2), D (6) d'un décodeur 7448 ; BI/RBO (4), RBI (5) et LE/STB (3) au niveau haut ; sorties QA (13), QB (12), QC (11), QD (10), QE (9), QF (15), QG (14) à travers 7 résistances de 220 (« 7x 220 ») vers un afficheur 7 segments à cathode commune à la masse.
- QC est reliée à l'entrée S de la bascule RS. QA, QB et QC entrent dans une porte OU à 3 entrées, suivie d'un inverseur dont la sortie va à l'entrée R (QD n'y entre pas).
(Compteur : QA est le poids faible [1], QD le poids fort [8] ; il avance sur front montant de CLK ; le tableau de la question 2.2 part de l'état 0000.)]

**Document constructeur du circuit 74LS169 : Compteur-décompteur binaire synchrone**

[Fig.6, symbole : CTRDIV16 ; LOAD barré (M1 LOAD / M2 COUNT) ; U/D̄ (M3 UP / M4 DOWN) ; ENT barré (G5) ; ENP barré (G6) ; CLK (2,3,5,6+/C7 ; 2,4,5,6−) ; entrées A, B, C, D et sorties QA [1], QB [2], QC [4], QD [8] ; RCO barré (3,5CT=15 ; 4,5CT=0).]

[Fig.6, chronogramme : LOAD barré passe à 0 puis revient à 1 (phase « Load ») ; données chargées A=1, B=0, C=1, D=1, soit 13 ; U/D̄ à 1 pendant le comptage puis à 0 pour le décomptage ; ENP and ENT (barrés) à 0 sauf pendant la phase « Bloqué » où ils sont à 1. Valeurs successives de la sortie : 13 | 14, 15, 0, 1, 2 (« Compte ») | 2 (« Bloqué ») | 2, 1, 0, 15, 14, 13 (« Décompte »). RCO barré passe à 0 à la valeur 15 en comptage et à la valeur 0 en décomptage.]

**2. Solution programmée.** Pour minimiser l'encombrement et le coût du circuit de comptage, on envisage une solution programmée à base de microcontrôleur du type PIC 16F876A dont le schéma structurel est représenté par la figure 7.

[Fig.7 : U1 = PIC16F876 ; quartz (CRYSTAL) entre OSC1 (broche 9) et OSC2 (10), C1 = 1nF et C2 = 1nF à la masse ; MCLR (broche 1) et RA0 à RA5 non reliés ; X14 sur RB4 (broche 25) ; X24 sur RB5 (broche 26) ; RC0 à RC6 (broches 11 à 17) à travers 7 résistances vers les segments a, b, c, d, e, f, g d'un afficheur à cathode commune à la masse ; RC7 (broche 18) non reliée.]

Le microcontrôleur fonctionne selon deux modes :
- Mode comptage : les impulsions de X14 incrémentent le compteur et celles de X24 n'ont aucun effet.
- Mode décomptage : les impulsions de X24 décrémentent le compteur et celles de X14 n'ont aucun effet.

On donne, ci-contre, le GRAFCET décrivant le fonctionnement du microcontrôleur selon ces deux modes. i : variable interne indiquant le contenu du compteur.

[GRAFCET : étape 30 (initiale) « // mode comptage » — transition i=4 → étape 31 « // mode décomptage » — transition i=0 → retour à 30.]

**Configuration du registre INTCON**

| Bit7 | Bit6 | Bit5 | Bit4 | Bit3 | Bit2 | Bit1 | Bit0 |
|---|---|---|---|---|---|---|---|
| GIE | EEIE | T0IE | INTE | RBIE | T0IF | INTF | RBIF |

- **GIE** pour autoriser **toutes** les interruptions
- **EEIE** autorise l'interruption de fin d'écriture de l'EEPROM
- **T0IE** autorise l'interruption de débordement du registre TMR0
- **INTE** autorise l'interruption sur la broche RB0/INT
- **RBIE** autorise l'interruption sur les broches RB4, RB5, RB6, RB7 du port B
- **T0IF** drapeau (flag) mis à 1 lors du débordement du registre TMR0
- **INTF** drapeau (flag) mis à 1 lors d'un front sur la broche RB0/INT
- **RBIF** drapeau (flag) mis à 1 lors d'un changement de niveau logique d'au moins une des broches : RB4, RB5, RB6 ou RB7.

### Dessin d'ensemble
[Page 7/7, « MECANISME D'ENTRAINEMENT », PANNEAU PUBLICITAIRE, échelle 1:1, dessin en coupe imprimé tourné d'un quart de tour. Note : « Les vis (8) et les rondelles (9) de fixation du moteur ainsi que les pièces (1,2,3,4,5,6…) du frein sont ramenées dans le plan de coupe. » Aucun ajustement ni cote n'est imprimé.
- **Moteur Mt1 et frein** : arbre moteur (1) ; hélice (6) en bout (liaison par un élément dessiné sans repère) ; flasque moteur (7) fixé au carter (13) par vis (8) et rondelles (9). En bout : disque frein (4) avec garnitures (3), coulissant sur (1) et lié en rotation par un élément dessiné sans repère, entre le plateau fixe (5) et le plateau mobile (2) guidé par les goujons (47) ; ressort (49) entre (2) et le porte-bobine ; électro-aimant (48) porté par les goujons (47) ; vis spéciale (51), vissée dans le porte-bobine, qui comprime le ressort (49), bloquée par le contre écrou (50). Le ressort pousse (2) vers (5) et serre les garnitures ; la bobine l'écarte.
- **Accouplement, élément « E »** (détail à l'échelle 2:1, coupe A-A, et éclaté 3D) entre l'arbre moteur (1) et la vis sans fin (11) : moyeu manchon (53) goupillé (55) sur la vis sans fin (11), couronne manchon (52) goupillée (55) sur l'arbre moteur (1), 6 plots en caoutchouc (54) logés entre les deux.
- **Réducteur** : vis sans fin (11) → roue creuse (12), clavetée (15) en bout de l'arbre intermédiaire (19) et retenue par vis et rondelle ; (19) tourne sur deux roulements à rouleaux coniques (18) réglés par l'écrou à encoche (17) ; à l'autre bout, pignon conique (21) claveté, avec cales de réglage (20) ; roue conique (23) clavetée (26) sur l'arbre de sortie (28), arrêtée par l'anneau élastique (25). Carters : demi-carter haut (13, avec pattes de fixation) et demi-carter bas (27), assemblés par vis (14) et positionnés par pieds (10) ; graisseur (16) ; plaque (24) de visite vissée sur (27).
- **Guidage de l'arbre de sortie (28)** : deux roulements à billes à contact radial (29) séparés par la bague entretoise (30), logés dans le flasque (32) fixé à (27) par vis (31) ; bague entretoise (33) ; couvercle (34) portant un joint à lèvres.
- **Limiteur de couple** : le disque (40) est monté sur le bout de (28) (clavette 43), maintenu par la rondelle spéciale (45) et la vis à tête fraisée (41) ; il porte les garnitures (46) sur ses deux faces et est pincé entre le plateau (38) et le plateau (42) ; 6 goujons (39) implantés dans (42), 6 ressorts (37) appuyés sur (38), écrous (36) et contre écrous (35) ; (42) est claveté (43) sur l'arbre du rouleau (44).
- **Arbre intermédiaire (19)** (vertical quand le moteur Mt1 est dessiné à droite, roue creuse en haut), décrit d'un bout à l'autre (côté pignon conique d'abord, côté roue creuse ensuite) : vis, rondelle Grower (22) et rondelle plate en bout, qui tiennent axialement le pignon (21) ; pignon (21) claveté (15), calé contre un épaulement de (19) par l'intermédiaire des cales (20) ; épaulement arrêtant la bague intérieure du premier roulement (18) ; second roulement (18) dont la bague intérieure est poussée par l'écrou à encoche (17), avec rondelle frein ; roue creuse (12) clavetée (15), appuyée sur un épaulement de (19) par une rondelle noircie sans repère, et tenue en bout par vis, rondelle Grower (22) et rondelle plate. Les bagues extérieures des deux roulements (18) s'appuient sur les épaulements du logement, côté intérieur (entre les deux roulements).
- **Arbre de sortie (28), de la roue conique vers le limiteur** : anneau élastique (25), qui arrête la roue (23) en bout ; roue (23) clavetée (26), appuyée de l'autre côté sur un épaulement de (28) par une rondelle noircie sans repère ; épaulement arrêtant la bague intérieure du premier roulement (29) ; entretoise (30), qui écarte les deux bagues intérieures ; second roulement (29) ; entretoise (33), qui appuie sur sa bague intérieure et passe sous le joint à lèvres ; moyeu du disque (40), qui appuie sur (33), lui-même retenu par la rondelle spéciale (45) et la vis (41). Bagues extérieures : d'un côté contre un épaulement du flasque (32), de l'autre contre le couvercle (34) (lecture sur le dessin).
- Vues 3D : cinématique (11, 12, 21, 23, limiteur avec 38 et 42).]

## Partie A — Génie mécanique

Barème imprimé : 10 points (dossier réponses, pages 1/8 à 4/8).

### 1. Analyse fonctionnelle
A partir du dessin d'ensemble (page 7/7 du dossier technique), compléter le diagramme FAST partiel relatif au mécanisme d'entrainement.

FP : Transmettre et adapter le mouvement de rotation de l'arbre moteur (1) à l'arbre du rouleau (44).

| Fonction technique | Composants / Processeurs |
|---|---|
| FT1 : …… | Moteur Mt1 |
| FT2 : Transmettre le mouvement de rotation de l'arbre moteur (1) à la Vis sans fin (11) | …… |
| FT3 : …… | Vis sans fin (11) et roue dentée creuse (12) |
| FT4 : Guider en rotation l'arbre intermédiaire (19) par rapport au demi-carter bas (27) | …… |
| FT5 : Transmettre le mouvement de rotation de l'arbre intermédiaire (19) à l'arbre de sortie (28) | …… |
| FT6 : …… | 2 roulements à contact radial (29) |
| FT7 : …… | Limiteur de couple (35,36,37,38,39,40,41,42,43,45,46) |

### 2. Etude technologique (voir dessin d'ensemble page 7/7)

**2.1.** Etude du limiteur de couple.

**a.** Indiquer sur le modèle 3D éclaté du limiteur de couple ci-contre les repères manquants des pièces.

[Figure : « Modèle 3D éclaté du limiteur de couple ». Seul le repère 28 (arbre) est donné. Dix cases « …. » à remplir : en haut, quatre flèches vers (de gauche à droite) un petit écrou mince, un second écrou, le grand plateau portant les goujons, le disque situé derrière ; à droite, trois flèches vers le grand plateau à moyeu, la petite vis, la petite rondelle ; en bas, trois flèches vers un ressort, un goujon et le disque.]

**b.** Quel est le rôle des pièces suivantes : (36) : …… ; (35) : ……

**c.** Relever à partir du dessin d'ensemble le nombre de surfaces de frottement « n » et les rayons correspondants « r » et « R ». n = …… ; r = …… ; R = ……  (lecture : aucune valeur imprimée ; mesure au pixel sur les garnitures (46) du dessin d'ensemble à l'échelle 1:1 : rayon intérieur lu ≈ r = 15 mm, rayon extérieur lu ≈ R = 25,5 mm.)

**d.** Calculer l'effort presseur Fr fourni par les 6 ressorts (37), permettant de transmettre un couple Ct=25 N.m. On donne : Ct = (2/3)·n·N·f·(R³ − r³)/(R² − r²) ; Coefficient de frottement f = 0,6. Fr = ……

**2.2.** Donner le nom avec type, la fonction et compléter le symbole de l'élément « E » : Nom et type : …… ; Fonction : ……
[Symbole à compléter : un carré vide avec un trait d'arbre sortant à gauche et un à droite.]

### 3. Cotation fonctionnelle
Tracer la chaine de côte [sic] relative à la cote condition « A ».

[Figure : demi-coupe autour de l'arbre (28), axe horizontal, repères 28, 29, 29', 30, 32, 33, 38, 40, 41, 42, 45, 46. De gauche à droite sur (28) : épaulement, roulement (29), entretoise (30), roulement (29'), entretoise (33), moyeu du disque (40), rondelle spéciale (45) en bout d'arbre maintenue par la vis (41). La cote condition A, flèche orientée vers la droite, est portée sous la figure. Vérifié à 700 DPI : sa ligne d'attache de gauche (coudée) part de la **fin du taraudage de l'arbre (28)** (le trou d'avant-taraudage continue plus à gauche) ; sa ligne de droite part du **bout gauche de la vis (41)**. A est donc la réserve de taraudage au-delà de la vis. Contacts visibles, utiles à la chaîne : tête fraisée de (41) dans la fraisure de (45) ; (45) en appui au fond du chambrage de (40), avec un jeu entre (45) et le bout de (28) ; (40)/(33), (33)/(29'), (29')/(30), (30)/(29), (29)/épaulement de (28). Une ligne repérée « Plan de jauge » est tracée dans la fraisure, au droit du contact conique de la vis (41) et de la rondelle (45). Aucune valeur.]

### 4. Etude de transmission
L'objectif de cette étude est de déterminer la vitesse du moteur Mt1 en fonction du diamètre moyen des rouleaux.

[Schéma bloc : Moteur Mt1 —(N1 = ?)→ Roue creuse et vis sans fin (Z12 = 22 dents ; Z11 = 2 filets) —(N19)→ Engrenage conique (Z21 = 17 dents ; Z23 = 40 dents) —(N28 moy = ?)→ Rouleau d'affiches (dmoyen = 150 mm ; Vdéf = 0.5 m/s).]

[Figure (page 3/8) : deux rouleaux l'un au-dessus de l'autre reliés par l'affiche ; le rouleau du haut, de diamètre dmoyen, tourne à N28moy ; les deux flèches de rotation sont dans le sens anti-horaire, l'affiche est tangente aux deux rouleaux du côté droit ; flèche V défilement vers le haut.]

**4.1.** Donner l'expression de la vitesse de rotation N28 moy en fonction de la vitesse de défilement Vdéf et du rayon du rouleau Rmoy. N28moy = ……

**4.2.** Déterminer le rapport global de la transmission. rg = ……

**4.3.** Calculer la vitesse de rotation N1 du moteur Mt1. N1 = ……

### 5. Vérification de la résistance de la vis sans fin (11)
On assimile la vis sans fin (11) à une poutre cylindrique pleine de diamètre d = 8mm sollicitée à la flexion plane simple.

[Figure : poutre horizontale d'axe x, axe y vertical, sens positif des moments anti-horaire. Points A (x = 0), B (x = 35), C (x = 70) ; la poutre se prolonge de 25 au-delà de C (cotes 35, 35, 25). F_A vers le haut en A, F_B vers le bas en B, F_C vers le haut en C.]

**5.1.** On donne FA = Fc = 150 N, Déterminer FB. FB = ……

**5.2.** Calculer le module de flexion (IGz/v). IGz/v = ……

**5.3.** Déterminer les expressions des moments fléchissants dans la zone (BC). Mfz(x) = ……
- En déduire Mfz en B. Mfz(B) = ……
- En déduire Mfz en C. ; Mfz(C) = ……

**5.4.** Vérifier la résistance de la poutre pour Mfz Maxi. On donne Re = 300 MPa et le coefficient de sécurité s = 2. Conclusion : ……

### 6. Etude de guidage de l'arbre de sortie (28)

**6.1.** Le guidage de l'arbre de sortie (28) est assuré par deux roulements à une rangée de billes à contact radial (29). Indiquer le type de la charge axiale supportée. (Cocher la bonne réponse) : Aucune charge axiale / Charge modérée / Charge très importante.

**6.2.** Afin d'améliorer la qualité de ce montage, le constructeur désire remplacer ces roulements par deux roulements à une rangée de billes à contact oblique.
- a. Quel est le type de montage à adopter ? (Cocher la bonne réponse). Montage en X / Montage en O.
- b. Justifier votre choix : ……

**6.3.** Conception du guidage de l'arbre de sortie (28)
- a. Compléter la liaison encastrement de la roue dentée (23) avec l'arbre de sortie (28) par un écrou à encoche et une clavette parallèle.
- b. Compléter le montage des roulements R1 et R2 en mettant en place les obstacles nécessaires.
- c. Compléter le montage du joint à lèvres.
- d. Inscrire sur le dessin ci-dessous les tolérances nécessaires au montage des roulements et du joint à lèvres.

[Figure à compléter, échelle 2:1, axe horizontal. Pré-dessinés : à gauche le moyeu de la roue (23) et le bout fileté de l'arbre (la portée de la roue n'est qu'ébauchée) ; au milieu le flasque (32) et deux roulements à billes R1 et R2 sans aucun arrêt axial (alésage du logement et portées d'arbre incomplets) ; à droite le couvercle (34) fixé par vis (31), le joint à lèvres en place, et l'arbre (28) avec un épaulement à droite de R2. Cinq lignes de cote « Ø…… » à renseigner : le diamètre extérieur de R1, l'alésage de R1, l'alésage de R2, le diamètre extérieur du joint, le diamètre d'arbre sous le joint.]

**Eléments standards**

[Dessins : écrou à encoches (cotes d, D, B, S, angle 30°) et rondelle frein (d1, E, s, G) ; clavette parallèle en coupe (a, b, j, k, Ød).]

| d x pas | D | B | S | d1 | E | G |
|---|---|---|---|---|---|---|
| M12 x 1 | 22 | 4 | 3 | 10.5 | 3 | 1 |
| M15 x 1 | 25 | 5 | 4 | 13.5 | 4 | 1 |
| M17 x 1 | 28 | 5 | 4 | 15.5 | 4 | 1 |

| d | a | b | j | k |
|---|---|---|---|---|
| 10 à 12 | 4 | 4 | d-2.5 | d+1.8 |
| 12 à 17 | 5 | 5 | d-3 | d+2.3 |
| 17 à 22 | 6 | 6 | d-3.5 | d+2.8 |

## Partie B — Génie électrique

Barème imprimé : 10 points (dossier réponses, pages 5/8 à 8/8).

### 1. Etude du Grafcet synchronisé
En se référant aux pages 1/7, 2/7 et 3/7 du dossier technique, compléter le Grafcet synchronisé ci-dessous.

- **Grafcet de conduite** : 0 (initiale) —S1. CI— 1 —X15— 2 —X25— retour à 0. (Entièrement pré-rempli.)
- **Grafcet défilement haut** : 10 (initiale) —……— 11 (action T1) —……— 12 (actions Q1, Q4, Q5, Q8) —C̄h— 13 (quatre cases d'action vides) —……— 14 (C:=C+1) ; divergence en OU : —N̄— retour avant 11 ; —……— 15 (aucune action) —……— retour à 10.
- **Grafcet défilement bas** : 20 (initiale) —……— 21 (action T2) —……— 22 (quatre cases d'action vides) —C̄h— 23 (actions Q2, Q3, Q6, Q7) —Ch— 24 (action ……) ; divergence en OU : —P̄— retour avant 21 ; —……— 25 (aucune action) —……— retour à 20.

NB : CI : conditions initiales (C :=0 et Ch=1)

### 2. Etude de la solution câblée du comptage des affiches exposées

**2.1.** En se référant au chronogramme du circuit 74LS169 (voir dossier technique page 5/7), compléter le tableau ci-dessous.

| Mode de fonctionnement | U/D̄ | LOAD barré | ENT barré and ENP barré |
|---|---|---|---|
| Compteur | …… | …… | …… |
| Décompteur | …… | …… | …… |

**2.2.** En se référant à la figure 5 de la page 5/7 du dossier technique :
- a. donner les équations logiques des entrées de la bascule RS ; S = …… ; R = ……
- b. compléter le tableau suivant :

| | Etat antérieur (Qn) QDQCQBQA | S | R | Q | Q̄ | U/D̄ | Etat présent (Qn+1) QDQCQBQA |
|---|---|---|---|---|---|---|---|
| front montant de X14 ↑ | 0000 | 0 | 1 | 0 | 1 | 1 | 0001 |
| front montant de X14 ↑ | 0001 | 0 | 0 | 0 | 1 | 1 | 0010 |
| front montant de X14 ↑ | …… | …… | …… | …… | …… | …… | …… |
| front montant de X14 ↑ | …… | …… | …… | …… | …… | …… | 0100 |
| front montant de X24 ↑ | 0100 | …… | …… | …… | …… | …… | …… |
| front montant de X24 ↑ | 0011 | …… | …… | …… | …… | …… | …… |
| front montant de X24 ↑ | 0010 | …… | …… | …… | …… | …… | 0001 |
| front montant de X24 ↑ | 0001 | 0 | 0 | 1 | 0 | 0 | 0000 |

### 3. Etude de la solution programmée du comptage des affiches exposées
Se référer dans cette partie à la page 6/7 du dossier technique. Les broches non utilisées sont considérées comme des entrées.

**3.1.** La valeur du registre INTCON = $88, Laquelle des interruptions est autorisée ? Cocher la réponse correcte. ☐ Interruption sur la broche RB0 ☐ Interruption sur les broches RB4 à RB7 ☐ Interruption par débordement du TMR0 ☐ Interruption de fin d'écriture de l'EEPROM

**3.2.** Compléter le tableau ci-dessous indiquant les états des segments pour afficher le chiffre 4. En déduire la valeur en hexadécimal du PortC.

| Broche/Segment | RC7 | g | f | e | d | c | b | a | PortC= $…… |
|---|---|---|---|---|---|---|---|---|---|
| Etat (0 ou 1) | 1 | …… | …… | …… | …… | …… | …… | …… | |

**3.3.** Compléter les instructions manquantes du programme ci – dessous.

```
program compteur;
const chiffre : array[5] of byte =($BF, $86, $DB,$CF,$........);
 var i, X30, X31 : ............ ;
 X14 : sbit at portb.4 ;
 X24 : .............................. ;
Procedure interrupt();
   begin
if (X14  and X30) then if (i<4)  then i:=.......... else i:=4;
if (X24 and X31) then if ( i>0) then i:=.......... else i:=0;
     INTCON:=$88;
       end ;
begin
TrisB:=$.......;               TrisC:=$........;
INTCON:=$88;
  X30:=.......;    X31:=......;i:=0;
 while (1) do
  begin
    if (X31 and (i=0))   then
begin  ..............;  ..............;  end ;
    if (X30 and (i=4))   then
begin  ..............;  ..............;  end ;
      PortC:= chiffre[i];
 ...........;
end.
```
(lecture : le programme est imprimé en deux colonnes ; la colonne de gauche va jusqu'au « end ; » de la procédure, la colonne de droite commence au « begin » du programme principal.)

### 4. Gestion du rétroéclairage des affiches
Se référer, dans cette partie, à la figure 4 de la page 3/7 du dossier technique.

**4.1.** Compléter le tableau ci-dessous.

| | Boucle (ouverte/fermée) | Régime | Nom de l'étage amplificateur |
|---|---|---|---|
| A.L.I.1 | …… | …… | …… |
| A.L.I.2 | …… | …… | …… |

**4.2.** Donner l'expression de V1 en fonction de R1, R2 et V0.

**4.3.** Exprimer V2 en fonction de R3, R4 et Vcc.

**4.4.** On donne R3= 0,8 KΩ, Déterminer la valeur de R4 pour que V2 soit égale à 4,8V.

**4.5.** Quelles sont les valeurs que peut prendre la tension V3 ?

**4.6.** Compléter le tableau suivant :

| | | V3 | Etat du transistor T (saturé ou bloqué) | KA (0 ou 1) | Etat des lampes (allumées ou éteintes) |
|---|---|---|---|---|---|
| Avant le coucher du soleil | V1< 4,8V | …… | …… | …… | …… |
| Après le coucher du soleil | V1> 4,8V | …… | …… | …… | …… |

(lecture : avec la LDR entre Vcc et le nœud de V0 comme sur la figure 4, V0, donc V1, est d'ordinaire plus grande au jour qu'à la nuit ; le tableau du sujet associe au contraire « avant le coucher du soleil » à V1 < 4,8V. Incohérence du sujet, laissée telle quelle.)

**4.7.** Compléter le chronogramme de l'état d'une LED d'éclairage "E" en fonction de la variation de la tension V1.

[Figure : en haut V1(t) sur un quadrillage de 18 colonnes (numérotées ici de 0 à 18 de gauche à droite) avec la droite horizontale 4,8V. La courbe part de 4,8 V à 0, reste sous 4,8 V jusqu'à l'abscisse ≈ 5, passe au-dessus (maximum vers ≈ 6,5), reste au-dessus en décroissant jusqu'à ≈ 12, repasse sous 4,8 V, reste en dessous jusqu'à ≈ 17, puis remonte au-dessus jusqu'à 18. En bas, axes E (niveaux 0 et 1) et t, même quadrillage, entièrement vierge.]

### 5. Etude du moteur Mt1
Le moteur d'entrainement du rouleau Mt1 est un moteur à courant continu à aimant permanent et à vitesse constante. Il porte sur sa plaque signalétique les indications suivantes :

**U = 48v ; Ra = 1Ω ; η= 79%**

**5.1.** Déterminer graphiquement, à partir des caractéristiques électromécaniques ci-dessous, la valeur du courant à vide (I0) absorbé par l'induit et la valeur de la vitesse de rotation à vide (n0). I0 = …… ; n0 = ……

[Figure de gauche : Tu (N.m) en fonction de I (A). Quadrillage d'un carreau par ampère jusqu'à 13 A (graduations imprimées 0, 1, 5, 10) ; ordonnées imprimées 2 ; 2,1 ; 2,2 avec axe coupé (un carreau = 0,1 N.m). Droite partant de (I = 1 A ; Tu = 0), passant par (7 ; 2) et (10 ; 2,2), prolongée jusqu'à I = 12. (lecture : l'axe vertical est coupé ; (7 ; 2) et (10 ; 2,2) sont lus sur le quadrillage.)]

[Figure de droite : T (N.m) en fonction de n (tr/min). Abscisses imprimées 0, 1200, 1300, 1400, 1500, 1600, 1700 (axe coupé) ; ordonnées 2 ; 2,1 ; 2,2 (un carreau vertical = 0,1 N.m ; deux carreaux horizontaux = 100 tr/min). Droite horizontale Tr = f(n) à 2,2 ; droite Tu = f(n) très inclinée, descendante, coupant Tr au point P (n ≈ 1650) et l'axe des abscisses à 1700.]

**5.2.** Déduire la valeur de la f.c.é.m à vide E'0.

**5.3.** En charge et au point de fonctionnement "P", le rouleau exerce un couple résistant **Tr = 2,2Nm**. Déterminer graphiquement à partir des mêmes caractéristiques :
- a. la valeur de la vitesse de rotation (n) en tr/min ;
- b. le couple utile (Tu) disponible sur l'arbre moteur ;
- c. le courant absorbé par l'induit (I).

**5.4.** Déterminer la valeur de la puissance utile (PU).

**5.5.** Déterminer la valeur de la somme des pertes du moteur (∑pertes).

## Rattachement

- A.1 Analyse fonctionnelle : diagramme FAST partiel → technologie-bac-techniques/16-transmission-palan-electrique (03-analyse-fonctionnelle-micro-tour, 01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non.
- A.2 Etude technologique : limiteur de couple à friction (effort presseur), accouplement élastique à plots → technologie-bac-techniques/16-transmission-palan-electrique (11-transmission-embrayage-a-disque). Hors programme : non. Dessin d'ensemble indispensable (2.1.a, 2.1.c).
- A.3 Cotation fonctionnelle : chaîne de cotes relative à A → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (07-communication-technique-machine-essai-traction, 05-communication-technique-poupee-mobile). Hors programme : non. Tracé sur la figure ; les deux surfaces de A sont identifiées.
- A.4 Etude de transmission : roue et vis sans fin, engrenage conique, vitesse linéaire → technologie-bac-techniques/16-transmission-palan-electrique (13-transmission-boite-de-vitesses-engrenages-frein, 12-transmission-tour-parallele pour la roue et la vis sans fin, 09-assemblages-extrudeuse-pate-a-savon). Hors programme : non.
- A.5 Résistance de la vis sans fin : flexion plane simple → technologie-bac-techniques/22-grue-d-atelier (18-flexion-banc-d-essai, 19-sollicitations-composees-micro-tour). Hors programme : non.
- A.6 Guidage de l'arbre de sortie : roulements BC et contact oblique, conception, tolérances → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. 6.3 est une construction graphique sur le dessin.
- B.1 Grafcet synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Solution câblée : compteur-décompteur intégré 74LS169 et bascule RS → technologie-bac-techniques/31-compteurs-integres-synchrones. Hors programme : non ; le 74LS169 et la bascule RS ne sont pas étudiés dans la fiche, mais le document constructeur du 74LS169 est fourni et la bascule est déjà câblée (à reprendre dans l'énoncé).
- B.3 Solution programmée : interruption RB4–RB7, programme mikroPascal, afficheur → technologie-bac-techniques/26-interruptions-microcontroleur (32-compteurs-programmes-timer0). Hors programme : non.
- B.4 Rétroéclairage : A.L.I. amplificateur non inverseur et comparateur, transistor, relais → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non ; la LDR n'est pas dans la fiche, aucune question ne porte sur elle.
- B.5 Moteur Mt1 à courant continu à aimant permanent : caractéristiques, f.c.é.m., puissances → technologie-bac-techniques/40-moteur-courant-continu. Hors programme : non.
