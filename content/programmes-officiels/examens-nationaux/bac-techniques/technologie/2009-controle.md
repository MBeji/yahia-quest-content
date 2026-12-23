---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2009
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2009-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2009-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: e97616be3b16c031fbb99017642c47ed5645b5211f9a80ec8709c6cee406c254
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION ET DE LA FORMATION · SESSION DE CONTRÔLE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2009 · SECTION : SCIENCES TECHNIQUES · ÉPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/5 à 5/5 ; des feuilles réponses, pages 1/8 à 8/8. Travail demandé : A- Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B- Partie génie électrique, pages 5/8 à 8/8 (10 points). « Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **UNITÉ DE PRODUCTION DE POTS DE MIEL**. L'en-tête du Ministère est bien visible (page 1). Chaque page du PDF porte en plus le bandeau du réseau éducatif www.edunet.tn.

## Dossier technique

### 1- Présentation du système

**a- Description.** L'unité de production de pots de miel se compose de quatre modules distincts :
- module de fabrication des pots par thermoformage ;
- module de remplissage des pots en miel ;
- module de fermeture des pots par soudage et découpage par groupe de 4 pots ;
- module d'empaquetage par paquet de 12 groupes.

[Figure : ❶ → Fabrication des pots → ❷ → Remplissage de 4 pots groupés → ❸ → Soudage → ❹ → Empaquetage de 48 pots → ❺. ❶ bandes de plastique ; ❷ bandes de 4 pots vides ; ❸ bandes de 4 pots pleins ; ❹ groupes de 4 pots soudés ; ❺ paquets contenant 12 groupes de 4 pots chacun. Photo : « Le pot est le contenant dans lequel est injecté le miel. »]

L'étude va porter sur le poste de **remplissage** des pots. Quatre pots sont remplis en même temps. Ce poste se compose de trois parties :
- un module de production d'eau chaude pour faire fondre le miel ;
- un module du dosage et d'injection du miel dans les pots actionné par le vérin C1 ;
- une carte à microcontrôleur permettant la gestion de l'ensemble.

### b- Fonctionnement du poste de remplissage

[Figure 1 : cuve de miel avec vérin C1 (vertical) et vérin C2 (horizontal), 4 buses, capteurs ℓ10, ℓ11, ℓ20, ℓ21, S1, S2, S3 ; tapis roulant Tp1 entraîné par le moteur réducteur Mt1.]

Le miel injecté est d'abord amené à une température de 74 °C pour le liquéfier grâce à un circuit d'eau chaude circulant autour de la cuve de miel (cette température doit être maintenue constante afin de faire fondre le miel sans déformer les pots).

L'arrivée des pots du poste de fabrication auprès d'un capteur **S1** et la condition initiale provoquent le cycle suivant :
- amener les pots sous les pistons seringues par le tapis roulant **Tp1** entraîné par un moteur réducteur **Mt1** avec une vitesse lente jusqu'à l'action sur le capteur **S2** ;
- descendre l'ensemble (cuve + buses + vérin C2) par le vérin **C1** ;
- remplir au miel les quatre pots par la rentrée puis la sortie du vérin **C2** ;
- remonter l'ensemble (cuve + buses + vérin C2) en position haute par la rentrée du vérin **C1** ;
- amener les pots remplis par le tapis **Tp1** avec une vitesse rapide jusqu'au poste de soudage et de contrôle détecté par un capteur **S3**.

Le cycle de remplissage se répète à chaque fois qu'un groupe de quatre pots vides se présente auprès du capteur **S1**.

Remarques :
- lors de la mise au point du poste, un problème est apparu : le miel étant visqueux, un fil de miel restait à la fin du remplissage entre les buses et le haut des pots. Pour résoudre ce problème, un temporisateur **T (15 s)** a été rajouté ;
- la régulation de la température du miel n'apparaît pas dans le GRAFCET.

### 2- Choix technologiques

**a- Tableau d'identification des entrées/sorties**

| Action | Actionneurs | Préactionneurs | Capteurs |
|---|---|---|---|
| Déplacer les pots | Mt1 : moteur électrique à courant continu à aimant permanent | KM1 : contacteur vitesse rapide ; KM2 : contacteur vitesse lente | S1 : présence pots ; S2 : pots sous buses ; S3 : pots au poste de soudage |
| Déplacer l'ensemble cuve + buses + vérin C2 | C1 : vérin pneumatique double effet | Distributeur 5/2 : 14M1 / 12M1 | ℓ11 : cuve en bas ; ℓ10 : cuve en haut |
| Doser et injecter le miel | C2 : vérin pneumatique double effet | Distributeur 5/2 : 14M2 / 12M2 | ℓ21 : fin d'injection du miel ; ℓ20 : fin d'aspiration du miel |
| | | Temporisateur T | t |

**b- Affectation des entrées/sorties au microcontrôleur**

| Entrées système | S1 | S2 | S3 | ℓ10 | ℓ11 | ℓ20 | ℓ21 |
|---|---|---|---|---|---|---|---|
| Entrées microcontrôleur | RA0 | RA1 | RA2 | RA3 | RA4 | RB0 | RB1 |

| Sorties système | KM1 | KM2 | 12M1 | 14M1 | 12M2 | 14M2 |
|---|---|---|---|---|---|---|
| Sorties microcontrôleur | RB2 | RB3 | RB4 | RB5 | RB6 | RB7 |

### 3- Contrôle de la température de la liquéfaction du miel

Afin de pouvoir remplir les pots en miel, ce dernier doit être liquéfié. Pour cela l'eau chaude circulant autour de la cuve de miel doit être amenée à une température de **74 °C ± 1 °C**. Le schéma synoptique de la carte qui gère la régulation en température du circuit d'eau chaude est le suivant :

[Figure 2 : diviseur R2 = 3 kΩ / R1 = 1 kΩ alimenté en +12 V (tension V aux bornes de R1) ; suiveur (sortie V1) ; amplificateur non inverseur avec R3 = 1 kΩ et RT (sortie V2) ; amplificateur +12 V avec Rx et R donnant V3 = 12,18 V ; deux comparateurs alimentés en +15 V (ε1 → V4 = entrée S, ε2 → V5 = entrée R d'une bascule SR, sortie Q) ; Q → R → transistor T1, relais avec diode DR (alimentation 24), contact 220 V vers l'élément chauffant.]

R0 = 100 Ω ; α = 0.4 (coefficient) ; θ : température ; RT = R0 (1 + α.θ).

Le capteur de température utilisé est une sonde PT100, la résistance RT de ce capteur varie en fonction de la température selon la relation **RT = R0 (1 + α.θ)**.

### 4- Comptage des pots

Le comptage des groupes de quatre pots est réalisé à l'aide d'un **capteur optique** associé à un compteur binaire : capteur optique → circuit de mise en forme → compteur modulo 12 (sorties Q0, Q1, Q2, Q3). On utilise un compteur à base de circuit intégré 7493.

[Figure 3 : 7493 = 4 bascules JK à front descendant ; la première (horloge CP0 barre, sortie Q0) indépendante ; les trois autres en cascade (horloge CP1 barre ; Q1, Q2, Q3) ; remise à zéro commune par porte NON-ET d'entrées MR1 et MR2.]

### 5- Dispositif d'entraînement du tapis roulant

L'entraînement du tapis roulant est assuré par un moteur et un réducteur à deux étages de réduction (engrenage à dentures droites (25,31) et roue et vis sans fin (7,18)). [sic : d'après la nomenclature et les questions, l'engrenage droit est (5,22) et la vis sans fin est (15) avec la roue (18)]

### Nomenclature — Dispositif d'entraînement du tapis roulant (Échelle : 1:2) [sic : le dessin porte « ECHELLE : 3:4 »]

La nomenclature ne donne ni matière ni observations.

| Rp | Nb | Désignation |
|---|---|---|
| 1 | 1 | Cloche |
| 2 | 2 | Roulement à une rangée de billes type BC |
| 3 | 1 | Arbre moteur |
| 4 | 1 | Couvercle |
| 5 | 1 | Pignon |
| 6 | 1 | Clavette parallèle, forme A, 4x4x20 |
| 7 | 1 | Anneau élastique |
| 8 | 1 | Corps intermédiaire |
| 9 | 1 | Couvercle |
| 10 | 1 | Cales |
| 11 | 3 | Vis à tête cylindrique à six pans creux, M6x20 |
| 12 | 1 | Coussinet à collerette fritté |
| 13 | 1 | Bouchon de remplissage |
| 14 | 1 | Carter |
| 15 | 1 | Vis sans fin, Z15 = 2 filets |
| 16 | 1 | Coussinet à collerette fritté |
| 17 | 1 | Bouchon de vidange |
| 18 | 1 | Roue |
| 19 | 1 | Arbre de sortie |
| 20 | 3 | Vis à tête cylindrique à six pans creux, M6X20 |
| 21 | 1 | Clavette parallèle, forme A, 6x6x30 |
| 22 | 1 | Roue |

[Figure : dessin d'ensemble A-A (page 5/5). Moteur électrique (stator, rotor) dont l'arbre 3 est porté par deux roulements 2 dans la cloche 1 et le couvercle 4 ; pignon 5 (clavette 6, anneau élastique 7) en bout de 3, engrenant avec la roue 22 montée sur la vis sans fin 15 ; corps intermédiaire 8, couvercle 9, cales 10, vis 11 ; 15 guidée par les coussinets 12 (dans le couvercle 9) et 16 (dans le carter 14) ; la vis 15 engrène avec la roue 18 clavetée (21) sur l'arbre de sortie 19, perpendiculaire ; bouchons 13 et 17 ; vis 20.]

## Partie A — Génie mécanique

En se référant au dessin d'ensemble du dispositif d'entraînement du tapis roulant et à sa nomenclature (dossier technique pages 4/5 et 5/5).

### 1. Étude du dispositif d'entraînement du tapis roulant

**1-1** Compléter le diagramme F.A.S.T relatif à la fonction FT1 en indiquant les fonctions techniques et les composants manquants.

FT1 : « Entraîner en rotation l'arbre de sortie du moto réducteur ».

| Repère | Fonction technique | Composants |
|---|---|---|
| FT11 | Convertir l'énergie électrique en énergie mécanique | Moteur électrique |
| FT12 | Transmettre le mouvement de l'arbre moteur (3) à l'arbre de sortie (19) | (se décompose en FT121 à FT124) |
| FT121 | Transmettre le mouvement de l'arbre moteur (3) à la vis sans fin (15) | ………… |
| FT122 | Guider en rotation l'arbre moteur (3) | ………… |
| FT123 | ………… | Vis sans fin (15) et roue dentée (18) |
| FT124 | ………… | Coussinets à collerette (12) et (16) |

- composants de FT121 [faisable]
- composants de FT122 [faisable]
- fonction FT123 [faisable]
- fonction FT124 [faisable]

**1-2** Compléter le schéma cinématique. [faisable]

[Figure : schéma cinématique. Moteur fixé au carter du réducteur (bâti) ; arbre moteur → liaison à compléter avec le bâti (ellipse pointillée) → liaison à compléter avec la roue 5 (ellipse pointillée) ; 5 engrène avec la roue repérée « 21 » [sic : la roue est le repère 22 ; 21 est la clavette] ; l'arbre de cette roue traverse une liaison à compléter avec le bâti (ellipse pointillée) puis porte la vis 15 ; la vis 15 engrène avec la roue 18, dont l'axe (perpendiculaire) est lié au bâti.]

### 2. Étude du moteur réducteur

Le tapis d'amenée des pots de miel est entraîné par un moteur et un réducteur de vitesse à deux étages (voir dossier technique, page 5/5). Sachant que :
- l'entraxe a₅₋₂₂ = 66 mm ; le module de l'engrenage cylindrique (5-22) est m = 2 mm ;
- le diamètre primitif d₅ = 56 mm ; Z₁₈ = 38 dents ; Z₁₅ = 2 filets ;
- le couple transmis par l'arbre de sortie (19) est C₁₉ = 90 Nm à une vitesse de rotation N₁₉ = 54 tr/min ;
- le rendement global du réducteur est η = 0.5.

**2-1** Calculer le nombre de dents de la roue (22). Z₂₂ = ………… [faisable]

**2-2** Calculer le rapport de réduction global du réducteur. r_g = ………… [faisable]

**2-3** Calculer la vitesse de rotation de l'arbre d'entrée (3). N₃ = ………… [faisable]

**2-4** Calculer la puissance de l'arbre de sortie (19). P₁₉ = ………… [faisable]

**2-5** Calculer la puissance du moteur. P_m = ………… [faisable]

**2-6** Choisir du tableau ci-dessous le moteur qui convient en cochant la case correspondante. [faisable]

| | Moteur 1 | Moteur 2 | Moteur 3 | Moteur 3 [sic] |
|---|---|---|---|---|
| N_mot (tr/min) | 1400 | 1400 | 1400 | 1410 |
| Puissance (W) | 550 | 750 | 1100 | 1510 |

### 3. Dimensionnement de l'arbre de sortie (19)

L'arbre (19) est assimilé à une poutre de section circulaire pleine de diamètre **d** et de longueur **L = 150 mm**, sollicitée à la torsion simple sous l'action du couple transmis par la vis sans fin (15) et un couple résistant.

On donne : couple C₁₉ = 90 Nm ; module d'élasticité transversal G = 80000 N/mm².

**3-1** Calculer le diamètre minimal d₁₉min de l'arbre pour que l'angle unitaire de torsion ne doit pas dépasser la valeur de 1,9°/m. d₁₉min = ………… [faisable]

**3-2** Dans ce qui suit on suppose que d₁₉ = 28 mm.

**3-2-1** Calculer l'angle de torsion relatif entre les deux sections extrêmes de la poutre. α = ………… [faisable]

**3-2-2** Calculer la contrainte tangentielle maximale. τ_max = ………… [faisable]

### 4. Étude du guidage de la vis sans fin (15)

[Figure : coupe axiale de la vis 15 (axe horizontal). À gauche, couvercle 9 (avec cale 10, vis 11) portant le coussinet à collerette 12, collerette tournée vers l'intérieur du carter ; à droite, carter 14 portant le coussinet à collerette 16, collerette tournée vers l'intérieur ; bouchon 13. **JA** : jeu à l'extrémité droite, entre le bout de l'arbre 15 (surface gauche) et le fond du logement du carter 14 (surface droite). **JB** : jeu côté gauche, entre la face de la collerette du coussinet 12 (surface gauche) et l'épaulement de la vis 15 (surface droite). Les deux flèches pointent vers la droite. Aucune valeur numérique.]

**4-1** La condition JA est-elle minimale ou maximale ? Justifier. [dessin indispensable]

**4-2** Tracer les chaînes de cotes relatives aux conditions JA et JB. [dessin indispensable]

### 5. Représentation graphique du couvercle (9)

En se référant au dessin d'ensemble du dispositif du tapis roulant et à sa nomenclature (dossier technique, pages 4/5 et 5/5) :

**5-1** Compléter le dessin du produit fini du couvercle (9) à l'échelle 1:2 par la vue de face en coupe A-A et la vue de gauche. [dessin indispensable]

**5-2** Inscrire les cotes dimensionnelles des surfaces fonctionnelles. [dessin indispensable]

**5-3** Inscrire les tolérances géométriques. [dessin indispensable]

[Figure : couvercle (9) en 3D (disque avec alésage central, trous de fixation) ; vue A-A incomplète et vue de gauche réduite au contour circulaire, axes à 60° et un trou lamé en haut.]

## Partie B — Génie électrique

### I. Gestion de l'unité de remplissage

En se référant au dossier technique (pages 1/5, 2/5 et 3/5) :

1- compléter le GRAFCET d'un point de vue de la partie commande et celui codé microcontrôleur. [Figure : deux GRAFCET linéaires à 8 étapes (0 à 7) avec bouclage ; actions et réceptivités à compléter ; seule la réceptivité 0→1 du GRAFCET P.C. est donnée : S1.ℓ10.ℓ21.]

2- Pour le microcontrôleur, déduire les valeurs affectées au port A et au port B :
Tris A = (…………)₂ = (…… ……)₁₆ ; Tris B = (…………)₂ = (…… ……)₁₆.

3- Compléter le programme en Mikropascal permettant la gestion de l'unité de remplissage avec le microcontrôleur 16F84A.

```
program remplissage;
Var x0,x1,X2,X3,X4,X5,X6,X7,T :byte;          //Déclaration des variables internes
begin
X0:=1; X1:=0; X2:=0;X3:=0;X4:=0;X5:=0;X6:=0;X7:=0;T:=0;
trisA:= $FF; trisB:=$03;                      //Configuration des ports A et B
while true do                                 //Boucle infinie
begin
if ((X0=1) and (PortA.0=1) and (PortB.1=1) and (PortA.3=1)) then begin X1:=1;X0:=0; end;   //Activation de X1 et désactivation de X0
if ( (X1=1) and (PortA.1=1)) then begin X2:=1;X1:=0; end;    //…………………
if ( (X2=1) and (PortA.4=1)) then begin X3:=1;X2:=0; end;    //Activation de X3 et désactivation de X2
if ( (X3=1) and (PortB.0=1)) then begin X4:=1;X3:=0; end;    //Activation de X4 et désactivation de X3
…………………  (4 lignes)                                        //Activation de X5 et désactivation de X4
if ( (X5=1) and (T=1) ) then begin X6:=1;X5:=0; end;         //Activation de X6 et désactivation de X5
if ( (X6=1) and (PortA.3=1) ) then begin X7:=1;X6:=0; end;   //Activation de X7 et désactivation de X6
if ( (X7=1) and (PortA.2=1) ) then begin X0:=1;X7:=0; end;   //Activation de X0 et désactivation de X7
if X1= 1 then PortB.3:=1 else PortB.3:= 0;    //…………………
if X2= 1 then PortB.5:=1 else PortB.5:= 0;    // Programmation de RB5
………………………                                    // Programmation de RB6
if X4= 1 then PortB.7:=1 else PortB.7:= 0;    // Programmation de RB7
if X5= 1 then begin vdelay_ms(15000); T:=1; end; else T:=0;
if X6= 1 then PortB.4:=1 else PortB.4:= 0;    // Programmation de RB4
if X7= 1 then PortB.2:=1 else PortB.2:= 0;    // …………………
end.
```

### II. Étude de la régulation de la température du miel

En se référant au schéma synoptique de la carte de commande (page 3/5 du dossier technique) :

1- Déterminer la valeur de V.
2- Exprimer V1 en fonction de V et déduire sa valeur.
3- Dans la suite on admet que **V1 = 3 volts** :
a- Montrer que : V2 = (R3 + RT).V1 / R3.
b- Déterminer pour θ = 73, θ = 74 et θ = 75 °C les valeurs de RT et de V2 (tableau à compléter).
c- Exprimer ε1 et ε2 en fonction de V2 et V3 puis ε2 en fonction de ε1.
d- Déterminer la valeur de V4 et V5 et l'état de sortie Q du bistable SR (tableau : ε1 (V), ε2 (V), V4 (V), V5 (V), état de Q pour V2 < V3, V2 = V3, V2 > V3).

### III. Étude du moteur à courant continu Mt1

Le moteur Mt1 du tapis Tp1 est à excitation indépendante constante, sa résistance d'induit Ra = 0.8 Ω et il est alimenté par une tension U réglable. À vide, on relève U0 = 48 V, I0 = 1.5 A.

1- Calculer pour ce régime de fonctionnement à vide les valeurs des pertes collectives.

En charge, l'induit absorbe un courant d'intensité constante Ia = 12 A.

2- Sous une tension U1 = 51 V, le rotor tourne à n1 = 1380 tr/min (**vitesse rapide**).
a- Calculer la valeur de la f.c.é.m E1'.
b- Établir la relation entre E' et n (en tr/min).

3- Sous une tension U2 = 24 V, le rotor tourne à n2 (**vitesse lente**).
a- Calculer la valeur de la f.c.é.m E2'.
b- Calculer la valeur de la vitesse n2.

### IV. Étude du circuit de comptage

Les pots sont empaquetés par lots de 12 groupes (quatre pots par groupe). On désire compter le nombre de groupes en utilisant le circuit intégré 7493 (structure interne à la page 4/5 du dossier technique). Compléter les deux schémas de câblage afin de réaliser un compteur modulo 12 :
a- 1ère solution : le signal issu du capteur est appliqué à l'entrée de l'horloge CP0 barre ;
b- 2ème solution : le signal issu du capteur est appliqué à l'entrée de l'horloge CP1 barre.

[Figure : 7493, broches 5 (+VCC), 10 (GND), 1 (CP1), 14 (CP0), 2 (MR1), 3 (MR2), sorties 11 (Q3), 8 (Q2), 9 (Q1), 12 (Q0).]
