---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2018
type_session: principale
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2018-principale.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2018-principale.pdf"
consulte_le: 2026-12-23
sha256: c8fef35ca08d656f12ce6c86fd3792bd35bcf1cdd490e4e9cc7441952fb6c496
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION 2018 · Session principale · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. La calculatrice non programmable est permise. »
>
> Système : **STATION DE PEINTURE DE CABINES**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1. Présentation

Dans une usine de fabrication de camions, la station de peinture (figure 1) est destinée à peindre les cabines. Elle est composée essentiellement d'un convoyeur et de trois robots sur lesquels sont montés des pulvérisateurs pour peindre les côtés et le toit de la cabine.

[Figure 1 : convoyeur, cabine, capteur infrarouge, deux robots latéraux (pulvérisateurs PLV1, capteur S1), robot de toit (pulvérisateurs PLV2, capteur S2) ; repère x, y, z.]

Chacun des deux robots latéraux est muni de trois mouvements permettant au pulvérisateur correspondant de suivre le profil exact de la cabine (figure 2) :
- une translation horizontale suivant l'axe X : course utile x = 400mm. Le déplacement en translation du pulvérisateur (PLV1) suivant l'axe X est assuré par un système pignon crémaillère ;
- une translation verticale suivant l'axe Z : course utile z = 2700mm. Le déplacement en translation du pulvérisateur (PLV1) suivant l'axe Z est assuré par un système poulies courroie ;
- un pivotement du pulvérisateur d'un angle α autour de l'axe Y d'amplitude −45° ≤ α ≤ +45°.

Le robot de peinture de toit (figure 2) permet au pulvérisateur (PLV2) un pivotement autour de l'axe X d'un angle d'oscillation β réglé entre deux valeurs extrêmes de 45° et 140° imposées par le cahier des charges fonctionnel.

[Figure 2 « Schéma cinématique de la station » : robot latéral : moteur M2 (pignon-crémaillère, translation X), moteur M3 (poulies-courroie, translation Z), moteur de pivotement MP (pivotement α de PLV1) ; robot de toit : moteur M4 + mécanisme de pivotement de PLV2 (oscillation β).]

### 2. Fonctionnement

**2.1. Description temporelle.** A l'état initial, la cabine étant placée sur le convoyeur, le pulvérisateur PLV1 est en haut et en position arrière et le compteur C étant initialisé à zéro.
- L'action sur le bouton "Dcy" permet l'avance de la cabine jusqu'au capteur S1.
- L'action sur S1 provoque l'avance du pulvérisateur PLV1.
- L'action sur le capteur pa provoque le fonctionnement du pulvérisateur et sa descente.
- L'action sur le capteur pb entraine le fonctionnement du pulvérisateur et sa montée.
- Une fois le capteur ph est actionné, le pulvérisateur recule jusqu'au capteur pr, ce qui provoque la validation du compteur C et l'avance de la cabine.
- Après 20 pas d'avance de la cabine (N = 1), si le capteur S1 est encore actionné, le cycle de peinture latérale recommence par la mise à zéro du compteur C et l'avance du pulvérisateur PLV1. Si non, la cabine avance jusqu'au capteur S2.
- Dès que le capteur S2 est actionné, le pulvérisateur PLV2 fonctionne et la cabine continue à avancer.
- La fin du cycle de peinture est obtenue dès que le capteur S2 n'est plus actionné.

**2.2. Positions des pulvérisateurs** [Figure 3 : haute ph = 1, pb = 0 ; basse ph = 0, pb = 1 ; avant pa = 1, pr = 0 ; arrière pr = 1, pa = 0.] N.B : le nombre de pas d'avance de la cabine est prédéterminé selon la largeur de la bande à peindre par PLV1 ; la peinture des faces avant et arrière n'est pas étudiée ; le réglage des capteurs S1 et S2 optimise la quantité de peinture ; les deux robots latéraux sont identiques.

**2.3. Entrées**

| Désignation | Fonction |
|---|---|
| Dcy | Débuter un cycle de peinture |
| S1 | Détecter une cabine devant le pulvérisateur PLV1 |
| S2 | Détecter une cabine au-dessous du pulvérisateur PLV2 |
| pa et pr | Détecter les positions avant et arrière du pulvérisateur PLV1 |
| ph et pb | Détecter les positions haute et basse du pulvérisateur PLV1 |
| Cpi | Détecter l'avance d'un pas du convoyeur |
| N | N = 1 après 20 pas d'avance du convoyeur |

**2.4. Sorties**

| Actionneur | Préactionneur | Fonction |
|---|---|---|
| Moteur asynchrone triphasé M1 | KM1 | Avancer la cabine |
| Moteur à courant continu M2 | KM2 | Avancer le pulvérisateur PLV1 |
| Moteur à courant continu M2 | KM3 | Reculer le pulvérisateur PLV1 |
| Electrovanne EV1 | KA1 | Pulvériser le produit de peinture PLV1 |
| Moteur à courant continu M3 | KM4 | Descendre le pulvérisateur PLV1 |
| Moteur à courant continu M3 | KM5 | Monter le pulvérisateur PLV1 |
| Electrovanne EV2 | KA2 | Pulvériser le produit de peinture PLV2 |

EN.C : variable de sortie associée à l'étape 41 utilisée pour valider le compteur C.

**2.5. Fonctionnement du robot de toit.** Le mécanisme du robot, représenté en 3D et sur le dessin d'ensemble page 7/7, transforme le mouvement de rotation continu du moteur électrique M4 en un mouvement oscillant (rotation alternative) de l'axe (31) porte pulvérisateur (PLV2).
Le mouvement de rotation de l'arbre d'entrée (44) est transformé en mouvement de translation alternative de la bielle à portée sphérique (21) à l'aide d'un système bielle manivelle (44+38, 28).
Le mouvement d'oscillation de l'axe de sortie (31) d'un angle β est assuré par un système bielle et excentrique (18, 16, 14 et 36). L'axe excentré (14) est monté serré dans le plateau (36).
Il est possible de régler l'angle d'oscillation β du pulvérisateur (PLV2) en variant l'excentrique « E » par le déplacement du doigt de réglage (38) par rapport à (44).

[Vue 3D du robot de toit : repères 13, 31, 37, 6, 2, 1, 44.]

### 3. Nomenclature

| Rep | Nb | Désignation | Matière |
|---|---|---|---|
| 1 | 1 | Carter inférieur fixe | Al Si 13 |
| 2 | 1 | Carter supérieur pivotant | Al Si 13 |
| 3 | 2 | Ecrou hexagonal ISO 4032 - M10 | |
| 4 | 1 | Rondelle plate ISO 10673 – Type N - 10 | |
| 5 | 1 | Axe fileté à tête fendu | |
| 6 | 1 | Plat de fermeture | S 235 |
| 7 | 7 | Rondelle plate ISO 10673 – Type N - 5 | |
| 8 | 1 | Bride de liaison support coussinets | Al Cu 4 Mg Si |
| 9 | 1 | Bride de liaison gauche | Al Cu 4 Mg Si |
| 10 | 2 | Coussinet | Cu Sn 12 P |
| 11 | 1 | Tube carter | |
| 12 | 1 | Bride de liaison droite | Al Cu 4 Mg Si |
| 13 | 1 | Carter cylindrique | |
| 14 | 1 | Axe excentré | |
| 15 | 4 | Vis à tête cylindrique à six pans creux ISO 4762 - M5-50 | |
| 16 | 1 | Chape mâle | C 45 |
| 17 | 2 | Goupille cylindrique ISO 8734 - 2x16 | |
| 18 | 1 | Bielle rotule | C 45 |
| 19 | 1 | Cale de réglage | |
| 20 | 1 | Fermeture rotule | |
| 21 | 1 | Bielle à portée sphérique | |
| 22 | 3 | Vis à tête cylindrique à six pans creux ISO 4762 - M5-30 | |
| 23 | 1 | Goupille cylindrique ISO 8734 - 3x30 | |
| 24 | 1 | Chape femelle | C 45 |
| 25 | 1 | Axe de chape | |
| 26 | 1 | Anneau élastique pour arbre, 4 x 0,4 | |
| 27 | 2 | Coussinet à collerette | Cu Sn 12 P |
| 28 | 1 | Bielle | C 45 |
| 29 | 3 | Vis à tête cylindrique à six pans creux ISO 4762 - M5-18 | |
| 30 | 1 | Axe d'articulation | |
| 31 | 1 | Axe de sortie | 100 Cr 6 |
| 32 | 1 | Support d'axe de sortie | C 45 |
| 33 | 1 | Ecrou hexagonal ISO 4032 - M24 | |
| 34 | 1 | Rondelle plate ISO 10673 – Type S - 24 | |
| 35 | 2 | Coussinet à collerette | Cu Sn 12 P |
| 36 | 1 | Plateau support excentrique | |
| 37 | 1 | Vis à tête moletée | |
| 38 | 1 | Doigt de réglage | C 22 |
| 39 | 1 | Coussinet | Cu Sn 12 P |
| 40 | 1 | Entretoise | |
| 41 | 2 | Anneau élastique pour arbre, 6 x 0,7 | |
| 42 | 1 | Anneau élastique pour alésage, 32 x 1,5 | |
| 43 | 1 | Anneau élastique pour arbre, 12 x 1 | |
| 44 | 1 | Arbre d'entrée | 100 Cr 6 |
| 45 | 2 | Roulement à une rangée de billes à contact radial | |
| 46 | 1 | Support roulements | Al Cu 4 Mg Si |

### 4. Gestion du mouvement d'avance de la cabine

**4.1. Circuit de comptage.** Compteur synchrone à base de deux circuits intégrés 40160 branchés en cascade asynchrone, incrémenté par le capteur Cpi, validé par X41, remis à zéro par X40 ou X42.

| CET | CEP | PE barré | MR barré | Fonction |
|---|---|---|---|---|
| 1 | 1 | 1 | 1 | Comptage |
| X | X | X | 0 | Remise à zéro |
| 0 | X | 1 | 1 | Sans changement |
| X | X | 0 | 1 | Prépositionnement |

C.I 40160 : compteur décimal (modulo 10). CEP : validation de comptage ; CET : validation de comptage et de retenue ; 3CT=9 : sortie de mise en cascade (front descendant au passage de 9 à 0). [Brochage : CEP 7, CET 10, PE 9, CP 2, MR 1, 3TC=9 15, A 3, B 4, C 5, D 6, Q0 14, Q1 13, Q2 12, Q3 11.]

**4.2. Programmation du comptage.** Le capteur infrarouge (Cpi) délivre une information logique à chaque pas d'avance. Il incrémente le compteur quand celui-ci est validé par l'étape 41 (EN.C = CEP = CET = 1).

[Grafcet : 40 (MR) —X3— 41 (EN.C) —N— 42 (MR) —X4— 40. Schéma PIC16F876A : X3 → RA0, X4 → RA1, capteur → RA4/T0CKI, RA5 → MR ; RB0–RB3 → afficheur dizaines ; RC0–RC3 → afficheur unités.]

Document constructeur PIC 16F876A (ADCON1, ADFM = 1) :

| PCFG3..0 | AN4/RA5 | AN3/RA3 | AN2/RA2 | AN1/RA1 | AN0/RA0 | VREF+ | VREF− |
|---|---|---|---|---|---|---|---|
| 0000 | A | A | A | A | A | VDD | VSS |
| 0100 | D | A | D | A | A | VDD | VSS |
| 011X | D | D | D | D | D | VDD | VSS |
| 0110 | D | D | D | D | A | VDD | VSS |

A : analogique ; D : numérique ; VDD = VCC = 5 V ; VSS = GND = 0 V. [sic : les lignes 011X et 0110 se recouvrent]

**4.3. Moteur d'entrainement du convoyeur (M1).** a- Moteur asynchrone triphasé à cage, réseau triphasé équilibré 230/400V ; 50 Hz. Facteur de puissance cos φ = 0,77. On néglige toutes les pertes sauf les pertes joules rotoriques. Le moteur est commandé par un contacteur tétrapolaire associé à un relais thermique. [sic : le dossier réponses demande un contacteur tripolaire]

[Figure : TU(n) et TR(n) en N·m, n de 0 à 1000 tr/min ; TR constant = 15 N·m ; TU part d'environ 33 N·m, maximum environ 42 N·m vers 750 tr/min, s'annule à 1000 tr/min (valeurs LUES sur la courbe).]

b- Moteurs asynchrones à 6 pôles (IP 55 - 50Hz – Classe F - ΔT 80 K 230VΔ / 400VY – S1) :

| Référence | PN (kW) | nN (tr/min) | TN (Nm) | IN (A) | cos φ | η % |
|---|---|---|---|---|---|---|
| FLS 100LK | 1,5 | 955 | 15 | 3,5 | 0,77 | 78,3 |
| FLS 112M | 2,2 | 960 | 22 | 5,2 | 0,76 | 80,0 |
| FLS 132S | 3 | 953 | 30 | 6,9 | 0,78 | 81,9 |

c- Relais thermiques TeSys D :

| Zone de réglage (A) | Fusible aM (A) | Référence |
|---|---|---|
| 1,6 … 2,5 | 4 | LRD 07 |
| 2,5 … 4 | 6 | LRD 08 |
| 4 … 6 | 8 | LRD 10 |

Contacteurs TeSys d, AC-3 :

| P (kW) 400/415 V | IN (A) | P (kW) 440 V | IN (A) | Référence |
|---|---|---|---|---|
| 0,75 | 2 | 1,1 | 2,37 | LC1 D09 •• |
| 1,5 | 3,5 | 1,5 | 3,06 | LC1 D09 •• |
| 5,5 | 11 | 5,5 | 10,4 | LC1 D12 •• |

### 5. Circuit de positionnement angulaire des pulvérisateurs latéraux

[Figure : A.L.I1 puis A.L.I2 (R1 réglable, R2 en réaction sur l'entrée +), transistors Q1/Q2, relais KA3/KA4 (+24V), moteur MP (bornes A, B), potentiomètre ; cycle d'hystérésis de l'A.L.I 2 (±Vsat, seuils V− et V+ ; échelle 1 carreau : 1 V en abscisse, 3 V en ordonnée).]

Le curseur du potentiomètre est lié à l'axe du moteur MP qui assure le pivotement de PLV1 d'un angle α entre −45° et +45°. Le potentiomètre délivre −9V pour α = −45° et +9V pour α = +45°. Les deux A.L.I sont supposés parfaits.

### Dessin d'ensemble (page 7/7) — STATION DE PEINTURE DE CABINES, ROBOT DE PEINTURE DE TOIT, échelle 3:4

[Figure : coupes A-A (plan y-z), B-B (plan x-z), C-C (à travers l'arbre d'entrée), détail F (3:2), deux vues 3D. De gauche à droite dans A-A et B-B : boitier (carter inférieur 1 fixe, carter supérieur 2 articulé sur l'axe 30, à gauche en bas) ; arbre d'entrée 44 (axe suivant y, sortant vers le bas du boitier) dans le support 46 (vis 29), porté par deux roulements 45 (entretoise 40, anneaux 42 et 43) ; au-dessus, le plateau de 44 reçoit le doigt de réglage 38, bloqué par la vis moletée 37 ; la bielle 28 (coussinet 39) relie 38 à la chape femelle 24 (axe 25, coussinets 27, anneau 26) ; 24 est goupillée (23) sur la bielle 21 ; 21 traverse les deux coussinets 10 logés dans la bride 8, puis porte à droite la sphère de la rotule (fermeture 20, cale 19) de la bielle rotule 18 ; 18 est goupillée (17) à la chape mâle 16 ; 16 est articulée sur l'axe excentré 14, monté dans le plateau 36, lui-même goupillé sur l'axe de sortie 31 (axe suivant x) ; 31 tourne dans les deux coussinets 35 du support 32, fixé au carter cylindrique 13 par l'écrou 33 (rondelle 34). Tube 11 entre les brides 9 (gauche) et 12 (droite) ; vis 22 (bride 8 sur le boitier) et 15 (carter 13 sur 12). En haut du boitier : axe fileté 5 (rondelle 4, écrous 3) portant le plat de fermeture 6, qui verrouille le carter 2.
NB imprimé : « Le boitier de roulement (46) n'est pas représenté coupé volontairement et la vis (15) est ramenée dans le plan de coupe. » « Les pièces liées au bâti ne sont pas représentées en 3D. »
[sic : dans la coupe C-C, le repère 41 (anneau élastique pour arbre dans la nomenclature) pointe sur le bord du carter]]

## Partie A — Génie mécanique

L'étude se limite aux mouvements des robots latéraux et du robot de toit. Pendant le recouvrement d'un côté latéral, PLV1 se déplace en translation suivant les axes X et Z, et pivote d'un angle (α = ±45°) autour de l'axe Y. Pendant le recouvrement du toit, le robot pivote les pulvérisateurs (PLV2) d'un mouvement alternatif de rotation d'un angle (β) autour de l'axe X.

### 1. Analyse fonctionnelle

**1.1** D'après le schéma cinématique de la station (page 2/7) et le dessin d'ensemble du robot de toit (page 7/7), compléter le diagramme FAST descriptif de la fonction principale **FP : Recouvrir totalement en peinture la cabine**.

| Fonction | Composants/Processeurs (noms et repères) | Étiquette de la case à remplir |
|---|---|---|
| FT1 : Recouvrir en peinture un côté latéral de la cabine | Robot latéral | (donné) |
| FT11 : Déplacer le pulvérisateur (PLV1) suivant l'axe X | …… | [faisable] |
| FT12 : …… | Poulies et courroie | [faisable] |
| FT13 : Orienter le pulvérisateur (PLV1) d'un angle (α) | Bol de pulvérisation | (donné) |
| FT2 : Recouvrir en peinture le toit de la cabine | Robot de toit | (donné) |
| FT21 : Animer en rotation continue l'arbre (44) | Moteur M4 | (donné) |
| FT211 (sous FT21) : Guider l'arbre d'entrée (44) en rotation | …… | [dessin indispensable] |
| FT22 : …… | Doigt (38), vis moletée (37), bielle (28) et chape (24) | [faisable] |
| FT221 (sous FT22) : Régler l'angle d'oscillation (β) | …… | [faisable] |
| FT222 (sous FT22) : …… | Coussinets (10) | [dessin indispensable] |
| FT23 : Transformer la translation alternative de la bielle (21) en rotation alternative de l'axe (31) | …… | [faisable] |
| FT231 (sous FT23) : …… | Coussinets (35) | [dessin indispensable] |

**1.2 Réglage de l'excentrique (E).** Compléter le graphe explicatif du réglage de l'excentrique (E) (voir dessin d'ensemble). [dessin indispensable]

Pivoter (5) pour libérer (6) → …… → …… → …… → Serrer la vis moletée (37) → …… → Pivoter (5) pour verrouiller (6).

**1.3** Compléter le tableau par la forme et/ou l'élément, avec son repère, réalisant les assemblages. [dessin indispensable]

| Assemblage | Mise en position | Maintien en position |
|---|---|---|
| (46)/(1) | …… | …… |
| (38)/(44) | …… | …… |

### 2. Etude cinématique

**2.1 Schéma cinématique.** Se référer au dessin d'ensemble et compléter le schéma cinématique du robot de toit suivant le plan (x, z). [dessin indispensable]

[Figure : bâti en bas. De gauche à droite : manivelle d'entrée (ω44, rotation continue, liaison déjà dessinée avec le bâti) ; cercle à compléter entre la manivelle et 28 ; cercle à compléter entre 28 et 21 ; cercle à compléter entre 21 et le bâti ; rotule dessinée entre 21 et (16+18) ; liaison dessinée entre (16+18) et (31+36) ; cercle à compléter en haut à droite entre (31+36) et le bâti (ω31, rotation alternative). Repère : x vers le bas, z vers la droite.]

**2.2 Vérification de l'angle d'oscillation β.** L'angle d'oscillation β du pulvérisateur de toit est réglable suivant la valeur de l'excentrique « E ». Sur les figures 1 et 2, on propose deux valeurs extrêmes de l'excentrique E1 = OA1 = OA2 et E2 = OA3 = OA4.

**a.** Représenter graphiquement pour chaque position de la manivelle OA les positions des points B, C et D relatives aux points A1, A2, A3 et A4 et déduire la valeur minimale de l'angle β dans le premier cas et sa valeur maximale dans le deuxième cas. βmini = …… ; βMaxi = …… [dessin indispensable]

[Figures 1 et 2 : manivelle OA (44) autour de O, bielle AB (28), bielle 21 (BC, horizontale sur la ligne O-E), rotule en C, bielle CD (16+18), manivelle ED (14+31+36) autour de E ; A1 à droite de O, A2 à gauche (figure 1) ; A3 à droite, A4 à gauche (figure 2). A est dessiné au-dessus de O, D en dessous de E ; O, B, C, E sont alignés. Aucune longueur n'est imprimée. Coordonnées MESURÉES (pixels de la page rendue à 1240 px de large, figure 1 puis figure 2) : O (196 ; 1551) / (176 ; 300) ; A1 à 37 px de O ; A3 à 53 px de O ; B (390 ; 1551) / (378 ; 299) ; C (785 ; 1549) / (767 ; 299) ; E (1092 ; 1551) / (1073 ; 298) ; D (1082 ; 1613) / (1064 ; 362).]

**b.** Vérifier si les valeurs de β imposées par le cahier de charges fonctionnel sont respectées. [dessin indispensable : dépend des tracés de a]

### 3. Etude en flexion du doigt de réglage (38)

On assimile le doigt de réglage (38) à une poutre cylindrique creuse soumise à une charge ||FB|| = 150 N (figure a).

[Figure a : poutre AC encastrée en A (à gauche), FB verticale vers le BAS en B ; AB = 12, BC = 9 (unité non imprimée) ; sens positif des moments : sens trigonométrique. Section : couronne de diamètre extérieur ØD, intérieur Ød. Figure b : axes (x, y) pour les actions ; figure c : diagramme Mf(x), « Echelle : 10mm → 1Nm ».]

**3.1** Isoler la poutre AC, mettre en place les actions mécaniques puis calculer celles en A (figure b). ||MA|| = …… ; ||RA|| = …… [faisable]

**3.2** Calculer les moments fléchissants le long de la poutre puis tracer sur la figure c le diagramme correspondant. [faisable]

**3.3** Déduire ||MfMax||. [faisable]

**3.4** On donne Rp = 80 N/mm² et D = 2d.
- **a.** Déterminer la valeur de Dmin pour que la poutre résiste en toute sécurité. [faisable]
- **b.** Déduire la valeur de dMax. [faisable]

### 4. Cotation fonctionnelle

Tracer la chaîne de cotes minimale relative à la condition Amini. [dessin indispensable]

[Figure : dessin partiel (2, 37, 28, 38, 1, 45', 40, 46, 45, 42, 43, 44). Amin (flèche vers la droite) : jeu axial entre la face droite du plateau de l'arbre 44 (à gauche) et la face gauche du support 46 (à droite), MESURÉ sur le tracé.]

### 5. Dessin de définition

On donne la représentation en 3D de la chape femelle (24) et sa vue de face en coupe A-A. Compléter à l'échelle du dessin la représentation de la chape (24) par : **a.** la vue de gauche ; **b.** la vue de dessus ; **c.** la section sortie B-B. [dessin indispensable]

## Partie B — Génie électrique

### 1. Etude du grafcet synchronisé

En se référant aux pages 1/7 à 3/7 et au grafcet de coordination donné, compléter les tâches 1, 2 et 3. N.B : le moteur MP n'est pas pris en compte.

[Figure — Coordination : 0 —Dcy . pr . ph— 1 (// Enclencher tâche 1) —X12— 2 (// Enclencher tâche 2) —X25— 3 (// Activer étapes 13 et 41) —X42— 4 (reprise vers 2 : X19) —X14— 5 (// Activer étape 15) —X16— 6 (// Activer étapes 17 et 31) —X18— 7 (// Activer étape 32) —X32— 0. Tâche 1 « avancer la cabine » : 10 —……— 11 (……) —S1— 12 —……— 13 (……) ; divergence : S1.X4 → 19 —X2— (retour vers 12) ; NON S1.X4 → 14 —……— 15 (……) —S2— 16 —……— 17 (……) —NON S2— 18 —X7— 10. Tâche 2 « pulvériser les surfaces latérales » : 20 —……— 21 (……) —pa— 22 (KM4, ……) —……— 23 (KM5, ……) —……— 24 (KM3) —……— 25 —X3— 20. Tâche 3 « pulvériser le toit » : 30 —……— 31 (KA2) —……— 32 —……— 30. Tâche 4 « compter les pas » : 40 (MR) —X3— 41 (EN.C) —N— 42 (MR) —X4— 40.]

### 2. Comptage des pas d'avance

**2.1** Compléter le schéma (deux 40160 dizaines et unités, afficheurs, porte NON-OU sur X40 et X42, X41, Cpi, LED) : a. validation ; b. remise à zéro (étape 40 ou 42) ; c. incrémentation et cascade ; d. LED allumée lorsque N = 1 (20 pas).

**2.2** Compléter le programme (PIC 16F876A). N.B : les quatre premières broches des ports B et C et la broche RA5 sont en sorties ; les autres broches non connectées des ports A, B et C sont en entrées.

```
program tache_4;                                   // Entête du programme
const code7seg: array[10] of byte
=($0,$1,$2,$3,$4,$5,$6,$7,$8,$9);var              // Code correspondant à l'affichage
   unite : byte; dizaine : byte;                   // Unités et dizaine, types octets
   X3: sbit at RA0_bit; X4: sbit at RA1_bit;       // X3 et X4 types bit sur RA0 et RA1
   MR: sbit at RA5_bit;                            // S42 : type bit, sur RA5   [sic]
   N :………;                                         // N : variable comptage type bit
   X40,X41,X42:………;                                // X40, X41 et X42 : type bit
Procedure affichage;                               // Procédure d'affichage
   ………                                             // Début
   unite:= TMR0 mod 10;  dizaine:= TMR0 div 10;    // Unité et dizaine
   Portc:= code7seg[unite];                        // Affectation du port des unités
   Portb:= code7seg[dizaine];                      // Affectation du port des dizaines
   ………;                                            // Fin
begin                                              // Configuration des registres tris
   trisA:= ………;                                    // Configuration du port A
   trisB:=………;trisC:=………;                          // Configuration des ports B et C
   ADCON1: =………;                                   // Port A numérique
   OPTION_REG := $E8;                              // Compteur à front montant sur RA4
   TMR0:=………;                                      // TMR0 ← 0
   PortB:=………;PortC:= ………;                         // Port B ← 0 ; Port C ← 0
   N:=………;                                         // N ← 0
   ……………                                           // X40 ← 1 ; X41 ← 0 ; X42 ← 0
   ……………                                           // Boucle Tant que
begin                                              // Début
   ………;                                            // Appel de la procédure affichage
   X40 := ………;                                     // Equation de l'étape 40
   X41 := ………;                                     // Equation de l'étape 41
   X42 := ………;                                     // Equation de l'étape 42
   ……………;                                          // Si TMR0 = 20 alors N←1 sinon N←0
   if ((X40=1) OR (X42=1)) then TMR0:=0;           // Remise à zéro de TMR0
   ……………;                                          // Equation de la sortie MR
………; ……… .                                          // Fin tant que ; Fin programme
```

### 3. Etude du moteur M1

**3.1** A partir de TU(n) et TR(n), remplir le tableau (expression, valeur et unité) : point de fonctionnement (couple utile TU, vitesse n), vitesse de synchronisme ns, puissance utile Pu, rendement η, courant en ligne I.

**3.2** a. Choisir la référence du moteur et relever Pn, nn, Tn, In. b. Choisir le contacteur tripolaire et le relais thermique tripolaire.

### 4. Circuit de détection du sens de rotation

**4.1** a. Régime de fonctionnement de l'A.L.I.2 et fonction réalisée. b. Valeurs de V+, V−, +Vsat (+VCC), −Vsat (−VCC). c. Expressions de V+ et V− en fonction de R1, R2 et Vsat. d. R1 si R2 = 10KΩ.

**4.2** Compléter :

| Vs | Q1 | Q2 | KA3 | KA4 | Sens du courant dans MP (A vers B / B vers A) |
|---|---|---|---|---|---|
| +Vsat | Saturé | Bloqué | | | |
| −Vsat | Bloqué | Saturé | | | |
