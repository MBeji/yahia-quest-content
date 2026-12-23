---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2011
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2011-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2011-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: dc8752ef4ba55036d4cdb5454ec72ad97140a61f06784e05f8ee366081743f7c
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · EXAMEN DU BACCALAUREAT, SESSION DE JUIN 2011 · SESSION DE CONTRÔLE · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DUREE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/6 à 6/6 ; des feuilles réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **MACHINE DE DEBITAGE DE CEINTURES**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1- Présentation du système

Le système à étudier (voir figure 1) est une machine équipant une chaîne de fabrication de ceintures en cuir ou en skaï. Cette machine permet de débiter des rubans de longueur variable.

[Figure 1 : vue 3D. Ruban cuir en rouleau ; pupitre de commande (potentiomètre de consigne de longueur, voyants Vert, Jaune, Rouge, boutons poussoirs Coupe, Avance, Arrêt, Marche) ; moteurs Mt1, Mt2, Mt3 ; vérin C ; couteau ; détecteur boucle minimum, détecteur boucle maximum, détecteur ruban tendu ; évacuation.]

### 2- Fonctionnement du système

**a- Schéma de principe** (voir figure 2)

[Figure 2 : de gauche à droite, rouleau de ruban cuir ; « Dérouler » : deux rouleaux en contact (le supérieur sur glissière, poussé par un ressort) ; boucle de ruban ; « Mesurer » : deux rouleaux de même architecture ; « Couper » : vérin vertical portant une lame mobile et lame fixe ; « Évacuer » : tapis roulant. Entrée « Ruban cuir en rouleau », sortie « Ruban cuir en morceau ».]

Le système renferme :
- un module de déroulement actionné par un moteur à courant continu Mt1 ;
- un module de mesure actionné par un moteur pas à pas Mt2 ;
- un module de coupe actionné par un vérin C ;
- un tapis roulant assurant l'évacuation, entraîné par un moteur triphasé Mt3.

**b- Réglage de la machine.** La mise en œuvre de la machine consiste à :
- installer manuellement le rouleau de ruban sur la machine ;
- engager le ruban dans le module de déroulement en réglant l'effort presseur des rouleaux ;
- former une boucle de longueur choisie par une commande d'avance manuelle ;
- engager le ruban dans le module de mesure en réglant l'effort presseur des rouleaux ;
- faire dépasser le ruban du couteau par une commande d'avance manuelle ;
- utiliser la commande manuelle de coupe pour obtenir une coupe franche du ruban afin de définir l'origine de mesure ;
- régler la longueur des morceaux à couper à l'aide du potentiomètre de consigne ;
- appuyer sur le bouton « Marche » pour démarrer la production.

### 3- Fonctionnement du mécanisme de déroulement du ruban

Le dessin d'ensemble (page 6/6 du dossier technique) représente le mécanisme de déroulement du ruban. Afin d'assurer le déroulement sans glissement du ruban de cuir entre les rouleaux (**12**) et (**21**), un effort presseur est réglé à l'aide de la vis (**32**), du ressort (**28**) et l'écrou (**31**). Le rouleau (**12**) est entraîné en rotation par l'intermédiaire du moteur **Mt1** et du réducteur à double étages formé par les engrenages (**2**, **44**) et (**41**, **6**).

### 4- Etude de la partie commande

#### 4-1/ Etude du moteur Mt1

Le moteur **Mt1** du module de déroulement, est commandé par un microcontrôleur **16F84** dont le **GRAFCET** de fonctionnement est donné ci-dessous.

bmin : détecteur boucle minimum ; bmax : détecteur boucle maximum ; d : ruban tendu.

[Figure : GRAFCET. Étape 0 initiale (Voyant rouge) → marche.bmin → étape 1 (M1 sens de déroulement | voyant vert) → bmin.bmax → étape 2 (Voyant vert) → divergence : bmin (retour à l'étape 1) ou d → étape 3 (Voyant jaune | alarme) → arrêt → étape 0.]

[Figure : câblage du PIC 16F84. Entrées : RA0 marche, RA1 arrêt, RA2 bmin, RA3 d, RA4/TOCKI bmax. Sorties : RB0 voyant rouge, RB1 voyant jaune, RB2 voyant vert, RB3 alarme, RB4 (avec la commande manuelle d'avance, par une porte OU « ≥1 ») Mt1 sens de déroulement ; RB5 à RB7 libres. Quartz Q et deux condensateurs C sur OSC1/OSC2 ; bouton RAZ sur MCLR̄ avec résistance R.]

#### 4-2/ Etude du moteur Mt2

Afin de gérer les longueurs du ruban, on utilise un moteur pas à pas, qui, suivant le nombre d'impulsion qu'il reçoit durant un intervalle de temps bien déterminé, entraîne la longueur à couper. Le schéma électronique suivant présente la commande du moteur Mt2.

[Figure : Horloge → carte de commande → sorties Q1, Q2, Q3, Q4 → résistances R1 à R4 → quatre transistors → quatre phases (Phase1 à Phase4) du moteur pas à pas, avec diodes de roue libre, +Vcc.]

La séquence d'alimentation des différentes phases est donnée par le chronogramme suivant (8 périodes d'horloge H) :

| Période d'horloge | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Ph1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 1 |
| Ph2 | 0 | 1 | 1 | 0 | 0 | 1 | 1 | 0 |
| Ph3 | 1 | 1 | 0 | 0 | 1 | 1 | 0 | 0 |
| Ph4 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |

(Tableau tiré du chronogramme dessiné.)

Les 4 phases du moteur sont commandées avec deux bascules D intégrées dans le circuit intégré 4013.

**Table de fonctionnement de la bascule D**

| Transition | | D |
|---|---|---|
| Enclenchement | ε | 1 |
| Maintien à zéro | µ0 | 0 |
| Maintien à un | µ1 | 1 |
| Déclenchement | δ | 0 |

**Brochage du C.I 4013** : 1 O1, 2 Ō1, 3 CLOCK 1, 4 RESET 1, 5 DATA 1, 6 SET 1, 7 masse ; 8 SET 2, 9 DATA 2, 10 RESET 2, 11 CLOCK 2, 12 Ō2, 13 O2, 14 +.

### 5- Composants normalisés

**Anneau élastique pour arbre** [Figure : cotes d, e (h11), c, l min, g]

| d | e | c | l | g |
|---|---|---|---|---|
| 15 | 1 | 23.2 | 1.1 | 14.3 |
| 16 | 1 | 24.4 | 1.1 | 15.2 |
| 17 | 1 | 25.6 | 1.1 | 16.2 |
| 18 | 1.2 | 26.8 | 1.3 | 17 |
| 20 | 1.2 | 29 | 1.3 | 19 |

**Anneau élastique pour alésage** [Figure : cotes D, E (h11), C, L min, G]

| D | E | C | L | G |
|---|---|---|---|---|
| 40 | 1.75 | 27.4 | 1.85 | 42.5 |
| 45 | 1.75 | 31.6 | 1.85 | 47.2 |
| 47 | 1.75 | 33.2 | 1.85 | 49.5 |
| 50 | 2 | 36 | 2.15 | 53 |
| 52 | 2 | 37.6 | 2.15 | 55 |

**Clavette parallèle, forme A** [Figure : cotes a, b, d, j, k]

| d | a | b | j | k |
|---|---|---|---|---|
| de 17 à 22 inclus | 6 | 6 | d−3,5 | d+2,8 |
| 22 à 30 | 8 | 7 | d−4 | d+3,3 |
| 30 à 38 | 10 | 8 | d−5 | d+3,3 |

### 6- Nomenclature — Mécanisme de déroulement du ruban

La nomenclature ne donne ni matière ni observations.

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Arbre moteur |
| 2 | 1 | Pignon |
| 3 | 2 | Anneau élastique pour arbre |
| 4 | 2 | Roulement rigide à une rangée de billes |
| 5 | 1 | Entretoise |
| 6 | 1 | Roue dentée |
| 7 | 1 | Arbre de sortie |
| 8 | 1 | Clavette parallèle, forme A |
| 9 | 1 | Manchon |
| 10 | 1 | Corps |
| 11 | 1 | Plaque de carter |
| 12 | 1 | Rouleau |
| 13 | 1 | Plaque de carter |
| 14 | 4 | Ecrou |
| 15 | 4 | Rondelle plate |
| 16 | 4 | Vis |
| 17 | 4 | Entretoise |
| 18 | 1 | Arbre |
| 19 | 2 | Coussinet |
| 20 | 2 | Vis sans tête |
| 21 | 1 | Rouleau |
| 22 | 2 | Anneau élastique pour alésage |
| 23 | 1 | Vis de pression |
| 24 | 1 | Axe |
| 25 | 2 | Anneau élastique pour arbre |
| 26 | 2 | Roulement rigide à une rangée de billes |
| 27 | 1 | Coulisseau |
| 28 | 1 | Ressort |
| 29 | 1 | Bague de guidage |
| 30 | 1 | Plaque |
| 31 | 1 | Ecrou |
| 32 | 1 | Vis |
| 33 | 4 | Vis à tête cylindrique à six pans creux |
| 34 | 1 | Axe |
| 35 | 1 | Coulisseau |
| 36 | 2 | Goupille élastique |
| 37 | 2 | Anneau élastique pour arbre |
| 38 | 2 | Roulement rigide à une rangée de billes |
| 39 | 1 | Carter |
| 40 | 1 | Corps de réducteur |
| 41 | 1 | Pignon arbré |
| 42 | 1 | Anneau élastique pour alésage |
| 43 | 1 | Entretoise |
| 44 | 1 | Roue dentée |
| 45 | 8 | Vis à tête cylindrique à six pans creux |
| 46 | 1 | Couvercle |
| 47 | 1 | Clavette parallèle, forme A |
| 48 | 1 | Clavette parallèle, forme A |
| 49 | 1 | Clavette parallèle, forme A |

[Figure — Mécanisme de déroulement du ruban, échelle 2:3, format A3 (page 6/6) : coupe A-A, coupe B-B, vue extérieure et vue 3D des plaques de carter 13 et 11 avec les coulisseaux 27 et 35. Moteur Mt1 : arbre 1 portant le pignon 2 (clavette 49, anneau 3) qui engrène avec la roue 44 (clavette 47) montée sur le pignon arbré 41 (entretoise 43, anneau alésage 42, roulements 38, anneaux 37) ; 41 engrène avec la roue 6 (clavette 48) sur l'arbre de sortie 7 (roulements 4, entretoise 5, anneau 3) ; 7 est accouplé à l'arbre 18 par le manchon 9 et la clavette 8 ; 18 tourne dans les coussinets 19 des plaques 11 et 13 et porte le rouleau 12 (vis sans tête 20). Au-dessus, le rouleau 21 tourne sur l'axe 24 par les roulements 26 (anneaux 22 et 25) ; 24 est porté par les coulisseaux 27 (vis de pression 23) et 35 (goupilles 36), réunis par l'axe 34, poussés par le ressort 28 (bague 29) réglé par la vis 32 et l'écrou 31 à travers la plaque 30.]

## Partie A — Génie mécanique

### 1. Etude du mécanisme de déroulement du ruban

En se référent au dessin d'ensemble du déroulement du ruban et à sa nomenclature (voir dossier technique pages 5/6 et 6/6),

**1-1** Compléter le diagramme F.A.S.T relatif à la fonction « Dérouler le ruban de cuir ».

FP : « Dérouler le ruban de cuir ».

| Fonction technique (texte imprimé) | Composants (texte imprimé) |
|---|---|
| Générer l'énergie mécanique nécessaire | Moteur Mt1 |
| Transmettre la rotation de l'arbre moteur (1) à l'arbre (7) | ………… |
| Guider l'arbre (7) en rotation | ………… |
| ………… | Accouplement (8, 9) |
| Guider l'arbre (18) en rotation | ………… |
| Lier le rouleau (12) à l'arbre (18) | ………… |
| Guider le rouleau (21) en rotation | ………… |
| Guider l'axe (24) en translation | Plaques de carter (11), (13) et les coulisseaux (27), (35) |
| Créer l'effort presseur sur le rouleau (21) | ………… |

- composants de « Transmettre (1) → (7) » [faisable]
- composants de « Guider l'arbre (7) » [faisable]
- fonction de l'accouplement (8, 9) [faisable]
- composants de « Guider l'arbre (18) » [faisable]
- composants de « Lier le rouleau (12) à l'arbre (18) » [dessin indispensable] (la nomenclature cite « Vis sans tête », rep. 20, Nb 2, sans dire quelle pièce elle lie)
- composants de « Guider le rouleau (21) » [faisable]
- composants de « Créer l'effort presseur » [faisable]

**1-2** Donner le rôle de l'ensemble formé par la vis (32) et l'écrou (31). [faisable]

**1-3** Compléter le schéma cinématique du mécanisme de déroulement du ruban de cuir. [faisable]

[Figure : schéma cinématique. Bâti « 10+11+13+30+39 ». « 31+32 » : liaison hélicoïdale (déjà tracée) avec le bâti, poussant le ressort 28 sur l'ensemble « 24+27+34+35 ». Une liaison à compléter (ellipse pointillée) entre le bâti et « 24+27+34+35 ». Sur l'axe de cet ensemble, le rouleau 21 en pivot (déjà tracé), en contact avec le rouleau 12. Liaison à compléter (ellipse) entre l'arbre 18 et le rouleau 12. L'arbre 18 est en pivot (déjà tracé) dans le bâti, accouplé à l'arbre 7. Liaison à compléter (ellipse) entre l'arbre 7 et le bâti ; 7 porte la roue 6. 6 engrène avec le pignon 41 ; liaison à compléter (ellipse) entre l'arbre 41-44 et le bâti ; la roue 44 engrène avec le pignon 2 de l'arbre 1 du moteur Mt1 (moteur fixé au bâti).]

### 2. Etude cinématique du mécanisme de déroulement du ruban

Pendant le déroulement du ruban, le cahier des charges impose que la vitesse de rotation du rouleau (12) ne doit pas dépasser la valeur **N12 = 130 tr/min**.

Données :
- **Z2 = 14 dents** ; **Z41 = 12 dents** ; **Z6 = 36 dents** ;
- le module de toutes les roues dentées est **m = 1,5 mm** ;
- la puissance minimale du moteur est **Pm = 350 W** ;
- les arbres (1) et (7) sont alignés.

**2-1** Calculer le nombre de dents de la roue (44). Z44 = ………… [faisable]

**2-2** Calculer le rapport de transmission entre les arbres (7) et (1). r = ………… [faisable]

**2-3** Déterminer la valeur de la vitesse de rotation Nm du moteur Mt1. Nm = ………… [faisable]

**2-4** Choisir du tableau ci-dessous le moteur qui convient en cochant la case correspondante. [faisable]

| | Vitesse nominale en tr/min | Puissance nominale en KW | Choix |
|---|---|---|---|
| Moteur ❶ | 950 | 0,25 | …….. |
| Moteur ❷ | 940 | 0,37 | …….. |
| Moteur ❸ | 955 | 0,55 | …….. |

**2-5** Calculer la vitesse réelle du rouleau (12) si on utilise le moteur choisi. N12 = ………… [faisable]

### 3. Vérification de la résistance de l'arbre (18)

L'arbre (**18**) est assimilé à une poutre cylindrique pleine de diamètre **d = 12 mm** sollicité à la flexion plane simple sous l'action des charges F_A, F_D et la charge uniformément répartie sur la longueur BC d'intensité linéique ‖q‖ = **12 N/mm** [sic : la liste « On donne » et les forces F_A = F_D = 54 N sur BC = 72 mm correspondent à q = 1,5 N/mm] due à l'action exercée par le rouleau (21).

La poutre est modélisée par la figure ci-dessus [sic : ci-dessous].

[Figure : poutre horizontale, points dans l'ordre A, B, C, D ; AB = 20 mm, BC = 72 mm, CD = 20 mm. Forces ponctuelles F_A en A et F_D en D dirigées vers le haut (+y) ; charge uniformément répartie q sur BC dirigée vers le bas (−y). Repère : x vers la droite, y vers le haut, sens positif des moments trigonométrique.]

On donne :
- ‖F_A‖ = ‖F_D‖ = **54 N** ;
- coefficient de charge entre B et C ; **q = 1,5 N/mm** ;
- le diagramme des moments fléchissants ;
- la résistance à la limite élasique [sic] **Re = 100 N/mm²** ;
- le coefficient de sécurité adopté **s = 3**.

[Figure : diagramme Mf (N·mm) en fonction de x (mm) : positif, nul en x = 0 et à l'extrémité droite (x = 112 non écrit) ; droite croissante de 0 à x = 20 ; courbe (arc de parabole) de 20 à 92 avec maximum (tangente horizontale) en x = 56 ; droite décroissante de 92 jusqu'à l'extrémité. Abscisses écrites : 20, 56, 92. Aucune valeur de Mf écrite.]

**3-1** Déterminer l'expression du moment fléchissant dans une section située entre B et C. [faisable]

**3-2** Déterminer par le calcul la valeur maximale du moment fléchissant. [faisable]

**3-3** Calculer la valeur maximale de la contrainte normale ‖σmax‖, puis vérifier si la poutre résiste en toute sécurité. [faisable]

### 4. Etude du guidage de l'arbre (18)

Afin de réduire les frottements au niveau du guidage de l'arbre (**18**) et augmenter le rendement du mécanisme, on se propose de remplacer les deux coussinets (**19**) par deux roulements rigides à contact radial **R1** et **R2**.

**4-1** Compléter sur le dessin ci-dessous le montage des roulements **R1** et **R2**. [dessin indispensable]

**4-2** Compléter la liaison encastrement de l'arbre (**18**) avec le rouleau (**12**) en utilisant les composants normalisés (voir dossier technique page 5/6). [dessin indispensable]

**4-3** Indiquer les tolérances des portées des roulements. [faisable] (arbre tournant ; la feuille porte les cotes à compléter Ø17…… sur l'arbre et Ø40…… dans l'alésage)

[Figure : dessin à compléter, échelle 1:1. Arbre 18 horizontal ; à gauche la plaque 13 avec le roulement R1 près du bout gauche de l'arbre ; au centre le rouleau 12 ; à droite la plaque 11 avec le roulement R2. Cotes à compléter : Ø 40…… (bague extérieure / alésage) et Ø17…… (bague intérieure / arbre).]

## Partie B — Génie électrique

### I- Etude du moteur Mt1

#### I.1 – Etude de la commande du moteur Mt1

**a-** En se référant au dossier technique (page 3/6) traduire le grafcet d'un point de vue de la partie opérative en un grafcet codé micro contrôleur.

[Figure : GRAFCET codé à compléter. X0 (« …… ») → RA0…… → X1 (RB4 | ……) → …… → X2 (« …… ») → divergence : « …… » (retour vers X1) ou RA3 → X3 (« …… » | « …… ») → RA1 → retour à X0.]

**b-** Compléter le programme en Mikropascal du GRAFCET déduit précédemment.

```
program Mt1 ;
Var X0, X1, X2, X3: byte;                    // déclaration des variables
Begin                                        // initialisation des variables et des sorties
X0:=1; X 1:=0; X 2:=0; X 3:=0;
trisA:=$.........; trisB:= $.........;
portB.0:=1;
While (1=1) do                               // boucle infinie
Begin
If ((X3=1) and (PortA.1=1)) then Begin X0:=1; X3:=0; end;                 // programmation de l'étape X0
If (((X0=1) and (PortA.0=1) and ( PortA.2=1) ) or ((X2=1) and (PortA.2=1))) then
Begin X1:=1; X0:=0; X2:=0; end;                                          // programmation de l'étape ……..
if ((X1=1) and (PortA.2=1) and (PortA.4=1)) then
begin X2:=1 ; X1:=0; end;                                                // programmation de l'étape X2
………………………………………………………………  (3 lignes)                          // programmation de l'étape X3
If (X0 =1) then PortB.0 :=1 else PortB.0:=0;                             // affectation voyant rouge
If ((X1=1) or (X2=1)) then PortB.2 :=1 else PortB.2 :=0;                 // affectation voyant vert
………………………………………………………………  (3 lignes)                          // affectation moteur sens de déroulement
If (X3=1) then Begin PortB.1:=1; PortB.3:=1; end
else Begin PortB.1:=0; PortB.3:= 0; end;                                 // affectation voyant jaune et alarme
end;
end.                                                                     // fin du programme
```

#### I.2 – Recherche du point de fonctionnement du moteur Mt1

Le moteur de déroulement du ruban est un moteur à courant continu à excitation indépendante dont on néglige les pertes constantes et pour lequel on considère le flux Φ constant. Lorsqu'il tourne à une vitesse de 900 tr/mn, la force contre électromotrice est E' = 180 V, la résistance interne de son induit est R = 1,91 Ω. ≈ 6/π. Sachant que **E' = N.Φ.n = K.n** avec E' en V et n en tr/s :

- a- Déduire la valeur de K (en V/tr/s).
- b- Montrer que son couple électromagnétique peut s'écrire sous la forme Cem = K1.I puis en déduire l'expression de K1 en fonction de K.
- c- Exprimer le courant induit I en fonction de U, E' et R.
- d- D'après les deux expressions précédentes, montrer que le couple électromagnétique peut s'écrire sous la forme Cem = a.U − b.n.
- e- Calculer a et b.
- f- Dans ce que [sic] suit on adopte a = 1 et b = 12. Pour une tension U = 200 V, calculer le couple électromagnétique pour : n1 = 960 tr/mn ; n2 = 990 tr/mn.
- g- Tracer la caractéristique mécanique : Cem = f(n) sur la figure 1 page 7/8.
- h- Déduire les coordonnées du point de fonctionnement (n, Cem) : n = ……… ; Cem = ………
- i- Calculer alors la puissance utile par ce moteur.

[Figure 1 : quadrillage, axe des ordonnées Cem (N·m) gradué 0, 5, 10 ; axe des abscisses n (tr/s) [sic : valeurs en tr/min] gradué 900, 950, 1000 (axe brisé avant 900) ; courbe du couple résistant Cr (N·m) : environ 0,7 à 900, environ 1,4 à 950, environ 3 à 970, environ 6 à 990, environ 8,5 à 1000, environ 11 vers 1009.]

### II- Etude de la commande du moteur Mt2

En se référant au schéma électronique et au chronogramme de la page 4/6 du dossier technique :
- a- Comparer les états logiques de la sortie Q1 à ceux de la sortie Q2, puis en déduire l'expression logique de Q2 en fonction de Q1. Q2 = ………
- b- Comparer les états logiques de la sortie Q3 à ceux de la sortie Q4, puis en déduire l'expression logique de Q4 en fonction de Q3. Q4 = ………
- c- Le générateur de séquences étant élaboré à base de deux bascules D ; compléter la table de fonctionnement des sorties Q1 et Q3 (colonnes « Etat n » Q3, Q1 et « Etat n+1 » Q3, Q1 ; première ligne donnée : Q3 = 1, Q1 = 1).
- d- Les 4 phases du moteur sont commandées avec deux bascules D. Déterminer les équations des entrées des bascules D1 et D3 (deux tableaux de Karnaugh Q3/Q1) : D1 = ……… ; D3 = ………
- e- Compléter le schéma de câblage de la carte de commande réalisée à base d'un circuit intégré 4013.

[Figure : 4013 alimenté en +12 V (broche 14) ; sorties Q1 (broche 1), Q2 (2), Q3 (13), Q4 (12) ; horloge H sur la broche 3 ; broches 4, 6, 7, 8, 10 à 0 V ; broches 5, 9, 11 non câblées (à compléter).]

### III- Lecture de la plaque signalétique du moteur Mt3

En se référant aux indications portées par la plaque signalétique ci-contre ; compléter le tableau ci-dessous.

[Figure : plaque LEROY SOMER, moteur asynchrone NFC 51-111 NOV.79, type LS 90 Lz 595257/3 ; kW 1,5 ; cos φ 0,78 ; ΔV 230, A 6,65 ; rdt % 76 ; λY 400, A 3,84 ; tr/min 1440 ; amb. 40 °C ; Hz 50 ; ph 3 ; service S1. Repères : 1 = 400 V, 2 = 3,84 A, 3 = 6,65 A, 4 = 230 V, 5 = 1,5 kW, 6 = 1440 tr/min, 7 = 0,78, 8 = 3 (ph).]

Tableau (repère à trouver) : courant en ligne pour un couplage étoile ; vitesse de rotation nominale ; facteur de puissance ; puissance utile (repère 5 donné) ; tension du réseau pour un couplage triangle ; nombre de phases ; courant en ligne pour un couplage triangle ; tension du réseau pour un couplage étoile.
