---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2016
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2016-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2016-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: f53b09769bae5db90eac2ae0fee5b29aa6bc09aa4a03144e2304343ea7136873
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2016 · Session de contrôle · Épreuve : TECHNOLOGIE · Section : Sciences Techniques · Durée : 4h · Coefficient : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie électricité pages 5/8 à 8/8 (10 points). « Observation : aucune documentation n'est autorisée ; l'utilisation de la calculatrice est permise. »
>
> Système : **Caméra mobile pour événements sportifs**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I- Présentation

En athlétisme, l'événement qui attire l'attention d'un grand nombre de téléspectateurs est l'épreuve du 100m masculin, notamment lors des jeux olympiques. Afin de retransmettre par vidéo cet événement et d'assurer une meilleure qualité d'image, une caméra mobile (fig.1) est fixée sur un chariot se déplaçant sur des rails parallèlement à la piste de course (fig.2). La caméra doit pouvoir pivoter d'un angle de 25° pour permettre de voir l'ensemble des athlètes au départ (fig.3) puis suivre la course de côté (fig.4).

[Figure 2 : rails, caméra pivotante sur chariot, poulie de renvoie [sic] (Ø 25 cm) à une extrémité, poulie (35) (Ø25 cm), réducteur de vitesse et moteur M1 à l'autre. Figures 3 et 4 : angle initial de visée θinitial, pivotement de 25°.]

### II- Fonctionnement (GRAFCET)

10 « Remettre à zéro le compteur » → Ordre de départ → divergence en ET : {11 « Translater le chariot à droite » → fin de translation à droite → 12 « Arrêter le chariot » → chariot à l'arrêt → 13 « Attendre »} ; {21 « Pivoter la caméra à droite d'un angle de 25° » → fin de pivotement à droite → 22 « Attendre »} ; {31 « Filmer l'événement sportif » → fin de translation à droite et fin de pivotement à droite → 32 « Attendre »} → =1 → 14 « Attendre pendant 5s » → temps écoulé → divergence en ET : {15 « Translater le chariot à gauche » → fin de translation à gauche → 16 « Arrêter le chariot » → chariot à l'arrêt → 17} ; {24 « Pivoter la caméra à gauche d'un angle de 25° » → fin de pivotement à gauche → 25} → =1 → 10. N.B : le cas d'un faux départ n'est pas étudié.

### III- Actionneurs, pré-actionneurs et capteurs

| Actions | Actionneurs | Pré-actionneurs | capteurs |
|---|---|---|---|
| Translater le chariot à droite | M1 : Moteur à courant continu | KM | SD |
| Translater le chariot à gauche | E : Electro-aimant ; M1 : Moteur à courant continu | KA ; KM | SG |
| Chariot à l'arrêt | | Capteur centrifuge : CF = 1 | |
| Pivoter la caméra à droite / à gauche | M2 : Moteur pas à pas | Compteur : CTR | N1 = 25 / N2 = 50 |
| Filmer l'événement | Caméra | Fm | |
| Ordre de départ | | | S1 |

### IV- Asservissement de la vitesse du chariot

Le chariot est entraîné par le moteur M1 dont sa vitesse de rotation est asservie. [Figure : radar Doppler (vitesse de l'athlète) → compteur modulo 256 → A ; roue codeuse (vitesse du chariot) → compteur modulo 256 → B ; comparateur binaire 16 bits → hacheur série → M1 ; oscillateur 1 (50 KHz). A, B : équivalents binaires à 8 bits des vitesses.] Les deux capteurs mesurent en permanence les vitesses de l'athlète et du chariot ; le résultat de la comparaison agit sur la vitesse de M1. Un oscillateur non représenté délivre un signal rectangulaire : niveau haut = commande du radar Doppler ; niveau bas = arrêt du radar et remise à zéro des deux compteurs.

### V- Description du mécanisme de déplacement de la caméra sur les rails

Le dessin d'ensemble (page 7/7) représente le mécanisme qui permet le déplacement de la caméra sur les rails. Le déplacement est assuré par le moteur électrique M1 accouplé au réducteur de vitesse (49, 11, 16, 25, 42) qui transmet le mouvement au renvoi d'angle (26, 26'). L'arbre de sortie (36) lié à la poulie (35) entraine le câble-courroie (38) auquel est accroché le chariot porteur de la caméra. Le mouvement à la sortie du renvoi d'angle est transmis à la poulie (35) suivant deux vitesses à sens inversés :
- **Vitesse lente pour la phase de poursuite** : la bobine (61), non excitée, libère le levier (56) qui est alors attiré à droite par le ressort (60) provoquant ainsi le crabotage du baladeur (45, 46, 54) avec la roue (42).
- **Vitesse rapide pour la phase de retour** (position du baladeur sur le dessin d'ensemble p. 7/7) : la bobine (61), excitée, attire le levier (56) à gauche permettant le crabotage du baladeur avec le pignon arbré (49).

### VI- Nomenclature

(Colonnes imprimées : Rp, Nb, Désignation. Aucune matière.)

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Moteur électrique M1 |
| 2 | 2 | Clavette parallèle forme A |
| 3 | 1 | Arbre moteur |
| 4 | 2 | Vis à tête cylindrique à six pans creux M5 |
| 5 | 2 | Rondelle plate |
| 6 | 1 | Gaine en caoutchouc |
| 7 | 6 | Broche |
| 8 | 2 | Plateau |
| 9 | 1 | Roulement à deux rangées de billes |
| 10 | 1 | Carter |
| 11 | 1 | Roue dentée m=1.25, Z11 = … |
| 12 | 1 | Pied de positionnement |
| 13 | 1 | Bague entretoise |
| 14 | 2 | Bouchon |
| 15 | 1 | Corps |
| 16 | 1 | Pignon m=1.25, Z16 = 24 |
| 17 | 1 | Coussinet à collerette |
| 18 | 1 | Arbre intermédiaire |
| 19 | 3 | Clavette parallèle forme A |
| 20 | 1 | Anneau élastique pour alésage |
| 21 | 1 | Roulement à deux rangées de billes |
| 22 | 1 | Rondelle plate |
| 23 | 1 | Vis à tête hexagonale M6 |
| 24 | 1 | Arbre intermédiaire |
| 25 | 1 | Pignon m=1.25, Z25 = 24 |
| 26 | 2 | Pignon conique |
| 27 | 2 | Clavette parallèle |
| 28 | 1 | Plaque |
| 29 | 1 | Arbre intermédiaire |
| 30 | 2 | Roulement à billes BC |
| 31 | 1 | Bague entretoise |
| 32 | (vide) | Cales de réglage |
| 33 | 1 | Joint à deux lèvres |
| 34 | 1 | Couvercle |
| 35 | 1 | Poulie D=250 mm |
| 36 | 1 | Arbre de sortie |
| 37 | 1 | Vis à tête hexagonale M10 |
| 38 | 1 | Câble-courroie |
| 39 | 2 | Roulement à rouleaux coniques |
| 40 | 1 | Rondelle frein |
| 41 | 1 | Écrou à encoches |
| 42 | 1 | Roue dentée m=1.25, Z42 = 48 |
| 43 | 1 | Pignon |
| 44 | 1 | Axe |
| 45 | 1 | Crémaillère |
| 46 | 1 | Crabot |
| 47 | 7 | Vis à tête cylindrique à six pans creux M6 |
| 48 | 1 | Cage à aiguilles |
| 49 | 1 | Pignon arbré m=1.25, Z49 = 60 |
| 50 | 2 | Roulement à une rangée de billes BC |
| 51 | 1 | Joint à lèvre |
| 52 | 1 | Couvercle |
| 53 | 4 | Vis à tête hexagonale M8 |
| 54 | 1 | Coussinet |
| 55 | 1 | Coussinet |
| 56 | 1 | Levier |
| 57 | 1 | Vis sans tête à téton long M6 |
| 58 | 1 | Écrou hexagonal M6 |
| 59 | 1 | Vis Q M4 |
| 60 | 1 | Ressort de rappel |
| 61 | 1 | Bobine |
| 62 | 2 | Tampon |
| 63 | 1 | Coussinet à collerette |

### VII- Moteur d'entrainement du chariot M1

Moteur à courant continu à excitation indépendante, type LAK 2112MA, série FR 154 code 241-BB : **UN = 500V ; IN = 13,4A ; PuN = 5KW ; ηN = 70,9% ; TuN = 29Nm ; nN = 1660tr/min**. Puissance d'excitation considérée comme pertes par effet Joule inducteurs **Pje = 420W**.

### VIII- Radar Doppler

Une carte électronique à base d'un radar Doppler délivre un signal de fréquence « Δf » proportionnelle à la vitesse de l'athlète affichée par un LCD. [Figure : antenne 1 (émission), antenne 2 (réception), oscillateur 2, mélangeur, filtre de fréquences ; convertisseur fréquence/tension → PIC 16F876A → LCD 32×2.]

### IX- Circuit d'affichage de la vitesse de l'athlète

LCD commandé par un PIC16F876A ; RA0/AN0 reliée à la sortie du convertisseur fréquence/tension (signal analogique 0 à 5V). [Figure : RB0 → RS, RB1 → E, RB2 à RB5 → D4 à D7 ; quartz, C1 = C2 = 15p ; MCLR : R1 10k et poussoir ; RV2 10k ; écran « Jeux Olympiques 2016 / Vitesse Athlète : 10 (m/s) ».]

Exemples mikroPascal Pro : `Lcd_Out(1, 3, 'Bonjour');` (ligne 1, colonne 3) ; `valeur_affichage : string[3];` ; `byteToStr(vitesse,valeur_affichage);` ; `adc_value:= ADC_Read(1);` (lecture sur le canal 1).

### X- Documents constructeurs

**74HC191** : D0 à D3 (15, 1, 10, 9), Q0 à Q3 (3, 2, 6, 7), RCO barré (13), CLK (14), E barré (4), D/U barré (5), PL barré (11), TC (12). [Chronogramme : LOAD (PL bas, charge 13 : D0 = D2 = D3 = 1, D1 = 0) ; COUNT UP 14, 15, 0, 1, 2 (D/U bas, E bas) ; INHIBITION 2 (E haut) ; COUNT DOWN 1, 0, 15, 14, 13, 12 (D/U haut).]

**74HC85 (7485)** : A0–A3 (10, 12, 13, 15), B0–B3 (9, 11, 14, 1), entrées de cascade A<B (2), A=B (3), A>B (4), sorties QA<B (7), QA=B (6), QA>B (5).

| A3,B3 | A2,B2 | A1,B1 | A0,B0 | A>B | A<B | A=B | Q A>B | Q A<B | Q A=B |
|---|---|---|---|---|---|---|---|---|---|
| A3>B3 | X | X | X | X | X | X | H | L | L |
| A3<B3 | X | X | X | X | X | X | L | H | L |
| A3=B3 | A2>B2 | X | X | X | X | X | H | L | L |
| A3=B3 | A2<B2 | X | X | X | X | X | L | H | L |
| A3=B3 | A2=B2 | A1>B1 | X | X | X | X | H | L | L |
| A3=B3 | A2=B2 | A1<B1 | X | X | X | X | L | H | L |
| A3=B3 | A2=B2 | A1=B1 | A0>B0 | X | X | X | H | L | L |
| A3=B3 | A2=B2 | A1=B1 | A0<B0 | X | X | X | L | H | L |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | H | L | L | H | L | L |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | L | H | L | L | H | L |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | L | L | H | L | L | H |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | X | X | H | L | L | H |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | H | H | L | L | L | L |
| A3=B3 | A2=B2 | A1=B1 | A0=B0 | L | L | L | H | H | L |

### Dessin d'ensemble (page 7/7) — « CAMERA MOBILE POUR EVENEMENTS SPORTIFS / MECANISME DE TRANSMISSION », Ech 3:4

[Figure : moteur M1 à gauche (horizontal) ; accouplement 2 à 8 (deux plateaux 8, gaine 6, broches 7) ; pignon arbré 49 guidé par deux roulements 50 dans le carter 10. La roue dentée de 49 engrène AU-DESSUS avec la roue 11. Arbre 18 (en haut), de gauche à droite : roulement 9 (dans 10), roue 11, bague 13, pignon 16, coussinet 17 (dans le corps 15) ; 11 et 16 clavetés. 16 engrène SOUS lui avec le pignon 25 (arbre 24, roulement 21), qui engrène sous lui avec la roue 42, coaxiale à l'arbre 29. L'extrémité gauche de l'arbre 29 est logée dans 49 (cage à aiguilles 48) ; baladeur (crabot 46, coussinet 54, crémaillère 45) sur les cannelures de 29, entre 49 (à gauche) et 42 (à droite), commandé par le pignon 43 / axe 44 SOUS la crémaillère. Arbre 29 sur deux roulements à rouleaux coniques 39 (écrou 41, rondelle 40), pignon conique 26 en bout droit, engrenant avec 26' sur l'arbre vertical 36 (roulements 30, entretoise 31, cales 32, joint 33, couvercle 34), poulie 35 en bas (vis 37). Bouchons : 14 EN HAUT du corps 15, 14' EN BAS. Vue « Système de commande du baladeur » : levier 56, tampons 62, bobine 61 à gauche, ressort 60, vis 59. Coupe A-A : arbre cannelé 29 au centre, crabot / coussinet 54 / crémaillère 45 avec ajustement Ø H7p6, vis à téton 57 (écrou 58) dans le corps 15, axe 44 sous la crémaillère, levier 56, coussinets 55 et 63. Perspective : crabot 46, coussinet 54, crémaillère 45, baladeur assemblé.]

## Partie A — Génie mécanique

### 1. Etude fonctionnelle

L'étude se limite au mécanisme de transmission (dessin d'ensemble page 7/7).

**1.1** Compléter la chaîne cinématique assurant la transmission de mouvement du moteur (1) à la poulie (35) en indiquant le nom et le repère des composants manquants. [faisable]

Moteur M1 → Accouplement → …… → puis OU :
- Bobine (61) non excitée : → Roue 11 → Arbre 18 → …… → Pignon 25 → …… → …… → Arbre 29 ;
- Bobine (61) excitée : → Baladeur à gauche → Arbre 29 ;

Arbre 29 → Renvoi d'angle 26,26' → …… → Poulie 35.

#### 1.2 Etude technologique

**1.2.1** Donner le type d'accouplement {2, 3, 4, 5, 6, 7, 8}. [faisable]

**1.2.2** Donner le rôle de la pièce (14) et de la pièce (14'). [faisable]

**1.2.3** Donner les noms et les repères des pièces qui contribuent au guidage en translation de la crémaillère (45). [dessin indispensable]

**1.3** Indiquer les noms et les repères des éléments et/ou les surfaces assurant la mise et le maintien en position. [dessin indispensable]

| | Mise en position | Maintien en position |
|---|---|---|
| Assemblage du carter (10) avec le corps (15) | …… | …… |
| Assemblage du moteur (1) avec le carter (10) | …… | …… |

**1.4** Compléter le schéma cinématique ci-dessous selon la position indiquée par le dessin d'ensemble. [dessin indispensable]

[Figure : M1 (bâti) → accouplement → pivot ; roue 49 engrenant avec 11 ; arbre 18 (pivot au bâti 15) portant 11 (liaison à compléter) et 16 ; roue intermédiaire sur pivot, puis roue 42 ; baladeur 46 avec crémaillère 45 et pignon de commande ; quatre bulles à compléter : 11/18, une liaison de commande au-dessus du baladeur, baladeur/arbre 29, roue 42/arbre 29 ; renvoi conique ; arbre vertical (pivot), et une bulle entre cet arbre et la poulie 35.]

### 2. Etude du réducteur

On donne le diamètre de la poulie (35), **D35 = 250mm**.

**Phase 1 : Vitesse rapide** ; vitesse de déplacement de la caméra **VMaxi = 20m/s**.

**2.1** Calculer la vitesse de rotation N35Maxi de la poulie (35). N35Maxi = …… tr/mn [faisable]

**2.2** En déduire la vitesse de rotation du moteur (1). N1 = …… tr/mn [faisable]

**Phase 2 : Vitesse lente** ; vitesse de déplacement de la caméra **Vmini = 10m/s**.

**2.3** Calculer la vitesse de rotation N35mini de la poulie (35). N35mini = …… tr/min [faisable]

**2.4** Sachant que la vitesse de rotation du moteur (1) N1 = 1528 tr/mini, calculer le nombre de dents de la roue (11). Z11 = …… [faisable]

### 3. Choix de matériaux de l'arbre de sortie (36)

L'encombrement et la masse du mécanisme de transmission exigent que le diamètre de l'arbre (36) ne dépasse pas 16mm.

**3.1** Sachant que l'arbre (36) transmet un couple maximal **CMaxi = 40Nm**, déterminer la contrainte tangentielle maximale τMaxi due à sa torsion. [faisable]

**3.2** Le constructeur doit choisir au moins un type d'acier du tableau qui vérifie les deux conditions de d36Maxi et CMaxi avec un coefficient de sécurité s = 5.

**3.2.1** Compléter sur le tableau la valeur de Rpg relative à chaque type d'acier, sachant que Reg = ½ Remini. [faisable]

| Acier | Z120M12 | 20M5 | 10NC6 | 25CD4 |
|---|---|---|---|---|
| Remini (N/mm²) | 315 | 490 | 615 | 785 |
| Rpg (N/mm²) | …… | …… | …… | …… |

**3.2.2** Citer le ou les types d'acier qui conviennent. [faisable]

**3.2.3** Justifier votre réponse. [faisable]

### 4. Cotation fonctionnelle

**4.1** Le montage du roulement (9) exige un jeu latéral au niveau de sa bague extérieure. Donner la position de ce jeu dans les cas où : A est mini ; A est Maxi. [dessin indispensable]

**4.2** Tracer la chaine de cotes relative à la cote condition Amini. [dessin indispensable]

[Figure : coupe de l'arbre 18 avec 10, 66, 9, 65, 64, 11, 12, 13, 14, 15, 16, 19, 67, 17, 18. Amini (flèche vers la droite) : de la face intérieure du fond du carter 10 (à gauche) à la face gauche de la tête de vis repérée 64 (à droite), MESURÉ sur le tracé. L'anneau 66 est dans une gorge de 10 à droite de la bague extérieure du roulement 9 ; 65 est la rondelle sous 64. [sic : les repères 64 à 67 ne figurent pas dans la nomenclature, qui s'arrête à 63]]

### 5. Représentation graphique du couvercle (34)

**5.1** Compléter la représentation du couvercle (34) à l'échelle du dessin par la vue de face en coupe C-C sans détails cachés et la vue de gauche. [dessin indispensable]

**5.2** Inscrire les tolérances des cotes fonctionnelles et les tolérances géométriques nécessaires au bon fonctionnement du mécanisme. [dessin indispensable]

[Figure : couvercle à trois oreilles (perspectives 3D) ; vue C-C entamée avec référence B sur le centrage, un « Ø … » et un cadre de tolérance référence B ; autre vue avec trois trous, un « Ø … » et un cadre référence B.]

## Partie B — Génie électrique

### 1. Synchronisation des différentes tâches

En se référant aux pages 2/7 et 3/7, compléter les grafcets d'un point de vue partie commande.

[Figure — Coordination : 0 (CTR:=0) → S1 → 1 → X13.X22.X32 → 2 → X17.X25 → 0. Tâche 1 : 10 → X1 → 11 (……) → …… → 12 → CF → 13 → …… → 14 (KA, T) → t/14/5s → 15 (……, ……) → …… → 16 (KA) → CF → 17 → …… . Tâche 2 : 20 → …… → 21 (CTR) → …… → 22 → …… → 23 (T) → t/23/5s → 24 (……) → N2 → 25 → X0. Tâche 3 : 30 → …… → 31 (Fm) → SD.N1 → 32 → X2.]

### 2. Etude du moteur M1

Le moteur M1 développe un couple utile **TuF = 20Nm** à **nF = 1528tr/min** au point de fonctionnement PF.
- **2-1** Déterminer la puissance utile PuF.
- **2-2** Courant absorbé **IF = 9,52A**, rendement **ηF = 68%**. Déterminer : a- la puissance totale absorbée PaF ; b- la tension UF à appliquer aux bornes de l'induit.

### 3. Etude du hacheur série

[Figure : hacheur H, source UN, inductance L, moteur M1, diode de roue libre DR ; iH(t), iF(t), uF(t).]
- **3-1** La tension d'alimentation UN du hacheur est égale à **500V**. Déterminer le rapport cyclique α pour que la valeur moyenne de la tension aux bornes de l'induit soit égale à **450V**.
- **3-2** Représenter à l'échelle le graphe de uF(t). [Figure : quadrillage uF (V), graduation 100 ; t(ms) : 0,5T, T, 1,5T, 2T.]

### 4. Circuit de commande du hacheur

(Page 6/7.)
- **4-1** Donner l'état logique de l'entrée PL et la combinaison des entrées de préchargement permettant la remise à zéro du 74191 : PL = …… ; D0D1D2D3 = ……
- **4-2** Compléter le schéma : a- cascade des deux circuits de chaque compteur ; b- entrées D0D1D2D3 au niveau logique correspondant ; c- entrées « A<B ; A=B ; A>B » du comparateur au niveau logique correspondant. [Figure : quatre 74HC191 (compteur 1 : vitesse de l'athlète ; compteur 2 : vitesse du chariot), deux 74HC85 en cascade, sortie QA>B → hacheur série ; oscillateur 1 → PL ; E et D/U à GND.]

### 5. Programmation du microcontrôleur

En se référant au schéma page 5/7, compléter le programme. Les broches non utilisées sont considérées comme des entrées.

```
program Affichage;
var
var_conversion: word;          // 2 octets car le résultat de conversion est sur 10 bits
var_calcul:real;               // Variable du type réel
vitesse:byte;                  // 1 octet car la vitesse réelle ne dépasse pas 15m/s
vitesse_affichee:..........;   // Chaine de 3 caractères pour afficher la vitesse
// Connections de l'LCD
  var LCD_RS:sbit at PORTB.0;
   var LCD_EN:sbit at PORTB.1;
   var LCD_D4:sbit at PORTB.2;
   var LCD_D5:sbit at PORTB.3;
   var LCD_D6:sbit at PORTB.4;
   var LCD_D7:sbit at PORTB.5;
   var LCD_RS_Direction:sbit at TRISB.0;
   var LCD_EN_Direction:sbit at TRISB.1;
   var LCD_D4_Direction:sbit at TRISB.2;
   var LCD_D5_Direction:sbit at TRISB.3;
   var LCD_D6_Direction:sbit at TRISB.4;
   var LCD_D7_Direction:sbit at TRISB.5;
begin
 adcon1:=%10001110;            // Choix de RA0/AN0 en tant qu'entrée analogique
 adc_init();                   // Initialisation du module CAN
 LCD_init();                   // Initialisation de l'LCD
 LCD_CMD(_LCD_CURSOR_OFF);     // Désactivation du curseur de l'LCD
 while true do
  begin
   var_conversion:=..........; // Lecture de la valeur fournie par le CAN sur le canal 0
   var_calcul:=(var_conversion* 30)/1023;   // Calcul de la vitesse
  vitesse:=byte(var_calcul);                // Transformation de la vitesse en octet
  ..........(vitesse,vitesse_affichee);     // Conversion de la vitesse en texte
  ..........(.....,......,'Jeux Olympiques 2016');  // ligne1, colonne2
  ..........(.....,......,'Vitesse Athlete:');      // ligne2, colonne1
  ..........(2,24,..........);              // Affichage de la valeur de la vitesse
  ..........(.....,......,'........');      // Unité ('m/s') ligne 2, colonne 28
 end;
end.
```

### 5 (bis). Etude de l'oscillateur 1

[sic : numéroté « 5 » une seconde fois]
Multivibrateur astable à A.L.I parfait, alimentation ±9V. [Figure : potentiomètre P entre sortie et entrée −, C = 10nF entre entrée − et masse ; R1 = 2KΩ entre entrée + et masse, R2 = 1KΩ entre sortie et entrée +.]
- **5-1** Exprimer Ve+ = f(Vs, R1, R2).
- **5-2** Déduire VH et VL de Ve+ en fonction de R1, R2 et Vsat : a- si Vd > 0 ; b- si Vd < 0.
- **5-3** Déterminer VH et VL si ±Vsat = ±9V.
- **5-4** T = 2.P.C.ln(1 + 2.R1/R2). Déterminer P pour que f = 50KHz.
- **5-5** Représenter à l'échelle l'allure du signal de sortie, le condensateur étant initialement déchargé. [Figure : chronogramme Vc (entre VL et VH) donné ; Vs (±9V) à tracer.]
