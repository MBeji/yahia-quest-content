---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2013
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2013-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2013-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 3815ddd55ea925c33c9cfe90b5efe9e1d403b771da78de130dee796f5b1452cb
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT — SESSION DE DE CONTRÔLE [sic] — JUIN 2013 · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice non programmable est permise. »
>
> Système : **UNITÉ DE MOULAGE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

Le système représenté ci-dessous permet de mouler sous pression des pièces (en alliage d'aluminium) dans un moule alimenté par une poche à partir d'un creuset.

[Figure 1 : en haut, une crémaillère horizontale fixe sur laquelle roule le chariot (mécanisme de déplacement horizontal avec moteur Mt2, roue dentée engrenant avec la crémaillère) ; capteurs S3 (à gauche) et S4 (à droite). Sous le chariot, le mécanisme de déplacement vertical avec moteur Mt1 (roue dentée et crémaillère verticale), capteurs S2 (haut) et S1 (bas), la poche au bas de la crémaillère et C3, vérin de basculement de la poche. A droite, en bas : creuset avec capteur de température. A gauche, en bas : moule avec C2 (vérin de fermeture du moule, capteurs ℓ20 et ℓ21), entonnoir, C1 (vérin d'injection).]

### 2- Fonctionnement du système

En fonctionnement normal, le moule est alimenté par une poche à partir d'un creuset contenant du métal en fusion. A l'état de repos, la poche est en position haute et à droite au dessus du creuset. Le moule étant ouvert. L'action sur un bouton départ cycle (Dcy) provoque le fonctionnement de l'unité de moulage selon la description temporelle suivante :

[Figure : GRAFCET de description — 0 → « Départ cycle et conditions initiales » → 1 « Descendre la poche » → « Poche dans le creuset » → 2 « attente T1 de 90 s » → « t1 écoulé » → 3 « Remonter la poche » → « Poche en position haute » → 4 « Translater la poche à gauche et fermer le moule » → soit « Poche au dessus du moule et moule fermé » (vers 9), soit « Poche au dessus du moule et moule non fermé » → 5 « attente T2 de 2 s » → soit « Moule fermé » (vers 9), soit « t2 écoulé » → 6 « Translater la poche à droite » → « Poche au dessus du creuset » → 7 « attente T3 de 60s » → « t3 écoulé » → 8 « Enclencher un avertisseur » → « Arrêt de l'avertisseur » → 0. 9 « Descendre la poche » → « Poche en position basse » → 10 « Vider la poche dans l'entonnoir » → « Poche vide » → 11 « Injecter le métal dans le moule et basculer la poche » → « Métal injecté et poche basculée » → 12 « Remonter la poche » → « Poche en position haute » → 13 « Translater la poche à droite » → « Poche au dessus du creuset » → 14 « Ouvrir le moule » → « Moule ouvert » → 0.]

NB : l'injection du métal dans le moule se fait par la rentrée et la sortie du vérin C1. La pièce moulée est retirée du moule manuellement. La phase de préparation et de réparation ne fait pas l'objet de cette étude.

### 3- Choix technologique

**3-1 Tableau d'identification des entrées et des sorties**

| Actions | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Translation verticale | Moteur Mt1 à deux sens de marche | KM1 (de haut en bas) | S1 : position basse |
| | | KM2 (de bas en haut) | S2 : position haute |
| Translation horizontale | Moteur Mt2 à un sens de marche | KB2 et KB3 (déplacement à gauche) | S3 : position gauche |
| | | KB1 et KB3 (déplacement à droite) | S4 : position droite |
| Basculement de la poche | Vérin C3 (SC3 / RC3) | Distributeur M3 : 14M3 / 12M3 | ℓ31 : fin de sortie ; ℓ30 : fin de rentrée |
| Injection du métal | Vérin C1 (SC1 / RC1) | Distributeur M1 : 14M1 / 12M1 | ℓ11 : fin de sortie ; ℓ10 : fin de rentrée |
| Fermeture et ouverture du moule | Vérin C2 (SC2 / RC2) | Distributeur M2 : 14M2 / 12M2 | ℓ21 : fin de sortie ; ℓ20 : fin de rentrée |
| signalisation | Avertisseur H | | S5 : arrêt de H |

T1 : temporisateur de 90 s ; T2 : 2 s ; T3 : 60 s. Dcy : départ cycle.

**3-2 Grafcet partiel d'un point de vue de la partie commande des séquences (5, 6, 7 et 8)**

A cause de la limite du nombre des entrées/sorties du PIC 16F84A, on se propose de commander le système par plusieurs microcontrôleurs. Pour cela on décompose le Grafcet d'un point de vue de la partie commande en Grafcets partiels synchronisés entre eux. On représente alors les étapes (5, 6, 7 et 8) par la séquence ci-contre.

[Figure : GRAFCET PC partiel — 20 → X4.S3.ℓ21barre → 21 « T2 » → soit t2/21/2s → 22 « KB1, KB3 » → S4 → 23 « T3 » → t3/23/60s → 24 « H » → S5 → 20 ; soit X9 : retour de 21 vers 20.]

| PIC 16F84A | | | | | | | | |
|---|---|---|---|---|---|---|---|---|
| Entrées : système | X4 | ℓ21 | S3 | S4 | S5 | X9 | | |
| Microcontrôleur | RB0 | RB1 | RB2 | RB3 | RB4 | RB5 | RB6 | RB7 |
| Sorties : système | KB1 | KB3 | H | | | | | |
| Microcontrôleur | RA0 | RA1 | RA2 | RA3 | RA4 | | | |

### 4- Gestion de la température du four

La détection de la température du métal en fusion est assurée par un thermocouple approprié. La tension délivrée par ce thermocouple est traitée selon le schéma électronique suivant. Le relais KA commande les éléments chauffants du four.

**Tension délivrée par le thermocouple**

| θ (°C) | 700 | 750 | 800 | 850 |
|---|---|---|---|---|
| Uθ (mV) | 28 | 30 | 32 | 34 |

[Figure 2 : pont Rb (haut) / Ra réglable (bas) sous Vcc = 12 V donnant Ua ; thermocouple donnant Uθ ; ALI1 non inverseur (R1, R2 réglable) de sortie U1 ; ALI2 soustracteur (R3, R4) de sortie U2 ; ALI3 inverseur (R5, R6, courants i3, i4) de sortie U3 ; diode D, R7, R8, transistor T, relais KA avec diode, sous Vcc = 12 V.]

La tension Uθ image de la température est amplifiée par l'A.L.I.1. La tension U1 est convertie en grandeur numérique selon le schéma de principe suivant :

[Figure 3 : ALI4 intégrateur (Uréf, R, C, interrupteur K), ALI5 comparateur (avec U1), porte ET avec horloge, logique de commande, compteur BCD centaine/dizaine/unité (74168), registre et décodeur (7447), affichage.]

Le document constructeur du compteur-décompteur décimal programmable 74168 :

[Figure 4 : CTRDIV 10 — LOAD barré (9), U/D barré (1), ENT barré (10), ENP barré (7), CLK (2), RCO barré (15, CT=9 / CT=0) ; A (3), B (4), C (5), D (6) ; QA (14), QB (13), QC (12), QD (11) ; DIL 16, Vcc 16, GND 8. Chronogramme : LOAD (7), Compte 8, 9, 0, 1, 2, Bloqué 2, 2, Décompte 1, 0, 9, 8, 7.]

### 5- Fonctionnement du mécanisme de déplacement horizontal

La page 6/6 du dossier technique représente le mécanisme assurant le déplacement horizontal du chariot porte poche. Ce mécanisme schématisé ci-contre fonctionne comme suit :
- **Déplacement à gauche : poche remplie** — Les bobines (B2) et (B3) sont excitées, le plateau (8') applique une force pressante sur les disques d'embrayages (9') et (42'), la rotation de l'arbre (1) est transmise à travers l'engrenage (13, 29).
- **Déplacement à droite : poche vide** — Les bobines (B1) et (B3) sont excitées, le plateau (8) applique une force pressante sur les disques d'embrayages (9) et (42), la rotation de l'arbre (1) est transmise à travers la chaîne (37).
- **Le freinage** — L'arrêt en translation du chariot est assuré par un frein électromagnétique commandé par la bobine (B3).

[Figure — schéma cinématique : arbre d'entrée horizontal en haut, guidé à ses deux extrémités par rapport au bâti ; au centre, deux embrayages multidisques électromagnétiques solidaires de l'arbre : E2 (bobine B2) à gauche, E1 (bobine B1) à droite, à ressorts de rappel ; la cloche de E2 entraîne, à gauche, une roue dentée montée folle sur l'arbre ; la cloche de E1 entraîne, à droite, un pignon à chaîne monté fou. Arbre inférieur : de gauche à droite, frein (B3, ressort), roue dentée engrenant avec la roue de E2 (engrenage extérieur), vis sans fin, pignon à chaîne relié par chaîne à celui du haut. La roue de la vis est SOUS la vis.]

### Nomenclature

(Aucune matière indiquée.)

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre d'entrée |
| 2 | 1 | Boîtier |
| 3 | 1 | Roulement à une rangé de billes à contact radial |
| 4 | 1 | Bague |
| 5 | 1 | Pignon à chaîne (Z5 = 12 dents) |
| 6 | 2 | Coussinet à collerettes |
| 7 | 2 | Support |
| 8 | 2 | Plateau |
| 9 | 10 | Disque mobile sur armature |
| 10 | 2 | Armature |
| 11 | 1 | Corps |
| 12 | 2 | Cloche |
| 13 | 1 | Roue dentée (Z13 = 16 dents) |
| 14 | 1 | Anneau élastique pour arbre |
| 15 | 1 | douille à aiguilles sans bague intérieure |
| 16 | 1 | Boîtier |
| 17 | 1 | Couvercle |
| 18 | 1 | Plaquette |
| 19 | 1 | Disque à garnitures |
| 20 | 1 | Plaquette |
| 21 | 3 | Ressort |
| 22 | 1 | Armature |
| 23 | 1 | Vis à tête hexagonale |
| 24 | 1 | Guide disque |
| 25 | 1 | Écrou à encoches |
| 26 | 1 | Rondelle frein |
| 27 | 1 | Roulement à une rangé de billes à contact radial |
| 28 | 1 | Bague |
| 29 | 1 | Roue dentée (Z29 = 30 dents) |
| 30 | 1 | Vis sans fin (Z30 = 3 filets) |
| 31 | 1 | Clavette parallèle |
| 32 | 1 | Roue dentée (Z32 = 40 dents) |
| 33 | 1 | Arbre de sortie |
| 34 | 1 | Goupille de positionnement |
| 35 | 1 | Pignon à chaîne (Z35 = 15 dents) |
| 36 | 1 | Clavette parallèle |
| 37 | 1 | Chaîne |
| 38 | 1 | garniture |
| 39 | 2 | Joint torique |
| 40 | 1 | Joint à deux lèvres |
| 41 | 3 | Vis à tête cylindrique |
| 42 | 10 | Disque mobile sur cloche |
| 43 | 3 | Vis à tête cylindrique |
| 44 | 3 | Vis de guidage |
| 45 | 1 | douille à aiguilles sans bague intérieure |
| 46 | 2 | Disque fixe sur armature |
| 47 | 6 | Ressort |

### Dessin d'ensemble (page 6/6)

[Figure — « Mécanisme de déplacement horizontal », échelle 1:2, une coupe et une perspective. « Remarque : B1 actionne l'embrayage E1 ; B2 actionne l'embrayage E2. »
Arbre d'entrée 01 horizontal en haut (il sort à droite). Sur lui, de droite à gauche : roulement 03 dans le boîtier 02 ; bague 04 ; pignon à chaîne 05 fixé sur le support 07, monté sur 01 par le coussinet 06 ; cloche 12 fixée à 07 ; disques 42 (sur cloche) et 09 (sur armature) ; plateau 08, bobine B1, ressorts 47, armature 10 (clavetée sur 01) — E1. Puis, en miroir : armature 10, bobine B2, plateau 08', disques 09' et 42', disques fixes 46, cloche 12', support 07', roue dentée 13, anneau 14, douille à aiguilles 15 dans le corps 11.
Arbre inférieur 30, de gauche à droite : frein (vis de guidage 44, ressorts 21, armature 22 avec bobine B3, plaquette 20, disque à garnitures 19 sur le guide 24 claveté en bout d'arbre et retenu par la vis 23, garnitures 38, plaquette 18), couvercle 17 avec joint 40, cales 39, boîtier 16, écrou 25 et rondelle 26, roulement 27, bague 28, roue 29 (clavetée ; elle engrène avec 13), vis sans fin taillée sur 30, pignon à chaîne 35 (clavette 36 ; relié à 05 par la chaîne 37), douille à aiguilles 45 dans 02.
Sous la vis : roue 32, clavetée (31) sur l'arbre de sortie 33, perpendiculaire au plan de coupe.
Le boîtier 02 est assemblé au corps 11 par les vis 41 et la goupille 34.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle

**1-1** En se référant au dossier technique du mécanisme de déplacement horizontal, compléter le diagramme **F.A.S.T** partiel relatif à la fonction **FP**.

| Repère | Fonction technique | Processeurs / Composants (noms et repères) |
|---|---|---|
| FP | Déplacer horizontalement la poche. | Mécanisme de déplacement horizontal |
| FT1 | Tourner l'arbre (1) | |
| FT11 | Animer l'arbre (1) d'un mouvement de rotation. | ………… |
| FT12 | ………… | Roulements (15) et (3) |
| FT2 | Transmettre le mouvement à volonté de l'arbre (1) à l'arbre (30). | |
| FT21 | Entrainer l'arbre (30) dans le même sens que l'arbre (1). | ………… |
| FT22 | ………… | Roulements (27) et (45) |
| FT22 [sic : repère répété, case sans texte ni composant] | | |
| FT23 | Tourner l'arbre (30) dans le sens contraire de l'arbre (1). | Engrenages (13)-(29) et embrayage (E2) |
| FT3 | Transmettre et adapter le mouvement de l'arbre (30) à l'arbre (33) | vis sans fin (30) et Roue (32) |
| FT4 | ………… | Frein électromagnétique (22), (20), (19), (18) et (44) |
| FT32 [sic : sous FT4] | Commander le frein | ………… |
| FT33 [sic] | ………… | Ressorts (21) |

- composants de FT11 [faisable]
- fonction FT12 [faisable]
- composants de FT21 [faisable]
- fonction FT22 [faisable]
- fonction FT4 [faisable]
- composants de FT32 [faisable]
- fonction FT33 [faisable]

**1-2** En analysant la solution constructive de l'assemblage du boîtier (2) avec le corps (11), compléter le tableau suivant : (Assemblage (2) et (11) : Mise en position …… ; Maintien en position ……) [dessin indispensable]

Indiquer par une croix le type d'ajustement entre (2) et (11) : ☐ Avec jeu ☐ Avec serrage ☐ Incertain [dessin indispensable]

**1-3** Schéma cinématique. En se référant au dessin d'ensemble (pages 5/6 et 6/6), compléter les blocs cinématiques qui constituent le dispositif de freinage en utilisant les repères des pièces suivantes : 19, 20, 22, 24.
A = { 16, 17, 18, …… } ; B = { 44, …… } ; C = { 38, …… } ; D = { 23, 30, …… } [dessin indispensable]

[Figure : schéma cinématique du frein : bâti A portant les deux bobines B3 et un ressort ; bloc B (plaquette mobile) ; disque C entre deux surfaces de friction ; arbre D.]

### 2. Cotation fonctionnelle

**2-1** Tracer la chaîne de cotes relative à la condition A. [dessin indispensable]

[Figure : demi-coupe du frein (axe horizontal en bas), de gauche à droite : 22 (vis 44, ressort 21, bobine B3), plaquette 20, disque à garnitures 19 sur le guide 24, plaquette 18, couvercle 17 (vis vers 16, joint 39), roulement 27, écrou 25, boîtier 16, bague 28, roue 29 sur 30 ; vis 23 à gauche. Condition **A** (flèche vers la droite), sous l'axe : de la face droite du moyeu du guide 24 (surface de gauche) à la face gauche du couvercle 17 en regard (surface de droite, dans le même plan que la face droite de 18).]

### 3. Transmission de mouvement

En se référant au dossier technique :

**3-1** Identifier les caractéristiques des embrayages en cochant la case correspondante. [faisable]

| Principe d'entraînement | Nature de la commande | Type de surface de contact |
|---|---|---|
| ☐ Par obstacle | ☐ Electromagnétique | ☐ Conique |
| ☐ Par adhérence | ☐ Manuelle | ☐ Plane |

**3-2** Compléter les deux chaînes de transmission de mouvement :
- a- Bobine B1 et B3 excitées : 01 → … → 09 → 42 → … → … → … → 37 → … → … → … → 33 [dessin indispensable]
- b- Bobine B2 et B3 excitées : 01 → … → 09' → 42' → … → … → … → … → … → … → 33 [dessin indispensable]

**3-3** Sachant que la vitesse du moteur Mt2 est **N_Mt2 = 1460 tr/min**, calculer pour chaque cas la vitesse de rotation N33 de l'arbre de sortie (33) en (tr/min) :
- a- Bobine B1 et B3 excitées. N33 = …… [faisable]
- b- Bobine B2 et B3 excitées. N33 = …… [faisable]

### 4. Transformation de mouvement

Le déplacement horizontal de la poche est assuré par le système pignon (48) et crémaillère (49) comme le montre la figure ci-contre, le pignon (48) est lié complètement à l'arbre (33). On donne : **Z48 = 30 dents** et module **m = 2mm**.

[Figure : chariot avec moteur Mt2, pignon 48 sur l'arbre de sortie 33, engrenant avec la crémaillère 49 située sous lui.]

**4-1** Calculer la vitesse de déplacement de la poche dans le cas où (B1 et B3 excitées). V_P.vide = …… m/s [faisable]

**4-2** Calculer la vitesse de déplacement de la poche dans le cas où (B2 et B3 excitées). V_P.pleine = …… m/s [faisable]

### 5. Résistance de l'arbre d'entrée (01)

L'arbre (01) est assimilé à une poutre cylindrique à section pleine sollicitée à la torsion simple sous l'action du couple moteur **Cmt2**. On donne : **Cmt2 = 30 N.m**, le module d'élasticité transversale **G = 80000 N/mm²** et l'angle unitaire de torsion **θmax = 1°/m**.

**5-1** Calculer le diamètre minimal **d_mini** de l'arbre. d_mini = …… [faisable]

**5-2** Sachant que le diamètre de cet arbre est d = 22 mm, calculer la contrainte tangentielle maximale et représenter sa répartition dans la section (S) suivante. τ_maxi = …… [faisable]

[Figure : section circulaire (S), axe y vers le haut, axe z vers la droite. Echelle : 1 N/mm² → 2 mm.]

### 6. Conception

La liaison pivot de la vis sans fin (30) est assurée par les roulements (27) et (45). A cause de l'effort axial élevé qu'elle subit et en vue d'améliorer cette solution nous vous proposons de la modifier en utilisant deux roulements à contact oblique de type BT.

**6-1** Compléter, à l'échelle du dessin, la représentation de la nouvelle solution. [dessin indispensable]

**6-2** Inscrire les tolérances des portées des roulements et du joint à lèvres. [dessin indispensable]

[Figure : coupe de l'arbre 30 à compléter, les deux roulements à contact oblique déjà placés (un à gauche dans le couvercle/boîtier, un à droite), avec « Cales de cliquant » [sic : clinquant] entre couvercle et boîtier.]

## Partie B — Génie électrique

### 1- Etude de la commande du système

**1-1** En se référant au dossier technique, compléter le GRAFCET d'un point de vue de la partie commande.

[Figure : 0 → Dcy …… → 1 « …… » → S1 → 2 « …… » → t1/2/90s → 3 « …… » → …… → 4 « …… , …… , …… » → divergence : « …… » → 5 « …… » ; ou S3.ℓ21 (vers 9). Après 5 : « …… » → 6 « …… , …… » → S4 → 7 « …… » → …… → 8 « …… » → S5 → 0 ; ou ℓ21 → 9 « …… » → …… → 10 « …… » → …… → 11 « 12M1, 14M3 » → ℓ10 → 12 « 14M1 » → ℓ11 ℓ31 → 13 « KM2 » → S2 → 14 « …… , …… » → …… → 15 « …… » → ℓ20 → 0.]

**1-2** En se référant au GRAFCET PC partiel et au tableau d'affectation correspondant (page 3/6), compléter le programme en Mikropascal de la séquence choisie.

```
Program GRAFCET partiel;
var X20,X21,X22,X23,X24,T2,T3 : byte;
begin
trisa:=$……;
trisb:=$……;
X20:=1;X21:=0;X22:=0;X23:=0;X24:=0;T2:=0;T3:=0;
while true do
begin
if (( X24=1) and (Portb.4=1)) then
begin X20:=1; x24:=0; end;
if ((X20=1) …… (Portb.0=1) …… (Portb.2=1) …… (Portb.1=0)) then
begin X21:=1; x20:=0; end;
if ((x21=1) and (portb.5=1)) then
begin ……; ……; end;
if ((X21=1) and (T2=1)) then
begin X22:=1; x21:=0; end;
if ((X22=1) and (Portb.3=1)) then
begin X23:=1; x22:=0; end;
if ((X23=1) and (T3=……)) then
begin X24:=1; x23:=0; end;
if X22=1 then Port……:=1 else Port……:=0;
if X22=1 then Porta.1:=1 else Porta.1:=0;
if X24=1 then Porta.2:=1 else Porta.2:=0;
if (X21=1) then
begin delay_ms(……); T2:=1; end
else T2:=0;
if (X23=1) then
begin delay_ms(……); T3:=1; end
else T3:=0;
end;
end.
```

### 2- Etude du moteur Mt1

Le moteur Mt1 est un moteur asynchrone triphasé à rotor en court-circuit portant sur sa plaque signalétique les indications suivantes : 230/400 V ; 5,88/3,4 A ; 50 Hz ; 1428 tr/min ; 1,5 KW ; cosφ = 0,82. Pour f = 50 Hz, la valeur efficace de la tension entre phase vaut 400 V. Au point de fonctionnement nominal :
- 2-1 Quel couplage doit-on réaliser sur la plaque à bornes du moteur ?
- 2-2 Déterminer la vitesse de synchronisme ns et le nombre de pôles du moteur.
- 2-3 Déterminer le glissement g du moteur.
- 2-4 Déterminer la puissance active Pa absorbée par le moteur.
- 2-5 Déterminer le rendement η du moteur.
- 2-6 Compléter le schéma de câblage permettant l'inversion du sens de rotation et la mesure de la puissance absorbée par le moteur par la méthode de deux wattmètres.

[Figure : réseau R, S, T, sectionneur Q, contacteurs KM1 et KM2 (à câbler), relais F, wattmètres P1 et P2, moteur M 3~.]

### 3- Gestion de la température du four

**3-1 Etude du circuit de détection de la température du four** (figure 2, page 4/6)

| Vcc | Ra | Rb | R1 | R2 | R3 | R4 | R5 | R6 |
|---|---|---|---|---|---|---|---|---|
| 12 V | 2 KΩ ≤ Ra ≤ 5 KΩ | 1 KΩ | 1 KΩ | 299 KΩ | 10 KΩ | 47 KΩ | 10 KΩ | 33 KΩ |

Grâce à des systèmes suiveurs, non représentés, les intensités i et i' sont nulles. Les amplificateurs opérationnels sont supposés parfaits et sont alimentés par ± 12 V. On suppose que pour Uc > 0 KA = 1, ce dernier commande alors un circuit de puissance alimentant les éléments chauffants du four électrique.

- 3-1-1 Exprimer Ua en fonction de Vcc, Rb et Ra.
- 3-1-2 Déterminer la plage de réglage de la tension Ua (Uamin, Uamax).

**On prendra, pour la suite de l'exercice, Ra = 3 KΩ et Ua = 9 V.**

- 3-1-3 Justifier le fonctionnement en régime linéaire de l'amplificateur A.L.I.1.
- 3-1-4 La tension U1 peut se mettre sous la forme U1 = (1 + R2/R1).Uθ, quelle est la fonction assurée par l'A.L.I.1, R1 et R2 ?
- 3-1-5 Calculer les valeurs de U1 pour θ = 700, 750, 800 °C.
- 3-1-6 La tension U2 peut se mettre sous la forme U2 = (R4/R3).(U1 − Ua), quelle est la fonction assurée par l'A.L.I.2, R3 et R4 ?
- 3-1-7 Calculer les valeurs de U2 pour U1 = 8,4 ; 9 ; 9,6 V.
- 3-1-8 Exprimer i3 en fonction de U2 et R5.
- 3-1-9 Exprimer i4 en fonction de U3 et R6.
- 3-1-10 En supposant que i3 = i4, montrer que U3 = (R4.R6)/(R3.R5).(Ua − U1).
- 3-1-11 Comment évolue la tension U3 quand la température θ augmente ?
- 3-1-12 Remplir le tableau donnant l'état du relais KA en fonction de la température (colonnes θ, Uθ, U1, U3, Uc (> 0, = 0, ≤ 0), KA ; lignes 650 (Uθ = 26 mV), 700, 750, 800).

**3-2 Etude du circuit d'affichage de la température** (figure 3)
- 3-2-1 Préciser la fonction assurée par l'amplificateur (A.L.I.4), R et C pour K ouvert.
- 3-2-2 Préciser la fonction assurée par l'amplificateur (A.L.I.5).
- 3-2-3 a- Compléter le tableau de fonctionnement du circuit 74168 :

| CLK | ENP barré and ENT barré | LOAD barré | U/D barré | Fonction |
|---|---|---|---|---|
| front montant | 0 | 0 | x | |
| front montant | 1 | x | x | |
| front montant | 0 | 1 | 1 | Comptage |
| front montant | 0 | 1 | 0 | |

- b- Compléter le câblage d'un compteur modulo 1000 à base du circuit 74168 en mode asynchrone.

[Figure : trois 74168 en cascade (RCO 15 → horloge 2 du suivant) ; logique de commande : RAZ → broche 9, horloge → broche 2 du premier ; rails +Vcc et 0V.]
