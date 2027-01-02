---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2021
type_session: principale
page: "https://examens.tn/fr/bac-sciences-techniques-2021-epreuve-technologie-305/"
reheberge_par: examens.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://examens.tn/pdf_viwer/sujet/2KfZhNiq2LnZhNmK2YUg2KfZhNir2KfZhtmI2Yov2KfZhNio2YPYp9mE2YjYsdmK2Kcv2KXZhdiq2K3Yp9mG2KfYqiDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINiq2YLZhtmK2Kkv2KXZhdiq2K3Yp9mG2KfYqiDYp9mE2KrZgtmG2YrYqSDYqNmD2KfZhNmI2LHZitinINi02LnYqNipINi52YTZiNmFINiq2YLZhtmK2KkvMjY0MTcucGRm"
consulte_le: 2027-01-02
sha256: a6692a0dc32dacd4f88bd7fcd5dabcff89d5261f9e5d745a20c7656c4809686e
lecture: vision
entete_ministere: true
corrige: aucun
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2021 · Session principale · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient de l'épreuve : 3.
>
> Constitution du sujet : un dossier technique pages 1/6 à 6/6 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. » Aucun barème par question n'est imprimé.
>
> Système : **UNITE D'IMAGERIE MEDICALE**.

## Dossier technique

### I. Présentation
L'unité d'imagerie (figure 1) permet de radiographier toutes les parties du corps du patient exposées aux rayons X.
Cette unité est principalement composée d' :
- une table télécommandée ;
- un tube à rayons X associé à un capteur ;
- un pupitre de commande à distance.

[Figure 1 : photo. Opérateur au pupitre de commande à distance devant un écran (radiographie d'un thorax agrandie au-dessus) ; à droite la table télécommandée, surmontée de la colonne portant le tube à rayons X.]

### II. Description de l'unité d'imagerie
L'unité d'imagerie est fixée au sol (figure 2). Elle est composée de différentes parties qui peuvent prendre plusieurs positions pour radiographier toutes les parties du corps du patient. Ces positions sont obtenues à partir des mouvements suivants :
- Elévation : déplacement vertical de la table suivant l'axe y₀ (vecteur).
- Chariotage : déplacement horizontal du chariot suivant l'axe x₀.
- Focal : déplacement vertical du tube et du collimateur le long de la colonne suivant l'axe y₀.
- Pivotement : pivotement de la colonne autour de l'axe z₀.
- Basculement : pivotement de la table autour de l'axe z₀.

[Figure 2 : vue de face de l'unité. Repère : y₀ vertical, x₀ horizontal vers la droite, z₀ sortant du plan. De bas en haut : sol (hachures), pied, table, chariot, colonne, collimateur, tube à rayon X. Flèches doubles : Pivotement (arc au-dessus du tube), Focal (verticale, près du tube), Chariotage (horizontale, au chariot), Elévation (verticale, à la table), Basculement (arc, sous la table à droite).]

### III. Description du mouvement de pivotement de la colonne
(Figure 3, figure 4 et dessin d'ensemble)

La colonne est équipée d'un moteur à courant continu à deux sens de rotation. Un système roue et vis sans fin (15,2) assure la transmission de mouvement et l'adaptation de la vitesse au pignon (32).
Le mouvement de pivotement de la colonne est réalisé par un système pignon et chaine (32,35). La chaîne (35) est fixée au chariot par ses deux extrémités (figure 4).
Deux pignons fous (37) sont placés de façon à assurer un arc d'enroulement correct de la chaîne autour du pignon (32). Ceci, permet à la colonne de pivoter à gauche ou à droite d'un angle maximal de 40° (figures 3 et 4).

[Figure 3 : colonne en position verticale et dans ses deux positions extrêmes, « Course 40° » de chaque côté. L'axe de pivotement est en bas. Sur la colonne : pignon moteur en haut, deux pignons fous en dessous ; la chaîne passe du pignon moteur entre les pignons fous puis s'appuie sur un « Guide chaîne » fixe en arc de cercle ; ses deux extrémités sont ancrées (une avec un ressort).]
[Figure 4 : vue de face du mécanisme réel : moteur en haut, colonne, pignon (32), deux pignons fous (37), chaine (35), chariot (trapèze) en bas portant l'axe de pivotement ; une extrémité de la chaîne boulonnée à gauche, l'autre sur un tendeur à droite.]

### IV. Gestion du temps d'exposition du patient aux rayons X
L'exposition du corps du patient aux rayons X pendant une durée de temps élevée peut causer des effets graves pour la santé. Ce risque peut être évité en respectant le temps d'exposition en fonction de l'énergie de rayonnement (W_RX). Durant ce temps, l'opérateur choisit la partie du corps à radiographier. L'opération de radiographie s'effectue en 2ms.
Le capteur des rayons X (RX-T100) a une sensibilité S = 0,82mV/KeV (milliVolt par KiloélectronVolts). Il ne fournit un signal électrique que si l'énergie de rayonnement (W_RX) soit supérieure ou égale à 20KeV.
La gestion du temps d'exposition du patient aux rayons X est assurée par une carte électronique dont le schéma de principe est représenté à la figure 5.

[Figure 5 : schéma synoptique. « Capteur de rayons X RX-T100 » → V_RX → « Circuit de conditionnement » ; « Pupitre de commande » → V_ref → « Circuit de conditionnement ». Le conditionnement sort V_s, impulsion de largeur t. V_s et l'horloge H entrent dans une porte « & », dont la sortie attaque l'entrée d'horloge du « Circuit de comptage » (compteur des unités, compteur des dizaines, compteur des centaines). Sorties du compteur des centaines Q3A, Q3B, Q3C, Q3D → entrées A0, A1, A2, A3 (nombre A) du « Circuit de comparaison ». Le pupitre contient la roue codeuse (affiche 8, boutons + et −, touches Start et RAZ) dont les sorties BCD B0, B1, B2, B3 → entrées B0–B3 (nombre B). Sortie du comparateur : « Arrêt de génération des rayons X ».]

Le signal d'horloge (H) appliqué à l'entrée est un signal de période T_H = 10ms. La remise à zéro est manuelle au moyen d'un bouton poussoir (RAZ).
L'opérateur choisit une position (1, 2, 3, 4, 5 ou 6) de la roue codeuse correspondant à l'énergie de rayonnement (W_RX) nécessaire au patient comme le montre le tableau ci-dessous.

| Position roue codeuse | 6 | 5 | 4 | 3 | 2 | 1 |
|---|---|---|---|---|---|---|
| W_RX (KeV) | 20 | 40 | 60 | 80 | 100 | 120 |
| Temps d'exposition (s) | 6 | 5 | 4 | 3 | 2 | 1 |
| Sortie roue codeuse (BCD) | 0110 | 0101 | 0100 | 0011 | 0010 | 0001 |

A chaque position de la roue codeuse (figure 5) correspond :
- une énergie de rayonnement (W_RX) ;
- un temps d'exposition (t) à ne pas dépasser ;
- un code BCD correspondant à l'équivalent décimal du numéro de la position choisie.

L'arrêt de génération des rayons X est obtenu par un signal délivré par un circuit de comparaison (figure 5). Ce signal est actif en cas d'égalité entre la sortie (BCD) de la roue codeuse et la sortie du circuit de comptage des centaines (Q3A, Q3B, Q3C, Q3D).

### V. Circuit de conditionnement du signal de sortie du capteur RX-T100
Ce circuit (figure 6) est un montage à base d'A.L.I. supposés parfaits de référence µA741.

[Figure 6 :
- Capteur de rayons X alimenté entre +8V et −8V ; « 1keV → 0,82mV » ; sortie V_RX (impulsion en cloche) par rapport à la masse.
- A.L.I.1 (±12V) : V_RX sur l'entrée + ; sortie V1 rebouclée directement sur l'entrée − (suiveur).
- A.L.I.2 (±12V) : V1 → R1 → entrée − ; R2 entre la sortie et l'entrée − ; entrée + à la masse ; sortie V2.
- A.L.I.3 (±12V) : V2 → R3 → entrée − ; R4 entre la sortie et l'entrée − ; entrée + à la masse ; sortie V3.
- A.L.I.4 (alimenté +5V / 0V) : V3 sur l'entrée + ; source réglable V_réf (pôle + vers l'entrée −, autre pôle à la masse) sur l'entrée − ; sortie V_S.]

R1 = 470 Ω ; R2 = 47 kΩ ; R3 = R4 = 10 kΩ ; V_réf = 2V.

### VI. Circuit de comptage
Le circuit de comptage (figure 5) est composé de 3 circuits intégrés de référence 74192 montés en cascade asynchrone. Le schéma de brochage et le chronogramme sont donnés à la figure 7.

[Figure 7 — brochage : 74192, CTR DIV10. CLR broche 14 (CT=0) ; UP 5 (2+, G1) ; DOWN 4 (1−, G2) ; LOAD barré 11 (C3) ; CO barré 12 (1̄CT=9) ; BO barré 13 (2̄CT=0) ; entrées A 15 (1), B 1 (2), C 10 (4), D 9 (8) ; sorties QA 3, QB 2, QC 6, QD 7 ; VDD 16, VSS 8.]
[Figure 7 — chronogramme : impulsion CLR à 1 (sorties à 0) ; puis LOAD barré à 0 (chargement de 7) ; DOWN à 1 et impulsions sur UP : comptage 8, 9, 0, 1, 2, avec CO barré à 0 pendant la demi-période basse à 9 ; puis UP à 1 et impulsions sur DOWN : décomptage 1, 0, 9, 8, 7, avec BO barré à 0 pendant la demi-période basse à 0.]

### VII. Circuit de comparaison
Le circuit de comparaison (figure 5) est un circuit intégré 7485 dont le schéma de brochage et le tableau de fonctionnement sont donnés à la figure 8.

[Figure 8 — brochage 7485 : A0 10, A1 12, A2 13, A3 15, B0 9, B1 11, B2 14, B3 1 ; entrées de cascade A<B 2, A=B 3, A>B 4 ; sorties A<B 7, A=B 6, A>B 5.]

| A3, B3 | A2, B2 | A1, B1 | A0, B0 | casc. A>B | casc. A<B | casc. A=B | A>B | A<B | A=B |
|---|---|---|---|---|---|---|---|---|---|
| A3 > B3 | × | × | × | × | × | × | 1 | 0 | 0 |
| A3 < B3 | × | × | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 > B2 | × | × | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 < B2 | × | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1>B1 | × | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1<B1 | × | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 >B0 | × | × | × | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 <B0 | × | × | × | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | 1 | 0 | 0 | 1 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | 0 | 1 | 0 | 0 | 1 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | 0 | 0 | 1 | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | × | × | 1 | 0 | 0 | 1 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | 1 | 1 | 0 | 0 | 0 | 0 |
| A3 = B3 | A2 = B2 | A1=B1 | A0 =B0 | 0 | 0 | 0 | 1 | 1 | 0 |

### VIII. Moteur d'entrainement du chariot
Le moteur d'entrainement du chariot est du type asynchrone triphasé à rotor en court-circuit ayant les caractéristiques nominales suivantes :
U = 400V ; f = 50Hz ; n = 1455tr/min ; I = 2,65A ; Pu = 1,1KW
La résistance mesurée à chaud entre phases du stator est : r = 2,5Ω.

### IX. Solution programmée
En vue d'améliorer les performances de gestion du temps d'exposition, la solution câblée (figure 5) est remplacée par une carte électronique composée d'un microcontrôleur PIC 16F876A, d'une roue codeuse et d'un afficheur LCD. (figure 9).

[Figure 9 :
- LCD LM016L (écran « TEMPS EXPOSITION ») : VSS (1) à la masse, VDD (2) à VCC, broche 3 et WR (5) à la masse ; RS (4) ← RB0 (broche 21) ; EN (6) ← RB1 (22) ; D4 (11) ← RB2 (23) ; D5 (12) ← RB3 (24) ; D6 (13) ← RB4 (25) ; D7 (14) ← RB5 (26). D0–D3 non reliées.
- Roue codeuse : 4 fils sur RA0, RA1, RA2, RA3 (broches 2 à 5).
- MCLR (1) : résistance R vers VCC et bouton poussoir vers la masse.
- RC0 (11) → « Commande du générateur de rayons X » ; RC1 (12) → « Alarme » ; RC6 (17) ← START ; RC7 (18) ← RAZ.]

L'action sur l'une des touches du pupitre de commande permet simultanément au microcontrôleur de commander le générateur des rayons X et de compter le temps d'exposition en millisecondes selon les données du tableau à la page 3/6 du dossier technique.

### Dessin d'ensemble (page 6/6) — Mécanisme de pivotement de la colonne, échelle 1:1

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Corps |
| 2 | 1 | Vis sans fin Z = 1 filet |
| 3 | 1 | Arbre moteur |
| 4 | 2 | Clavette parallèle |
| 5 | 8 | Vis CHc |
| 6 | 1 | Cloche |
| 7 | 1 | Joint à lèvres |
| 8 | … | Cales de réglage |
| 9 | 1 | Roulement à rouleaux coniques |
| 10 | 1 | Bouchon de vidange |
| 11 | 1 | Joint plat |
| 12 | 1 | Roulement à rouleaux coniques |
| 13 | 1 | Couvercle |
| 14 | 2 | Tirant |
| 15 | 1 | Couronne dentée Z = 40 dents |
| 16 | 1 | Joint plat |
| 17 | 1 | Bouchon de remplissage |
| 18 | 1 | Noix |
| 19 | 2 | Vis de pression |
| 20 | 1 | Accouplement à soufflet |
| 21 | 1 | Vis à tête hexagonale |
| 22 | 1 | Rondelle spéciale |
| 23 | 1 | Boîtier droit |
| 24 | 2 | Anneau élastique pour arbre |
| 25 | 1 | Clavette parallèle |
| 26 | 2 | Roulement à contact radial |
| 27 | … | Cales de réglage |
| 28 | 2 | Joint à lèvres |
| 29 | 1 | Boîtier gauche |
| 30 | 1 | Arbre de sortie |
| 31 | 2 | Clavette parallèle |
| 32 | 1 | Pignon Z = 24 dents |
| 33 | 1 | Rondelle spéciale |
| 34 | 2 | Vis à tête hexagonale |
| 35 | 1 | Chaîne double |
| 36 | 1 | Arbre |
| 37 | 2 | Pignon fou Z = 16 dents |
| 38 | 1 | Coussinet |
| 39 | 1 | Rondelle spéciale |
| 40 | 2 | Vis CHc |

[Figure, coupe A-A (à droite), de gauche à droite : moteur et son arbre (3) ; cloche (6), fixée à la bride du moteur par des vis CHc (5) et au corps (1) par d'autres vis CHc (5) (8 au total) ; son nez cylindrique est centré dans l'alésage du corps, un joint mince non repéré sépare les deux faces planes. Accouplement à soufflet (20) : manchon gauche sur l'arbre moteur (3), manchon droit sur le bout de la vis (2), une clavette (4) et une vis de pression (19) par manchon (Nb = 2 et 2 ; seules celles du côté (2) sont repérées). Joint à lèvres (7) logé dans la cloche, lèvre sur la vis (2). Vis sans fin (2), horizontale, d'une seule pièce avec son arbre, guidée par deux roulements à rouleaux coniques : bague extérieure de (9), à gauche, arrêtée à gauche par les cales (8) serrées contre le nez de la cloche (6) ; bague intérieure de (9) arrêtée à droite par le gros épaulement de (2) ; bague intérieure de (12), à droite, arrêtée à gauche par un épaulement de (2) ; bague extérieure de (12) arrêtée à droite par le corps (1) (montage en X ; les cales (8) règlent le jeu). Couvercle (13) emboîté dans l'alésage du corps, au bout droit. Au-dessus de la vis : couronne (15) en prise, montée sur la noix (18) avec l'ajustement « ØH7p6 » ; la noix (18) porte quatre rainures à 90° dans lesquelles se logent quatre saillies intérieures de la couronne (15), avec un jeu à fond de rainure ; au centre l'arbre (30), claveté dans (18) (une clavette, en haut). Bouchon de remplissage (17) et joint (16) en haut, bouchon de vidange (10) et joint (11) en bas, tirants (14) dans les deux angles supérieurs du corps.]
[Figure, coupe B-B (à gauche), de gauche à droite : vis à tête hexagonale (34) et rondelle spéciale (33), vissées en bout de (30), serrent le moyeu du pignon double (32) contre la collerette de l'arbre de sortie (30) ; (32) est lié en rotation par deux clavettes (31) diamétralement opposées. De l'autre côté de la même collerette, l'arbre (30) entre dans la noix creuse (18), dont la face gauche s'appuie sur la collerette ; clavette (25) ; à droite, la rondelle spéciale (22) et la vis (21), vissée dans un trou taraudé borgne de (30), plaquent la noix contre la collerette (un jeu reste entre le bout de (30) et la rondelle). La noix (18), qui porte la couronne (15) en son milieu, est guidée par deux roulements à contact radial (26), symétriques : bague intérieure arrêtée côté intérieur par un épaulement de (18), côté extérieur par un anneau élastique (24) ; bague extérieure arrêtée côté extérieur par un épaulement du boîtier gauche (29) ou droit (23). (lecture : côté intérieur, l'alésage de chaque boîtier porte une gorge, sans anneau repéré ni inscrit à la nomenclature.) Joints à lèvres (28), lèvre sur (18), à l'extérieur des roulements ; cales (27) entre le corps (1) et chaque boîtier ; vis (2) en section sous la couronne.]
[Figure, détail : pignon fou (37) monté sur le coussinet à collerette (38) sur l'arbre (36), entre l'épaulement de (36) et la rondelle (39) serrée par une vis à tête hexagonale non repérée ; la collerette du coussinet est côté rondelle ; chaîne double (35) entre (32) et (37). Vue 3D : (32), (30), (18), (15), (2), (20).]

## Partie A — Génie mécanique

(10 points) Se référer au dossier technique pour répondre aux questions posées dans cette partie.

### 1. Analyse fonctionnelle

Compléter le diagramme F.A.S.T relatif à la fonction **FP1 : « Pivoter la colonne »** en indiquant les fonctions techniques et les composants manquants.

| Fonction | Fonction technique | Composant / processeur (nom et repère) |
|---|---|---|
| FT1 | Convertir l'énergie électrique en énergie mécanique | …… |
| FT2 | Transmettre le mouvement de l'arbre moteur (3) à la colonne | (se décompose en FT21 à FT27) |
| FT21 | …… | Accouplement à soufflet (20) |
| FT22 | Guider en rotation la vis sans fin (2) | …… |
| FT23 | …… | Vis sans fin (2) et roue (15) |
| FT24 | Guider en rotation l'arbre (30) | …… |
| FT25 | Lier complètement l'arbre (30) au pignon (32) | …… |
| FT26 | …… | Pignon (32) et chaine (35) |
| FT27 | …… | Les pignons fous (37) |

### 2. Etude de l'accouplement (20)

**2.1.** Donner le type de l'accouplement (20).

**2.2.** Citer trois défauts qui peuvent être corrigés par cet accouplement.

### 3. Etude des assemblages

Indiquer, sur le tableau ci-dessous, les noms et les repères des éléments et/ou les surfaces assurant la mise et le maintien en position des assemblages proposés.

| Assemblage | Mise en position | Maintien en position |
|---|---|---|
| La cloche (6) avec le corps (1) | …… | …… |
| La noix (18) avec l'arbre de sortie (30) | …… | …… |
| L'accouplement (20) avec la vis sans fin (2) | …… | …… |

### 4. Etude cinématique

En se référant au dessin d'ensemble du mécanisme de pivotement de la colonne (Page 6/6 du dossier technique), compléter le schéma cinématique ci-dessous par les symboles normalisés.

[Figure : schéma en deux vues, à compléter aux cercles en pointillés.
- Vue de gauche : bâti en cadre hachuré ; pignon (32) à gauche sur un arbre horizontal traversant le cadre, qui porte la roue (arc en haut) ; vis (2) vue en bout en bas du cadre ; chaîne (35) descendant vers le pignon (37). Deux liaisons à compléter : entre l'arbre de sortie et le bâti (bout droit) ; au centre du pignon fou (37).
- Vue de droite : « Moteur » lié au bâti ; arbre horizontal moteur → vis sans fin ; roue (15) au-dessus (son centre est relié au côté droit du cadre). Deux symboles à compléter : entre l'arbre moteur et la vis (cercle contenant un carré, accouplement) ; au bout droit de la vis, entre la vis et le bâti.]

### 5. Choix du moteur de pivotement de la colonne

Le temps mis pour le pivotement de la colonne impose une vitesse de rotation du pignon fou N37 = 51 tr/min avec une puissance P37 = 520 W. Les caractéristiques des élements de transmission sont : Z15 = 40 dents, Z2 = 1 filet, Z32 = 24 dents et Z37 = 16 dents.

**5.1.** Calculer la vitesse de rotation N32 du pignon (32). N32 = …… tr/min

**5.2.** Déterminer la vitesse de rotation N2 de la vis sans fin (2). N2 = …… tr/min

**5.3.** Pour la suite du calcul on propose une valeur de la vitesse de rotation de la vis sans fin (2) N2 = 1380 tr/min.
- **a.** Déduire la vitesse de rotation (Nm) fournie par le moteur. Nm = …… tr/min
- **b.** Calculer la puissance (Pm) fournie par le moteur sachant que le rendement global du mécanisme est η = 0,8. Pm = …… W

**5.4.** En tenant compte des résultats précédents, mettre une croix pour choisir le moteur convenable au mécanisme de pivotement à partir du tableau des caractéristiques techniques indiquées ci-dessous.

| Moteur | Puissance nominale (w) | Vitesse de rotation (tr/min) | Choix |
|---|---|---|---|
| Moteur 1 | 380 | 750 | |
| Moteur 2 | 550 | 1280 | |
| Moteur 3 | 650 | 1400 | |
| Moteur 4 | 840 | 2000 | |

### 6. Dimensionnement de l'arbre de sortie (30)

L'arbre (30) est assimilé à une poutre de section circulaire pleine sollicitée à la torsion simple sous l'action d'un couple C30 = 120 Nm.
Sachant que :
- le module d'élasticité transversale G = 80000 N/mm² ;
- la limite élastique au glissement Reg = 175 N/mm² ;
- le coefficient de sécurité s = 2.

**6.1.** Calculer le diamètre minimal d1mini de l'arbre pour qu'il résiste en toute sécurité au couple C30. d1mini = ……

**6.2.** Calculer le diamètre minimal d2mini de l'arbre pour que l'angle unitaire de torsion θ ne dépasse pas la valeur de 6,97×10⁻⁵ rd/mm. d2mini = ……

**6.3.** Déduire le diamètre minimal d30mini de l'arbre qui vérifie les deux conditions. d30mini = ……

### 7. Cotation fonctionnelle

**7.1.** Tracer la chaine de cotes relative à la condition A.

**7.2.** Ecrire les équations de A_Maxi et de A_mini relatives à la condition A. A_Maxi = …… ; A_mini = ……

[Figure : demi-coupe B-B supérieure (repères 34, 33, 32, 31, 30, 29, 28, 27, 26, 18, 25, 24, 23, 22, 21). La condition A, flèche orientée vers la droite, est cotée sous l'axe, dans le bout droit de l'arbre (30), entre la fin du filetage du trou taraudé (trait de gauche) et l'extrémité de la vis (21) (trait de droite) : c'est la réserve de taraudage en bout de vis (lu ≈ 4,5 mm sur la page). Aucune valeur n'est imprimée.]

### 8. Dessin d'un produit fini

Compléter, à l'échelle 1:1, le dessin de définition de la noix (18) par :

**8.1.** la vue de face en coupe B-B sans détails cachés ;

**8.2.** la section sortie S-S.

Sur le même dessin de définition de la noix (18) :

**8.3.** reporter la ou les cotes fonctionnelles de la chaine de cotes tracée précédemment (question 7) ;

**8.4.** indiquer les conditions géométriques ;

**8.5.** indiquer les tolérances dimensionnelles nécessaires au montage des roulements (26) et des joints à lèvres (28).

[Figure : à gauche, vue de face à compléter : contour extérieur de la noix (18), axe horizontal ; de chaque côté une portée Ø égale avec une gorge d'anneau et un chanfrein en bout, puis un épaulement (la partie gauche, entre la portée et la couronne centrale, est légèrement conique, la droite cylindrique) ; au milieu, la couronne centrale, où le fond des rainures est déjà tracé (un trait horizontal en haut, un en bas) ; trace du plan de coupe S-S au milieu de cette couronne, flèches vers la droite. L'alésage, la rainure de clavette et les hachures restent à tracer. Cotation déjà tracée : à gauche en haut, cadre de tolérance « [case vide] [symbole à compléter, case barrée d'une croix] A » avec flèche sur la portée gauche, référence B posée sur cette portée ; en bas à gauche, cadre « [vide] [croix] B » pointant l'épaulement gauche ; référence A sur la portée droite ; deux lignes de cote « Ø…… » sur la partie droite (une de chaque côté de la gorge). À droite, seuls l'axe horizontal prolongé et la trace verticale du plan de coupe B-B, flèches vers la gauche, sont tracés : c'est la place de la section sortie S-S (question 8.2). « Echelle 1:1 ».]

## Partie B — Génie électrique

(10 points)

### 1. Etude du circuit de conditionnement du signal de sortie du capteur RX-T100

Se référer, dans cette partie, aux pages 3/6 et 4/6 du dossier technique.
Le radiologue a choisi la position 4 de la roue codeuse du pupitre de commande. Ceci est valable pour les questions suivantes.

**1.1.** Quelle est la valeur de l'énergie délivrée par le générateur des rayons X choisie par le radiologue ? Donner son unité.

**1.2.** Exprimer la tension V_RX délivrée par le capteur RX-T100 en fonction de la sensibilité (S) et l'énergie (W_RX). Calculer en (milliVolt) la tension V_RX correspondante à la position 4.

**1.3.** Quelle est la fonction du montage à base d'A.L.I.1 ? En déduire la relation entre V1 et V_RX.

**1.4.** Exprimer V2 en fonction V_RX, R1 et R2. Calculer sa valeur en Volt.

**1.5.** Exprimer la tension V3 en fonction de V2, R3 et R4. Calculer sa valeur en Volt.

**1.6.** Compléter la graduation de l'axe de la tension V_S et celui du temps t(s).

**1.7.** Tracer l'allure de V_S = f(t). Interpréter cette allure.

[Figure : deux graphes superposés sur quadrillage. Graphe du haut, V3(V) en fonction de t(s) : courbe en cloche, pic imprimé 4,94 (ligne de rappel), droite horizontale pointillée « V_réf = 2V ». Un carreau = 0,5 V et 0,5 s. La courbe part un peu sous 2 V (≈ 1,8 V), coupe 2 V à t ≈ 1 s, culmine à t ≈ 3 s, recoupe 2 V à t ≈ 5 s et finit vers 1,9 V à t ≈ 6 s (lu ≈, sur la graduation du graphe du bas, alignée). Graphe du bas, V_S(V) vierge : axe vertical gradué « 2 », puis « …. » et « …. » (deux graduations à remplir, au même pas : 2 carreaux, soit 2 V par graduation) ; axe des temps gradué « 1 », puis cinq « … » (2 carreaux par graduation).]

(lecture : le pic imprimé est 4,94 V alors que S × W_RX × R2/R1 = 0,82 mV × 60 × 100 = 4,92 V.)

### 2. Etude du circuit de comptage et du circuit de comparaison

Se référer, dans cette partie, aux pages 3/6, 4/6 et 5/6 du dossier technique.

**2.1.** L'opérateur a choisi la position 4 de la roue codeuse du pupitre de commande. Relever à partir du tableau le temps d'exposition et le code en BCD correspondants.

**2.2.** Déterminer le nombre d'impulsions appliquées à l'entrée d'horloge du compteur. En déduire la combinaison à la sortie du circuit des centaines Q3DQ3CQ3BQ3A. Nombre d'impulsions = …… ; Q3DQ3CQ3BQ3A = ……

**2.3.** Compléter, ci-dessous, le schéma du circuit de comptage en tenant compte de :
- la remise à zéro des trois circuits ;
- la mise en cascade asynchrone ;
- la validation du circuit des unités ;
- la désactivation de l'entrée de programmation ;
- la comparaison entre les sorties de la roue codeuse et celles du compteur des centaines ;
- la configuration des entrées de mise en cascade du comparateur.

[Figure : rail +Vcc en haut, rail 0V (masse) en bas.
- Déjà tracés : bouton poussoir RAZ entre +Vcc et un nœud ; résistance R entre ce nœud et 0V ; une amorce de fil partant du nœud ; porte « & » avec entrées V_S (venant du « Circuit de conditionnement ») et H (signal carré), sortie reliée à UP du compteur des unités ; les entrées A, B, C, D des trois 74192 (Unités, Dizaines, Centaines) reliées à la masse.
- Non reliés : CLR, DOWN, LOAD barré, CO barré, BO barré des trois compteurs (UP des dizaines et centaines aussi) ; sorties des unités (imprimées Q1A, Q1B, Q1C, QC [sic]), des dizaines (Q2A, Q2B, Q2C, Q2C [sic]) et des centaines (Q3A, Q3B, Q3C, Q3D), de haut en bas, poids faible en haut ; roue codeuse « Pupitre de commande » (sorties B0, B1, B2, B3) ; 7485 : entrées A0 (10), A1 (12), A2 (13), A3 (15), B0 (9), B1 (11), B2 (14), B3 (1), cascade A<B (2), A=B (3), A>B (4) ; une borne +Vcc est dessinée à côté des entrées de cascade.
- Sorties du 7485 : QA<B (7), QA=B (6, tracée en trait épais), QA>B (5).]

**2.4.** Compléter le tableau ci-dessous en indiquant les valeurs logiques des sorties du comparateur.

| B : B3 B2 B1 B0 | A : Q3D Q3C Q3B Q3A | QA<B | QA=B | QA>B |
|---|---|---|---|---|
| 0 0 0 1 | 0 0 0 0 | | | |
| 0 0 1 0 | 0 0 0 1 | | | |
| 0 0 1 1 | 0 0 1 1 | | | |
| 0 1 1 0 | 0 1 0 1 | | | |

### 3. Etude du moteur d'entrainement du chariot

Se référer, dans cette partie, à la page 5/6 du dossier technique. En régime de fonctionnement nominal, déterminer :

**3.1.** Le glissement « g »

**3.2.** Le couple utile « Tu »

**3.3.** Le couple électromagnétique sachant que les pertes mécaniques pm = 200W.

**3.4.** La puissance transmise au rotor « Ptr »

**3.5.** Les pertes par effet Joule dans le rotor « pjr »

**3.6.** Les pertes par effet Joule dans le stator « pjs »

**3.7.** La puissance absorbée « Pa » sachant que que [sic] les pertes fer dans le stator pfs = 135W.

**3.8.** Le rendement du moteur « η »

**3.9.** Le facteur de puissance « cos(φ) »

### 4. Etude d'une solution programmée

Se référer, dans cette partie, à la page 5/6 du dossier technique.
La solution proposée consiste à utiliser une carte électronique à base de microcontrôleur PIC16F876A programmé en langage mikroPascal PRO. On demande de compléter, ci-après, les instructions manquantes en s'inspirant des commentaires associés.

Déclarations :

```
program Temps_exposition;                      // Titre
var                                            // Variables
 START : sbit ……; RAZ : ……;                    // START → portc.6 ; RAZ → portc.7 ;
t: ……;                                         // t : type entier;
 ……, ……, ……, ……, ……, …… : ……;                   // X1,X2, X3,X4, X5,X6 :type octet ;
 N: byte;                                      // N :type octet ;
 temps_aff : string[12];                       // Texte pour affichage ;
LCD_RS:sbit at portb.0;  LCD_EN: ……;           // Connexion de l'afficheur LCD ;
 LCD_D4: ……; LCD_D5:sbit ……;
 LCD_D6: ……; LCD_D7:sbit ……;
 LCD_RS_Direction: sbit at TRISb.0;
 LCD_EN_Direction: ……;
 LCD_D4_Direction: ……;
 LCD_D5_Direction: ……;
 LCD_D6_Direction: ……;
 LCD_D7_Direction: ……;
```

Initialisations et affichage :

```
begin                                          // DEBUT ;
  TrisA:= ……;  TrisB:= ……;  TrisC:= ……;        // Configurations des registres A, B et C ;
 portC:=0;                                     // Initialisation à 0 du port C ;
ADCON1:=$87;                                   // Choix du port A en entrées numériques ;
  t:= ……;                                      // t ← 0 ;
  lcd_init();                                  // { Initialisation de l'afficheur }
  lcd_cmd(_LCD_CURSOR_OFF);
  lcd_out(1,3,'TEMPS EXPOSITION');
while (1=1) do                                 // Boucle infinie
  begin                                        // DEBUT ;
  inttostr(t,temps_aff);                       // instructions d'affichage
  lcd_out(……,……,……);                            // lcd_out ( Ligne 2, colonne 5, temps_aff) ;
  lcd_out(……,……,'……');                          // lcd_out(Ligne 2, colonne 12 , 'ms') ;
begin                                          // DEBUT
```

Boucle :

```
begin                                          // DEBUT
  begin                                        // DEBUT
  N:=(porta);                                  // {Equations des variables internes destinées à la mémorisation
  X1:= not(t=1000)and not(RAZ)and((N=1)and(START)and(t=0)or(X1));   //  des actions des positions de la roue codeuse 1, 2, 3, 4, 5 et 6 }
  X2:= not(t=2000)and not(RAZ)and((N=2)and(START)and(t=0)or(X2));
  X3:= not(t=3000)and not(RAZ)and((N=3)and(START)and(t=0)or(X3));
  X4:= not(t=4000)and not(RAZ)and((N=4)and(START)and(t=0)or(X4));
  X5:= not(t=5000)and not(RAZ)and((N=5)and(START)and(t=0)or(X5));
  X6:= not(t=6000)and not(RAZ)and((N=6)and(START)and(t=0)or(X6));
   if(RAZ=1)then                               // { SI portc.0=1 ALORS t←0 ;
     t:=0;                                     //   Equation du générateur RX ; Equation de l'alarme ;}
  PortC.0:=((X1)OR(X2)OR(X3)OR(X4)OR(X5)OR(X6));
  PortC.1:=((t=1000)OR(t=2000)OR(t=3000)OR(t=4000)OR(t=5000)OR(t=6000));
 end;                                          // FIN ;
  begin                                        // DEBUT
  if((X1)OR……) ……                              // SI ((X1) +(X2)+(X3)+(X4)+(X5)+(X6))ALORS
  ……                                           // DEBUT
  t:= ……;  delay_ms(……);                        // t←t+1 ;  temporisation ← (1ms)
 ……;                                           // FIN ;
end ; end ; end ; end.                         // FIN; FIN; FIN; FIN.
```

(lecture : le commentaire imprime « SI portc.0=1 » en face de « if(RAZ=1) », alors que RAZ est sur portc.7. Le programme imprimé ouvre sept « begin », celui à compléter compris, et n'en ferme que six : il manque un « end » avant « end. ». Les lignes sont recopiées telles quelles.)

## Rattachement

- A.1 Analyse fonctionnelle : FAST de « Pivoter la colonne » → technologie-bac-techniques/16-transmission-palan-electrique (03-analyse-fonctionnelle-micro-tour, 01-analyse-fonctionnelle-micro-fraiseuse). Hors programme : non.
- A.2 Accouplement à soufflet : type, défauts corrigés → technologie-bac-techniques/16-transmission-palan-electrique (11-transmission-embrayage-a-disque). Hors programme : non. Nécessite de savoir que (20) est à soufflet (imprimé).
- A.3 Assemblages : mise et maintien en position → technologie-bac-techniques/10-assemblages-chariot-elevateur (09-assemblages-extrudeuse-pate-a-savon, 08-assemblages-tete-universelle-fraiseuse). Hors programme : non. Question impossible sans le dessin ou sa description. (lecture : le chapitre 25 parle aussi de MIP et de MAP, mais pour une pièce sur son porte-pièce, pas pour un assemblage.)
- A.4 Schéma cinématique → technologie-bac-techniques/14-transmission-fraiseuse-universelle (08-assemblages-tete-universelle-fraiseuse, 05-communication-technique-poupee-mobile, 03-analyse-fonctionnelle-micro-tour). Hors programme : non. Question impossible sans le dessin.
- A.5 Vitesses et puissance du moteur (chaîne, roue et vis sans fin, rendement) → technologie-bac-techniques/16-transmission-palan-electrique (12-transmission-tour-parallele pour la roue et la vis sans fin). Hors programme : non. Faisable sans le dessin.
- A.6 Torsion de l'arbre (30) : résistance et rigidité → technologie-bac-techniques/21-machine-de-torsion-de-limes-dentaires (17-torsion-banc-d-essai). Hors programme : non. Faisable sans le dessin.
- A.7 Cotation fonctionnelle : chaîne de cotes A → technologie-bac-techniques/24-projet-maquette-train-epicycloidal (07-communication-technique-machine-essai-traction, 05-communication-technique-poupee-mobile). Hors programme : non. Question impossible sans le dessin.
- A.8 Dessin de définition de la noix (18) : coupe, section sortie, tolérances → technologie-bac-techniques/25-projet-maquette-mecanisme-a-came (24-projet-maquette-train-epicycloidal, 07-communication-technique-machine-essai-traction). Hors programme : non. Question impossible sans le dessin.
- B.1 Conditionnement : suiveur, inverseurs, comparateur → technologie-bac-techniques/35-ali-comparateurs-astable (34-ali-regime-lineaire). Hors programme : non.
- B.2 Comptage (74192 en cascade) et comparaison (7485) → technologie-bac-techniques/31-compteurs-integres-synchrones (29-additionneur-soustracteur-comparateur). Hors programme : non.
- B.3 Moteur asynchrone triphasé : bilan des puissances → technologie-bac-techniques/38-moteur-asynchrone-puissances (37-moteur-asynchrone-constitution-couplage). Hors programme : non.
- B.4 Programme mikroPascal : entrées-sorties, LCD, temporisation → technologie-bac-techniques/32-compteurs-programmes-timer0 (28-convertisseur-analogique-numerique pour le LCD). Hors programme : non.
