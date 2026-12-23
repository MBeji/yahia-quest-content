---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2017
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2017-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2017-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: f04cc46a6b3a5e716967cec5afc394a22b55ddfbc4ee7eceff741c14c4c0c9d6
lecture: vision
---

> RÉPUBLIQUE TUNISIENNE — MINISTÈRE DE L'ÉDUCATION · EXAMEN DU BACCALAURÉAT, SESSION 2017 · Session de contrôle · Épreuve : Technologie · Section : Sciences Techniques · Durée : 4h · Coefficient : 3.
>
> Constitution du sujet : un dossier technique pages 1/7 à 7/7 ; un dossier réponses pages 1/8 à 8/8. Travail demandé : A- Partie mécanique pages 1/8 à 4/8 (10 points) ; B- Partie électricité pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **ENCAISSEUSE DE COFFRETS D'EXTINCTEURS**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### 1. Présentation

Le système technique (figure 1) est destiné à encaisser dans des cartons des lots de 15 extincteurs d'incendie mis chacun dans un coffret en bois (figure 2). Chaque lot est formé par un empilage de trois couches dont chacune est constituée de 5 coffrets d'extincteurs.

[Figure 1 : tapis d'amenage (moteur Mt1), capteur P0, vérin C1 (capteurs L10, L11), vérin C2 (L20, L21, L22), capteur P1, plateau empileur (moteur Mt2, niveaux N0, N1, N2 de haut en bas), carton vide, tapis d'évacuation (Mt3). Figure 2 : extincteur dans son coffret.]

### 2. Constitution

L'encaisseuse est constituée principalement d' :
- un tapis d'amenage des coffrets d'extincteur jusqu'au capteur P0 ;
- un vérin C1 pour former une couche de 5 coffrets devant le vérin C2 détectée par le capteur P1 ;
- un vérin C2 pour transférer une couche vers le plateau empileur, ou le lot de trois couches dans le carton ;
- un plateau empileur, à mobilité verticale, pour former le lot des 15 coffrets.

### 3. Fonctionnement

**3.1. Empilage.** Les coffrets sont regroupés en couches de 5. Celles-ci seront placées l'une sur l'autre pour former un lot de trois couches à l'aide du plateau empileur (figure 1) selon six étapes :

[Figure 3 : ① Descendre couche 1 ; ② Transférer couche 2 ; ③ Descendre couche 1 et 2 ; ④ Transférer couche 3 ; ⑤ Monter les 3 couches ; ⑥ Lot prêt à être encaissé.]

La montée et la descente, à une même vitesse, du plateau empileur sont assurées par un système vis-écrous. Ce dernier est accouplé au moteur Mt2 par l'intermédiaire de deux embrayages électromagnétiques.

**3.2. Description d'un cycle.** Initialement, les tiges des vérins sont rentrées (L10 = L20 = 1), le plateau empileur est en position haute (N0=1) et présence d'un carton vide détectée par le capteur P2 (non représenté).

[Grafcet synchronisé, point de vue système. Coordination : 0 —(Dcy et Conditions initiales)— 1 (// Enclencher Tâche 1 et initialiser compteur) —Tâche 1 achevée— 2 (Descendre plateau) —Plateau au niveau N1— 3 (// Enclencher Tâche 1) —Tâche 1 achevée— 4 (Descendre plateau) —Plateau au niveau N2— 5 (// Enclencher Tâche 1) —Tâche 1 achevée— 6 (Monter plateau) —Plateau au niveau N0— 7 (// Enclencher Tâche 2) —Tâche 2 achevée— 0. Tâche 1 « former et pousser une rangée » : 10 —Tâche 1 enclenchée— 11 (Amener un coffret) —coffret amené— 12 (Pousser un coffret) —Couche préparée (sinon « Couche non préparée » → 11)— 13 (Pousser une couche) —Couche poussée— 14 —Tâche 1 achevée— 10. Tâche 2 « Encaisser lot dans le carton » : 20 —Tâche 2 enclenchée— 21 (Encaisser un lot dans le carton) —Lot encaissé— 22 —Tâche 2 achevée— 20.]

**Remarques** : la pose devant le plateau empileur et la mise sur le tapis d'évacuation du carton sont réalisées manuellement ; le moteur Mt2 tourne en permanence, son étude ne fera pas l'objet du GRAFCET.

**3.3. Choix des éléments technologiques**

| Action | Actionneur | Préactionneur | Capteur |
|---|---|---|---|
| Entraîner tapis d'amenage | Mt1 : Moteur asynchrone triphasé | KM1 | P0 |
| Former couche de 5 coffrets | Vérin C1 : vérin à double effet | Sortie : 14M1 ; Rentrée : 12M1 | L11 ; L10 |
| Pousser couche ou lot | Vérin C2 : vérin à double effet | Sortie : 14M2 ; Rentrée : 12M2 | L21, L22 ; L20 |
| Monter plateau d'empilage | Embrayage électromagnétique E1 | KA1 | N0, N1, N2 |
| Descendre plateau d'empilage | Embrayage électromagnétique E2 | KA2 | N0, N1, N2 |

### 4. Contrôle de la position du plateau empileur

Le contrôle de la position du plateau empileur est assuré par un circuit électronique utilisé pour compter le nombre de tours de l'arbre moteur Mt2. La hauteur d'une couche est de 8 cm. La montée ou la descente de 8 cm du plateau entre deux niveaux consécutifs correspond à 65,5 tours de l'arbre moteur.

Un capteur magnétique délivre une impulsion à chaque 1/12 de tour du disque solidaire de l'arbre moteur. Le compteur (F2) reçoit le signal CLK et délivre une impulsion (Nc) à chaque fin du cycle de comptage. Cette impulsion est appliquée à l'entrée du circuit (F3) qui fournit trois informations N0, N1 et N2 correspondantes aux niveaux du plateau empileur.

[Figure 4 : KA1 et KA2 (5V, résistances R) → porte « =1 » → porte ET avec Vcp → CLK → Comptage F2 → Nc → Détection des niveaux F3 (N0, N1, N2) ; capteur magnétique → Vp → Mise en forme F1 → Vcp.]

**4.1. Circuit de mise en forme (F1).** A.L.I supposé idéal. Ve = 5V, R1 = 0,1KΩ et R2 = 10KΩ. [Figure 5 : Vp du capteur sur l'entrée + ; pont R2 (haut, sous Ve) – R1 (bas) donnant Vr sur l'entrée − ; sortie Vcp.]

### 5. Fonctionnement du mécanisme de déplacement vertical du plateau empileur

Le mécanisme d'entrainement vertical du plateau empileur, représenté à la page 7/7, fonctionne comme suit :
- **Cas de la montée** : L'excitation de la bobine (KA1) provoque le freinage de la roue dentée (24) et l'arrêt en rotation de l'écrou (17). La rotation de l'arbre moteur (30) est transmise à la vis d'entrainement (19) par l'intermédiaire de l'engrenage (29,8), le plateau d'embrayage inférieur (35) et l'engrenage (36,5). Cette chaine de transmission assure la montée du plateau empileur lié à la vis (19). Le plateau empileur n'est pas représenté sur le dessin d'ensemble.
- **Cas de la descente** : L'excitation de la bobine (KA2) provoque l'arrêt en rotation de la vis d'entrainement (19). La rotation de l'arbre moteur (30) est transmise à l'écrou (17) par l'intermédiaire de l'engrenage (29,8), le plateau d'embrayage supérieur (25) et l'engrenage (24,10). Ceci entraine la descente du plateau empileur.

### 6. Rondelle plate normalisée

| d | t | D |
|---|---|---|
| 4 | 0,8 | 14 |
| 5 | 1 | 16 |
| 6 | 1,2 | 18 |
| 8 | 1,5 | 22 |

(t : épaisseur ; D : diamètre extérieur.)

### 7. Nomenclature — MECANISME D'ENTRAINEMENT DU PLATEAU EMPILEUR

| Rep | Nb | Désignation |
|---|---|---|
| 1 | 1 | Flasque inferieure |
| 2 | 1 | Ecrou à encoches |
| 3 | 1 | Rondelle frein |
| 4 | 1 | Clavette parallèle forme A |
| 5 | 1 | Roue dentée Z5 = …… ? m = 2 |
| 6 | 1 | Bague entretoise |
| 7 | 2 | Roulement à une rangée de billes |
| 8 | 1 | Roue dentée Z8 = 50 |
| 9 | 1 | Carter |
| 10 | 1 | Roue dentée m = 2 |
| 11 | 1 | Clavette parallèle forme A |
| 12 | 6 | Vis à tête hexagonale |
| 13 | 1 | Flasque supérieure |
| 14 | 6 | Rondelle Grower |
| 15 | 2 | Bague entretoise |
| 16 | 1 | Ecrou à encoches |
| 17 | 1 | Ecrou |
| 18 | 1 | Arbre de sortie |
| 19 | 1 | Vis d'entrainement |
| 20 | 2 | Écrou à encoches |
| 21 | 1 | Bobine KA1 |
| 22 | 6 | Garniture |
| 23 | 12 | Rivet F/90 1,5-13 |
| 24 | 1 | Roue dentée m = 2 |
| 25 | 1 | Plateau d'embrayage supérieur |
| 26 | 2 | Roulement à une rangée de billes |
| 27 | 1 | Disque |
| 28 | 1 | Capteur |
| 29 | 1 | Roue dentée Z29 = 25 |
| 30 | 1 | Arbre moteur |
| 31 | 4 | Vis à tête cylindrique à six pans creux |
| 32 | 1 | Clavette parallèle forme A |
| 33 | 4 | Vis à tête hexagonale |
| 34 | 1 | Anneau élastique pour alésage |
| 35 | 1 | Plateau d'embrayage inférieur |
| 36 | 1 | Roue dentée Z36 = …… ? m = 2 |
| 37 | 6 | Vis sans tête |
| 38 | 1 | Bobine KA2 |
| 39 | 2 | Cage à aiguilles |
| 40 | 2 | Ressort |
| 41 | 2 | butée à aiguilles |
| 42 | 1 | Arbre intermédiaire |
| 43 | 1 | Rondelle frein MB |
| 44 | 1 | Roulement à deux rangées de billes BE |
| 45 | 1 | Anneau élastique pour alésage |
| 46 | 12 | Rivet F/90 1,5 - 5 |

### 8. Table de fonctionnement du compteur binaire 4516 (figure 6)

| MR | U/D | CE barré | PL | Action au front montant d'horloge |
|---|---|---|---|---|
| 1 | X | X | X | Forçage à zéro |
| 0 | 1 | 0 | 0 | Comptage (incrémentation) |
| 0 | 0 | 0 | 0 | Décomptage (décrémentation) |
| 0 | X | X | 1 | Chargement des données (D3…..D0) |
| X | X | 1 | X | Blocage |

### 9. Circuit de puissance du moteur Mt2

[Figure 7 : L1, L2, L3 → disjoncteur D → contacts KM2 → relais F → M 3~.]

### 10. Étude de la carte de commande

La partie commande est composée principalement d'une carte électronique à base de microcontrôleur PIC 16F877A. [Figure 8 : RB0–RB7 → interface → 14M1 (Y1), 12M1 (Y2), 14M2 (Y3), 12M2 (Y4), KM1, X1, KA1, KA2 ; RC0–RC7 ← Dcy, N0, N1, N2, P0, P1, L10, L11 ; RD0–RD2 ← L20, L21, L22.]

### 11. Programmation en langage Mikropascal Pro (programme incomplet)

```
program encaisseuse ;                              // Nom du programme
var
X0,X1,X2,X3,X4,X5,X6,X7:byte;                      // Déclaration des variables
X10,X11,X12,X13,X14,X15,X16:byte;
X20,X21,X22,X23:byte;
Y1: sbit at PortB.0;   Y2: sbit at PortB.1;
Y3: sbit at PortB.2;   Y4: sbit at PortB.3;
KM1: sbit at PortB.4;
KA1: sbit at PortB.6;  KA2: sbit at PortB.7;
Dcy: sbit at PortC.0 ;
N0: sbit at PortC.1;   N1: sbit at PortC.2;
N2: sbit at PortC.3;
P0: sbit at PortC.4;   P1: sbit at PortC.5;
L10: sbit at PortC.6;  L11: sbit at PortC.7;
L20: sbit at PortD.0;  L21: sbit at PortD.1;
L22: sbit at PortD.2;
begin                                              // Initialisation
X0:=1; X1:=0; X2:= 0; X3:=0; X4:=0; X5:=0;
X6:=0;  X7:=0;
X10:=1; X11:=0; X12:= 0; X13:=0;
X14:=0;X15:=0;X16:=0;
X20:=1; X21:=0; X22:= 0; X23:=0;
TRISB:=$00; TRISD:=$07; TRISC:=$FF;
portb:=0;
while true do                                      // début boucle infinie
  begin
  if ((X0=1) ……    // Programmation du Grafcet de conduite
  end;
  if ((X10=1) ……   // Programmation du Grafcet Tâche1
  end;
  if ((X20=1) ……   // Programmation du Grafcet Tâche2
  end;
  if ((X2=1) ) ……  // Programmation des sorties
  end;                                             // Fin boucle infinie
end.                                               // Fin programme
```

### Dessin d'ensemble (page 7/7) — MECANISME D'ENTRAINEMENT DU PLATEAU EMPILEUR, échelle 3:2

[Figure : coupe à axes verticaux, avec coupe C-C (cannelures 18 dans 19). Trois ensembles empilés, de haut en bas : flasque supérieure 13, carter 9, flasque inférieure 1, serrés par les vis 12 (rondelles 14). Trois axes, de gauche à droite : axe de la vis/écrou, axe de l'arbre intermédiaire 42, axe du moteur.
- Axe de gauche : arbre de sortie 18 (cannelé en haut) à l'intérieur de la vis creuse 19 (liaison par cannelures) ; l'écrou 17 entoure la vis 19. L'écrou 17 est porté par le roulement à deux rangées de billes 44 dans la flasque 13 (anneau 45, bagues 15, écrou à encoches 16, rondelle 43) et porte la roue 10 (clavette 11), sous le roulement. L'arbre 18 est porté en bas par deux roulements 7 (le supérieur dans le carter 9, l'inférieur dans la flasque 1) ; la roue 5 y est clavetée (4), entre les deux roulements, avec la bague 6 ; écrou 2 et rondelle 3 au bout inférieur.
- Axe du milieu : arbre intermédiaire 42 porté par deux roulements 26 dans le carter 9 (anneau 34) ; la roue 8 y est clavetée (32) au milieu. Plateaux d'embrayage 25 (en haut) et 35 (en bas) liés à 42 par clavettes. En haut, la roue 24 (sur cage à aiguilles 39, butée 41, ressort 40, écrou 20) se trouve entre la bobine KA1 (21, au-dessus, fixée dans la flasque 13 par vis sans tête 37) et le plateau 25 (au-dessous) ; garnitures 22 sur les deux faces. En bas, même montage en miroir : roue 36 entre le plateau 35 (au-dessus) et la bobine KA2 (38, au-dessous). Dans la position dessinée, chaque ressort pousse sa roue contre son plateau d'embrayage, à l'écart de la bobine.
- Engrènements : 24 avec 10 (en haut) ; 8 avec 29 (au milieu) ; 36 avec 5 (en bas).
- Axe de droite : moteur Mt2 (au-dessous du carter, vis 33), arbre moteur 30 portant la roue 29 et, au-dessus, le disque 27 devant le capteur 28.]

## Partie A — Génie mécanique

### 1. Etude fonctionnelle

En se référant au dessin d'ensemble (page 7/7) et à sa nomenclature (page 4/7).

**1.1** Compléter l'extrait du diagramme F.A.S.T relatif à la fonction FP en indiquant les fonctions techniques et les composants/processeurs manquants.

FP : Déplacer verticalement le plateau empileur → FT1 : Assurer la montée du plateau ; FT2 : Assurer la descente du plateau (non développée).
FT1 → FT11 : Transmettre le mouvement de rotation de l'arbre (30) à la vis (19) ; FT12 : Guider en translation la vis (19) par rapport à (18) → Cannelures ; FT13 : Transformer la rotation de (19) en translation → Système vis-écrou (19),(17).

| Fonction technique (sous FT11) | Composants (noms et repères) / processeurs | Étiquette de la case à remplir |
|---|---|---|
| FT111 : Transmettre le mouvement de rotation de l'arbre (30) à l'arbre (42) | …… | [faisable] |
| FT112 : …… | Roulements (26) | [dessin indispensable] |
| FT113 : Freiner la roue (24) | …… | [faisable] |
| FT114 : Transmettre le mouvement de rotation de l'arbre (42) à la roue (36) | Embrayage inférieur (35) + (36) | (donné) |
| FT115 : Transmettre le mouvement de rotation de la roue (36) à l'arbre (18) | Engrenage (36,5) | (donné) |
| FT116 : Guider l'arbre (18) en rotation | …… | [dessin indispensable] |
| FT117 : …… | Cannelures (même case que pour FT12) | [faisable] |

**1.2** En vous référant au dossier technique, compléter le tableau suivant en cochant la ou les cases correspondantes selon les états des bobines KA1 et KA2. [faisable]

| KA1 | KA2 | Montée | Descente | Ni montée ni descente |
|---|---|---|---|---|
| Excitée | Non excitée | | | |
| Non excitée | Excitée | | | |
| Excitée | Excitée | | | |
| Non excitée | Non excitée | | | |

### 2. Etude cinématique

**2.1** En se référant au dessin d'ensemble, compléter le schéma cinématique du mécanisme d'entrainement du plateau empileur. [dessin indispensable]

[Figure : bâti 9 ; en haut roue 10 sur l'axe de gauche, avec un cercle de liaison à compléter et deux guides de part et d'autre ; au milieu la vis 19 (cadre) avec un cercle à compléter entre 19 et 18 ; en bas roue 5 sur 18 et un cercle à compléter entre 18 et le bâti hachuré. Sur l'arbre 42 : roue 24 (en haut) et roue 36 (en bas), chacune avec un cercle à compléter, ressort, garnitures et bobine (21 en haut, 38 en bas) ; roue 8 au milieu engrenant avec 29 ; moteur Mt2 sous la roue 29, sa liaison déjà dessinée.]

**2.2** Recherche du pas de la vis d'entrainement (19). On donne :
- La hauteur d'une couche de coffrets d'extincteurs est **h = 80mm**. La montée du plateau de cette hauteur exige un nombre de tour du moteur égal à 65,5 tours.
- Z29 = 25 dents et Z8 = 50 dents.
- Le rapport de transmission de l'engrenage (Z36, Z5) est r = 11/18.
- L'entraxe a36-5 = 58mm.
- Les roues (36), (5), (24) et (10) sont de même module m = 2mm.

**2.2.1** Calculer la course totale Ct de la montée du plateau après avoir formé un lot de 3 couches. Ct = …… [faisable : avec la figure 3 (la montée part du niveau N2 et s'arrête au niveau N0)]

**2.2.2** Calculer le nombre de dents des roues Z36 et Z5. Z36 = …… ; Z5 = …… [faisable]

**2.2.3** Calculer le rapport global rg du réducteur. rg = …… [faisable]

**2.2.4** Pour préparer un lot de trois couches de coffrets, le plateau parcourt une course totale Ct.
- **a.** Calculer dans ce cas le nombre de tours nm effectué par le moteur. nm = …… [faisable]
- **b.** Déduire le nombre de tour nv effectué par la vis d'entrainement (19). nv = …… [faisable]

**2.2.5** Déterminer le pas p de la vis (19). p = …… [faisable]

### 3. Cotation fonctionnelle

**3.1** Tracer la chaîne de cotes relative à la condition JAmin. [dessin indispensable]

[Figure : dessin partiel du bas du mécanisme (flasque 1, carter 9, vis 12, rondelle 14, roue 5, bague 6, roulements 7 et 7', arbre 18, vis 19, écrou 2, rondelle 3). JAm (flèche vers le haut) au fond de la flasque 1, sous le bout inférieur de l'arbre 18 : entre la face intérieure du fond de 1 et le bout de l'arbre 18 (surfaces MESURÉES sur le tracé).]

**3.2** A partir de la chaîne de cotes relative à JB tracée, calculer : JBMax, JBmin et déduire JB. On donne : B1 = 79 ±0,05 ; B12 = 68 ±0,4 ; B14 = 2 ±0,05. JBMax = …… ; JBmin = …… ; JB = …… [faisable : la chaîne est donnée, à refaire en SVG]

[Figure (chaîne JB, surfaces lues sur le tracé) : de bas en haut, la tête de la vis 12 est sous la flasque 1, avec la rondelle 14 entre les deux ; la vis monte à travers 1 et se visse dans le carter 9, posé sur la face supérieure de 1. **B1** : hauteur de la flasque 1, de sa face d'appui sur 9 (en haut) à sa face d'appui sur la rondelle (en bas). **B14** : épaisseur de la rondelle 14, sous la flasque 1. **B12** : sur la vis 12, de sa face sous tête (contre la rondelle) au début de la partie filetée (bout de la tige lisse), vers le haut. **JB** (flèche vers le haut) : du début du filetage de la vis 12 à la face de contact 1/9. Les trois cotes sont sur des lignes verticales parallèles.]

### 4. Etude de résistance des matériaux

En pleine charge, l'arbre (18) transmet un couple maxi CMaxi = 8 Nm. Cet arbre est assimilé à une poutre cylindrique pleine de résistance pratique Rpg = 40 N/mm² et un module d'élasticité transversale G = 8·10⁴ N/mm².

**4.1** Condition de résistance : calculer le diamètre minimal d1mini de l'arbre pour qu'il résiste à ce couple. d1mini = …… [faisable]

**4.2** Condition de rigidité : calculer le diamètre minimal d2mini de l'arbre pour que l'angle unitaire de torsion θ ne dépasse pas la valeur de 1,5·10⁻⁴ rad/mm. d2mini = …… [faisable]

**4.3** Quel diamètre minimal d18mini faut-il choisir pour respecter les deux conditions ? d18mini = …… [faisable]

### 5. Représentation d'une solution constructive

Compléter à l'échelle 3:1 le dessin d'ensemble partiel en représentant la liaison entre l'arbre (30), le disque (27) et la roue (29). Cette liaison complète est réalisée par une vis à tête hexagonale M5 x 10, une rondelle plate et une clavette parallèle forme A. [dessin indispensable]

[Figure : bout de l'arbre 30 (vertical) portant la roue 29 et, au-dessus, le disque 27 ; tête de vis hexagonale dessinée au-dessus ; capteur 28 à droite, vissé dans la paroi.]

## Partie B — Génie électrique

### 1. Etude du fonctionnement du système

Compléter le grafcet de coordination et le grafcet de la tâche 1 d'un point de vue partie commande.

[Figure — Coordination : 0 —Dcy . N0 . L10 . L20— 1 (C:=0) —X16— 2 (KA2) —……— 3 —……— 4 (KA2) —……— 5 —……— 6 (KA1) —……— 7 —……— 0. Tâche 1 : 10 —X1+X3+X5— 11 (……) —P0— 12 (……) —……— 13 (12M1) —L10.P1 (reprise vers 11 : L10 . NON P1)— 14 (14M2) —L21— 15 (……) —L20— 16 —X2+X4+X6— 10. Tâche 2 (donnée) : 20 —X7— 21 (14M2) —L22— 22 (12M2) —L20— 23 —X0— 20.]

### 2. Etude du moteur d'entrainement de l'empileur Mt2

Mt2 : moteur asynchrone triphasé MHL6065K ; plaque : 200 W ; (230/400) V, 50 Hz. Sur un réseau triphasé 400 V entre phases, 50 Hz, il absorbe 0,39 A avec cos φ = 0,83.

**2.1** Calculer la tension simple du réseau. **2.2** Mode de couplage ? Justifier. **2.3** Exprimer puis calculer : a. la puissance absorbée ; b. le rendement en %. **2.4** Compléter le tableau (nom et fonction de D, KM2, F).

### 3. Etude du circuit de mise en forme (F1)

Voir figure 5. **3.1** Fonction réalisée par l'A.L.I. ? **3.2** Exprimer Vr = f(R1, R2, Ve) ; valeur en mV. **3.3** Représenter Vr = f(t) sur le repère 1. **3.4** Représenter Vcp = f(t) sur le repère 2.

[Figure : repère 1 : Vp(t) en mV (graduations 0, 25, 50, 75, 100, 125), deux impulsions de crête 125 mV sur 0…2T ; repère 2 : Vcp (0 à 5 V) vierge.]

### 4. Etude du circuit compteur (F2)

**4.1** Nombre d'impulsions N délivrées par le capteur quand le plateau se déplace de 8cm. **4.2** Modulo du compteur, résultat en binaire. **4.3** Compteur formé de trois 4516 en cascade : équation simplifiée de MR. **4.4** Compléter le schéma. [Figure : trois 4516 en cascade (TC barré → CLK suivant), MR du premier via OU avec X1, porte ET à 4 entrées → Nc.]

### 5. Détection des niveaux du plateau empileur (F3)

[Figure : un 4516 (CLK = Nc ; MR = X1 + Q2) et portes ET/inverseurs donnant N0, N1, N2.]

**5.1** Le 4516 est câblé en compteur modulo 4 : équation de MR. **5.2** Équations de N0, N1, N2 en fonction de Q0 et Q1. **5.3** Compléter les chronogrammes. **5.4** Quel niveau (N0, N1 ou N2) est à 1 lorsque l'entrée CLK (figure 4) délivre 1020 impulsions ?

### 6. Programmation de la tâche 2

Écrire les instructions du programme pour : activation de 21 et désactivation de 20 ; de 22 et désactivation de 21 ; de 23 et désactivation de 22 ; de 20 et désactivation de 23.
