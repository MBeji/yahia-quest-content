---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2021
type_session: controle
page: "https://examens.tn/fr/bac-sciences-techniques-2021-examen-rattrapage-815/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMjY0MTgucGRm"
consulte_le: 2027-01-02
sha256: 4ee71e1567f37c73c147b7714ead1951233cb796c6b1c2fcf733145ecb43d90f
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2021 · Session de contrôle · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **SYSTEME DE FABRICATION DE CARTONS ONDULÉS**.

## Dossier technique

### 1. Présentation
Le système de fabrication (figure 1) permet la production de cartons ondulés qui seront destinés à la fabrication de boîtes d'emballage de différents produits fragiles (verrerie, médicament …etc.).

[Figure 1 : vue en perspective, quatre postes.
- « Poste de fabrication de bandes cannelées » : rouleau R1, cylindres cannelés, moto-réducteur M1 (courroies), bande cannelée.
- « Poste d'assemblage et d'entraînnement » [sic] : rouleau R2 (bande lisse supérieure), rouleau R3 (bande lisse inférieure), cylindres d'injection de la colle, cylindre d'entraînnement [sic], moto-réducteur M2, puis four de séchage.
- « Poste de découpage » : cisaille, moto-réducteur embrayage frein M4, capteur S1 (cisaille), bandes séchées.
- « Poste d'empilement et d'évacuation » : capteurs S2 et S3, rampe inclinée, carton ondulé, palette, tapis roulant T (« Arrivée des palettes vides », « Vers l'évacuation ») entraîné par le moto-réducteur frein M3, capteur Sp, vérin C1.
- Bouton m. Détail : carton = bande cannelée entre deux bandes lisses.]

### 2. Description du système
Le système de fabrication de cartons ondulés comprend :
- un poste de fabrication de bandes cannelées permettant de réaliser des cannelures sur une bande déroulée du rouleau de papier (R1). Le déroulement est assuré par deux cylindres cannelés entraînés par le moto-réducteur M1 ;
- un poste d'assemblage composé de deux cylindres, mus par le moto-réducteur M2, entrainant les deux bandes lisses et la bande cannelée. Il est composé aussi de deux autres cylindres d'injection de la colle assurant le collage de ces trois bandes ;
- un four de séchage des bandes assemblées ;
- un poste de découpage des bandes assemblées en plaques dimensionnées (40×60cm) appelées cartons ondulés. Cette opération est assurée par une cisaille actionnée par le moteur M4 ;
- un poste d'empilement et d'évacuation des cartons ondulés dans des palettes de capacité variable. L'évacuation d'une palette est obtenue par la sortie puis la rentrée de la tige du vérin (C1).

[Schéma-bloc : Rouleau R1 → « Réaliser des cannelures » → bande cannelée → « Assembler et avancer » (reçoit aussi Rouleau R2 et Rouleau R3) → bande ondulée → « Sécher » → bandes séchées → « Découper la bande » → carton ondulée [sic] → « Empiler et évacuer » → palette évacuée.]

### 3. Fonctionnement du système
**Etat initial du système :**
- le four fonctionne en permanence et la température de séchage est atteinte (Th = 1) ;
- le moteur M4 entrainant la cisaille fonctionne en permanence ;
- le dispositif de découpage est débrayé (KA1 = 0) et la cisaille est en position haute (S1 = 1) ;
- la tige du vérin d'évacuation (C1) est rentrée. Les capteurs ℓ10 et ℓ11 ne sont pas représentés ;
- les trois rouleaux R1, R2 et R3 sont détectés respectivement par les capteurs Sb1, Sb2 et Sb3 (non représentés). Les bouts des trois bandes de carton sont introduits manuellement.

Les conditions initiales sont désignées par la variable CI = Sb1 . Sb2 . Sb3 . S1 . ℓ10 . Th

**Cycle de fonctionnement :**
L'opérateur fixe le nombre de cartons ondulés à préparer (N1).
- une impulsion sur le bouton de mise en marche (m) provoque l'amenage d'une palette vide par le tapis roulant (T) détectée par le capteur Sp ;
- l'action sur le capteur Sp provoque simultanément : la préparation de la bande cannelée ; l'assemblage et l'avance de la bande cannelée et des deux bandes lisses d'une longueur détectée par le capteur S2 ;
- le découpage de la bande ondulée est réalisé par la descente et la montée de la cisaille ;
- le carton découpé est récupéré par la rampe inclinée puis empilé par gravité dans la palette ;
- le comptage des cartons découpés est enclenché par un capteur S3 ;
- le cycle se répète automatiquement tant que le nombre de cartons préparés (Nc) est inférieur à N1 et tant que les trois rouleaux ne sont pas encore épuisés ;
- si le nombre de cartons préparés (Nc) dans une palette est égal à N1, le vérin (C1) provoque l'évacuation de cette palette ;
- le système s'arrête si les conditions initiales ne sont pas assurées.

### 4. Choix technologique

| Action | Actionneur | Pré-actionneur | Capteur / information de fin d'action |
|---|---|---|---|
| Amener la palette | Moteur asynchrone triphasé M3 | KM3 | Sp |
| Préparer la bande cannelée | Moteur à courant continu M1 | KM1 | S2 |
| Assembler les bandes et avancer la bande ondulée | Moteur à courant continu M2 | KM2 | S2 |
| Découper la bande ondulée | Bobine de l'embrayage | KA1 | S1 |
| Compter le nombre de cartons ondulés | Compteur | C | N : N = 0 si Nc<N1 ; N = 1 si Nc=N1 |
| Evacuer la palette | Vérin double effet C1 | 12M1 ; 14M1 | ℓ10 (12M1) ; ℓ11 (14M1) |

### 5. Gestion de la température du four électrique
Le contrôle de la température à l'intérieur du four Th est assuré par une carte à base d'A.L.I supposés parfaits (figure 2) de façon qu'elle soit comprise entre 30°C et 60°C. Un capteur "LM35DZ" servant à mesurer cette température et fournir une tension U_Th proportionnelle à la température U_Th = 10⁻³. Th (U_Th en V). La tension U_Th, image de la température est amplifiée par l'A.L.I1 tel que : Av = U1/U_Th = 100. Le relais KA2 commande les résistances chauffantes du four.

[Figure 2 :
- LM35DZ alimenté sous 5V ; sa sortie U_Th sur l'entrée + de A.L.I 1 (alimenté 15V / masse).
- A.L.I 1 non inverseur : R1 = 1 KΩ entre l'entrée − et la masse ; R2 réglable entre la sortie U1 et l'entrée −.
- Diviseur : Vcc = 15V → 3R → nœud V_B → R → nœud V_A → R → masse (courant i).
- U1 passe par R3 = 5 KΩ puis attaque l'entrée − de A.L.I 2 et l'entrée + de A.L.I 3.
- A.L.I 3 : entrée − = V_B, entrée + = U1 ; sortie U_R → entrée R de la bascule.
- A.L.I 2 : entrée − = U1, entrée + = V_A ; sortie U_S → entrée S de la bascule. (A.L.I 2 et 3 alimentés 15V / masse.)
- Sortie Q → R_b → base du transistor T (émetteur à la masse) ; au collecteur, bobine KA2 sous Vcc = 15V avec diode D en parallèle.
- Circuit de puissance : L1, L2, L3 → fusibles F → trois contacts KA2 → trois résistances Rch (reliées en un point commun), « Four de séchage ».]

### 6. Etude du moteur d'entrainement du tapis roulant M3
Le moteur M3 est du type asynchrone triphasé à cage de caractéristiques nominales : **400/690V ; 50Hz ; 1440tr/min.**
On donne, ci-contre, les caractéristiques mécaniques Tu = f(n) et Tr = f(n).

[Figure 3 : axes Tu, Tr (Nm) en fonction de n (tr/min), quadrillage. Graduations imprimées : n = 0, 500, 1000 (5 carreaux pour 500 tr/min) ; couple : 10 (2 carreaux pour 10 Nm) ; un carreau = 100 tr/min et 5 Nm, axes partant de 0 sans interruption. Courbe Tu : part du point A sur l'axe des couples (lu ≈ 59 Nm, juste sous la ligne des 60), à peu près horizontale jusqu'à 200 tr/min, monte jusqu'à un maximum (lu ≈ 99 Nm vers n ≈ 1150 tr/min), puis chute jusqu'au point B sur l'axe des vitesses (lu ≈ 1500 tr/min). Tr : droite issue de l'origine, tracée jusqu'à (1500 tr/min ; ≈ 58 Nm), coupant Tu en (≈ 1400 tr/min ; ≈ 55 Nm), presque sur un nœud du quadrillage (mesures en pixels).]

(lecture : le point d'intersection se lit à ≈ 1400 tr/min, alors que la vitesse nominale imprimée est 1440 tr/min ; ce sont deux régimes différents.)

### 7. Description et fonctionnement du dispositif de découpage
Le dessin d'ensemble de la page 7/7 du dossier technique et la (figure 4) représentent le dispositif de découpage (cisaillage) de la bande ondulée. Il est constitué essentiellement d' :
- un moteur asynchrone triphasé M4 ;
- un embrayage frein à commande électromagnétique non representé [sic] sur la (figure 4) assurant l'accouplement de l'arbre (1) avec l'arbre (15) ou l'arrêt immediat [sic] de ce dernier ;
- un réducteur à un engrenage cylindrique à dentures droites (16,17) et un engrenage cylindrique à dentures hélicoïdales (49,22) adaptant et transmettant le mouvement de rotation de l'arbre (15) à l'arbre (25) ;
- un système bielle manivelle (27,32) transformant le mouvement de rotation de l'arbre (25) en mouvement de translation alternative de l'axe porte-cisaille (33).

[Figure 4 : vue 3D écorchée : axe porte cisaille (33), bielle (32), arbre de sortie (25), roue (22), pignon (16), arbre d'entrée (15), cisaille (40), manivelle (27), pignon arbré (49), couronne (17).]

### 8. Nomenclature

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 6 | Goujon |
| 3 | 1 | Corps |
| 4 | 1 | Bobine KA1 |
| 5 | 1 | Clavette parallèle forme A |
| 6 | 1 | Plateau moteur |
| 7 | 4 | Vis à tête hexagonale M10x20 |
| 8 | 12 | Rivet F/90 |
| 9 | 2 | Garniture |
| 10 | 1 | Frotteur |
| 11 | 2 | Vis à tête hexagonale M10x30 |
| 12 | 1 | Rondelle spéciale |
| 13 | 1 | Disque |
| 14 | 6 | Ressort |
| 15 | 1 | Arbre d'entrée |
| 16 | 1 | Pignon Z16 = 42 dents |
| 17 | 1 | Couronne dentée Z17 = 130 dents |
| 18 | 1 | Bouchon de remplissage |
| 19 | 2 | Rondelle frein |
| 20 | 2 | Ecrou à encoches |
| 21 | 1 | Flasque intermédiaire |
| 22 | 1 | Roue dentée Z22 = 42 dents |
| 23 | 2 | Clavette parallèle forme A |
| 24 | 1 | Flasque réducteur |
| 25 | 1 | Arbre de sortie |
| 26 | 1 | Support cisaille |
| 27 | 1 | Manivelle |
| 28 | 1 | Maneton 1 |
| 29 | 2 | Anneau élastique pour arbre |
| 30 | 1 | Clavette parallèle forme A |
| 31 | 1 | Anneau élastique pour arbre |
| 32 | 1 | Bielle |
| 33 | 1 | Axe porte-cisaille |
| 34 | 1 | Maneton 2 |
| 35 | 2 | Coussinet |
| 36 | 5 | Vis à tête cylindrique à six pans |
| 37 | 2 | Coussinet |
| 38 | 3 | Vis à tête cylindrique à six pans |
| 39 | 1 | Mâchoire pince gauche |
| 40 | 1 | Cisaille |
| 41 | 1 | Mâchoire pince droite |
| 42 | 3 | Rondelle W8 |
| 43 | 8 | Vis à tête cylindrique à six pans |
| 44 | … | Cale de réglage |
| 45 | 1 | Bouchon de vidange |
| 46 | 1 | Corps du réducteur |
| 47 | 1 | Clavette parallèle forme A |
| 48 | 2 | Roulement à rouleaux coniques |
| 49 | 1 | Pignon arbré Z49 = 13 dents |
| 50 | 1 | Bague entretoise |
| 51 | 4 | Roulement de type BC |
| 52 | 1 | Couvercle |
| 53 | 1 | Joint à lèvres |
| 54 | 1 | Support |
| 55 | 1 | Rondelle spéciale |

### 9. Gestion du nombre de cartons ondulés
La gestion du nombre de cartons ondulés est assurée par une carte électronique (figure 5). L'opérateur choisit et fixe le nombre de cartons (N1) à remplir dans chaque palette. Un compteur assure le comptage des cartons préparés (Nc). Un comparateur binaire délivre un signal logique (N) lorsque Nc = N1.

[Figure 5 : « Choix du nombre de cartons à préparer (N1) » → N1 (8 bits) → « Comparateur binaire » ; « Comptage des cartons ondulés préparés » (horloge X24, RAZ par X20) → Nc (8 bits) → comparateur. Sorties Nc>N1, Nc=N1 (→ N), Nc<N1.]

### 10. Extraits du document constructeur
**10.1. Compteur synchrone 4510**

[Figure 6 — brochage : 4510, CTR DIV 10 : MR (CT=0), U/D barré (M1 : U/D̄), CE barré (G2, actif à 0), PL (C3), CP (G1,2+/1,2−, front montant), sortie TC barré ; entrées P0–P3 (3D), sorties Q0–Q3.]
[Figure 6 — chronogramme : MR à 1 au tout début (sorties 0) ; U/D̄ à 1 puis à 0 (pendant l'intervalle « 4 ») ; CE barré à 1 autour du front montant qui sépare les deux « 3 » : ce front est ignoré ; PL à 1, avec P0 = P1 = P2 = 1 et P3 = 0, autour du front qui suit l'état 1 : les sorties passent à 7. Les sorties changent sur les fronts montants de CP (fléchés). États lus sous le chronogramme : 0, 1, 7, 8, 9, 0, 1, 2, 3, 3, 4, 3, 2, 1, 0, 9, 8, 7, 6, 5. TC barré passe brièvement à 0 au début de l'état 9 en comptage, et de la fin de l'état 1 au début de l'état 0 en décomptage ; il vaut 1 ailleurs.]

**10.2. Comparateur binaire 4063** (figure 7)

| A3,B3 | A2,B2 | A1,B1 | A0,B0 | casc. A<B | casc. A=B | casc. A>B | QA<B | QA=B | QA>B |
|---|---|---|---|---|---|---|---|---|---|
| A3 > B3 | x | x | x | x | x | x | 0 | 0 | 1 |
| A3 = B3 | A2 > B2 | x | x | x | x | x | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 > B1 | x | x | x | x | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 > B0 | x | x | x | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 0 | 0 | 1 | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 0 | 1 | 0 | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 = B0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 = B1 | A0 < B0 | x | x | x | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1 < B1 | x | x | x | x | 1 | 0 | 0 |
| A3 = B3 | A2 < B2 | x | x | x | x | x | 1 | 0 | 0 |
| A3 < B3 | x | x | x | x | x | x | 1 | 0 | 0 |

[Brochage 4063 : A0 10, A1 12, A2 13, A3 15, B0 9, B1 11, B2 14, B3 1 ; cascade A>B 4, A=B 3, A<B 2 ; sorties QA>B 5, QA=B 6, QA<B 7.]

### 11. Programmation du grafcet de la tâche 2 par microcontrôleur
Le grafcet de la tâche 2 (page 5/8 du dossier réponse) est traduit en un programme en microPascal Pro implanté dans un microcontrôleur du type 16F877A branché dans la carte électronique ci-dessous.

[Figure 8 : 16F877A, quartz et deux condensateurs sur OSC1/OSC2 ; MCLR : résistance R vers VDD et bouton RAZ vers la masse. Capteurs (contact entre VDD et la broche, résistance R à la masse) : S3 → RB0 (33), S1 → RB1 (34), S2 → RB2 (35). X2 → RB3 (36), X4 → RB4 (37), CI → RB5 (38). Roues codeuses N1 (chiffres « 2 » et « 1 ») sur RC0–RC7 : le chiffre « 2 » sur RC0–RC3, le « 1 » sur RC4–RC7. RD0 (19) → KM1 et KM2 (même broche) ; RD1 (20) → KA1. LCD : RS ← RD2, EN ← RD3, D4–D7 ← RD4–RD7 ; VSS et R/W à la masse, VDD à VDD, VEE sur le curseur du potentiomètre P. Écran d'exemple : « N = 0 Repos / N1 = 12 ».]
VDD = 5V ; VSS = 0V.

Le choix d'un nombre (N1) de cartons par palette est obtenu à l'aide d'une roue codeuse à 2 digits branchée sur le port C. La roue codeuse délivre un code en BCD correspondant à un chiffre décimal choisi par l'opérateur (exemple : N1 = 12 ; PortC ← (0001 0010) BCD).

### Dessin d'ensemble (page 7/7) — Dispositif de découpage, échelle 1:2

[Figure, une coupe ; de droite à gauche :
- Moteur (à droite) et son arbre (1) ; plateau moteur (6) claveté (5) sur (1), arrêté par rondelle et vis (11). Corps (3) portant la bobine (4), assemblé au support (54) et à la bride moteur par goujons (2) ; couvercle-frotteur (10) fixé par vis (7).
- Disque (13) portant deux garnitures (9) rivetées (8), monté coulissant sur le bout de l'arbre d'entrée (15) (lecture : liaison sans clavette repérée, l'aspect du bout d'arbre évoque des cannelures) ; six ressorts (14) logés dans (13), en appui à droite sur la rondelle spéciale (12) fixée en bout de (15) par la deuxième vis (11) : ils poussent (13) vers la gauche, vers le frotteur (10). Dans la position dessinée, la garniture gauche touche (10) et un intervalle reste visible entre la garniture droite et le plateau (6) ; la bobine (4) est de l'autre côté du plateau (6).
- Arbre d'entrée (15), de gauche à droite : écrou à encoches (20) et rondelle frein (19), pignon (16) claveté (23), roulement BC (51), bague entretoise (50), roulement BC (51), gros épaulement de (15). L'écrou serre tout l'empilage (pignon, bagues intérieures, entretoise) contre l'épaulement. Bagues extérieures dans le corps (46) : celle du roulement gauche en regard d'un épaulement du corps, à gauche ; celle du roulement droit arrêtée à droite par le couvercle (52). La rondelle spéciale (55) est serrée entre le corps (46) et le couvercle (52) ; joint à lèvres (53) dans le couvercle.
- Pignon arbré (49), en bas, de gauche à droite : pignon taillé dans l'arbre, qui engrène avec la roue (22) ; roulement à rouleaux coniques (48) dans le flasque intermédiaire (21) ; moyeu de la couronne (17), clavetée (47), qui engrène (denture intérieure) avec (16) ; collerette de (49) ; second roulement (48) dans le corps (46). Le moyeu de (17) est pris entre la bague intérieure gauche et la collerette ; la bague intérieure droite s'appuie sur la collerette. Bagues extérieures arrêtées côté extérieur, à gauche par (21), à droite par (46) (montage en X).
- Arbre de sortie (25) guidé par deux roulements BC (51) dans le flasque réducteur (24) ; à droite roue (22) clavetée (23), rondelle frein (19) et écrou à encoches (20) ; à gauche manivelle (27) clavetée (30), serrée entre l'épaulement de (25) et l'anneau élastique (31). (lecture : autour des deux roulements, l'arbre, les arrêts et les logements ne sont pas dessinés : c'est l'objet de la question 7.)
- Flasque réducteur (24), flasque intermédiaire (21) et corps (46) assemblés par les vis (43), avec des cales de réglage (44) de part et d'autre de (21) ; le corps (46) est posé sur le support (54) ; bouchons (18) en haut, (45) en bas.
- Maneton 1 (28) vissé dans la manivelle, bielle (32) avec coussinets (35), anneaux (29), maneton 2 (34) vissé dans l'axe porte-cisaille (33) ; (33) vertical, guidé par deux coussinets (37) dans le support cisaille (26), fixé au flasque (24) par vis (36). En bas, cisaille (40) serrée entre les mâchoires (39) et (41) par vis (38) et rondelles (42). Vue 3D « Cisaille en 3D ».]

## Partie A — Génie mécanique

(10 points) Se référer au dossier technique pour répondre aux questions suivantes.

### 1. Analyse fonctionnelle

Compléter le diagramme F.A.S.T descriptif relatif à la fonction **FP1 : « Découper les bandes assemblées »**.

| Fonction | Fonction technique | Composant / processeur (nom et repère) |
|---|---|---|
| FT1 | Convertir l'énergie électrique en énergie mécanique | …… |
| FT2 | Transmettre le mouvement de l'arbre moteur (1) à la cisaille (40) | (se décompose) |
| FT21 | …… | Embrayage (4,6,9,13) |
| FT22 | Guider l'arbre d'entrée du réducteur (15) en rotation | …… |
| FT23 | …… | Engrenage (16, 17) |
| FT24 | Guider le pignon arbré (49) en rotation | …… |
| FT25 | Transmettre le mouvement de rotation du pignon arbré (49) à l'arbre de sortie du déducteur [sic] (25) | …… |
| FT26 | Guider l'arbre de sortie du réducteur (25) en rotation | Roulements BC (51) |
| FT27 | Transformer le mouvement de rotation de l'arbre (25) en mouvement de translation alternative de l'axe porte cisaille (33) | …… |
| FT271 (sous FT27) | Guider en rotation la bielle (32) par rapport au maneton (28) | Coussinets (35) |
| FT272 (sous FT27) | Guider en rotation la bielle (32) par rapport au maneton (34) | …… |
| FT26 [sic : numéro répété] | …… | Coussinets (37) |

### 2. Étude de l'embrayage frein

**2.1.** Donner le type de l'embrayage (cocher la bonne réponse) : instantané ☐ ; progressif ☐.

**2.2.** Quel est le type de commande de l'embrayage ?

**2.3.** Quel est ou quels sont le(s) élément(s) qui créent l'effort presseur pour l'embrayage ?

**2.4.** Quel est ou quels sont le(s) élément(s) qui créent l'effort presseur pour le freinage ?

**2.5.** Dans quelle position le mécanisme est-il représenté sur dessin d'ensemble ? (Cocher la bonne réponse) Position embrayée ☐ ; Position freinée ☐.

### 3. Schéma cinématique

**3.1.** Compléter le schéma cinématique partiel du mécanisme de transformation de mouvement ci-contre par les symboles normalisés.

**3.2.** En se référant au diagramme FAST de la question 1, indiquer sur le schéma cinématique les fonctions techniques demandées.

[Figure : schéma partiel. Bâti (hachures à gauche et en bas). (33) vertical, terminé en bas par le symbole de la cisaille ; un cercle pointillé à compléter entre (33) et le bâti de gauche. Un deuxième cercle à compléter entre (33) et le bas de la bielle (barre verticale). En haut de la bielle, liaison pivot déjà dessinée avec la manivelle (27), encadrée « FT….. ». Un troisième cercle à compléter entre (27)/arbre de la roue (22) et le bâti du bas. Roue (22) engrenant avec le pignon de (49) : engrènement encadré « FT….. » ; liaison pivot de (49) avec le bâti déjà dessinée, encadrée « FT….. ».]

### 4. Cotation fonctionnelle

**4.1.** Tracer la chaine de cotes relative à la condition « A » entre (16) et (46).

**4.2.** Ecrire les équations de A_Maxi et A_mini relatives à la condition « A ».

A_Maxi = …… ; A_mini = ……

[Figure : demi-coupe autour de l'arbre (15) avec les repères 46, 18, 17, 19, 20, 16, 51', 50, 51, 55, 52, 53, 15. La condition A, flèche orientée vers la droite, va de la face droite de la denture de (16) (trait de gauche, qui est aussi celle de (17)) à la face intérieure en regard du corps (46) (trait de droite, dévié pour être lisible). Une autre condition, « Jeu », flèche vers la droite, est déjà tracée en haut : entre l'épaulement du corps (46) (trait de gauche) et la face gauche de la bague extérieure du roulement (51') (trait de droite, dévié) ; les deux faces sont confondues sur le dessin. De gauche à droite sur (15) : écrou (20), rondelle (19), pignon (16), roulement (51'), entretoise (50), roulement (51), épaulement de (15) ; à droite, couvercle (52) contre la bague extérieure de (51), cale (55) entre (46) et (52). Aucune valeur imprimée.]

### 5. Etude cinématique

Pour avoir un découpage correct des bandes, le cahier de charges fonctionnel impose une vitesse tangentielle du maneton (28) : [0,55 m/s ≤ V28 ≤ 0,65 m/s] (voir figure ci-contre).
Sachant que le moteur M4 a une vitesse motrice Nm = 1440 tr/min.

[Figure : cercle représentant la manivelle (27), maneton (28) au sommet, rayon R27 du centre à l'axe du maneton, vecteur V28 horizontal vers la gauche.]

**5.1.** Calculer le rapport global rg du réducteur du mécanisme de découpage. rg = ……

**5.2.** Calculer la vitesse de rotation N25 de l'arbre de sortie du réducteur (25). N25 = …… tr/min

**5.3.** Déduire la vitesse angulaire ω25 de l'arbre (25). ω25 = …… rd/s

**5.4.** En se référant au dessin d'ensemble, calculer la vitesse tangentielle V28 (vecteur) du maneton (28). ‖V28‖ = …… m/s

**5.5.** Vérifier si la condition imposée par le cahier de charges est respectée.

(lecture : aucune valeur de R27 n'est imprimée, ni dans le dossier technique ni dans le dossier réponses ; il se mesure. Sur la figure de la question 7, à l'échelle 1:1 (page 4/8 du dossier réponses), la distance entre l'axe du trou du maneton (28) dans la manivelle (27) et l'axe de l'arbre (25) est lue ≈ 39 mm. Sur le dessin d'ensemble, dans le PDF au format A4, elle mesure ≈ 14,2 mm ; ce dessin y est réduit dans un rapport ≈ 0,72 par rapport à l'échelle 1:2 imprimée (comparaison de l'entraxe des roulements (51) sur les deux figures), ce qui donne encore R27 ≈ 39 mm. Ne pas appliquer l'échelle 1:2 directement aux 14,2 mm.)

### 6. Etude du maneton (34) à la flexion

Le maneton (34) est assimilé à une poutre cylindrique pleine en acier ayant une résistance élastique à la traction ou à la compression Re = 200N/mm². Cette poutre est encastrée en A et soumise à une charge verticale F32 = 200N en B. (voir Fig. a).
On donne AB = 26mm et le coefficient de sécurité s = 3.

[Figure : Fig. a : repère (x, y), sens positif de rotation indiqué (+), encastrement en A à gauche, poutre horizontale jusqu'à B, F32 verticale vers le bas en B. Fig. b : axes vierges T (y) en fonction de x, repère en B. Fig. c : axes vierges Mf en fonction de x.]

**6.1.** Isoler la poutre AB et représenter sur la (fig. a) les actions mécaniques en A puis les calculer.

**6.2.** Calculer les efforts tranchants le long de la poutre.

**6.3.** Représenter sur la (fig. b) le diagramme des efforts tranchants. Echelle : 1mm → 10N.

**6.4.** Calculer les moments fléchissants le long de la poutre.

**6.5.** Représenter sur la (fig. c) le diagramme des moments fléchissants. Echelle : 1mm → 0,5Nm.

**6.6.** Déduire le moment fléchissant maximum.

**6.7.** Déterminer le diamètre minimal d34 du maneton pour qu'il résiste en toute sécurité. d34mini = ……

### 7. Conception

La fonction FT26 : « Guider l'arbre de sortie du réducteur (25) en rotation », est réalisée par deux roulements à une rangée de billes de type BC (51).

**7.1.** Compléter à l'échelle 1:1 le montage des roulements réalisant cette liaison pivot.

**7.2.** Indiquer les tolérances demandées nécessaires au bon fonctionnement de ce montage.

[Figure : coupe à l'échelle 1:1 (repères 27, 26, 25, 51, 23, 24, 22). Déjà tracés : manivelle (27) clavetée à gauche avec anneau élastique, support (26) et sa vis, flasque (24), les deux roulements (51) posés en place sans leurs arrêts, un joint à lèvre à gauche (côté manivelle), roue (22) clavetée (23) avec rondelle frein et écrou à droite. À compléter : arbre (25) entre les roulements, épaulements et arrêts des bagues, logements dans (24). Quatre lignes de cote « …… » : diamètre extérieur du joint (logement dans (26)), diamètre de l'arbre sous la lèvre du joint, diamètre intérieur du roulement gauche (portée sur l'arbre) et diamètre extérieur du roulement droit (logement dans (24)).]

## Partie B — Génie électrique

(10 points)

### 1. Etude du GRAFCET synchronisé

En se référant aux pages 1/7, 2/7 et 3/7 du dossier technique et au grafcet de la tâche 2, compléter le grafcet de conduite et ceux des tâches 1 et 3.

[Figure — **Grafcet de conduite** : 0 (initiale) —m.CI— 1 (// Tâche 1) —……— 2 (// Tâche 2) —……— 3 (// Tâche 3) —……— 4 —X10 . X20 . X30— retour à 0.]
[Figure — **Tâche 1 : amenage palette** : 10 (initiale) —……— 11 (action ……) —Sp— 12 —……— retour à 10.]
[Figure — **Tâche 2 : préparation, assemblage et découpage** (donnée) : 20 (initiale, C := 0) —X2— 21 (KM1, KM2) —S2— 22 (KA1) —S̄1— 23 —S3 . S1— 24 (C := C+1). Après 24, divergence en OU : « S̄3 . N̄ . CI » → retour à l'étape 21 ; « S̄3 . (N + C̄I) » → 25 —X4— retour à 20.]
[Figure — **Tâche 3 : évacuation palette** : 30 (initiale) —……— 31 (action ……) —……— 32 (action ……) —……— 33 —……— retour à 30.]

Conditions initiales : CI = Sb1 . Sb2 . Sb3 . S1 . ℓ10 . Th

### 2. Gestion de la température du four électrique

Se référer, dans cette partie, au schéma structurel, (Voir dossier technique page 3/7 figure 2).

**2.1.** Exprimer puis calculer la valeur de la résistance R2 à choisir pour que Av = U1/U_Th = 100.

**2.2.** Exprimer puis calculer les valeurs des tensions V_A et V_B sachant que V_CC = 15V.

**2.3.** Analyser le fonctionnement de la carte de gestion de température en complétant le tableau ci-dessous.

| Th(°C) | U_Th(mV) (Amplification) | U1(V) (Amplification) | U_S(V) (Comparaison) | U_R(V) (Comparaison) | S (0 ou 1) (Mémorisation) | R (0 ou 1) (Mémorisation) | Qn+1 (0 ou 1) (Mémorisation) |
|---|---|---|---|---|---|---|---|
| Th<30 | …… | …… | …… | …… | …… | …… | …… |
| 30<Th<60 | 30<U_Th<60 | 3<U1<6 | …… | …… | …… | …… | Qn |
| Th>60 | U_Th>60 | …… | …… | …… | …… | …… | …… |

### 3. Etude du moteur d'entrainement du tapis roulant M3 (page 3/7 du dossier technique)

**3.1.** Déterminer la vitesse de synchronisme (ns) et le nombre de pôles au stator (2p).

**3.2.** Exprimer puis calculer la valeur du glissement (g).

**3.3.** Indiquer le couplage des enroulements statoriques dans les deux cas suivants :
- réseau 230/400V : couplage ……
- réseau 400/690V : couplage ……

**3.4.** Se référer, dans cette question, aux caractéristiques mécaniques Tu = f(n) et Tr = f(n) à la page 3/7 du dossier technique.
- **3.4.1.** Que représente le point A ?
- **3.4.2.** Que représente le point B ?
- **3.4.3.** Déterminer graphiquement les coordonnés [sic] du point de fonctionnement : Tu = …… ; n = ……

### 4. Chaine de commande et de protection du moteur d'entrainement de la cisaille M4

**4.1.** Compléter le schéma du circuit de puissance composé d'un sectionneur à portes fusibles (Q) à commande par levier, d'un contacteur (KM4) et d'un relais thermique (F).

**4.2.** Compléter le schéma du circuit de commande à arrêt prioritaire sachant que la mise en marche est effectuée par un bouton poussoir (Sm) et la mise à l'arrêt est effectuée par un bouton poussoir (Sa).

[Figure : à gauche, circuit de puissance : L1, L2, L3 → zone quadrillée en pointillés à compléter → moteur « M4 3~ ». À droite, circuit de commande alimenté entre L3 (en haut) et L2 (en bas) : un contact « Q » déjà dessiné, puis zone quadrillée à compléter, puis la bobine KM4 reliée au retour L2.]

### 5. Gestion du nombre de cartons ondulés

En se réferant [sic] au schéma synoptique (page 5/7 du dossier technique), compléter le schéma structurel ci-dessous.

[Figure :
- Rail +Vcc et masse à gauche ; bornes X20 et X24 en bas à gauche, à relier (pointillés).
- Deux 4510 : celui du haut sort sur les « Dizaines », celui du bas sur les « Unités » de Nc (Q0–Q3 déjà tracés vers le bus Nc ; dans chaque groupe de quatre fils, Q3 est à gauche et Q0 à droite). Entrées à compléter sur chacun : MR, U/D̄, CE̅, PL, CP, P0–P3 ; sortie TC̅ (celle du 4510 du bas est prolongée en pointillés).
- « Choix du nombre (N1) », sorties B7B6……B0, déjà reliées aux entrées B des deux 4063 (4063 du haut : B3 B2 B1 B0 = B7 B6 B5 B4 de N1 ; 4063 du bas : B3 B2 B1 B0 = B3 B2 B1 B0 de N1).
- Entrées A0–A3 des deux 4063 non reliées au bus Nc (à compléter).
- 4063 du bas : cascade A>B et A<B à la masse, A=B à +Vcc (déjà tracé) ; ses sorties QA>B, QA=B, QA<B partent en pointillés (à relier).
- 4063 du haut : entrées de cascade A>B, A=B, A<B à relier ; sortie QA=B → N.]

### 6. Solution programmée

Se référer à la page 6/7 du dossier technique et au grafcet de la tâche 2 page 5/8 du dossier réponses.
Compléter le programme en mikroPascal Pro du grafcet de la tâche 2 par :
- la déclaration des variables d'étapes du grafcet, des variables d'entrée et celles de sortie ;
- la configuration des registres "TRIS", l'initialisation du port D et des variables d'étapes ;
- les conditions d'activation et de désactivation de chaque étape ;
- les équations des variables externes de sortie et les instructions d'affichage sur "LCD".

```
program TacheDeux                                   // Titre du programme
var                                                 // Variables
X20, ……, ……, ……, ……, …… : ……;                        //Variables d'étapes du GRAFCET : type bit
S1: ……; S2: ……;                                     {Variables d'entrée et de sortie du type bit : Nom,
CI:SBIT at RB5_bit;        X2:SBIT at RB3_bit;       déclaration, branchement et type. Ne pas déclarer S3}
 X4: SBIT at ……         KM1 : SBIT at ……;
 KM2 : SBIT at RD……_BIT ;    KA1 : ……;
N1, Nc: integer; EtatS, N : bit; NbCrP: string[12]; NbCrD: string[12];     //Variables comptage
LCD_RS : sbit at RD2_bit;  LCD_EN : sbit at RD3_bit;    LCD_D4 : sbit at RD4_bit;  LCD_D5
: sbit at RD5_bit;   LCD_D6 : sbit at RD6_bit;    LCD_D7 : sbit at RD7_bit;          {Connexion des broches
LCD_RS_Direction : sbit at TRISD2_bit;  LCD_EN_Direction : sbit at TRISD3_bit;        de l'afficheur LCD }
LCD_D4_Direction : sbit at TRISD4_bit;  LCD_D5_Direction : sbit at TRISD5_bit;
LCD_D6_Direction : sbit at TRISD6_bit;   LCD_D7_Direction : sbit at TRISD7_bit;
begin                                               //DEBUT
trisB:=$……;   trisD:=$ ……;   trisC:=$ ……;           // Configuration des registres TRIS
……                                                  // Initialisation à 0 du portD
LCD_init();        LCD_cmd(_LCD_cursor_off);        // Configuration de l'LCD
LCD_out (1,1,'Nc =');      LCD_out (2,1,'N1 =');    // Affichage des données : N et N1
X20:=…;  X21:=…;  X22:=…; X23:=…; X24:=…; X25:=…;   // Initialisation de X20 à 1, les autres 0 ;
EtatS :=0;          N:=0;          Nc :=0 ;         //Initialisation des variables compteur
While true do                                       // TANT QUE VRAIE FAIRE
begin                                               // DEBUT
N1:=((portc.0+2*portc.1+4*portc.2+ 8*portc.3)+10*(portc.4+2*portc.5+4*portc.6 + 8*portc.7));   {Nombre de cartons
 if ((Button(PORTB, 0, 0, 0) AND NOT(X24)) then EtatS := 1;                                    par palette N1,
 if (EtatS AND Button(PORTB, 0, 0, 1)  AND X24) then begin INC(Nc); EtatS := 0; end;           comptage de Nc
  if (Nc=N1) then N:=1 else N:=0;                                                              et affichage}
inttostr (Nc,NbCrP); LCD_out (1,7,NbCrP); inttostr (N1,NbCrD);   LCD_out (2,7,NbCrD);
If ( (X24 AND  NOT(N) AND CI AND NOT(portb.0) ) OR (X20 AND X2 ) )  then       {Etapes du GRAFCET
begin……                                                               end;     Conditions d'activation
If … X21 ……then    ……                                                 end;     et celles de désactivation
If … X22 ……then ……                                                    end;     de la ou les étapes
if(X23  AND portB.0 AND S1) then  begin  ……                           end;     immédiatement
if ( (X24 AND NOT(portb.0))   AND   (N OR NOT(CI) ) )    then                  précédente(s) ainsi que
   begin              ……;              ……;                            end;     les instructions
If …X25……   then   begin  X20:=… ;  X25:=…  ;                        end;     correspondantes.}
KM1 : = …… ; ……               ……                    //Equation de KM1, KM2 et KA1
if (  X20  ) then begin     Nc:=0;     end;     // SI X20 =1 ALORS DEBUT Nc ← 0 ; FIN ;
if (  X20  ) then LCD_out (1,13, '-Repos-' );   // SI X20 =1 ALORS afficher '-Repos-' ; ligne 1 colonne 13
……                                              // SI X21 =1 ALORS afficher 'preparer' ; ligne 1 colonne 13
……                                              // SI X22 =1 ALORS afficher '-Amener-'; ligne 1 colonne 13
……                                              // SI X23 =1 ALORS afficher '-Couper-' ; ligne 1 colonne 13
……                                              // SI X24 =1 ALORS afficher '-Compter-'; ligne 1 colonne 13
……                                              // SI X25 =1 ALORS afficher 'Palette-' ; ligne 1 colonne 13
end ;        end.                               // Fin de la boucle TANT QUE ; FIN du Programme
```

(lecture : dans le programme, portb.0 désigne S3 (RB0, figure 8) ; l'écran d'exemple de la figure 8 affiche « N = » alors que le programme écrit 'Nc ='. La ligne « if ((Button(PORTB, 0, 0, 0) AND NOT(X24)) then » a une parenthèse ouvrante de trop, et « program TacheDeux » n'a pas de point-virgule : imprimé ainsi. Le commentaire fait afficher '-Amener-' à l'étape 22 et '-Couper-' à l'étape 23, alors que KA1, qui commande le découpage, est l'action de l'étape 22.)

## Rattachement

- A.1 Analyse fonctionnelle : FAST de « Découper les bandes assemblées » → technologie-bac-techniques/16-transmission-palan-electrique (03-analyse-fonctionnelle-micro-tour, 01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non.
- A.2 Embrayage-frein électromagnétique : type, commande, efforts presseurs, position → technologie-bac-techniques/16-transmission-palan-electrique (14-transmission-fraiseuse-universelle, 11-transmission-embrayage-a-disque). Hors programme : non. Questions 2.3 à 2.5 impossibles sans le dessin ou sa description.
- A.3 Schéma cinématique bielle-manivelle → technologie-bac-techniques/16-transmission-palan-electrique (15-transmission-moteur-a-explosion, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Question impossible sans le dessin.
- A.4 Cotation fonctionnelle : condition A → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (07-communication-technique-machine-essai-traction, 05-communication-technique-poupee-mobile). Hors programme : non. Question impossible sans le dessin.
- A.5 Cinématique : rapport de réduction, vitesse du maneton → technologie-bac-techniques/16-transmission-palan-electrique (15-transmission-moteur-a-explosion, 13-transmission-boite-de-vitesses-engrenages-frein). Hors programme : non. 5.4 exige R27, à donner (≈ 39 mm, mesuré).
- A.6 Flexion du maneton (34) : actions en A, T, Mf, diamètre → technologie-bac-techniques/22-grue-d-atelier (18-flexion-banc-d-essai, 19-sollicitations-composees-micro-tour). Hors programme : non. Faisable sans le dessin.
- A.7 Montage de roulements et tolérances → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Question impossible sans le dessin.
- B.1 GRAFCET synchronisé → technologie-bac-techniques/33-grafcet-synchronise. Hors programme : non.
- B.2 Régulation de température : A.L.I non inverseur, comparateurs, bascule RS → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.3 Moteur asynchrone : vitesse, glissement, couplage, point de fonctionnement → technologie-bac-techniques/38-moteur-asynchrone-puissances (37-moteur-asynchrone-constitution-couplage). Hors programme : non.
- B.4 Départ moteur : puissance et commande → technologie-bac-techniques/39-moteur-asynchrone-demarrage-protection. Hors programme : non.
- B.5 Comptage (4510) et comparaison 8 bits (4063) → technologie-bac-techniques/31-compteurs-integres-synchrones (29-additionneur-soustracteur-comparateur). Hors programme : non ; le 4063 n'est pas dans la fiche, mais son document constructeur est fourni (à reprendre dans l'énoncé).
- B.6 Programmation d'un GRAFCET en mikroPascal, LCD → technologie-bac-techniques/33-grafcet-synchronise (32-compteurs-programmes-timer0, 28-convertisseur-analogique-numerique). Hors programme : non pour les lignes à compléter ; la fonction Button, déjà écrite dans le programme, n'est pas dans la fiche.
