---
source: officiel
examen: "examen du baccalauréat — section sciences techniques"
matiere: technologie
session: 2012
type_session: controle
page: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2012-contr%C3%B4le.pdf"
reheberge_par: devoir.tn (portail du Ministère injoignable depuis le cloud)
fichier: "https://www.devoir.tn/secondaire/Doc/4-%C3%A8me-%D9%85%D9%88%D8%A7%D8%B6%D9%8A%D8%B9-%D8%A7%D9%84%D8%A8%D9%83%D8%A7%D9%84%D9%88%D8%B1%D9%8A%D8%A7/Technique/technique/technique-2012-contr%C3%B4le.pdf"
consulte_le: 2026-12-23
sha256: 7c72a2ccda08787d35086617d076c5c20bb2ee398f5938aba15c9cb8df4d6d23
lecture: vision
---

> REPUBLIQUE TUNISIENNE — MINISTERE DE L'EDUCATION · SESSION DE CONTROLE · EXAMEN DU BACCALAURÉAT, SESSION DE JUIN 2012 · SECTION : SCIENCES TECHNIQUES · EPREUVE : TECHNOLOGIE · DURÉE : 4 heures · COEFFICIENT : 3.
>
> Constitution du sujet : un dossier technique, pages 1/5 à 5/5 ; un dossier réponses, pages 1/8 à 8/8. Travail demandé : A. Partie génie mécanique, pages 1/8 à 4/8 (10 points) ; B. Partie génie électrique, pages 5/8 à 8/8 (10 points). « Observation : Aucune documentation n'est autorisée. L'utilisation de la calculatrice est permise. »
>
> Système : **TAPIS DE COURSE**. L'en-tête du Ministère est bien visible (page 1).

## Dossier technique

### I- Présentation

Le tapis de course schématisé par la figure ci-contre est un système complet de fitness. Il permet à l'utilisateur de pratiquer le sport de course à domicile.

[Figure : photo du tapis de course avec console.]

### II- Fonctionnement

L'utilisateur court sur un tapis mobile entraîné dans le sens inverse de la course. La vitesse de déplacement du tapis est réglable pour permettre au coureur de changer son rythme de course tout en restant sur place.
Le système propose quatre programmes préréglés en fonction des fréquences cardiaques.
La gestion du tapis est réalisée comme suit :
- Le tapis roulant est initialement entraîné à une vitesse faible (Prog. 1 par défaut).
- L'utilisateur peut changer le programme de fonctionnement à volonté pour varier la vitesse.
- Après deux minutes de fonctionnement, trois diodes électroluminescentes signalent l'efficacité du programme choisi par comparaison avec la fréquence cardiaque de l'utilisateur.
- La console informe en permanence l'utilisateur de sa fréquence cardiaque.
- Pour développer plus d'effort, l'utilisateur peut régler l'inclinaison du tapis roulant (ce cas ne fait pas partie de l'étude).

### III- Détection du rythme cardiaque

**a- Principe.** L'activité du cœur provoque la circulation du sang à travers tout l'organisme selon un rythme cardiaque donné. On exploite la variation de la transparence du doigt, due à la circulation sanguine, pour détecter ce rythme en utilisant un capteur optique comme le montre la figure ci-contre.

[Figure : doigt entre un émetteur et un récepteur.]

**b- Schéma synoptique.** La carte électronique du système peut être représentée par le schéma synoptique suivant :

[Figure : Capteur (source lumineuse, doigt, capteur optique) → Adaptation du signal → Amplification → Mise en forme → Comptage → Conversion numérique analogique → Commande moteur ; Comptage → Signalisation de l'efficacité, Affichage du rythme.]

**c- Mise en forme du signal issu du capteur.** Une fois adapté et amplifié, le signal issu du capteur optique doit être mis en forme par l'un des montages électroniques à base d'A.L.I. suivants :

[Figure : six montages à A.L.I.
- Montage 1 : Ve sur l'entrée +, source 0,5 V (fléchée vers le bas) sur l'entrée −, alimentation +Vcc / −Vcc.
- Montage 2 : Ve sur +, entrée − à la masse, alimentation +Vcc / masse.
- Montage 3 : Ve sur +, entrée − à la masse, alimentation : symbole de masse en haut [sic], −Vcc en bas.
- Montage 4 : inverseur, résistance R en entrée sur −, résistance R de contre-réaction, + à la masse, ±Vcc.
- Montage 5 : Ve sur +, source 0,5 V (fléchée vers le haut) sur −, alimentation +Vcc / masse.
- Montage 6 : Ve sur +, entrée − reliée à la masse par R, contre-réaction R, ±Vcc.]

**d- Comptage des impulsions du rythme cardiaque.** Pour connaître le nombre des impulsions cardiaques par minute, on procède comme suit :
- comptage des impulsions issues du capteur optique, durant une minute ;
- lecture et affichage du nombre des impulsions comptées ;
- remise à zéro (RAZ) du compteur. Puis, un nouveau cycle de comptage recommence.

Le schéma de la carte de commande du système est le suivant :

[Figure : trois compteurs 4518 (unités, dizaines, centaines) → décodeurs 4511 → afficheurs 7 segments ; quatrième 4518 (horloge base de temps, Q0 et Q3) et portes (Comptage, Lecture, RAZ) pour la gestion de comptage ; deux verrous 4508 → PIC 16F84A (RA0 à RA4) ; RB0 bouton « Choix du programme » ; RB1 à RB4 LED Prog.1 à Prog.4 et entrées d'un CNA de sortie Vx ; RB5, RB6, RB7 LED Faible, Bon, Fort.]

**e- Affichage de la zone de travail cardiaque.** Durant l'exercice d'entraînement physique, l'utilisateur se renseigne sur l'efficacité du programme choisi par trois diodes électroluminescentes fonctionnant comme suit :
- une Led jaune D1 s'allume pour un exercice inefficace (faible) ;
- une Led verte D2 s'allume pour un exercice efficace (Bon) ;
- une Led rouge D3 s'allume pour un exercice surpuissant (fort).

On note Fc : fréquence cardiaque de l'utilisateur en battements/minute ; Fp : fréquence cardiaque préprogrammée en battements/minute.

Une comparaison entre Fc et Fp est effectuée pour savoir quelle diode led doit être allumée. Le choix du programme et le contrôle de l'efficacité de l'exercice relatif sont gérés par un microcontrôleur PIC 16F84A.

### IV- Description de la partie opérative

L'étude de la partie opérative portera principalement sur la fonction technique « déplacer le tapis » assurée par le système d'entraînement du tapis de course représenté sur le dessin d'ensemble à la page 5/5.

La poulie flasquée (5), encastrée sur l'arbre moteur (29), transmet le mouvement de rotation au rouleau avant grâce à la courroie crantée (8) et la poulie réceptrice (33). La tension du tapis est assurée par le recul du rouleau arrière (18).

La tension de la courroie crantée est assurée par la variation de l'inclinaison du moteur à courant continu. L'inclinaison du tapis est produite par un motoréducteur monté entre le cadre d'inclinaison articulé (9) et le châssis comme le montre la figure suivante :

[Figure : vue 3D : tapis, rouleau avant, courroie crantée, moteur à courant continu, motoréducteur, cadre d'inclinaison, châssis.]

### V- Eléments standards

**Anneaux élastiques pour arbres** [Figure : d, e (h11), c, f min, g ; « c : espace libre nécessaire au montage »]

| d | e | c | f | g |
|---|---|---|---|---|
| 15 | 1 | 23,2 | 1,1 | 14,3 |
| 17 | 1 | 25,6 | 1,1 | 16,2 |
| 20 | 1,2 | 29 | 1,3 | 19 |

**Anneaux élastiques pour alésages** [Figure : D, E (h11), C, F min, G]

| D | E | C | F | G |
|---|---|---|---|---|
| 20 | 1 | 10,6 | 1,1 | 21 |
| 40 | 1,75 | 27,4 | 1,85 | 42,5 |
| 60 | 2 | 44,4 | 2,15 | 63 |

### Nomenclature — Système d'entraînement du tapis, tapis de course (page 5/5)

La nomenclature ne donne ni matière ni observations.

| Rep | Nb | Désignation |
|---|---|---|
| 01 | 02 | Ecrou frein M5 |
| 02 | 02 | Vis à tête hexagonale M5 |
| 03 | 01 | Flasque avant |
| 04 | 01 | Porte balai |
| 05 | 01 | Poulie flasquée |
| 06 | 01 | Clavette forme A |
| 07 | 01 | Anneau élastique pour arbre |
| 08 | 01 | Courroie crantée |
| 09 | 01 | Cadre d'inclinaison |
| 10 | 02 | Embout soudé d'articulation |
| 11 | 01 | Chassis mécano-soudé |
| 12 | 02 | Vis à tête hexagonale M10 |
| 13 | 02 | Bague d'articulation |
| 14 | 02 | Rondelle plate |
| 15 | 02 | Ecrou hexagonal M10 |
| 16 | 01 | Tapis |
| 17 | 03 | Boitier soudé |
| 18 | 02 | Rouleau |
| 19 | 01 | Arbre rouleau arrière |
| 20 | 04 | Bague de guidage |
| 21 | 04 | Anneau élastique pour alésage |
| 22 | 02 | Rondelle plate |
| 23 | 02 | Vis à tête cylindrique à six pans creux M6 |
| 24 | 01 | Flasque arrière |
| 25 | 02 | Bague de guidage à collerette |
| 26 | 01 | Ventilateur |
| 27 | 01 | Corps |
| 28 | 01 | Inducteur |
| 29 | 01 | Arbre moteur |
| 30 | 01 | Collecteur |
| 31 | 02 | Balai |
| 32 | 02 | Ressort balai |
| 33 | 01 | Poulie réceptrice |
| 34 | 04 | Vis à tête cylindrique à six pans creux M5 |
| 35 | 01 | Boitier porte poulie |
| 36 | 01 | Arbre rouleau avant |
| 37 | 01 | Support |
| 38 | 01 | Vis à tête cylindrique à six pans creux M6 |

[Figure — Dessin d'ensemble, échelle 3:4, format A3, avec « Détail du montage de la poulie réceptrice (33) » et « Détail du montage de l'arbre rouleau avant (36) » en 3D : moteur à courant continu (arbre 29, collecteur 30, balais 31, ressorts 32, porte-balai 4, ventilateur 26, flasques 3 et 24, bagues 25) portant la poulie flasquée 5 (clavette 6, anneau 7) ; courroie 8 → poulie réceptrice 33 fixée par les vis 34 au boîtier 35 du rouleau avant 18′, qui tourne sur l'arbre fixe 36 (bagues de guidage 20, anneaux 21), l'arbre 36 tenu par le support 37 et la vis 38 ; tapis 16 enroulé sur les rouleaux avant 18′ et arrière 18 ; rouleau arrière 18 tournant sur l'arbre fixe 19 (bagues 20, anneaux 21), l'arbre 19 traversé à chaque bout par une vis 23 (rondelles 22) ; cadre d'inclinaison 9 articulé sur le châssis 11 (vis 12, embouts 10, bagues 13, rondelles 14, écrous 15). Le repère 18′ désigne le rouleau avant.]

## Partie A — Génie mécanique

### 1. Analyse fonctionnelle

En se référant au dossier technique du système

**1-1** Justifier l'utilisation de la courroie crantée (08). [faisable]

**1-2** La poulie (05) est flasquée ; justifier la présence des flasques. [faisable]

**1-3** Réglage de la tension du tapis : L'utilisation prolongée du tapis provoque sa dilatation d'où la nécessité de régler sa tension.

- **a-** Expliquer brièvement comment tendre le tapis (16). [faisable] (avec la description « recul du rouleau arrière » par les vis 23 ; le dessin montre le montage)
- **b-** On donne le pas de la vis (23) p = 1 mm.
  - **b-1** Donner l'expression du déplacement. [faisable]
  - **b-2** Déterminer le nombre de tours de la vis (23) n23 pour faire reculer le rouleau arrière de 3 mm. n23 = ………… [faisable]

### 2. Etude cinématique

L'objectif de l'étude est de déterminer la vitesse de rotation maximale du moteur électrique N29.
- Le tapis est réglé à l'horizontale et se comporte comme une courroie.
- La vitesse maximale de défilement du tapis (16) : **V16/châssis = 10 Km/h** (vitesse maximale du coureur autorisée par le tapis).
- Le diamètre d'enroulement du tapis sur le rouleau avant : d(18') = **50 mm**.
- Le diamètre primitif de la poulie réceptrice (33) : **dp33 = 90 mm**.
- Le diamètre primitif de la poulie motrice (05) : **dp05 = 30 mm**.

[Figure : schéma cinématique. Moteur en haut, porté par le cadre 09 ; poulie 05 sur son arbre ; courroie crantée 08 vers la grande poulie 33 située en bas, sur l'axe du rouleau avant (pivot avec le cadre 09) ; rouleau avant 18′ entraînant le tapis.]

**2-1** Déterminer la vitesse angulaire maximale du rouleau avant (18') : ω18'. ω18' = ………… rd/s [faisable]

**2-2** Déduire la vitesse de rotation du rouleau avant (18') : N18'. N18' = ………… tr/min [faisable]

**2-3** Calculer le rapport de réduction du système poulies-courroie crantée r5/33. r5/33 = ………… [faisable]

**2-4** En déduire la vitesse de rotation du moteur N29. N29 = ………… tr/min [faisable]

**2-5** Calcul de puissance. Le couple d'entraînement du rouleau est engendré par une charge tangentielle **T = 200 N**. Calculer la puissance appliquée au niveau du rouleau (18') nécessaire pour entraîner le tapis. P = ………… [faisable]

[Figure : tapis vu de côté sur deux rouleaux, effort T appliqué sur le brin supérieur, V16 = 10 km/h.]

### 3. Etude comportementale

Le rouleau arrière (18) est supposé sollicité à la flexion plane simple sous l'action du tapis. Le tapis tendu exerce une charge uniformément répartie sur une partie de la longueur du rouleau. La charge équivalente Q est estimée à **400 N**, le tapis est de largeur **500 mm**. Le rouleau et son arbre sont assimilés à une poutre cylindrique modélisée comme suit :

‖R_A‖ = ‖R_D‖ = **200 N**

[Figure : poutre horizontale, points A, B, C, D dans cet ordre ; AB = 25, BC = 500, CD = 25 (mm) ; appuis en A et D ; R_A en A et R_D en D vers le haut ; charge uniformément répartie q sur BC vers le bas. Repère x vers la droite, y vers le haut, sens + trigonométrique. Aucune valeur de q écrite.]

On donne le diagramme des efforts tranchant.

[Figure : T(N) en fonction de x (mm), échelle 10 mm → 200 N : T constant négatif (−200) de A à B ; croît linéairement de B à C en passant par zéro au point M (milieu) ; constant positif (+200) de C à D. Seule la valeur 200 est écrite.]

**3-1** Ecrire pour chaque zone l'expression du moment fléchissant et calculer ses valeurs aux points extrêmes.
- Entre A et B : Mfz = ………… ; en A ………… et en B ………… [faisable]
- Entre B et C : Mfz = ………… ; en B ………… , en M ………… et en C ………… [faisable]
- Entre C et D : Mfz = ………… ; en C ………… et en D ………… [faisable]

**3-2** Tracer le diagramme des moments fléchissant le long de la poutre. [faisable] (axes Mf (N·m), échelle 10 mm → 10 N·m ; points A, B, M, C, D)

**3-3** Calculer la contrainte normale maximale de flexion σmax sachant que le module de flexion **IGZ / v = 12000 mm³**. σmax = ………… N/mm² [faisable]

### 4. Cotation fonctionnelle

Tracez les chaînes de côtes qui installent les conditions A et B.

[Figure A : articulation du cadre (coupe axiale horizontale, de gauche à droite) : tête de la vis 12, châssis 11, embout 10 soudé sur le tube du cadre, bague d'articulation 13, rondelle 14, écrou 15. A : flèche vers la droite entre la face droite de l'écrou 15 (surface de gauche) et le bout de la tige de la vis 12 (surface de droite) : dépassement de la vis hors de l'écrou.]

[Figure B : section droite de la poulie 05 sur l'arbre 29 avec la clavette 06. B : flèche vers le haut entre le dessus de la clavette 06 (surface inférieure) et le fond de la rainure du moyeu de la poulie 05 (surface supérieure).]

- chaîne de cotes de la condition A [faisable] (pièces 12, 11, 10, 13, 14, 15 en empilage ; se refait en SVG sur une coupe simplifiée, les surfaces d'appui exactes se lisant sur le dessin)
- chaîne de cotes de la condition B [faisable] (clavette : arbre 29, clavette 06, poulie 05)

### 5. Conception

On se propose d'assurer le guidage en rotation du rouleau (18) par deux roulements à billes à contact radial R1 et R2 (type BC) étanches des deux côtés.

**5-1** Compléter à l'échelle du dessin le montage des roulements en vous aidant des éléments standards de la page 4/5 du dossier technique. [dessin indispensable]

**5-2** Inscrire les côtes tolérancées relatives au montage des roulements. [faisable] (pour les classes de tolérance : arbre 19 fixe, rouleau 18 tournant ; aucun diamètre n'est écrit sur la feuille)

[Figure : dessin à compléter, échelle 1:1 : arbre fixe 19 tenu à ses deux bouts par les vis 23 (rondelles 22) ; roulements R1 et R2 placés dans les boîtiers soudés aux extrémités du rouleau 18.]

## Partie B — Génie électrique

### 1. Etude de la mise en forme du signal

Après adaptation et amplification du signal délivré par le capteur photo-résistance, il est mis en forme avec un montage à base d'amplificateur linéaire intégré. Les signaux avant et après la mise en forme sont les suivants :

[Figure : Ve(V), échelle 0 à 1 (repère 0,5) : impulsions en forme d'arches, crête environ 0,8, palier bas environ 0,1. Vs(V) : créneau 0 / Vcc, à Vcc quand Ve dépasse 0,5.]

- **a-** Déduire la valeur de la tension d'entrée pour laquelle la tension de sortie bascule de 0 V à +Vcc et inversement.
- **b-** En se référant au tableau des différents montages à base d'A.L.I donnés à la page 2/5 du dossier technique, quel est le montage permettant d'aboutir au résultat ci-dessus ?

### 2. Etude du convertisseur numérique analogique

[Figure : sommateur inverseur : R1 = 525 (VB1), R2 = 420 (VB2), R3 = 350 (VB3), R4 = 300 (VB4) sur l'entrée −, contre-réaction R = 840, entrée + à la masse, ±Vcc, sortie Vs, puis un bloc « ? » de sortie Vx.]

- **a-** exprimer Vs en fonction de VB1, VB2, VB3 et VB4.
- **b-** Compléter le tableau ci-dessous en calculant la valeur de la tension Vs pour les différentes valeurs des tensions appliquées à l'entrée.

| VB1 | VB2 | VB3 | VB4 | VS |
|---|---|---|---|---|
| 0 V | 0 V | 0 V | 5 V | …… |
| 0 V | 0 V | 5 V | 0 V | …… |
| 0 V | 5 V | 0 V | 0 V | …… |
| 5 V | 0 V | 0 V | 0 V | …… |

- **c-** En se référant au tableau des montages à base d'A.L.I donné à la page 2/5 du dossier technique, choisir le montage convenable permettant d'avoir Vx = −Vs.

### 3. Asservissement de vitesse

La vitesse de rotation **n** (en tr/min) du moteur est liée à la tension d'alimentation **U** et au couple **T** (en Nm) qu'il fournit par la relation : **n = 15.U − 25.T**. Le moteur est dit « à vide » s'il ne fournit aucun couple, et « en charge » lorsqu'il fournit un couple T = 6 Nm.

- **a-** Pour une tension d'alimentation U = 200 V, calculer la vitesse de rotation à vide n0 et en charge n1. En déduire la variation relative de la vitesse due à la charge Δn1/n0 en % avec Δn1 = n0 − n1.
- **b-** Pour améliorer le comportement de ce moteur vis-à-vis de la charge, on asservit sa vitesse selon le schéma fonctionnel ci-contre. Entourer sur ce schéma fonctionnel les blocs qui traduisent l'équation n = 15.U − 25.T.

[Figure : Vx → comparateur (+, −) → ε → bloc 40 → U → bloc 15 → sommateur (+ ; − venant de T à travers le bloc 25) → n ; retour par le bloc 0.0025.]

- **c-** Le moteur n'est pas chargé (T = 0). Etablir la relation entre n et Vx et en déduire la valeur de la consigne Vx0 qui donne une vitesse de rotation n0 = 3000 tr/min.
- **d-** Exprimer la sortie n en fonction de la consigne Vx et du couple fourni T pour le moteur fonctionnant en charge.
- **e-** Pour la valeur de la consigne Vx0 calculée précédemment, calculer la nouvelle valeur n2 de la vitesse en charge et en déduire la nouvelle variation relative de la vitesse Δn2/n0 en %.
- **f-** Comparer les deux variations Δn/n0 calculées en (a-) et (e-) puis en déduire l'intérêt de la solution mise en œuvre.

### 4. Etude de la base de temps

On se propose de faire l'étude de la fonction « gestion de comptage » (voir le schéma structurel donné à la page 3/5 du dossier technique) à base de bascules D en mode synchrone.

**a-** Compléter la table de vérité du compteur synchrone modulo 10 :

| H | Q3 Q2 Q1 Q0 (n) | Q3 Q2 Q1 Q0 (n+1) | Comp | Lect | Raz |
|---|---|---|---|---|---|
| ↑ | 0000 | 0001 | 1 | 1 | 0 |
| ↑ | 0001 | | 1 | 1 | 0 |
| ↑ | 0010 | | 1 | 1 | 0 |
| ↑ | 0011 | | 1 | 1 | 0 |
| ↑ | 0100 | | 1 | 1 | 0 |
| ↑ | 0101 | | 1 | 1 | 0 |
| ↑ | 0110 | | 1 | 1 | 0 |
| ↑ | 0111 | | 1 | 1 | 0 |
| ↑ | 1000 | | 0 | 0 | 0 |
| ↑ | 1001 | 0000 | 0 | 1 | 1 |

Table de fonctionnement d'une bascule D : ε → D = 1 ; δ → 0 ; µ0 → 0 ; µ1 → 1.

**b-** Compléter les tableaux de Karnaugh et les équations des différentes entrées D0 et D1 des bascules 0 et 1 et des sorties : comptage (Comp), lecture (Lect) et remise à zéro (Raz) : D0 = …… ; D1 = …… ; D2 = Q2 ⊕ (Q1.Q0) (donné) ; D3 = Q0.Q1.Q2 + Q̄0..Q3 [sic] (donné) ; Comp = …… ; Lect = …… ; Raz = …….

### 5. Etude de la carte d'affichage et de commande

Sur la console de commande on trouve : un bouton poussoir pour choisir le programme d'entrainement ; 4 diodes Leds pour indiquer le numéro du programme choisi ; 3 diodes Leds pour renseigner sur l'efficacité du programme choisi.
Pour gérer le fonctionnement des différents éléments de la carte de commande, on utilise un microcontrôleur Pic 16F84 dont le programme en Mikropascal est le suivant :

```
program affichage;                                   //Nom du programme
var Ant,n,xp,Fp :integer;                            //Déclaration des variables
begin                                                //Début programme
trisa:=$ff;                                          //Configuration des entrées /sorties
 trisb:=$01;
portb:=0;
 n:=1;
delay_ms(120000);                                    //Attente de deux minutes
while true do                                        //Début boucle
 begin
if Button(PORTB, 0, 1, 0) then Ant := 255;           //Détection du front montant du signal appliquée sur le portb.0
  if Ant and Button(PORTB, 0, 1, 1) then
  begin                                              //Choix du programme rythme
    n :=n + 1; if n=5 then n:=1;
    Ant := 0;
  end;
    if n=1 then PORTb.1:= 1 else portb.1:=0;
    if n=2 then PORTb.2:= 1 else portb.2:=0;
    if n=3 then PORTb.3:= 1 else portb.3:=0;
    if n=4 then PORTb.4:= 1 else portb.4:=0;
    Fp:= 60+n*20;
Xp:=porta.0*100+(porta.1+porta.2*2+porta.3*4+porta.4*8)*10;   //Renseignement sur l'efficacité du programme choisi
    if xp<(Fp-10) then portb.5:=1 else portb.5:=0;
    if ((xp>=(Fp-10)) and ( xp<(Fp+10))) then portb.6:=1 else portb.6:=0;
    if (xp>= (Fp+10)) then portb.7:=1 else portb.7:=0;
end;                                                 //Fin boucle
end.                                                 //Fin programme
```

En se référent au schéma structurel donné à la page 3/5 du dossier technique et au programme Mikropascal ci-dessus, compléter le tableau ci-dessous pour différents rythmes cardiaques (Fc) du coureur en écrivant Fc en BCD ou en décimal ; calculant Xp et Fp ; cochant la case correspondante à la diode led allumée.

Colonnes : Fc ; Centaines QC3 QC2 QC1 QC0(RA0) ; Dizaines QB3(RA4) QB2(RA3) QB1(RA2) QB0(RA1) ; Unités QA3 QA2 QA1 QA0 ; n ; Xp ; Fp ; L1(RB5) ; L2(RB6) ; L3(RB7).

| Fc | Centaines | Dizaines | Unités | n | Xp | Fp | L1 | L2 | L3 |
|---|---|---|---|---|---|---|---|---|---|
| 64 | …… | …… | …… | 1 | 60 | …… | | | |
| 126 | …… | …… | …… | 2 | …… | …… | | | X |
| …… | 0001 | 0011 | 0111 | 4 | …… | 140 | | | |
